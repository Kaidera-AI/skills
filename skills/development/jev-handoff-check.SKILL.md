---
name: jev-handoff-check
version: 0.1.3
description: "Sends the text you give it to TypeSafe AI, a service outside your company, and only with your own key; without a key it sends nothing. Optional check of a GUARDED or unclear worker handoff's receipt contract and blocked protocol before the accountable lead sends it; a routine handoff needs none."
kaidera:
  category: development
  trust_tier: unvetted
  risk_level: medium
  capabilities_required:
    - tool:file_read
    - tool:code_interpreter
  allowed_domains:
    - api.typesafe.ai
    - github.com
  content_hash: ""
  signed_by: ""
  last_reviewed: ""
  reviewer: ""
  source:
    repo: Kaidera-AI/skills
    path: skills/development/jev-handoff-check
    content_sha256: 1ee31102fbf024d01489f7dd3caa4f5501ce7cd08f8dc97e690ea8fdd3d9437f
author: Kaidera-AI
license: Apache-2.0
updated: 2026-12-30
tags: ["jev", "gavel", "handoff", "receipts"]
attribution_author: TypeSafe AI and Joey Kudish
attribution_url: https://github.com/jkudish/jev-mcp
attribution_notes: "Retain the core ATTRIBUTION.md MIT donor notices and this skill Apache-2.0 LICENSE; it counts for this skill, not the CC-BY-4.0 licence of the repository."
parameters:
  input:
    type: string
    required: true
    description: Sanitized input path or stdin marker, when invoking the separately installed core.
safety_constraints:
  - "Model judgments are advisory evidence, never permission to accept, send, merge, deploy, publish, delete or spend."
  - "Use only a separately approved project transfer policy; never publish that policy, raw transcripts, customer data, code, credentials or receipt files."
  - "The process TYPESAFE_API_KEY is read by name, not printed, and never sourced from .env; lack of core, policy or grant stops the call."
  - "Install the compatible jev core in this same project separately; the skill installer does not install sibling dependencies."
---

# Jev handoff check

**This skill sends text outside.** Sends the text you give it to TypeSafe AI, a service outside your company, and only with your own key; without a key it sends nothing. Use it only when a person has switched it on.

**Optional and advisory** (the skill `kaidera-sdlc` wins). Use on a GUARDED or unclear **draft** handoff before its accountable lead sends it. A routine handoff needs no check, and this is never a gate. Do not grade a worker's arrived return here (`jev-return-triage`), sort a backlog (`jev-backlog-rank`) or settle an implementation choice (`jev-option-decision`). A typed check is evidence for the lead, not permission to dispatch.

## Core presence before handoff text

Model selection belongs to the shared core configuration; this wrapper does not hard-code a model. Use the model id returned by each call.

From the project root run `python3 .agents/skills/jev/tools/jev.py --version` **before** loading the draft. If it fails or reports below `jev 0.1.1`, STOP and report that the jev core is missing or incompatible; never install, copy or fetch it during a task. Installation at project scope is an operator action through the project's approved skill-install process; a global core cannot find the project policy and abstains. Do not invent a second client, credential lookup, sanitizer or policy. `requires` metadata is not a transitive install.

Put only a classified, minimum sanitized handoff summary in a UTF-8 text file (or `-` for stdin). It should name one owner, each step's verifiable receipt, the gate/checklist row, exclusions and what to do if blocked (consult with options). For example:

```text
Owner: worker@fixture. Step 1: inspect the process receipt at docs/sample.txt; return its SHA-256 identity. Gate: lead checks the receipt before dispatch. Out of scope: publication and unrelated changes. If blocked, consult the lead with two options.
```

Run from the project root with the SDLC role you are actually acting in:

```sh
python3 .agents/skills/jev/tools/jev.py lead dispatch <handoff.txt|-> --role <bound-role> --json
```

**Gavel dispatch policy:** `has_receipt_contract` or `blocked_protocol` under 0.5 is a question to the lead, not a verdict: read the handoff again and look at the `weakest_part` first. Change the draft only if the gap is real. Read `names_gate`, `scope_excluded` and `single_owner` alongside them, rather than reducing the check to one number. No score dispatches the handoff or overrides the named human gate. A high score is not proof a receipt exists; inspect it independently.

Only categories granted to your role by `.agents/config/transfer-policy.<project>.json` may leave, such as project keys, agent-role names, repository-relative source paths, SHA-256 identities or minimum process/receipt/dependency/stop summaries where granted. Agent identities in the `<name>@<project>` form and role names may pass; email addresses may not. Absolute user and system paths abstain; use repository-relative paths. Never send code/diff text, keys, customer/employee data, raw transcripts or confidential payloads. If decisive evidence cannot be summarized, HOLD instead of sending. The core alone checks the project-owned transfer policy and three sanitizer layers. Pass `--role` as your actual lead/cpo/pm/orchestrator role; it is a declared policy selector, not authentication or a way to widen a grant. The client reads only the process `TYPESAFE_API_KEY`; relay a value-free legacy `JEV_API_KEY` rename message, never a value. Receipts are opt-in.
For one invocation, load `TYPESAFE_API_KEY` by name from the project's secret store in the same command as an environment assignment to `python3`; never pass its value as a visible argument, echo it or write it to a file.
If several project transfer-policy files exist, the core abstains; append `--project <project-key>` from the trusted project context, never a guessed or hardcoded project. With one policy file the core auto-selects it. A missing file still means HOLD.

| Core status | Exit | Response |
|---|---:|---|
| `ok` | 0 | Advisory handoff-quality judgments for the lead's own pre-send ruling. |
| `abstained_no_key` | 2 | No check; report credential migration by name only. |
| `abstained_no_policy_file`, `abstained_policy`, `abstained_deny_pattern` | 2 | No check was made; HOLD the text back from the provider and name missing policy/role/category or matched class. |
| `fallback_heuristic` | 2 | Low-trust review flag only, never a ready-to-send label (not a normal dispatch result). |
| `error_provider`, `error_validation` | 2 | No trusted check; report value-free reason, do not silently send or retry outside the core. |

## Files

The installable directory form contains these exact files (SHA-256 of raw file bytes); the flat manifest does not embed runtime code. Install `jev` separately in the same project before using a wrapper. A project-owned transfer policy and opt-in `runs/` stay outside this distribution.

| Relative file | SHA-256 |
|---|---|
| `CHANGELOG.md` | `27fbb34c0bd8768f359fefea1b19d348168b7d1e0025e425d6e8e2fff19611af` |
| `LICENSE` | `50e6751797c50dedd75ef1b8a0d9e42f5f8472e9fbce91f34718e9f97b0c780a` |
| `NOTICE` | `d1b553087dc58dad641cd3cb1d132dcb61c9fc9e9e837af9d2b1ca556b0f6dd9` |
| `SKILL.md` | `786c2396dadb24addc180ab51583224af38f0dae5c2da0b5e712deee71c3782e` |
