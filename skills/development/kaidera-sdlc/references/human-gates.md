# Human gates: what reaches a person, and what they decide

Applies to GUARDED work and releases only. Agents act up to the gate and cannot pass it. FAST and BUILD work never reaches a human gate. This file covers the release authority, a role held by one person by a dated record, and any human a project names for a gate. It adds nothing to what an agent may do (`governance.md`).

## 1. What the human decides

| Gate | The human decides |
|---|---|
| Release, publish, or a merge or change that goes to production | The go, after testing the running thing and reading the packet. |
| A plan touching live customer data, deletes, credentials, keys or money | Whether this is the plan. |
| Irreversible steps | Deletion, database reset, restore-over, public publishing, spend. Never an agent's. |
| Priority and product boundary | Whether the work is wanted now. Routine ordering is the lead's. |
| Rule exceptions | A dated decision with a reopening trigger. Never an agent's. |

Diagnosis, building, checking, review and the order of routine work are the agents'.

## 2. What arrives: the gate packet

One message, in this order. A packet missing any part goes back to the lead.

1. **The ask in one sentence**, with the gate named: "Go to release X", "Approve the plan for Y", "Authorise deleting Z".
2. **The running thing**: where it is deployed and how to reach it. For a plan or an irreversible step write "no deployment: decision on the plan".
3. **The proof**: what you saw run, before and after where a person sees a change, with the commit, host or deployment.
4. **The review**: the one reviewer's verdict line, counts, and what could not be run.
5. **The rollback**: what happens and how long it takes if the answer is yes and it turns out wrong.
6. **What the human is not being asked**, so a yes cannot be stretched.

## 3. How the human answers

- **Go**: a yes with the date. The lead writes it as a dated record with the human as the authoriser.
- **Go with conditions**: the conditions become results the lead must return first.
- **No, or not yet**: with the reason.
- **Question**: one at a time, answered with evidence.

Silence is not a go. An agent never infers one. The one other form is a test the owner named beforehand as the go (page, section 1): its clean result on the same commit, written down like a go.

## 4. Expectations

- Send a packet only when it is complete. Batch gate requests into a short queue. Say how fast the answer is needed, and why if it is urgent.
- The human decides on the running thing and the packet. Reading the diff is the reviewer's job. If the packet is not enough to decide, the lead fixes the packet.
- A human who also works in the project follows the worker rules (`references/team.md`) and never gates their own work.
