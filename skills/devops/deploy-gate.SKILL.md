---
name: deploy-gate
version: 2.0.0
description: |
  GUARDED only: a release, a publish, or a push or deploy to main, a protected
  branch or production. One safety net, one reviewer, the human go. A merge to
  the integration branch is not gated here (kaidera-sdlc wins).

kaidera:
  category: devops
  trust_tier: unvetted
  risk_level: medium
  capabilities_required:
    - tool:file_read
  allowed_domains: []
  content_hash: ""
  signed_by: ""
  last_reviewed: ""
  reviewer: ""

author: Kaidera
license: Apache-2.0
updated: 2026-12-05
tags: [deployment, release, git, authorization, rollback]

parameters:
  action:
    type: string
    required: true
    description: The proposed push, pull request, merge, release, or deployment.

safety_constraints:
  - Never mutate a protected or production target without current explicit authorization.
  - Never treat old authorization as proof that present target state is safe.
  - Never expose credentials in commands, logs, or evidence.
---

# Deploy Gate

**GUARDED only.** Use this for a release, a publish, or a push, merge or deploy to
`main`, a protected branch or production. A merge to your project's integration
branch when CI is green is BUILD, as long as that merge deploys nothing to a live
place: tests and CI are the review, and no gate runs. A
push follows your project's git rule
(the skill `kaidera-sdlc`, it wins).

Before the step:

1. Name the exact repository, branch, environment and account (and region or cluster).
2. Check that the human go you hold covers this action and this target. A go is
   permission, not proof that the target is safe now: if it is old or the target
   has changed, ask again.
3. Have one rollback or backup ready.
4. Read fresh test and CI output for the exact revision you ship.

After the step, look at the real result: configuration, workload health, outside
reachability and the user journey.

Report `DONE <action and target, revision or digest> <where to see it>` or
`BLOCKED <what> <who can unblock>`. Add `NOT CHECKED <what>` for anything skipped.
Never put a credential in a command, a log or the report.
