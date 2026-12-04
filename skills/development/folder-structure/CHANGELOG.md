# Changelog

## 0.11.1 -- 2026-12-04 candidate update

- Added project-level brand routing for shared masters and scoped product, application and website design work.
- Kept tracked website source and runtime asset copies in their repositories, with source provenance on brand design snapshots.

## 0.11.0 -- 2026-11-26 candidate update

- Added `references/storage.md`: the three stores a project needs and what each must give, provider-neutral; the mount rules; the archive naming rule for a superseded document (dated day folder, the file's own path, a per-day `MANIFEST.sha256` of the old bytes, permissions as the share gives them, nothing deleted by the writer).
- Corrected a claim the earlier storage text carried: share-level soft delete protects the **share**, not the files in it. Recovering an individually deleted file needs a retained snapshot or another backup; an individually deleted snapshot is outside share soft delete.
- `SKILL.md` points at the new reference from the storage section and carries the correction in one line.
- Two custody rules added after review: the deployment record carries **custody references only** - where a credential
  lives and who reads it - and key or token values stay outside both records in approved secret custody; and a
  second revision to the same path on the same day **refuses** an archive path already occupied with different
  bytes, leaving the previous file and its manifest untouched until the owner approves collision handling.

## 0.9.1 -- 2026-11-22 candidate update

- Added the plain-language human guide as `references/human-guide.md`, linked from `SKILL.md` and the repository README. The guide explains the existing rules and changes none of them.

## 0.9.0 -- 2026-11-22 candidate update

- Added a portable four-turn clean-up method with explicit holding, consumer, manifest, and count checks.
- Added the product wireframes area and its editable source, rendered image, and index to the starter definition and template.
