---
name: flow-of-work
description: "Use when you must decide what to do next, hand work on, ask a question or wait. Work is pulled from one ordered list, never by a time."
license: Apache-2.0
metadata:
  version: 1.1.0
  updated: "2026-12-29"
  author: Kaidera-AI
  applies_to: [lead, project-manager, orchestrator, developer, devops, reviewer, security-reviewer, documentarian]
  authority: "The project's accepted work policy and lead-owned priority order."
  risk_level: medium
  capabilities_required: [tool:file_read, tool:file_write]
  allowed_domains: [github.com]
  tags: [planning, priority, operations, coordination]
  attribution_author: Kaidera-AI
  attribution_url: https://github.com/Kaidera-AI/skills
  attribution_notes: "Adapted from Kaidera's internal Flow of Work operating method; project-specific policy and incident records are excluded."
  safety_constraints:
    - "A task claim never grants authority for a public write, security-sensitive read, destructive action, or live-system change."
    - "Keep secrets and personal network addresses out of task records and memory entries."
    - "Do not send a message or modify a record outside the project's approved coordination system."
---

# Flow of work

Flow is section 2 of the skill `kaidera-sdlc`; that page wins. This page adds only what it lacks.

Two words: a **row** is an entry on the project's work list. To **ring** somebody is to send them one short message that names the row.

## The shelf

- Shelve work finished ahead of its turn. Write on the list its exact commit, the commit it was built on, and what it waits for.
- When the awaited item lands, the orchestrator puts "merge it" at the top. If the base moved, "re-check on the new base" comes first.

## The pieces of a job

How a job is cut and which model takes a piece stands in section 2a of `kaidera-sdlc`. On the list it looks like this:

- Name each piece "job, piece n of m". What the pieces share is the first piece, and it is frozen before the others start.
- Start at once every piece that waits on nothing. One worker takes one piece.
- Joining the pieces is an item of its own, and it waits for all of them. The one strong reading is the last item.
- What the reading sends back is a new small piece. It comes before new work, unless the lead puts it elsewhere.

## Waiting

- An item is started when it can be started, at any hour. A date on it is the latest moment. A change on a live system waits for its approved window; that is a reason.
- An item that waits names the thing and the person it waits for, and that person has been asked, by the lead when a run needs it. An hour alone is no reason.

## The question route

- Ask your team lead by a row and a ring. The lead answers or asks the programme lead. The programme lead answers or takes it to the owner.
- Never ask the person at your own screen. Write the row; pull your next item.
- Pass a question up in the same turn; never skip a step, never stop at one. Where your project has no such role, the question goes to the next person on this route who exists.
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
