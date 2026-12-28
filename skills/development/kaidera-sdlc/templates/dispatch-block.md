# Dispatch block (kaidera-sdlc 3.5.4)

For a dispatch row between workers. A card follows section 2a of the page. Paste at the end of the row:

```
RULES: .agents/skills/kaidera-sdlc/SKILL.md (3.5.4). LANE: <FAST | BUILD | GUARDED>.
```

For BUILD add the five lines, for example:

```
GOAL: List command accepts --json.
DONE-WHEN: The list command prints valid JSON with id and status.
STEPS: add the flag; print rows as JSON; add a test; update --help.
RISK: Low. Default text output must not change.
CHECK: Run the new test, then the command on real data into a JSON parser.
```
