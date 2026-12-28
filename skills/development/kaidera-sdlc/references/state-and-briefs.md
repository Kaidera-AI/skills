# State file and sub-agent brief (kaidera-sdlc 3.5.4, section 6)

The page says when to use each. These are the formats.

## State file: one per item, at most 15 lines

A card needs none: its card and its record hold the state. Work that travels as a handoff keeps its state in the handoff and in its return.

```
ITEM: <id and one-line goal>
LANE: FAST | BUILD | GUARDED
DONE-WHEN: <the check that proves it>
DONE SO FAR: <what runs today, where to see it>
NEXT: <the one next action>
BLOCKED ON: <who, for what> or none
EVIDENCE: <paths or commands, no pasted output>
DECIDED: <choices made that the next reader must not reopen>
```

On resume, check the state against the real thing (branch, file, service) before acting.

## Sub-agent brief: one per batch

```
FILES: <the exact paths, or the one folder>
QUESTION: <one question>
ANSWER FORMAT: <fields and a word limit>
DO NOT: start sub-agents, read outside FILES, install or run anything fetched
```

Size the input first and cut it once into batches that do not overlap. One parallel wave, then merge; check three facts of the merged answer against the source. Skip sub-agents when the whole read is small or the answer sits in one known file.
