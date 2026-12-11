---
name: folder-structure
description: Place source, worktrees, builds, caches, scratch, evidence and backups in their designated stores, with a cleanup owner for each.
license: CC-BY-4.0
metadata:
  version: "0.14.0"
  authority: The project's accepted structure definition, storage policies and approved move list.
  risk_level: medium
  capabilities_required: ["tool:file_read", "tool:file_write", "tool:code_interpreter"]
  allowed_domains: []
  tags: [files, structure, custody, migration]
  safety_constraints:
    - Resolve paths and owners from the accepted project definition.
    - Keep unique work and required recovery copies on durable storage.
    - Move or remove only exact paths named in an approved disposition.
---

# Folder structure

Open your project's approved folder map and its host-specific placement table before creating files. The table names the real paths on this machine, size limits or review thresholds, cleanup owners, and when each owner clears a folder. The names below are examples. Resolve them through your local map before using them. When your project has no map, ask the project owner to approve one using the [starter definition](references/structure.yaml).

**Day one.** Make a registered worktree under the mapped DevVault worktree root, direct build output to your assigned build directory, and set the tool's temporary-directory setting (such as `TMPDIR`) to a private task directory before launch.

| What | Example location | Size rule | Who clears it and when |
| --- | --- | --- | --- |
| Tracked source and tests | `<DevVault>/<project>/<repository>` | Keep generated output outside the reference checkout. | Repository owner applies Git retention. |
| Development worktrees | `<worktrees>/<project>/<task>` | Use the project's per-worktree review threshold. | Creating worker retires the exact worktree after preserving local changes and checking for consumers. |
| Builds and packaging | `<build-scratch>/<worker>/<run>` | Budget space for each run. | Build owner clears after retaining required packages and receipts. |
| Rebuildable caches | `<cache>/<tool>` | Set a per-tool size limit. | Tool owner evicts under its policy and verifies a cold start. |
| Tests and temporary files | `<private-temp>/<worker>/<task>` | Review per task, with a separate budget for large runs. | Running worker clears after the run closes and the evidence is retained. |
| Reader documents and document evidence | `<DocVault>/<project>/<product>` | Apply the project's records policy. | Producers file retained evidence; records owners manage expiry. |
| Service data, dumps and backups | `<service-data>/<service>` and `<backup-store>/<service>` | Apply the service's backup and retention policy. | Service or backup owner verifies durable copies and restoration before clearing staging files. |

## Protect the storage boundary

Keep project data and generated output off the operating-system volume on hosts with separate stores. Verify the backing device and stop a dependent operation when a required store is unavailable. Follow the documented policy on single-disk hosts. Treat disposable build scratch as lost on any machine stop. Preserve unique changes, release artifacts, evidence and rollback inputs on durable storage first. Keep credentials and service state in their approved restricted stores.

A housekeeping report names exact paths, sizes, owners, live consumers and holds. Route each candidate to its owner. Clear only approved paths after checking that the run is closed and required material is retained. Leave live or sealed records with their custodians.

For a move, inventory one authorized filesystem at a time. Record the exact source, destination, consumers, approval and rollback. Copy with required permissions, verify bytes and access, switch consumers, and test normal use and rollback before approved source removal. Record the result. Use the [adoption guide](references/adoption.md) for an existing project and the [housekeeping guide](references/housekeeping.md) for recurring reports.
