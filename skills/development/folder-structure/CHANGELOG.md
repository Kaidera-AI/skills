# Changelog

## 0.14.0

- Name DevVault as the fast working store and DocVault as lower-cost, documents-only storage.

## 0.13.0

- Add day-one placement instructions and neutral examples. Keep host-specific placement in the adopting project.

## 0.12.0 active

- Status changed from candidate to **active**. The skill's authority line points at the project's accepted structure definition; the skill still grants no authority by itself.
- Added one rule: a shared documents store holds several projects, so a clean-up works only inside its own project folder and never moves another project's folder. It is in `SKILL.md` and in `references/cleanup-method.md`.
- Migration note for the 0.9.1 wireframe naming (`<area>.excalidraw`, `<area>.png`, `index.md`): it applies to **new** wireframes. An older wireframe is renamed when someone next touches it; nothing is renamed in bulk.
- The word "candidate" is removed from the skill text and the status section. No other rule changes.

## 0.11.0 candidate update

- Added `references/storage.md`: the three stores a project needs and what each must give, provider-neutral; the mount rules; the archive naming rule for a superseded document (dated day folder, the file's own path, a per-day `MANIFEST.sha256` of the old bytes, permissions as the share gives them, nothing deleted by the writer).
- Corrected a claim the earlier storage text carried: share-level soft delete protects the **share**, not the files in it. Recovering an individually deleted file needs a retained snapshot or another backup; an individually deleted snapshot is outside share soft delete.
- `SKILL.md` points at the new reference from the storage section and carries the correction in one line.
- Two custody rules added after review: the deployment record carries **custody references only** - where a credential
  lives and who reads it - and key or token values stay outside both records in approved secret custody; and a
  second revision to the same path on the same day **refuses** an archive path already occupied with different
  bytes, leaving the previous file and its manifest untouched until the owner approves collision handling.

## 0.9.1 candidate update

- Added the plain-language human guide as `references/human-guide.md`, linked from `SKILL.md` and the repository README. The guide explains the existing rules and changes none of them.

## 0.9.0 candidate update

- Added a portable four-turn clean-up method with explicit holding, consumer, manifest, and count checks.
- Added the product wireframes area and its editable source, rendered image, and index to the starter definition and template.
