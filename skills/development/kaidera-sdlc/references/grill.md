# Grill: ask until the intent is clear

Applies when intent is unclear, and to GUARDED work before it starts. A clear FAST or BUILD task needs no grill. An idea the owner mentions goes into the idea list first (page, section 5). A grill never blocks work in hand.

## Pick a mode

| Mode | When | Depth |
|---|---|---|
| **Quick** (default) | A one-liner, a sanity check, a handoff summary | 5 to 8 questions, one lens. |
| **Full** | GUARDED work (forced list below), a new epic, "stress-test this" | Every branch of the decision tree. |
| **Re-grill** | Reality moved: a review came back, a ruling changed | Only the branches that changed. |

Risk beats urgency. Full mode is forced by: an incident or alert; destructive work that cannot be undone (restore, reset, clean, rm, down, force); security; money; customer data; a migration; a removal or a fold; any cross-project change. "No time" changes the pace of the answers, never the set of questions. A forced question with no answer is written down as an owned unknown that blocks the work. A rollback that your project has approved beforehand for this case runs before the grill; the template `templates/bands.yaml` alone approves nothing. Unsure of the mode: ask once.

## Rules

1. Ask one question at a time and wait.
2. Facts are yours to find (filesystem, repo, Cortex, tools). What can be undone you decide yourself and write down. What cannot be undone, and money, customers, security and the goal itself, is theirs: put each to the human and wait.
3. Use a multiple-choice question for discrete options. Number free-text questions so they can be answered by number.
4. Walk the decision tree. Resolve dependencies one by one.
5. Challenge the premise first: should this exist, and is this the narrowest thing that proves it?
6. Stop when someone who was not in the conversation could do the work from what is written.
7. Write the result in the task or idea row. In chat, point at it. Do not recap it.

## The forcing questions (ask the ones the branch needs, in order)

1. What problem, in the originator's words? Who feels it? What do they do today?
2. Why now? What changed?
3. What outcome, stated so it can be measured?
4. What is the narrowest wedge that tests the riskiest assumption? What would falsify it?
5. Who and what is affected: users, systems, data, other projects, the platform boundary?
6. Which constraints are real (policy, security, licence, budget, ruling) and which are habit?
7. What could break? Which step is riskiest? What is the blast radius?
8. Which alternatives did you consider, and why not those?
9. What is the proof: which command, test or screen shows it worked?
10. What is the rollback?
11. What stays human: which approval, judgement or taste call?
12. What do we not know yet, and who finds out?
13. Removal or fold only: which definitions, files, migrations and config keys go, listed by name from the merged tree and not from the branch diff? Which consumers still reference each? Does the diff touch an applied migration (any byte: refuse, applied migrations are immutable)? Prove it after the merge with the symbol-loss scan (grep every deleted definition for surviving references) and the full consumer suites on the merged commit, never a filtered run. A fold can delete live code while every unit suite stays green.

## Lenses (name the one you use)

Product: is there a smaller or better version. Engineering: data flow, migrations, failure modes, tests, one concern per commit. Operator: the first five minutes, the empty state, the error text. Security: trust boundaries, secrets, injection, PII in logs, least privilege. Validation: test the riskiest assumption first. Adversarial: try to refute every claim with evidence.

## Exit

Put one block at the top of the task: the mode (and what forced Full), decisions taken and by whom, open questions with owners, and the next step.
