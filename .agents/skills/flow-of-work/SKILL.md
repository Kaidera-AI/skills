---
name: flow-of-work
description: "Use when you must decide what to do next, hand work on, ask a question or wait. Work is pulled from one ordered list, never by a time."
license: Apache-2.0
always_load: false
metadata:
  version: 1.0.0
  updated: 2026-12-05
  author: kai@helix
  created: 2026-11-20
  applies_to: [lead, cpo, pm, orchestrator, full-stack-developer, devops, code-reviewer, security-reviewer, documentarian]
  authority: "CTO D254 (2026-11-20); folded into kaidera-sdlc 3.0.0 section 2."
  project_sop: /srv/documents/helix/docs/guides/SOP-flow-of-work.md
---

# Flow of work

Flow is section 2 of `kaidera-sdlc` 3.0.0; it wins. This page adds only what that page lacks.

## The shelf

- Shelve work finished ahead of its turn. Write its pin, its base and what it waits for on the list.
- When the awaited item lands, the orchestrator puts "merge it" at the top. If the base moved, "re-check on the new base" comes first.

## The question route

- Ask your team lead by a row and a ring. The lead answers or asks the programme lead. The programme lead answers or takes it to the owner.
- Never ask the person at your own screen. Write the row; pull your next item.
- Pass a question up in the same turn; never skip a step, never stop at one.
- Write the answer where the next reader looks, so nobody asks twice.
- A question is an item, at the place of what it blocks.

## Shared machines

- Treat a machine, test lane or build runner as a queue. Take your turn in list order; work on your next item meanwhile.
- Take a shared tree one run at a time, with a lock inside the run's own command.

## The orchestrator, each pass

- Ring a free worker with a ready item for the role.
- Ring the person an item is parked on, top of the order first.
- Ring the lead for a worker with nothing ready.
- Ring a worker to close a done item not yet returned.
- Keep the list true: confirm dependencies, track the shelf, propose a new order for the lead. Never set a priority.
