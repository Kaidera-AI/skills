---
name: gsd-core
description: "The GSD method under the one-page way of working: fast (do it inline), quick (five lines of plan), phases that each end in something that runs, idea capture, the state file, pause and resume. Use when planning, slicing or resuming work."
license: CC-BY-4.0
metadata:
  version: "2.0.0"
  risk_level: "medium"
  capabilities_required: ["tool:file_read", "tool:file_write", "tool:code_interpreter", "tool:web_search"]
  allowed_domains: ["github.com", "registry.npmjs.org"]
  updated: "2026-12-05"
  tags: ["gsd", "planning", "sdlc", "resume"]
  attribution_author: "OpenGSD"
  attribution_url: "https://github.com/open-gsd/gsd-core/tree/9302bb79b05978f2f061cbaf0cfe4e9929dac960"
  attribution_notes: "Original Kaidera adaptation and routing text informed by inspected pinned upstream sources. No upstream executable, installer, plugin or skill body is bundled."
  safety_constraints: ["Preserve Cortex ownership of generated harness files and the project SDLC gates.", "Native runtime migration requires accepted scope, preserved state and rollback.", "Use only the task-authorized tools, data and external actions.", "Source publication does not grant runtime trust, installation, release authority or provider spend."]
---

# GSD Core

The GSD method under `kaidera-sdlc` 3.0.0. That page wins; read it first.

| GSD | Is |
|---|---|
| fast | The FAST lane: inline, no plan, no sub-agent. |
| quick | The BUILD lane: five lines of plan in the task, one executor. |
| phase | A slice of a BUILD or GUARDED item that ends in something that runs. |
| idea capture | The idea list: same turn, the owner's words; the owner closes it. |
| state, pause, resume | The state template in `.agents/skills/kaidera-sdlc/references/state-and-briefs.md`. |

## Method

- Read wide in fresh-context sub-agents at depth 1: one per batch, briefed as in the same file. They start none.
- Keep a phase card for a release item only. Write four lines: goal, owner, done-when check, state and next action.
- Run the independent verifier once, on the release candidate. It repeats the done-when check on that exact candidate and records the output, failures included.
- Stop before release or publish. The owner says go.

## Recover without inventing progress

- Check the real thing (branch, working tree, file, service) before trusting a recorded state.
- Read the project's planning root (upstream: `.planning/`) and any handoff file. Rebuild a missing state from plans and source; mark what is uncertain.
- Never re-run a completed migration, send, signature or publish because a note is missing. Check the destination first.
- On pause, write the last checked step and the next action.

For a native GSD runtime or legacy migration, read [runtime and migration](references/runtime-and-migration.md). This skill works as plain instructions without installing that runtime.
