# Code review: one reviewer, one pass

Applies to BUILD and GUARDED work, and to all code that goes into a release: one reviewer, one pass. FAST has no review. In BUILD what goes to others is read once by somebody who did not make it.

## 1. The reviewer

The reviewer is somebody else than the author: another agent, or a person. They never review their own tooling, never merge and never pass a gate. Where the roster allows, one agent's only lane is review, so review does not compete with delivery. Who holds the role is a dated Cortex record or, without Cortex, a dated entry in the project's register of decisions.

## 2. The pass

1. Fix the range once: base and tip. Review those bytes. Anything committed after the tip is unreviewed.
2. Run the cheap checks first: scope check, type check, linters, affected tests, secret and dependency scans. Their output is a candidate finding until you verify it.
3. Read the change with the four passes in `templates/REVIEW.md`. Every changed path ends as reviewed, unreadable, or skipped with a reason.
4. Only what the change introduced or activated can block it. An adjacent finding needs an activation path.
5. Try to refute every critical and high finding before you report it. No evidence, no claim. What you could not run goes in the report as a limit.
6. Change nothing in the repository under review.
7. Report one list and one verdict line.

## 3. Fixes

The author fixes the confirmed findings. The reviewer checks the fixed hunks once. Whatever is still open goes to the owner to rule. There is no third pass: if an item needed two reworks, make it smaller (page, section 3).

## 4. A second opinion

A second reviewer, such as a review service, is a bonus. It advises. The reviewer verifies every finding reported as material and never drops one on a model's word. Only when your project allows this service, and then only finding text, `file:line` and short redacted excerpts, may leave the machine: never secrets or customer data. If the second reviewer is down, do not wait for it: say in the report that it did not run.
