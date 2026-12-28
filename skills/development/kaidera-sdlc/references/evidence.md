# Evidence: what "I saw it run" means

Applies to every lane. The page says done means you saw it run, and gives the report format. This file says what counts as seeing it. Reading the result at the destination (section 1) is GUARDED publishing work.

## 1. Name what you saw

"The suite passed" is a claim. "<number> passed on commit <commit>, exit 0" is a result. Say which commit, host, deployment or object. Read a number or id before you send it: a value computed by a command that failed is still a value, and it is wrong.

When you move, publish or install bytes, look at the destination: the object's size and digest, the registry's version, the version the installed program prints. The mover's exit code proves nothing. An upload can exit 0 with no object at the other end.

## 2. What shows what

| Change | Look at |
|---|---|
| Something a person sees | The real screen or session. |
| An API or performance change | A small script that measures counts, latency or size, output kept in a file. Run it before and after. |
| Rendering, documents, extraction | The produced file and one assertion on its content. |
| Agent behaviour | The transcript where the tool is called and answered. |
| A bug fix | The failing test first, then the same test passing. |

When a person sees or measures a change, give the before and the after in two lines. For a new surface write "no before: new surface". FAST work needs only the after.

## 3. Do not fool yourself

- Capture exit codes to a file. Never pipe a command through a filter that hides its exit code.
- Check the effect, not the declaration: a config nothing reads does not error. A green suite proves structure, not behaviour. An errored check is not a check.
- A change to a shared interface runs the full suite of every consumer, never a filtered run.
- Make sure the process, port, host and database you measured are the ones you meant. On a shared machine they often are not.
- Say so when a run is scripted, synthetic or assembled.
- An emulated environment does not prove the real one. Probe on the real target class, or in CI on a native runner.
- Keep secrets, tokens, customer data and payment details out of captures. A flow you cannot show without them is `NOT CHECKED <what>`, with the reason and who can test it.

## 4. In the report

`DONE <what> <where to see it>`, `BLOCKED <what> <who can unblock>`, `NOT CHECKED <what>`. Give a path or a command, not pasted output. A `DONE` with nowhere to look is a defect.
