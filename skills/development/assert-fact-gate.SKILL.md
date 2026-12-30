---
name: assert-fact-gate
version: 1.1.1
description: |
  A technique, not a gate: the evidence ladder for what a command, commit, build
  or deployment does and does not prove. Done and report rules are in
  kaidera-sdlc, which wins.

kaidera:
  category: development
  trust_tier: unvetted
  risk_level: low
  capabilities_required:
    - tool:file_read
  allowed_domains: []
  content_hash: ""
  signed_by: ""
  last_reviewed: ""
  reviewer: ""

author: Kaidera
license: Apache-2.0
updated: 2026-12-30
tags: [verification, evidence, source-control, testing, release]

parameters:
  claim:
    type: string
    required: true
    description: The factual claim that must be verified.

safety_constraints:
  - Read-only verification unless the user separately authorizes a change.
  - Never fabricate command output, identifiers, versions, or test results.
  - Never expose credentials or sensitive payloads while collecting evidence.
---
# Assert Fact Gate

**A technique, not a gate.** The rule is on the `kaidera-sdlc` page, section 3
(the skill `kaidera-sdlc`, it wins): done
means you saw it run on the real thing, and you compared it once more with what
was asked. Read the real source when you report a
fact, then report `DONE <what> <where to see it>`.

What each piece of evidence proves:

- A local commit does not prove a remote branch was updated.
- A remote branch does not prove a build completed.
- A build does not prove deployment.
- Deployment health does not prove the user journey.
- A returned handoff does not prove its promised artifact exists.
- Empty output is not success.

Prefer the remote branch, the artifact, the target environment or the API record
over a local copy or someone else's report. If you could not check it, say
`NOT CHECKED <what>`. Do not upgrade a guess into a fact.
