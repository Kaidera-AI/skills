# Review instructions

Applies to GUARDED work, and to all code that goes into a release: one reviewer, one pass (`references/code-review.md`). FAST has no review. BUILD uses tests and CI until its code goes into a release. The author never approves their own GUARDED work. The reviewer never merges.

A project may copy this file, for example into a release folder, to add passes or examples. A copy may add, never remove or weaken. Where it and this template differ, this template wins.

## The range
Review one fixed range: `<base>..<tip>`. Anything committed after the tip is unreviewed. A path in the diff that the commit message does not explain is a finding. List every command you ran to break the change, with its exit code. "No findings" with no commands listed is not a review.

## Passes
Tag each finding with its pass.
- **Bugs**: logic errors, broken edge cases, subtle regressions, silent failure paths.
- **Security**: injection, auth gaps, secrets in diffs or logs, PII exposure, trust boundaries.
- **Compliance**: the change matches the task, the rulings in force (architecture rule, editions, one owner per fact) and the operating procedures (change isolation, immutable migrations, the destructive-operation checklist).
- **Structure**: policy reached from plumbing, duplicated operational logic, sharing before the rule of three, a baked model id or a defaulted host, path or key, a dropped failure (`references/code-quality.md` section 3).

## Verdicts
Every finding carries one verdict with evidence: CONFIRMED (reproduced, with command and output), REFUTED (why the claim does not hold) or REWORK (what must change and the test that proves it). A finding without evidence is a question.

## Severity
Reserve Important for findings that break behaviour, lose or leak data, or breach a policy. Style and naming are nits. Report at most five nits and give the rest as a count.

## Do not report
Generated output with no policy or behavioural effect: a regenerated bundle whose source change is in the same commit and moves no pin, hash or baseline; vendored code that did not change; an item that CI or a fitness test already enforced on the reviewed tree.

## Report and ratify
List every changed hash, pin, baseline or regenerated artifact as its own item, ratify or refuse, with evidence. A refused item blocks the merge until it is reverted or justified.
- Projection drift: a public or generated copy says less than its source (controls dropped, a rule weakened).
- A version, image, hash or baseline moved without a reason.
- A regeneration with no source change, or with an unrelated edit.

## After the pass
The author fixes confirmed findings. The reviewer checks the fixed hunks once. Whatever is still open goes to the owner to rule. No third pass. When the same policy finding appears twice, change the rule, the skill or the test that should have caught it.
