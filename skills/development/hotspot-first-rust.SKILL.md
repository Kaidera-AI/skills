---
name: hotspot-first-rust
version: 1.0.0
description: |
  Plan and carry out an authorized, incremental conversion of an application to
  Rust: measure and rank the hotspots, port one slice at a time, and check
  behavior and performance before the next one. Use when the conversion is
  already decided. Do not use it to decide whether to convert, or to speed up
  code that stays in its language.

kaidera:
  category: development
  trust_tier: unvetted
  risk_level: medium
  capabilities_required:
    - tool:file_read
    - tool:file_write
    - tool:code_interpreter
  allowed_domains: []
  content_hash: ""
  signed_by: ""
  last_reviewed: ""
  reviewer: ""

author: Kaidera-AI
license: Apache-2.0
updated: 2026-12-30
tags: [rust, migration, performance, profiling, porting]
safety_constraints:
  - Convert only the application and the boundary that its owner has approved.
  - Measure with synthetic data in an isolated environment, never with production data.
  - Keep the original and a way back until the port is accepted.
  - Do not enable a port that failed a check or was not reviewed.
---

# Hotspot-first Rust

Use this for an authorized conversion to Rust. Preserve the approved eventual conversion scope; a fast hotspot is the first slice, not evidence that the rest is unnecessary.

Work in the project's own plan, review and release gates. The skills `kaidera-sdlc` and `gsd-core` in this repository supply them if the project has none; this skill works without them.

1. **Identify.** Name the exact application, owner, conversion boundary, representative synthetic workload, correctness contract and accepted plan. Record source revision, environment, metrics and baseline. If the target or permission to run is unclear, do not invent it.
2. **Profile and rank.** Profile the workload with a tool and in a place the project approves. Rank candidates by measured impact, cost, risk and dependencies. Include problematic or non-portable work in the plan rather than silently dropping it. Keep a repeatable baseline and note profiling overhead.
3. **Port one slice.** Implement a bounded Rust port under the accepted plan. Preserve behavior, errors, side effects, concurrency and interfaces as applicable. Keep the original and a rollback route until the change is accepted.
4. **Compare.** Test the port against the original with independent, held-out and edge cases, including failure behavior. Recorded examples alone do not prove equivalence. Run the project's relevant tests, and compare end-to-end performance with repeatable conditions and noise controls. Record regressions and limits; do not enable a failed or unreviewed port.
5. **Hand in and go on.** Submit the evidence for code and security review and complete the release gates that apply. Then measure again and select the next slice. Keep a coverage ledger through the full approved conversion.

## Example of a coverage ledger

The application and all figures are invented. The baseline is the whole import of 100,000 synthetic rows, median of 20 runs.

| Slice | Share of baseline time | State | Whole import before | Whole import after | Open |
| --- | --- | --- | --- | --- | --- |
| Parse rows | 61% | accepted | 8.2 s | 3.9 s | none |
| Match addresses | 22% | in review | 3.9 s | 2.6 s | differs on two non-ASCII names |
| Plug-in loader | 1% | planned, not portable as it is | | | needs a new interface first |

The second slice is faster and still not enabled: it gives another answer than the original on two cases.

## Tools that convert or optimize by themselves

A tool that profiles, rewrites or replaces code for you runs the workload, may record its values and may start other programs. Pin its version, read its source and get the project's security approval first. Run it on synthetic data in a disposable, isolated environment, without its automatic enablement. Its own report does not replace the comparison in step 4 or the review in step 5. Stop on unexpected effects.
