# Governance: what stays human

Applies to GUARDED work and releases only. FAST and BUILD need none of it. Where this file asks for more than the page, the page wins.

## What stays human

- Policy: security, licence, architecture rulings, editions.
- The release, the publish, the merge to `main`, and any plan that touches live customer data, deletes, credentials or money.
- Incident triage: fix now, schedule, dismiss with reason.
- Taste: product scope, UX, naming, messaging.
- Escalations: policy conflicts, repeat incidents, cross-project boundaries.

Agents own everything else: diagnosis, drafting, building, checking their own work, review, and preparing a release up to the human go.

## A GUARDED step, in order

What reaches the human and how they answer is `references/human-gates.md`.

1. Take a backup before anything that deletes or overwrites data; without data a way back is enough. Say which it is.
2. Do the work up to the step that cannot be undone; that step waits for the human go. Run the project's checks and look at the real result.
3. Get one reviewer, somebody else than the author, one pass (`templates/REVIEW.md`).
4. After the merge, rerun the project's gate suite on the merged commit. A green run before the merge proves nothing about the merged tree.
5. For an appliance or a service, prove it on a fresh host.
6. The release authority tests the running thing at the merged commit, then says go. The agent prepares and stops. Where the owner has named a test beforehand whose clean result counts as that go, the clean result of exactly that test, on the same commit, is the go.
7. Write the go once, as a dated record: who said go or which named test was clean, for which version or commit, on which date. It is stale if the target branch head moved after the test (`git rev-parse <target-branch>`).

## Separation of duties

The author never approves their own GUARDED work. The reviewer never merges. The identity that merges does not authorise the release. The release authority is a human, never an agent. Who that is, is a dated Cortex record or, without Cortex, a dated entry in the project's register of decisions: the role, the occupant, who authorised it, from when until when, and what reopens it.

The newest record in force wins. A role with no record in force is empty, and the step stops: no reviewer, no review; no release authority, no go. A document that names a person for a role does not assign it. In a one-agent project the human is both reviewer and go.

## Enforcement that does not depend on advice

- Cortex rules injected at boot for policy that must always hold.
- Fitness tests that fail when the effect is missing, and guards that print their full output, including the destructive-operation checklist.
- Branch protection: agents open pull requests. Nothing lands on `main` directly.
- Managed permissions where the harness has them: deny reads of secrets and `.env*`, deny arbitrary network egress, allow the safe inner loop (git, build, test, lint), approved hooks and MCP servers only.

Every action leaves a timestamped record where it happened: git for diffs, Cortex for claims, returns, decisions and lessons. Reports point to the record. They do not replace it.
