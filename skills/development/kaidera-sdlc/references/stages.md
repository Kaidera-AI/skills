# Release system

Applies to GUARDED work and releases only. FAST and BUILD never need this file. The page (`SKILL.md`) is the loop.

## Authority

The accepted project release plan owns cadence, cut criteria, supported targets and product-specific release rules. This file sets no clock and no platform list. If the plan is missing or unclear, ask the project's release authority before you set a cut or a target.

Do not invent a deadline, add a platform requirement, or treat a missed cut as permission to skip a check, a security control, a signature or the human go. If nothing can ship, write the blocking step, its owner and the next action in the release state. Keep one release state per product. GSD phase documents link to it.

Per deliverable, the release state holds: goal, customer capability, owner, exact candidate (source revision, product version, artifact digest), acceptance command or tester steps, latest result, blocker, next action. If the candidate bytes change, run the affected acceptance checks again.

## The release, in order

1. Pick one bounded deliverable from the open release.
2. Build only the targets the plan names. Note the revision, version and digests. Keep the signing, security and isolation controls the project names.
3. Run the acceptance command on the exact candidate, through the real customer or admin path, and check its downstream effect. Files and a green build alone do not prove the journey. Keep failed, blocked and missing checks visible.
4. Get one reviewer, one pass, on that candidate (`templates/REVIEW.md`). The author does not approve their own work. Disclose REDs, blocked checks and exceptions.
5. Prepare the gate packet (`references/human-gates.md`) and stop. Publish only after the human release authority says go. After publishing, read the result back at the destination and check what the customer sees.
6. Update the release state: last verified step, blocker, owner, next action.

For an appliance or a service, prove it on a fresh host. A warm host is a different product. Name the rollback and how long it takes. Take one backup before anything that deletes or overwrites data.

## When a release check goes RED

Keep the command, exit code or signal, output, and any service logs or engine inspect data. Write "missing" for evidence you could not get. Keep secrets out: record variable names only, never credential values, tokens, DSNs or private user data.

Keep going where later checks are still safe. Mark dependent checks BLOCKED and name the failed one. Do not repair the host, retry with weaker settings or create extra infrastructure. The run stays RED until a new full run on the fixed candidate passes. A later green never erases the first failure.

## Fix class and the signing turn

Class the fix by the signed artifact inventory, not by its filename.

| Class | Boundary | Next action |
|---|---|---|
| **docs/host** | A guide, run-sheet or host change leaves every signed payload, image, manifest and signature byte unchanged. A doc packaged inside signed bytes is not in this class. | Show the bytes are unchanged, then rerun the required check. The signature stands. |
| **PRODUCT** | Source, image, packaged config, entrypoint, payload or manifest changes signed bytes. Unproven impact is not docs/host. | Write down the cause, the exact bytes and the smallest scope. Ask the owner when the order does not already cover a rebuild. Then fix with a failing test first, rebuild only the affected artifacts, regenerate the manifest, rerun the checks and get a new signature. Mark the old packet as replaced and do not publish it. |

Prepare one signing command per release, bound to the reviewed candidate and the final-byte inventory. Signing, notarization and stapling finish before the final package digests enter the shared manifest. Show the command only when it is the owner's turn. Earlier updates name the pending signing step, not a command. Only the owner runs or authorises signing. Agents never substitute TEST signatures and never borrow signing credentials. After signing, verify the signature and digests before you ship.

## Progress and naming

Keep the project's release-status file as the one quick glance: one entry per product and open release. Update it from verified results: units done against a stated denominator, last observation, blocker, next owner. Review, signing and publication are separate states. The lead owns the view. Workers report results, not competing progress.

Every release stays installable through its documented route. Use no "manual" qualifier in new public release names, versions or notes. Keep historical signed identifiers as they are: renaming one is an artifact change and follows the PRODUCT row above. If a newer project decision changes cadence, targets, signing authority or a gate, cite it.

## Keep a product healthy

Detect with a script, not a model. Put one metric with a stable baseline and control bands in `templates/bands.yaml`. Call the agent only when a band is breached, at the tier the band allows: log, diagnose read-only, or propose through a pull request or a pre-approved runbook. The diagnosis becomes an item in the list. Every shipped fix adds a test. Run security, dependency and licence scans on a schedule. Production access stays denied to the agent.

Mistake twice, rule once. Working knowledge lives in the boot pointer and in Cortex. Policy that must always hold lives in rules, fitness tests and hooks.
