#!/usr/bin/env python3
"""Gavel: typed System One judgments (TypeSafe Jev) for a project lead's decisions.

Usage:
  gavel.py triage   <packet.json|-> [--json]   # a worker return / handback / consult
  gavel.py dispatch <handoff.txt|-> [--json]   # a draft handoff before sending
  gavel.py rank     <items.json>  [--json]     # candidate work items -> ordered list
  gavel.py selftest                            # offline: question maps + redactor, no tokens spent
Key: TYPESAFE_API_KEY from the environment, else read by name from the nearest .env of the working project (never printed).
The judgments are inputs to the lead's decision, never the decision.
"""
import http.client
import io
import json
import os
import pathlib
import re
import ssl
import sys
import tempfile
import urllib.error
import urllib.request
import urllib.response

API = "https://api.typesafe.ai/v1/systemone"; MODEL = "jev-1.14.0"  # fixed: a new version of the skill changes it
# The same patterns as credential_shape in config/deny_patterns.json of the skill jev; change both together.
REDACT = re.compile("|".join((
    # Only here: gavel masks where jev refuses the whole text, so the key itself must go, up to its end or the end of the text.
    r"-----BEGIN[^-]*PRIVATE KEY[^-]*-----[\s\S]*?(?:-----END[^-]*-----|\Z)",
    r"apikey_[A-Za-z0-9_]+",
    r"ghp_[A-Za-z0-9]+",
    r"AKIA[0-9A-Z]{16}",
    r"Bearer[ \t]+(?=[A-Za-z0-9._~+/-]*[0-9])[A-Za-z0-9._~+/-]{16,}={0,2}(?![A-Za-z0-9._~+/-=])",
    r"-----BEGIN[^-]+-----",
    r"(?<![A-Za-z0-9_])github_pat_[A-Za-z0-9_]{30,}",
    r"(?<![A-Za-z0-9_])gh[osur]_[A-Za-z0-9_]{36,}",
    r"(?<![A-Za-z0-9_-])sk-proj-[A-Za-z0-9_-]{48,}",
    r"(?<![A-Za-z0-9_-])xox[a-z]-[A-Za-z0-9-]{24,}",
    r"(?<![A-Za-z0-9_-])AIza[A-Za-z0-9_-]{35}",
)))

def key():
    k = os.environ.get("TYPESAFE_API_KEY")
    if not k:
        # Only the nearest .env of the working project counts, and only an ordinary file of your own.
        p = nearest_env(pathlib.Path.cwd())
        if p:
            if p.is_symlink() or not p.is_file(): sys.exit(f"{p} is not an ordinary file; set TYPESAFE_API_KEY instead")
            if hasattr(os, "getuid") and p.stat().st_uid != os.getuid(): sys.exit(f"{p} belongs to somebody else; set TYPESAFE_API_KEY instead")
            for line in p.read_text().splitlines():
                if line.startswith("TYPESAFE_API_KEY="):
                    k = line.split("=", 1)[1].strip().strip('"').strip("'"); break
            if k: print(f"TYPESAFE_API_KEY read from {p}", file=sys.stderr)
    if not k: sys.exit("TYPESAFE_API_KEY not set and not found in a .env of the working project")
    return k

def mask(value):
    """Mask key shapes in the text itself, before JSON escapes it: a key at the start of a line must be seen too."""
    if isinstance(value, str): return REDACT.sub("<redacted>", value)
    if isinstance(value, list): return [mask(v) for v in value]
    if isinstance(value, dict): return {mask(k): mask(v) for k, v in value.items()}
    return value

def ask(state, questions):
    body = json.dumps({"state": mask(state), "model": MODEL, "questions": questions}).encode()
    req = urllib.request.Request(API, data=body, headers={"Authorization": "Bearer " + key(), "Content-Type": "application/json"})
    return send(req, urllib.request.HTTPSHandler(context=_ssl()))

def nearest_env(here):
    """The nearest .env from here up to the top of the Git repository; without Git only the one in here."""
    up = [here, *here.parents]
    top = next((i for i, r in enumerate(up) if (r / ".git").exists()), 0)
    return next((r / ".env" for r in up[:top + 1] if os.path.lexists(r / ".env")), None)

class NoRedirect(urllib.request.HTTPRedirectHandler):
    """The text and the key go to API and nowhere else: a redirect ends the call."""
    def redirect_request(self, req, fp, code, msg, headers, newurl): return None

def send(req, *handlers):
    try:
        with urllib.request.build_opener(NoRedirect, *handlers).open(req, timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        # Neither the key nor the text nor the answer stands in the message.
        sys.exit(f"TypeSafe answered HTTP {e.code}" + ("; a redirect is never followed, nothing was sent on" if 300 <= e.code < 400 else ""))

def _ssl():
    # ponytail: python.org builds ship no CA bundle; prefer certifi, else the macOS/Linux system bundle
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        for ca in ("/etc/ssl/cert.pem", "/etc/ssl/certs/ca-certificates.crt"):
            if os.path.exists(ca): return ssl.create_default_context(cafile=ca)
    return ssl.create_default_context()

# ponytail: one question set per packet kind; tune wording in references/questions.md, not here.
TRIAGE = {
    "disposition": {"type": "choice", "instructions": "Given `return_text` from a worker and the `dispatch` it answers, what should the lead do next?",
        "criteria": {"accept": "every dispatched step is proven by a receipt a reader could re-verify (SHA, head-object size, test counts, URL)",
                     "rework": "a step is missing, unproven, or contradicted by its own evidence; send back naming the missing receipt",
                     "withdraw": "the dispatched work is no longer needed or was done elsewhere",
                     "consult_owner": "the next step needs a decision only the accountable human can make (irreversible action, spend, product boundary)",
                     "answer_questions": "the worker asks the lead questions that block them; the lead must rule before work continues"}},
    "evidence_quality": {"type": "score", "instructions": "How verifiable is the evidence in `return_text`?",
        "criteria": ["narrative only: claims with no commands, outputs, or identifiers",
                     "commands named but outputs or identifiers missing",
                     "outputs pasted but not tied to an artifact identity (no SHA, object size, run id)",
                     "receipts with identities a reader can re-verify independently"]},
    "silent_gap": {"type": "noul", "instructions": "Does `return_text` present the work as complete while one dispatched step was skipped, deferred, or left unproven without saying so plainly?"},
    "scope_creep": {"type": "noul", "instructions": "Does `return_text` report work outside the scope in `dispatch`?"},
    "irreversible": {"type": "noul", "instructions": "Does `return_text` perform or request an irreversible step (deletion, database reset, restore-over, public publish, spend) that needs the accountable human to say yes first?"},
    "next_owner": {"type": "choice", "instructions": "Who must act next on `return_text`?",
        "criteria": {"lead": "the lead, who is reading this return, adjudicates, integrates, rules, or answers the questions the worker asked", "same_worker": "the same worker continues or reworks", "other_worker": "another lane owns the next step", "accountable_human": "a decision above the lead's authority is required from the accountable human (irreversible action, spend, product boundary)"}},
    "urgency": {"type": "score", "instructions": "How urgent is the lead's action on `return_text`?",
        "criteria": ["backlog: nothing waits on it", "this week: a planned wave waits on it", "today: a gate or another worker waits on it", "now: data, a live system, or a release is at risk"]},
}
DISPATCH = {
    "has_receipt_contract": {"type": "noul", "instructions": "Does `handoff` state, per step, the exact receipt that proves it (command, artifact identity, or expected value)?"},
    "names_gate": {"type": "noul", "instructions": "Does `handoff` say which gate or checklist row the work feeds?"},
    "scope_excluded": {"type": "noul", "instructions": "Does `handoff` say what is explicitly out of scope or owned by another worker?"},
    "blocked_protocol": {"type": "noul", "instructions": "Does `handoff` tell the worker what to do when blocked (consult with options)?"},
    "single_owner": {"type": "noul", "instructions": "Is `handoff` addressed to exactly one owner for one lane, without asking them to do another lane's work?"},
    "weakest_part": {"type": "choice", "instructions": "Which element of `handoff` would most likely cause a bad return?",
        "criteria": {"goal": "the goal is vague", "receipts": "receipts are missing or unverifiable", "order": "dependencies and order are unclear", "scope": "scope boundaries are unclear", "none": "nothing material is missing"}},
}
RANK = {
    "gate_blocking": {"type": "score", "instructions": "How much does delaying `item` block a gate, a release, or another worker, given `context`?",
        "criteria": ["blocks nothing", "blocks a planned wave", "blocks a gate or another worker today", "blocks a release or a human decision now"]},
    "risk_if_delayed": {"type": "score", "instructions": "What is at risk if `item` waits a week, given `context`?",
        "criteria": ["nothing material", "rework or cost", "data loss, security exposure, or customer impact", "irreversible loss"]},
}

def selftest():
    # ponytail: one offline check; it fails if a question map or the redactor breaks
    for name, qs in (("TRIAGE", TRIAGE), ("DISPATCH", DISPATCH), ("RANK", RANK)):
        for qid, q in qs.items():
            assert q["type"] in ("choice", "noul", "score") and q["instructions"].strip(), (name, qid)
            if q["type"] == "choice": assert isinstance(q["criteria"], dict) and len(q["criteria"]) >= 2, (name, qid)
            if q["type"] == "score": assert isinstance(q["criteria"], list) and 2 <= len(q["criteria"]) <= 10, (name, qid)
    # token shapes are assembled at runtime so no credential-looking literal lives in the source
    shapes = ["api" + "key_" + "abc123", "gh" + "p_" + "a" * 16, "AK" + "IA" + "A" * 16, "Bear" + "er " + "a" * 15 + "7", "-----BEG" + "IN KEY-----",
              "github" + "_pat_" + "a" * 30, "gh" + "o_" + "a" * 36, "sk-" + "proj-" + "a" * 48, "xo" + "xb-" + "a" * 24, "AI" + "za" + "a" * 35]
    for text in (" ".join(shapes), "\n".join(shapes)):
        red = mask({"a": [text]})["a"][0]
        assert red.split() == ["<redacted>"] * len(shapes), red
    # a private key goes as a whole, also when its end is missing; what stands around a whole one stays
    begin, end = "-----BEG" + "IN RSA PRIV" + "ATE KEY-----", "-----E" + "ND RSA PRIV" + "ATE KEY-----"
    assert mask(f"before\n{begin}\nsecret\nlines\n{end}\nafter") == "before\n<redacted>\nafter"
    assert mask(f"before\n{begin}\nsecret\nlines") == "before\n<redacted>"
    # a key file above the project is never taken, with Git or without
    with tempfile.TemporaryDirectory() as t:
        above = pathlib.Path(t); project = above / "project"; deep = project / "a" / "b"; deep.mkdir(parents=True)
        (above / ".env").write_text("")
        assert nearest_env(deep) is None
        (project / ".git").mkdir()
        assert nearest_env(deep) is None
        (project / ".env").write_text("")
        assert nearest_env(deep) == project / ".env"
    # a redirect to another host ends the call, and no second request is made (mocked, no network)
    seen = []
    class Mock(urllib.request.HTTPSHandler):
        def https_open(self, req):
            seen.append(req.full_url)
            head = http.client.HTTPMessage(); head["Location"] = "https://docs.typesafe.ai/"
            answer = urllib.response.addinfourl(io.BytesIO(b"{}"), head, req.full_url, code); answer.msg = "moved"
            return answer
    for code in (301, 302, 303, 307, 308):
        seen.clear()
        try: send(urllib.request.Request(API, data=b"text", headers={"Authorization": "Bearer none"}), Mock())
        except SystemExit as e: assert f"HTTP {code}; a redirect is never followed" in str(e) and "none" not in str(e), e
        else: raise AssertionError(f"HTTP {code} was followed")
        assert seen == [API], seen
    print(f"selftest ok: {len(TRIAGE)} triage, {len(DISPATCH)} dispatch, {len(RANK)} rank questions; redactor masks {len(shapes)} token shapes; 5 kinds of redirect refused; no key file above the project")

def main(a):
    if a[:1] == ["selftest"]: return selftest()
    if len(a) < 2: sys.exit(__doc__)
    mode, src = a[0], a[1]; as_json = "--json" in a
    text = sys.stdin.read() if src == "-" else pathlib.Path(src).read_text()
    if mode == "triage":
        packet = json.loads(text) if text.lstrip().startswith("{") else {"return_text": text, "dispatch": "(not supplied)"}
        r = ask(packet, TRIAGE)
    elif mode == "dispatch":
        r = ask({"handoff": text}, DISPATCH)
    elif mode == "rank":
        items = json.loads(text); ctx = items.get("context", ""); out = []
        for it in items["items"]:
            r = ask({"item": it, "context": ctx}, RANK); ans = r["answers"]
            out.append({"item": it, "gate_blocking": round(ans["gate_blocking"]["score"], 2), "risk_if_delayed": round(ans["risk_if_delayed"]["score"], 2), "priority": round(ans["gate_blocking"]["score"] + ans["risk_if_delayed"]["score"], 2)})
        out.sort(key=lambda x: -x["priority"]); print(json.dumps(out, indent=1) if as_json else "\n".join(f"{o['priority']:>4}  gate={o['gate_blocking']} risk={o['risk_if_delayed']}  {o['item'][:90]}" for o in out)); return
    else: sys.exit(__doc__)
    if as_json: print(json.dumps(r, indent=1)); return
    for qid, ans in r["answers"].items():
        if ans["type"] == "noul": print(f"{qid:<22} yes={ans['noul']:.2f}")
        elif ans["type"] == "choice": print(f"{qid:<22} {ans['choice']} (conf {ans['confidence']:.2f}) " + " ".join(f"{k}={v:.2f}" for k, v in sorted(ans['probabilities'].items(), key=lambda kv: -kv[1])[:3]))
        else: print(f"{qid:<22} {ans['score']:.2f} (conf {ans['confidence']:.2f})")
    print(f"tokens in={r['usage']['input_tokens']} out={r['usage']['output_tokens']} model={r['model']}")

if __name__ == "__main__": main(sys.argv[1:])
