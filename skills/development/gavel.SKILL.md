---
name: gavel
version: 1.1.3
description: |
  Sends the text you give it to TypeSafe AI, a service outside your company, and only with your own key; without a key it sends nothing.
  Gavel - optional, advisory typed judgments for a project lead. Before you rule on a guarded
  or unclear worker's
  return, send a handoff, or order a backlog, ask a fixed set of narrow questions and get
  typed answers with probabilities: disposition, evidence quality, silent gaps, scope creep,
  irreversibility, next owner, urgency; whether a draft handoff carries a receipt contract;
  how gate-blocking and risky each backlog item is. Powered by TypeSafe's System One model
  (Jev) through a bundled stdlib helper. Use when triaging a return, handback or consult;
  before sending a guarded or unclear handoff; when prioritising a checklist. Works in any project, any
  harness, any model. Judgments are inputs, never the decision.

kaidera:
  category: development
  trust_tier: unvetted
  risk_level: medium
  capabilities_required:
    - tool:file_read
    - tool:code_interpreter
  allowed_domains:
    - api.typesafe.ai
    - docs.typesafe.ai
    - github.com
  content_hash: ""
  signed_by: ""
  last_reviewed: ""
  reviewer: ""
  source:
    repo: Kaidera-AI/skills
    path: skills/development/gavel
    content_sha256: 803040989980ae03e58abcf44a1db191002f03685f705df37f9447c9b549d0be

author: Kaidera-AI
license: Apache-2.0
updated: 2026-12-30
tags: [gavel, lead, decision-making, adjudication, handoff, triage, prioritisation, typesafe, system-one]
attribution_notes: "Builds on the TypeSafe skill (typesafe-ai/skills, MIT) and docs.typesafe.ai (System One primitives Choice, Noul, Score). Requires a TypeSafe API key supplied by the user as TYPESAFE_API_KEY."

parameters:
  mode:
    type: string
    required: true
    description: One of triage, dispatch, rank, selftest.
  input:
    type: string
    required: false
    description: Path to the packet, handoff text or items JSON, or "-" for stdin (not used by selftest).

safety_constraints:
  - Judgments are inputs to a human or lead decision, never the decision; the skill authorises no merge, deploy, publish, deletion or spend.
  - Sends the text you pass (returns, handoffs, backlog items) to api.typesafe.ai only after explicit user permission, an agreed experiment budget, and disclosure of the data being sent; never pass secrets, credentials, customer data or private keys. The built-in redactor is a backstop, not permission.
  - The API key is read by name from the environment or a local .env and is never printed, logged or committed.
  - Harness-agnostic by construction - plain files and a stdlib Python helper; no vendor plugin or harness-only feature is required.
---

# Gavel - typed judgments for the lead

**This skill sends text outside.** Sends the text you give it to TypeSafe AI, a service outside your company, and only with your own key; without a key it sends nothing. Use it only when a person has switched it on.

**Optional and advisory** (the skill `kaidera-sdlc` wins). Use it for a GUARDED return or handoff, or when you are unsure. It never passes a GUARDED step and is never a gate: FAST and BUILD work needs no Gavel call.

## What it is

A lead's day is rulings: is this return acceptable, is this handoff ready to send, what comes first. Each ruling is a handful of narrow judgments over a piece of text. Gavel asks those judgments of a small, fast, calibrated model (TypeSafe's System One model, Jev) in one request and returns **typed answers with probabilities** - a choice with its distribution, a yes/no probability, a position on a described scale. It does not write prose, does not reason out loud, and does not decide. The lead decides; Gavel makes the decision inspectable and catches the miss.

It is project-agnostic: nothing in it names a project, a worker or a repository. Any lead in any project uses the same three commands.

## Setup (once per machine or project)

1. Get a TypeSafe API key and put it where the helper can read it **by name**: `TYPESAFE_API_KEY` in the environment, set by your secret store and not typed into a command, or a line `TYPESAFE_API_KEY=...` in the `.env` of your project. The helper takes the nearest `.env` between your working directory and the top of its Git repository; without Git only the one in the working directory itself. It must be an ordinary file of your own, and the helper says which file it was. It never looks above your project or beside itself. Never paste it into chat, handoffs, logs or git.
2. Check the install without spending tokens: `python3 tools/gavel.py selftest`. The commands on this page are written from the folder of this skill. From the top of your project the helper is `.agents/skills/gavel/tools/gavel.py`; run no other file of that name.
3. After explicit user approval, one live check: `echo "Done. All tests pass." | python3 tools/gavel.py triage -` - expect `evidence_quality` near 0 and `disposition` away from `accept`.

Every live triage, dispatch or rank call sends its input to TypeSafe. Before a live call, get the user's explicit permission, agree an experiment budget, and disclose the data that will be sent, including any personal or private data, and use of `TYPESAFE_API_KEY`. If permission is absent, stop at the offline selftest. The model is fixed in the helper (`jev-1.14.0`), so that cost and behaviour do not change by themselves; a new version of this skill changes it.

## The three commands

| Moment | Command | Input | You get |
|---|---|---|---|
| A return, handback or consult lands | `python3 tools/gavel.py triage <file or ->` | JSON `{"dispatch": "...", "return_text": "..."}` or just the return text | `disposition`, `evidence_quality` 0-3, `silent_gap`, `scope_creep`, `irreversible`, `next_owner`, `urgency` 0-3 |
| A handoff is drafted, not yet sent | `python3 tools/gavel.py dispatch <file or ->` | the handoff text | `has_receipt_contract`, `names_gate`, `scope_excluded`, `blocked_protocol`, `single_owner`, `weakest_part` |
| A backlog or checklist needs an order | `python3 tools/gavel.py rank <items.json>` | `{"context": "...", "items": ["...", "..."]}` | `gate_blocking` + `risk_if_delayed` per item, sorted by the sum |

Add `--json` for the raw response. About 1,000 input and 190 output tokens per triage; one request per ranked item.

## Reading the answers

- **Choice** (`disposition`, `next_owner`, `weakest_part`): the winning option, its confidence, and the distribution. Confidence is how concentrated the distribution is, not how right the answer is. A 0.46 on "consult the owner" with 0.32 on "rework" is the model telling you the case is genuinely ambiguous - say so in your ruling.
- **Noul** (`silent_gap`, `scope_creep`, `irreversible`, the dispatch checks): probability of yes. 0.5 means "could be either", not "medium".
- **Score** (`evidence_quality`, `urgency`, the rank scores): a position on the described levels, possibly between two. `evidence_quality` 3 means a reader could re-verify from identities (commit SHA, object size, run id, test count); 0 means narrative only.

## The lead's policy (what to do with the answers)

1. **Disagreement is the signal.** If `disposition` differs from your instinct, or its confidence is under 0.6, give your reason in your one-line ruling. Agreement at high confidence is a reason to move faster, not proof.
2. **`accept` with `evidence_quality` under 2.5 is a contradiction.** Ask where to see it first.
3. **`silent_gap` over 0.5 is a reason to look for the skipped step.** If it is real, send the return back with the step named, whatever the disposition says.
4. **`irreversible` over 0.4 stops you** until the accountable human has said yes (deletion, reset, restore-over, public publish, spend).
5. **Dispatch-check a GUARDED or unclear handoff before sending.** A routine handoff needs no check. For a checked one, `has_receipt_contract` or `blocked_protocol` under 0.5 is a question to you, not a verdict: read the handoff again and look at the `weakest_part` first. On first use this caught one of the author's own plan handoffs (receipts 0.15, blocked protocol 0.09); the corrected text scored 0.86 and 0.97.
6. **`rank` is a check, not the order.** It does not infer dependencies from prose. State them as facts in `context` ("A blocks gate G; B needs A") or keep your dependency order and use the scores to argue exceptions.
7. **Never pass secrets, credentials, customer data or private keys.** Returns, handoff texts, checklist rows and receipts are fine. The helper redacts common token shapes as a backstop; it is not a permission.

## Worked example

```
$ cat packet.json
{"dispatch": "Upload the archive; receipt = object size equals the local byte count.",
 "return_text": "Upload exit code 0, logs empty. Object check: 404 Not Found."}
$ python3 tools/gavel.py triage packet.json
disposition            rework (conf 1.00) rework=1.00 accept=0.00 withdraw=0.00
evidence_quality       2.74 (conf 0.74)
silent_gap             yes=0.62
irreversible           yes=0.05
next_owner             same_worker (conf 0.67) ...
urgency                2.75 (conf 0.75)
```
Ruling: rework - the exit code said success, the receipt said absent; `silent_gap` over 0.5 confirms the return must name the missing object. That is policy lines 1 and 3 applied.

## What it is not

Not a code reviewer, not a gate, not a replacement for reading the receipt, and never run on the workers' side to grade themselves. It does not override priorities the accountable human has set.

## Make it available to a lead

- **Any harness, any model:** the skill is plain files. Read the files of one commit, then copy the `gavel/` directory into `.agents/skills/`. If you use an installer for plain files, name its exact version.

## Files

- `tools/gavel.py` - the helper (stdlib only): `triage`, `dispatch`, `rank`, `selftest`. Question wording lives in its `TRIAGE`, `DISPATCH`, `RANK` maps.
- `references/questions.md` - why each question exists and how the wording evolved.
- `references/calibration.md` - dated results on real cases; add a row whenever a judgment was wrong and say why.
- `CHANGELOG.md` - one line per change.
- Live docs for the model and primitives: docs.typesafe.ai (start at `/llms.txt`); read the primitive's page before changing a question's shape.


---

## Bundled file: `references/calibration.md`

````markdown
# Calibration log

## 2026-09-17 - first run on four real returns (jev-1.13.0)

| case | lead's ruling | Jev disposition (conf) | evidence | silent_gap | irreversible | urgency | verdict |
|---|---|---|---|---|---|---|---|
| an upload that exited 0 with empty logs while the object check returned 404 | rework | rework (1.00) | 2.74 | 0.62 | 0.05 | 2.75 | agrees; evidence 2.74 is generous - the receipt proved absence, which is still a receipt |
| a release-pipeline repair (root cause, credential rotated, job rerun green, four install channels verified) | accept | accept (0.56; rework 0.34) | 2.81 | 0.23 | 0.11 | 0.17 | agrees but soft; the rework mass likely reflects "rotated a secret" reading as unverified - acceptable |
| a worker's consult with four numbered questions, blocked by design until the lead rules | answer_questions | answer_questions (0.99) | 1.82 (conf 0.00) | 0.21 | 0.03 | 1.79 | agrees; evidence confidence 0 is correct for a consult with no receipts to grade |
| a return reporting a pending irreversible deletion, with options for the owner | consult_owner | consult_owner (0.33; rework 0.32) | 0.41 | 0.19 | 0.46 | 2.97 | agrees on outcome, low confidence mirrors real ambiguity; urgency 2.97 correct |

Dispatch check on one of the lead's own plan handoffs: receipts 0.15, blocked protocol 0.09, weakest = receipts. Correct - the handoff listed checklist rows without per-row receipts; an addendum with per-row receipts was sent the same hour and scored 0.86 / 0.97.

Rank of a release-cut checklist: Jev put the SBOM row first and a dependency-pin row second; the lead kept the pin first because it blocks two gates, a dependency the context stated only in prose. Lesson: pass dependencies as structured facts.

Cost: ~1,000 input / ~190 output tokens per triage; ~900/146 per dispatch check; ~2 requests per ranked item.

## 2026-09-17 - gavel reviews its own release (1.0.0)

The author triaged the pull request that publishes this skill as if it were a worker's return. Verdict: `rework` (0.90), evidence 2.83, scope_creep 0.66, against the author's instinct to accept. Policy line 1 applied - the disagreement was written down and examined, and it was right twice: the return admitted an unfinished step (a stale registration under the old name), and the option names still carried one project's own names for its roles. Both were fixed before merge: the stale registration was removed, the options became `consult_owner`, `lead`, `accountable_human`, and the four labelled evals were rerun (4/4 agree; the consult case's next owner moved from 1.00 to 0.90 `lead` after the wording change). The scope_creep signal was a false positive: the marketplace's own tests require the catalogue, policy and manifest updates. Lesson: state repository-mandated side work in the dispatch, or the model reads it as creep.

## 2026-09-18 - rulings mixed with work score low on the receipt contract

Instrument: `gavel.py dispatch --json`, answer `has_receipt_contract` (probability of yes), model jev-1.13.0. Inputs: eleven handoff drafts written by the lead on 2026-09-18 for four workers (four mixed, the same four rewritten, three later ones). Four drafts combined rulings on earlier returns with new work: 0.40, 0.34, 0.38, 0.40. The same four rewritten as work-only handoffs with a labelled receipt per step: 0.89, 0.69, 0.85, 0.83. Two later work-only handoffs: 0.70 and 0.84; one rework handoff: 0.81. n is small and the drafts were written by one author, so this supports a working rule (send rulings and work separately), not a threshold. The draft texts are not committed because they name internal hosts; the rule reopens if split handoffs start scoring below 0.5.
````


---

## Bundled file: `references/questions.md`

````markdown
# Question catalogue and rationale (gavel 1.0.0)

Designed by the TypeSafe rules: one narrow judgment per question, complete meaning in the question (ids are not shown to the model), named state fields (`dispatch`, `return_text`, `handoff`, `item`, `context`), criteria that describe concrete situations, a no-match outcome where nothing may fit, independent questions asked together so they run in parallel.

## triage (state: dispatch, return_text)
- `disposition` Choice - the five outcomes a lead actually has when a return lands. `withdraw` exists because work is sometimes done elsewhere (another worker closed an incident before the dispatch for it went out).
- `evidence_quality` Score, four levels from narrative to re-verifiable identities - the ladder behind "read the receipt before you send it" and "a green suite is not evidence".
- `silent_gap` Noul - the classic failure: exit code 0 with no artifact; "done" with a step skipped.
- `scope_creep` Noul - protects lane boundaries (one owner per fact).
- `irreversible` Noul - the destructive-operation trigger: stop for the accountable human.
- `next_owner` Choice - lead / same_worker / other_worker / accountable_human.
- `urgency` Score - backlog / this week / today / now.

## dispatch (state: handoff)
Mirrors a good handoff contract: receipt per step, gate named, exclusions stated, blocked protocol, single owner; `weakest_part` names what to fix.

## rank (state: item, context)
Two Scores per item, `gate_blocking` and `risk_if_delayed`; the composite is the sum. Dependencies must be stated in `context` as facts; the model does not infer a graph from prose reliably (see calibration).

## Wording history
- 0.1.0: first set. A pre-release probe with the phrasing "claims success while its own evidence shows the deliverable is missing" scored only 0.23 on a silent-failure case; the shipped `silent_gap` wording ("presents the work as complete while one dispatched step was skipped, deferred, or left unproven without saying so plainly") scored 0.62 on the same case. Phrase gaps as omissions, not as contradictions.
````


---

## Bundled file: `tools/gavel.py`

````python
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
````
