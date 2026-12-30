# Changelog

- 1.1.3 (2026-12-30) - the first line says that the skill sends text to an outside service, and only with the own key; no change to the helper.
- 1.1.2 (2026-12-30) - the helper masks the same ten key shapes as the skill `jev`, also at the start of a line, and a private key as a whole, not only its first line; the lines about an installer command that does nothing any more are gone; the usage text names each command correctly.
- 1.1.1 (2026-12-29) - the helper reads a key only from the environment or the nearest ordinary `.env` of the working project, never from above the top of its Git repository and never from folders above the helper itself; the model is fixed to `jev-1.14.0` and `JEV_MODEL` is gone; a redirect ends the call, so the text and the key go to TypeSafe only.
- 1.1.0 (2026-12-05) - optional and advisory under kaidera-sdlc: no check on routine work, only a GUARDED or unclear return or handoff; no helper or question change.
- 1.0.2 (2026-11-20) - read `TYPESAFE_API_KEY` by name, remove the legacy key alias, and require permission, budget and data disclosure before any live request.
- 1.0.1 (2026-09-18) - calibration entry: rulings mixed with work score low on the receipt contract (eleven drafts); no change to questions or helper. The marketplace projection is re-rendered after the merge.
- 1.0.0 (2026-09-17) - renamed from kaidera-lead-judgment to gavel; option names made project-agnostic (`consult_owner`, `lead`, `accountable_human`); project-agnostic wording; setup, reading-the-answers, worked example and availability sections; helper renamed `tools/gavel.py` with an offline `selftest`; marketplace renderer emits the flat manifest and an agnostic-CLI directory form.
- 0.1.0 (2026-09-17) - first version: triage / dispatch / rank question sets, calibration on four real returns.
