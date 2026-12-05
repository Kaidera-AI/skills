---
name: infra-naming-gate
version: 1.1.0
description: |
  A naming rule, not a gate: lowercase-hyphen grammar for infrastructure names
  (organization, project, environment, role, locality, ordinal). Apply it when
  you name a resource. kaidera-sdlc 3.0.0 wins.

kaidera:
  category: devops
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
tags: [infrastructure, naming, governance, cloud, operations]

parameters:
  resource_name:
    type: string
    required: true
    description: The proposed infrastructure resource name.

safety_constraints:
  - Review only; do not create, rename, or delete infrastructure.
  - Existing live names remain exact until an approved migration verifies all consumers.
  - Never infer a target project's naming exception without evidence.
---

# Infrastructure Naming Gate

**A naming rule, not a gate.** Apply it when you name a resource. Creating a
resource you can undo is FAST. It becomes GUARDED only if it touches live customer
data, credentials, money or anything public
(`/home/azureuser/DevVault/helix/.agents/skills/kaidera-sdlc/SKILL.md`, it wins).

Know the resource type, the owning organization and project, the environment, the
functional role, whether it is a singleton or a fleet, and the target naming policy.

## Portable grammar

Use lowercase ASCII tokens separated by hyphens. Select the smallest form that is
unique in the target inventory:

- `{org}-{project}-{env}-{role}`
- `{org}-{project}-{env}-{role}-{n}`
- `{org}-{project}-{env}-{role}-{region}-{zone}`
- `{org}-{project}-{env}-{role}-{region}-{zone}-{n}`

The target project's canonical policy may omit a redundant token or define a
documented exception. Read that policy before you name.

## Reject

- vague or transient roles such as `box`, `new`, `temp`, or `final`
- a person's name as a functional role
- uppercase, spaces, underscores, or punctuation beyond hyphens
- a managed product, hardware feature, or implementation detail encoded as the role
- locality before ownership, environment, and role
- an ordinal on a singleton without a documented reason
- an asserted exception with no owner or approval evidence

## Answer

One line: `PASS <name>` or `FAIL <name>: <reason>; use <corrected-name>`.

Existing live names stay exact until a migration has checked every consumer.
