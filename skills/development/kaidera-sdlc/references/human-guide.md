# The human's guide to kaidera-sdlc

Applies to the people on a project: founders, developers, product owners, anyone who receives work from agents or works beside them. The page (`SKILL.md`) is the standard. This guide says why, what to expect, how to set up a project and how humans and agents share a repository.

## 1. Why this skill exists

Models write code faster than people can read it. Without a method, that speed gives work nobody can check or undo. The skill fixes the method, not the model. Spend care only where a mistake is expensive and hard to undo. Everywhere else, move fast and look at the real result. The skill is plain files and works in any harness with any model.

## 2. The way, in one paragraph

Every task takes one of three lanes. FAST is the default: do it, look at the result, end with a short receipt. BUILD (more than one sitting, or shared interfaces): five lines of plan, slices that run, tests, and one reading by somebody else. GUARDED (live customer data, deletes, credentials or keys, money, anything public or external): one backup or rollback, one reviewer, one pass, and your go for a release. Agents pull the top item they can do and start. Every idea you mention goes into the idea list the same turn, in your words, and only you close it.

## 3. What is expected

**Of everyone doing work**
- Claim before you start. In a shared repository, check for other people's in-flight work first and build in your own worktree (`references/team.md`).
- Report `DONE <what> <where to see it>`, `BLOCKED <what> <who can unblock>` or `NOT CHECKED <what>`. A silent skip is a defect. A named `NOT CHECKED` is welcome.
- Write for the reader (`references/writing.md`).
- When blocked, name who can unblock it, tell them once and pull the next item. Never grant yourself a workaround.

**Of the lead**
- Keep three ready items ahead of every worker. Name the default for anything that can be undone. Answer what blocks the top item first.
- Keep your human's queue short: only a complete gate packet reaches a person.

**Of the reviewer (GUARDED work, and code that goes into a release)**
- Fix the range, account for every path, refute your own material findings, never merge (`references/code-review.md`).

**Of the human at a gate**
- Test the running thing, read the packet, decide. Answer in the stated time or say when. The decision is written down with the date.

## 4. What lands on your desk

A **gate packet** (`references/human-gates.md`): one sentence with one decision, where to try the running thing, the proof, the reviewer's verdict, the rollback and what you are not being asked. Expect one when a release, a publish or a merge to `main` is ready, a plan touches live customer data, credentials or money, an irreversible step is proposed, or a rule exception is asked for. Routine work does not come to you.

## 5. Setting up a project

1. **The repository.** Keep the workflow, not repository facts, in the pointer every harness reads (`AGENTS.md` and its per-harness links).
2. **The skills.** Install this skill and `gsd-core` as plain files in the repository, never through a vendor plugin. Register them in the coordination store and bind them to the roles.
3. **The roster.** One lead and workers. Where the roster allows, one reviewer agent whose only lane is review. Who holds a role is a dated record.
4. **The rules.** Put the standing rules where every session reads them first: the project's `AGENTS.md` and, where the harness has them, the boot rules.
5. **Credentials.** In the file `.env` of the project, which never enters git, or in a secret store you name. Agents reach APIs with keys, never a human sign-in session.
6. **The first item.** Run one small FAST item end to end before parallel work starts.

## 6. Humans and agents in the same repository

Each task gets its own branch and working copy, for people as for agents. The rules for sharing a machine and a repository are `references/team.md` section 3. A human who works in the project follows them too.

## 7. Questions people ask

- *Do I have to read the diff?* No. Test the running thing and read the packet. If that is not enough to decide, the packet is wrong and the lead fixes it. You may read the diff.
- *Do I have to write a plan for something small?* No. FAST needs no plan. BUILD needs five lines.
- *What if the agents disagree?* The author answers the reviewer's findings with evidence. What stays open goes to the owner once. There is no third pass.
- *What if I want a change a rule forbids?* Ask for an exception as a dated decision with a reopening trigger.
- *Where do I see progress?* In the list, the item's state file, and the dated decisions.

## 8. Words the agents use

- **Claim**: taking a task in the coordination store before touching it.
- **Lane**: FAST, BUILD or GUARDED, picked by risk.
- **Gate**: a stop where the human decides. Only GUARDED work has one.
