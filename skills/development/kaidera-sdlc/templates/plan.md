# Plan: <short name>

Applies to BUILD work (five lines) and GUARDED work (add the sixth). FAST work needs no plan. Put these lines in the task or the handoff row. Do not write a separate document. Wait for approval only where `references/human-gates.md` asks for one.

GOAL: <one sentence: what is different when this is done>
DONE-WHEN: <the check that proves it>
STEPS: <the slices, each ending in something that runs>
RISK: <the riskiest step and what could break>
CHECK: <the command or screen you will look at, on the real thing>
SAFETY NET (GUARDED only): <the one backup or rollback, and what stays human>

If the work changes a shared interface (a port, adapter or client signature, a schema or migration, a CLI or API contract, a generated pointer, a skill bound to other roles), list every consumer and run each consumer's full suite on the final tree. Otherwise write "no shared interface".
If the work departs from the plan, change the plan in the same commit. For a release, see `references/stages.md`, "Release system".
