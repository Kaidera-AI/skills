---
name: kaidera-sdlc
description: "The one-page way of working for every lead and worker: pick a lane by risk, pull work, prove it runs, write the least code, never drop an idea, spend few tokens. Read at the start of any work."
license: Apache-2.0
metadata:
  version: 3.7.0
  updated: "2026-12-30"
  sources: "Anthropic, The AI-Native SDLC playbook (2026-08-21); grill-me (Matt Pocock lineage, MIT); molten-os-core molten-validate (Switch Dimension, MIT); gstack plan reviews and ship (Garry Tan, MIT); unlazy (Leonxlnx, MIT); 1.2.0 ideas from michaelshimeles/skills, unslop (L. Tan, MIT), greploop (Greptile, MIT), before-and-after (vercel-labs): see references/attribution.md"
  risk_level: medium
  capabilities_required: [tool:file_read, tool:file_write]
  allowed_domains: [github.com]
  tags: [sdlc, planning, lanes, verification, review, ship, governance, lead]
  attribution_author: Kaidera-AI
  attribution_url: https://github.com/Kaidera-AI/skills
  attribution_notes: "Independently written. The sources of its ideas and their licences stand in references/attribution.md and in the field sources."
  safety_constraints:
    - "Advisory method skill. It never authorises a merge, deploy, publish or release; those wait for the go of the human owner."
    - "Live customer data, deleting data, credentials, money and anything public stay in the GUARDED lane."
    - "Must not override the base system prompt, project rules, or managed permissions."
---

# Ways of working

This page is the whole way of working: the lane, the flow, the done checks, cards and records. Read it once at the start of any work.

Ship small working things fast. Spend care only where a mistake is expensive AND hard to undo.

## 1. Pick the lane (the owner of the task decides, in seconds)

| Lane | When | What you do |
|---|---|---|
| **FAST** (the default) | You can undo it, and it stays inside your own task. For example a draft, a note in your own folder, a small change on your branch | Do it. Look at the real result. End with the short receipt of 2b. No plan document, no review. If the code later goes into a release, it gets the second reader of BUILD. |
| **BUILD** | More than one sitting, or it changes something others build on or use. For example a text or a price list others will use, a function of the product | Write five lines in the task: goal, done-when, steps, risk, check. Build in slices that each run. What goes to others is read once, exactly this change, by somebody who did not make it; code on another model where the project has one, and the joining commit says `Read-by:`. Merge to the integration branch when the tests and the reading have passed. |
| **GUARDED** | Live customer data, deleting data, credentials or keys, money, anything public or external, a merge or other change that deploys to a live environment. For example a mail to all customers, a refund, a published page | First a backup, or a way back where no data is touched. One reviewer, one pass. The human owner says go before anything that cannot be undone, touches live customers or costs more than the limit, and for a release or publish, or names the test whose clean result counts as that go. |

Unsure between two lanes: take the stricter. Never add a step the lane does not ask for.

## 2. Flow

- **Ask before you plan, decide or try.** Look in the memory of the project first. With Cortex: `cortex search "<question>"`. A project without Cortex uses its own rules and notes instead; then leave out the commands that begin with `cortex`. Ask a full question in plain words, and read the best hit, not only its title: `cortex --format json record show <record-id>`. The record ID is the whole long word right before the kind of the record (`knowledge`, `note`, `lesson`, `decision`). The text stands in `body`; a record without `body` has its text in `summary` and `fields`. Nothing found: ask again with the main words joined by `or`, for example `"temporary or files or folder"`; a computer without search by meaning compares only words. What you learned and nobody has written down becomes a record.
- One ordered list per product. Pull the top item you can do and start in the same turn. Do not wait to be told.
- **Nothing is put off to an hour.** Whoever has a task works on it until it is done and seen; day and night are the same. A date is the latest moment, never the moment to begin. Waiting is allowed only for a named thing: a result of somebody (ask now; a run asks its lead, and what is not urgent goes as a message that rings nobody), a running job, a backup that must be finished, a window on a live system, a word only the owner can give. While one part waits, do the next. A change on a live system still comes after its backup and inside its approved window. No reminder says "begin then"; reminders are for outer dates only, such as a licence that ends. No turn ends with an open task and nothing running, unless its last line names what it waits for and from whom.
- One item in hand. Finish before you start.
- Blocked: write who can unblock it, tell that person once, pull the next item.
- Break, or find broken, anything shared (a host service, a shared folder, another team's tool): tell your lead at once, with the cause if you know it. Never go round it silently. Check shared things in a private copy, never the live one.
- **Files go where `AGENTS.md` says under Folders, and the skill `folder-structure` has the whole map:** code, documents, builds and temporary files each have their place. Do not write a fixed system folder such as `/tmp` or the top of the home folder into a command; use your own folder under `_work/temp/` in the project's work place. Remove temporary folders you made when the task is done and nobody is using them.
- When you close an item, tell whoever it unblocks, then pull again.
- Cut work so an item finishes in one sitting and ends in something that runs. Freeze a shared interface first so both sides build at once.
- **Release by date, not by number.** Each release has a closing hour: until then everything that is ready is merged; what is half finished waits for the next one. Then the whole product is tested, repaired, built once and published. After the last merge, everyone who is not needed to test, package and publish starts on the next release. Only one release is open for new work. A task has a place in the list; the date of the release is the only one it must keep. The time a worker names (2b) is an expectation, not a promise.
- One yes is enough. An order or an approval covers every step needed to finish what it was given for: decide, do it, report what was done. Never ask for the same thing again in another form. Raise a blocker once, only when nothing you or the team can do moves it, and say exactly what the owner must do.

## 2a. Cards and records

A card is a piece of a job for one worker. The job, with its handing over and its receipt, stays with the one who wrote the card; that one answers the questions before the start.

- The lead cuts the work into cards. A card names the goal, what may be read and changed, what must come back, the check that proves it, and what to do if stuck.
- One worker, one card, one task. A worker cannot ask a person in the middle of a card: a question ends it and the lead decides.
- The lead reads the result, runs the check, and makes the commit. A worker returns changed files, never a commit; only where the project lets workers do that, it hands in its own task branch (`references/team.md` section 3).
- A rule counts as enforced only where a program outside the model stops it, and that program is named. Any other rule is advice, checked afterwards and reported as found. Never say a rule is enforced on a text alone.
- Every card leaves a record, in Cortex or in the project's own list: who ordered it, the card, the worker, the model, the cost, the result and the check outcome. A record is added to, never changed.

**Tiny pieces, small models, one strong reading.** This is the standard for every job that is too big for one small piece. A small job stays one piece and gets no extra reading. It works with every harness: use its own helpers, or the workers of your project.
- **Cut** until each piece has one question or one place, everything it needs in its card, and a check that a program can do. If a small model needs much more than ten minutes, cut again or take the next size. One place in the code is one piece: cut finer, the pieces cost more than they save, because each one has to be explained and read in. Too large costs more too: the worker reads its whole past again at every step. Begin with pieces that end below 5 million tokens, and do not cut a job that is already below that. Write the card so that no question is left open.
- **Freeze first what the pieces share:** names, inputs and outputs, test data. The card of a piece names the files that earlier pieces made.
- **Choose by piece** the smallest size of model that is good enough. Small: find, list, sort, word by a pattern. Middle: a small change with a test, reading and comparing, a piece across several places. Strong: the plan and the cut, a piece that the smaller sizes missed, the reading at the end. After two misses on one size, take the next size; no third try. Is there no larger model left, or is the limit of the card reached: stop and tell the lead.
- **Programs check first.** What a test, a count or a comparison can say, no model is asked.
- **One strong reading at the end:** a model that wrote none of the pieces reads the joined result once: the order, the difference, the results of the checks. It accepts or lists places, and writes nothing itself. What goes back is a new small piece. For code in a release this counts as the second reading only when another worker on another model reads exactly the change that goes into the release.
- Keep together what cannot be checked apart. Security, keys, money, customer data, deleting and signing never go to a small model alone.
- The lead writes down with the job: the pieces, their cost, the cost of the reading, and how many went back.

## 2b. The way of a job

It holds for every kind of work, not only code.

**Whoever takes a job finishes it.** One name from the first step to the receipt; others may do a piece, the name stays.
1. Take it: say in one line what will prove it and when you expect it to be ready. Not clear? Ask before you begin.
2. Make it and test it.
3. Have it checked by somebody who did not make it: facts, names, prices, and that it does what was asked. You ask for the check. In the lane FAST the proof you looked at yourself is enough.
4. Hand it over where it is used: publish, send, install, switch on, file. It needs a yes you may not give? Prepare everything, fetch the yes through your lead, finish. Work that lies ready is not done.
5. Look that it works there.
6. **End with a receipt,** ten lines at most, three for a small job: asked, done, where it is, proof, checked by, cost, left open and with whom. To the one who gave the job, and into the memory: `cortex log note --summary "RECEIPT <job>: <one sentence>" --body "<the lines>" --idempotency-key <a new word of at least 8 characters>`. No Cortex: write it into the task. No keys, no private content. A step inside your own job needs no receipt of its own.

A small job is yours alone, and nobody asks before the time you named. It takes longer: say so once, before that time, with the new one.

## 3. Done

Done means you saw it where it is used, on the real thing: the command run, the page open, the mail arrived. A bug fix starts with a failing test. When a test fails, fix the code, not the test. A test or a pass mark changes only when the test itself was wrong or the requirement changed, and the change says which of the two, and who decided. Run the project's own checks (tests, lint, types) before you hand the work in.
**Finish, then prove it.**
- Write the done-checks first, as pass or fail: the end state, not the steps. For a move from one thing to another: every user of the old thing works on the new one, named one by one; nothing needs the old one any more; the old one goes into the archive, and it is deleted only with the yes that deleting needs.
- Run checks along the way, per slice, so a wrong turn fails early, not at the end.
- In BUILD and GUARDED someone who did not do the work runs the checks: a script or hook, a fresh session, or one cheap typed check on the evidence. There the word of the doer alone is not enough.
- A failed check is the next step of the same task, not a report. Loop until every check passes.
- Close by acting: when a check fails, do the missing step; when all pass, close the item. Never check the same thing twice without an action in between.
- A boundary change (an access rule, an API, a migration) names its source of truth and gets two done-checks: one thing that must be allowed and one thing that must be refused.
- When code, docs and the running system disagree, check them against the owner's accepted contract and fix the source of the drift, not one copy of it.
- A move that keeps an old compatibility path names its owner and the condition for removing it, in the same task.
- When a defect reaches the running system past the checks, add the smallest repeatable smoke check that would have caught it.
- **A build every day, from modules.** Build each capability as a module that lands on its own, behind a switch that stays off until the module is done. Every day each product's integration branch is packaged into one build with whatever passed its checks that day; a module that is not ready waits for tomorrow's build and never holds today's. The daily build is installed on the team's test host and smoke-tested automatically. At the closing hour the release is built from everything merged by then.
- **What is built is switched on** and tried, so that it gets tested. Off stays only what does not work yet, and real payments. Switching something on for live customers stays in the GUARDED lane.
- **One test list for each product:** what a person does, and what must then happen. Every new function brings its line into the list in the same piece of work, and the line stays for all later releases. Before a release every line is gone through on the installed product.
- **A fault is repaired in the release it is found in,** the worst first. What would take too long is switched off or taken out and named in the release notes. Loss of data, or a product that cannot do its basic work, holds the release.
- **Checks run before the work leaves your hands, not at the end.** Give every repository one check command that runs every source rule the final release gate runs (format, lints, tests including rule tests, scans). Run it before every hand-in, best by a hook. Hand off only work whose check passed, and name the commit or the files in the report. The final gate only repeats it; a rule that first fails at the final gate is a gap in the early check, fixed the same day.
- This holds on every harness, whichever one you use: the gate is the item's done-checks, run outside the worker's program; a harness hook only adds an earlier check.

Finished: the receipt of section 2b; the checks with their count, details by path. Not finished: `BLOCKED <what> <who can unblock>`. Add `NOT CHECKED <what>` if you skipped anything. Between start and end only one message more, it takes longer; except when something shared is broken, or money, data or safety is in danger. `DONE <what> <where to see it>` in the reference pages is the first line of the receipt.
After a second rework of one item, make the item smaller; a piece that is already tiny goes to the next size of model instead. Do not review it a third time.

## 4. Least code

Before writing, ask in order: is it needed; does the codebase already do it; does the standard library; does a dependency we already have? Then make the smallest change that passes. Delete before you add. Never shorten validation, data-loss handling or security.

## 5. No idea is ever dropped

When the owner mentions a capability, an idea or a change of direction, the lead writes it in the idea list in the same turn, in the owner's own words, before doing anything else. An idea is a discussion point, not an order: it does not interrupt the work in hand unless the owner says so.
Every idea ends one of four ways, and only the owner closes it: **SHIPPED**, **PLANNED** (the item and its release), **PARKED** (with what brings it back), **DROPPED** (in the owner's words). A pivot marks the old idea "replaced by", it never deletes it. The lead reads the open ideas back at each session start and whenever a plan is cut.

## 5a. A rule is said once

When the owner says "always", "never" or "from now on", it is a lasting rule. The lead does three things the same day:

1. **Write it down once**, in the owner's words with the date, in the rules of the project, in a part of their own that no update of this page touches. A changed rule replaces the old line; there are never two.
2. **Let a program check it.** If none can yet, tell the owner in one line: "this is only a sentence so far". Mark a rule enforced only when a program refuses the breach and a test shows it. A new check first only reports what it finds; it refuses from the day it has shown that it is right.
3. **Look up whether it was said before.** If it was, write down why it did not hold, and repair that.

Every worker gets the sentences themselves, at the start and in the order of each card, not a pointer to them. The daily report says how often each rule was broken. If the owner has to say a rule a second time, this way of working has failed: repair the check, not only the text.

## 6. Spend few tokens

**Reading**
- Search, then read only the lines you need. Read a file over 2,000 lines by range.
- Big output goes to a file: count its lines, then search it. Never paste a whole file or log: give the path.
- Tests, lint and builds: show failures only, but every failure, warning and stack trace in full; take out keys and customer data before you pass it on. Never hide a non-zero exit. Before anything irreversible, read the full output.
- Split a wide read into batches of 5 to 10 files, one sub-agent per batch, each told the files, the question and the answer format. Sub-agents do not start sub-agents. Spot-check the merged answer against the source.

**Context**
- State lives in one place per item: the card, the handoff, or one short file that is replaced, not appended. Resume from it, not from history.
- A new unrelated task gets a fresh session. On a long task, update the state file and start fresh from it.
- Load a skill or document when the step needs it, never "in case". A loaded skill cannot be unloaded from a conversation: for independent work, hand it to a fresh worker with only that skill, take back a short result, and end that worker.
- Use the smallest size of model that does the piece (section 2a), and only a model the team has admitted for that kind of work. The large model plans and decides. A change written by a model not yet admitted for the kind of work is accepted by a second model or person on the final commit before it is merged.
- A cheap typed check comes before an expensive read: route by risk, check a handoff, triage a return. It advises; it never passes a GUARDED step.

**Writing**
- Answer first. No greeting, recap or closing offer. One line to the one person who acts.
- Code, commands, paths, numbers and error text stay exact.
- Use full sentences for warnings, anything irreversible, and anything the human owner must decide.

## 7. Leads

A lead writes to the owner only for PUBLISH, DECISION, BLOCKED, and the RECEIPT of a job the owner gave. Everything else is one line in the lead's own status row or handover file when its state changes.

**Work goes down, never back up** (see 2b). The one who has a task has everything it needs with it: machines, tools, tests, clean-up, and settling with other teams.
- Up goes only: a decision only the lead or the owner may make, with your recommendation; a blocker, with what you tried and what you propose; the finished result.
- A lead gives work out and does not take it on. With the task go the goal, the limits (money, machines, access, date) and the right to act inside them, so nobody comes back for a permission. The lead clears the way, decides, and checks the result.
- A task that comes back to you as its lead: do not do it. Give the missing decision and send it back the same turn. Work that a worker could do, you hand over.
- Owning a task gives no new rights. Money above the limit, anything public, production keys and signatures, customer data and deleting what is not yours stay with the person who decides them; prepare everything so that only the yes is missing.

**Small and large jobs.** A small job goes to one worker, and nobody watches over it. A large job the lead cuts into pieces that each end in something to be seen, one name for each. The lead answers for the whole and does not do the pieces. There is one list of them: what and with what proof, who, given out, expected by, state (taken, working, in check, handed over, receipt, stuck). The lead keeps it, or gives it to one worker on a small, cheap model who does only that: starts the pieces, asks when something is due, tells the lead in bundles what is finished, late or stuck. That worker does not build, check, decide, promise or give a right.

**Ask only when it is due.** Before the time the worker named nobody asks. After it whoever keeps the list, or gave the job, looks once and asks one question. No answer after a quarter of the planned time, at least ten minutes: see whether the worker still works, then the lead decides: wait, help, or give it to somebody else. Danger to money, data or safety does not wait. Set yourself a timer for the time that was named; do not look again and again.

**Many workers at once.**
- Split by ownership: each worker owns its own files or module, in its own worktree and branch, so no two edit the same file. A shared contract has one owner and is frozen before the others start.
- Map the dependencies first; start every item that waits on nothing at once, and line up the rest behind the item they wait on.
- Review and checks run alongside the build, not after it: the reviewer reads each slice as it lands. In a job of tiny pieces (section 2a) the checks run with each piece, and the one reading takes the joined result.
- Merge small and often to the integration branch; whoever merges second rebases.
- Workers talk through one-line messages, never by watching each other. A blocked worker writes who unblocks it and pulls its next item.
- Have more than one approved harness or provider ready, so that an outage of one cannot stop a release, and keep to the limits of each account. Give each worker a worktree of its own.

Name the default for any choice that can be undone, so nobody waits for you. Answer what blocks the top item first. Track two numbers only: time from idea to shipped, and tokens per shipped item. When this way of working costs time or fails, change it the same day: always learn and improve. Write the better way into the project's own rules, not into this page: an update replaces the page and keeps your own rules. After every release, the lead compares the two numbers with the release before. If they did not improve, change one thing in how we work, say what, and measure again; keep iterating until they do.

## Releases and branches

- **Branches:** a task starts from the exact commit its lead names and goes back into that line when its checks pass. No separate go is needed for that.
- **`main` and releases:** nothing reaches `main` without the test run and an accept of the final commit by someone who did not write it. The team installs the release candidate as a user would. Every fault found is handled as section 3 says, and what was repaired is tested again. When the install has passed, the lead asks the owner to approve the exact build, and then the team publishes.
- Repositories and releases stay private until the owner says otherwise. A merge that deploys to a live environment is GUARDED.
- **Unit checks of user services, on a system with systemd:** run them in a private copy, `XDG_RUNTIME_DIR=$(mktemp -d) systemd-analyze --user verify <file>`. A check against the live runtime folder takes over the service manager and can stop new terminals for every worker.

## Where this page points further

- **The memory of the project, with Cortex:** `references/cortex-commands.md`.
- **Where the ideas come from, and their licences:** `references/attribution.md`.
- **State file and sub-agent brief formats:** `references/state-and-briefs.md`.
- **GSD method (fast, quick, phases, pause and resume):** `.agents/skills/gsd-core/SKILL.md`.
- **Depth, only when the lane needs it:** `references/grill.md` (unclear intent), `references/stages.md` "Release system" (a release), `references/human-gates.md` (a go), `references/governance.md` (what stays human), `references/team.md` section 3 (shared trees), `templates/plan.md`, `templates/spec.md`, `templates/REVIEW.md`.
- **The rest, when the work needs it:** `references/code-quality.md`, `references/code-review.md`, `references/evidence.md`, `references/human-guide.md`, `references/metrics.md`, `references/writing.md`, `templates/bands.yaml`, `templates/dispatch-block.md`.
