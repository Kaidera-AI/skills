---
name: route-handoff-gate
version: 2.0.0
description: |
  GUARDED only. For a handoff that crosses a project or data boundary or carries
  customer data, check the destination and read the record back. Routine
  handoffs follow kaidera-sdlc 3.0.0, which wins.

kaidera:
  category: context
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
updated: 2026-12-05
tags: [handoff, routing, orchestration, ownership, multi-agent]

parameters:
  work:
    type: string
    required: true
    description: The work to route and its intended outcome.

safety_constraints:
  - For a GUARDED handoff, do not create or reroute work until project and role ownership are verified.
  - Do not cross project or data boundaries without explicit authority.
  - Never place secrets or sensitive payloads in a handoff summary.
---
# Route Handoff Gate

**GUARDED only.** Use this for a handoff that crosses a project or data boundary,
or that touches customer data, credentials, money or anything public. A routine
handoff needs no gate: the task brief on the `kaidera-sdlc` page is enough
(`/home/azureuser/DevVault/helix/.agents/skills/kaidera-sdlc/SKILL.md`, it wins).

For a GUARDED handoff:

1. Read the destination project and role from the current roster or registry.
   Do not infer ownership from a tool name, a broad label or a remembered team shape.
2. Put in the handoff: project and role, outcome, files or systems in scope, the
   expected result, and who takes the return. Never put a secret or a sensitive
   payload in it.
3. After you create it, read the queue or API record back and confirm it landed on
   the right project and role.

If project, role or authority is unclear, ask for the smallest answer that settles it.
