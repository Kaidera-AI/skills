# Working as a team

Applies to BUILD and GUARDED work where more than one agent works at once. A FAST task in your own tree needs none of it. The project's operating procedure owns the exact contract where this differs.

## 1. Roles

Originator, lead, worker, reviewer and release authority are roles. Who holds each is a dated Cortex record or, without Cortex, a dated entry in the project's register of decisions, not a line here (`governance.md`).

- The lead orders the work, dispatches it and keeps three items ready ahead of every worker.
- Workers take items from their roster lane and report with `DONE` (the first line of the receipt, page, section 2b), `BLOCKED` or `NOT CHECKED`. A worker never passes a GUARDED gate.
- A gate is requested by an agent and passed by the release authority, a human.

The project manager owns the delivery plan, milestones and shared commitments. Team leads assign work and route protected decisions to the named authority. Workers keep taking eligible items while one is blocked. Bring the project manager a plan change or a real cross-team conflict, with the affected resource and a proposed fix. A team handoff proceeds when the task and recipient are ready, even if the orchestrator is unavailable.

## 2. Before the first edit: find out who else is there

Run this and read all of it. `SINCE` is the date of the integration commit you branched from, or 14 days ago, whichever is earlier. Never cut the output with `head`.

```
git worktree list
git for-each-ref --format='%(committerdate:short) %(refname:short)' refs/heads refs/remotes \
  | awk -v since="$SINCE" '$1 >= since' | sort -r | while read -r _ ref; do
    git diff --name-only "<integration-branch>...$ref" -- <your paths> 2>&1 | sed "s|^|$ref: |"
  done
git -C <shared checkout> status --porcelain
```

Every line the loop prints is a recent branch that touches your paths, or a ref git could not compare: look at that one by hand. If someone else's in-flight work touches your paths, stop and tell the lead once, naming the overlap. Do not settle it between workers. Pending handoffs in other lanes are invisible to a worker, so the lead checks those at dispatch.

## 3. Keeping out of each other's way

1. **A tree has one owner.** Do not edit, clean, reset, restore or commit in a tree you do not own. File times you did not cause mean someone else is there: stop.
2. **A worktree separates files and nothing else.** Ports, databases, the container engine, the coordination store and package caches are shared by every tree on the machine. Before you trust what a port serves, find the process behind it and read its command line. Reloading or resetting a shared database is its owner's job alone: API stopped, backup first, and a human has said yes to exactly this.
3. **Build the environment inside the tree.** Virtualenvs and `node_modules` are per tree.
4. **One change per command, and look at the result.** Stage by pathspec and commit with pathspecs. Never hide a git command's errors.
5. **Handing work in follows your project's git rule.** Hand in only your own task branch, and only where the project lets workers do that. Never rewrite the integration branch's history. Use `--force-with-lease` on your own pushed task branch, never a bare `--force`.
6. **Conflicting lockfiles** are rebuilt by the package manager, not edited by hand.
7. **After the merge**, delete the task branch with `git branch -d`. Use `-D` only after you show the tip is an ancestor of, or tree-equal to, the integration tip.

## 4. Dispatches and returns

A dispatch names the goal, the exact files, the expected result and the answer format. End it with `templates/dispatch-block.md`. Obey the channel's limits (for example ASCII only and a fixed length; put long material in a file and give the path). One open dispatch per worker.

Rulings and new work travel separately. A note that carries rulings asks for nothing.

A return is `DONE <what> <where to see it>`, `BLOCKED <what> <who can unblock>` or `NOT CHECKED <what>`. A `DONE` with nowhere to look is a defect signal.

## 5. When the coordination channel is down

Write dispatches to files and file them when the channel is healthy. Nobody repairs another lane's system to be helpful. Check by id any write made during a repair window before you rely on it.
