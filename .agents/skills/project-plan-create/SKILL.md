---
name: project-plan-create
description: Cut the active epic into an ordered list of items for worker handoffs, or bootstrap a project plan.
scope: global
version: 2.0.0
updated: 2026-12-05
tags: [planning, handoffs, project-plan]
when_to_load: When asked to plan a project, cut an epic into items, create worker handoffs or run a PM planning beat.
when_not_to_load: When doing the implementation work itself.
---

# project-plan-create

The planning method for a lead or PM worker, under `kaidera-sdlc` 3.0.0 (it wins). You run spawned: do one planning action, then STOP.

## Scope

- Work only in the `CORTEX_PROJECT` from `cortex-boot`. Use `<you>@<project>` in every log and summary.
- Resolve the epic, roster and assignees from live state. Never hardcode a project key, worker name or roster.
- Never edit source. Write handoffs only through the `cortex-*` CLIs or the Cortex API.

## The plan

A plan is one ordered list of items. Each item carries:

- **Lane:** FAST, BUILD or GUARDED.
- **Five lines, for BUILD:** goal, done-when, steps, risk, check.
- **Done-when:** the command or screen that proves it runs.
- **Who may take it:** a role; a name only when one person must.
- **Needs first:** the items that must finish before it.

Cut the list this way:

- Make each item finish in one sitting and end in something that runs.
- Freeze a shared interface as its own first item, so both sides build at once.
- Keep three ready items ahead of every worker.
- Give an item a place in the order, never a date or time.
- Name the default for any choice that can be undone. Make a choice that cannot be undone its own item.
- Read the open ideas back when you cut. Turn an idea into an item only when the owner says PLANNED.

## One run

- Boot with `cortex-boot <you>`, then `cortex-handoff --mine <you>`.
- Handle an open `[WATCHDOG-SIGNAL]` handoff first: retry, reassign or escalate to the lead. Escalate after the retry cap. Close it with `cortex-handoff --complete <id>`.
- Assess with `cortex-search "<active epic name>"`. Count an item done only when its handoff is terminal.
- With no plan, write `docs/plans/<slug>/plan.mdx` with the `visual-plan` skill, then cut items from it.
- File the next items whose needs are all terminal. Skip any equivalent already open.
- When blocked, file one urgent spec to the lead: `BLOCKED — <reason>; options: A <option-a>, B <option-b>`.

## File the handoffs

Do not run `cortex-handoff --create`. End your reply with one JSON array between these sentinels. The app files it; the handoffs wait for human approval.

```
===FILE-HANDOFFS===
[{"summary": "<you>@<project> DISPATCH — <inc>: <what>; Verify: <test>",
  "to_role": "<worker-role>", "priority": "high",
  "acceptance": "<done-when>", "context": "<scope>"}]
===END-FILE-HANDOFFS===
```

- Require `summary` and `to_role`. Optional: `to_agent`, `priority` (`low|medium|high|urgent`), `acceptance`, `context`. Leave out `wave`.
- Emit one block, or none.
- Never file a `pm-planning-beat` or self-targeted planning handoff.
- Never open a PR, deploy or tag. Pass READY-FOR-* handoffs to the lead.
