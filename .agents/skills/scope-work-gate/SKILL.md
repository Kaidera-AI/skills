---
name: scope-work-gate
version: 2.0.0
description: |
  Pointer only. Scope and ownership are covered by the lanes in kaidera-sdlc
  3.0.0; this is not a step to run before routine work.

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
tags: [scope, ownership, roles, orchestration, delivery]

parameters:
  work:
    type: string
    required: true
    description: The work under consideration.

safety_constraints:
  - Do not execute cross-project or cross-lane work without current authority.
  - Do not expand a bounded task into an unrelated cleanup or redesign.
  - Preserve sensitive project boundaries while routing out-of-scope work.
---
# Scope Work Gate

**Pointer only. Not a gate.** Scope is covered by the lanes in
`/home/azureuser/DevVault/helix/.agents/skills/kaidera-sdlc/SKILL.md` (it wins):
pull the top item you can do, keep to your own task, and send work that belongs to
another role to that role in one line. Work that changes what another team builds
against is BUILD. Live customer data, deleting data, credentials, money or anything
public is GUARDED: do not cross a project or lane boundary there without current authority.
