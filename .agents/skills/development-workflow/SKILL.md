---
name: development-workflow
description: Plan and deliver software with AI and human workers, using bounded tasks, independent code review, risk-based QA, and recorded human decisions. Use for development projects and their service operations; do not bind to non-development projects.
license: Apache-2.0
metadata:
  version: 1.0.0
  source: Kaidera-AI/skills
  posture: unvetted-source-candidate
---

# AI+Human Development Workflow

Superseded by `kaidera-sdlc` 3.0.0 for every Kaidera project. Use its lanes (FAST, BUILD, GUARDED). Do not load this skill beside it.

The old profile was the portable lifecycle: INTENT, GRILL, SPEC, PLAN, BUILD, VERIFY, REVIEW, SHIP, MAINTAIN. It added a role table, a task contract, independent review of every changed file and risk-based QA.

Its `references/`, `rules/` and `templates/` folders are background only. Where they ask for more steps than the page, the page wins.
