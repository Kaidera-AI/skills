# Cortex commands

Only the commands the project's `AGENTS.md` and Cortex itself name. Run them from the project root.

| Purpose | Command or workflow |
|---|---|
| Sign in | `cortex boot <your name>` |
| The rules of the project | `cortex rules show` |
| What we know about this project | `cortex search "<question>"` |
| Read what the search found | `cortex --format json record show <record-id>`. The record ID is the whole long word right before the kind of the record. The text stands in `body`; a record without `body` has its text in `summary` and `fields`. Without `--format json` you get only the title. If a line of the search begins with two IDs, the first is the project ID and the second the record ID: add `--project <project-id>` to the command. |
| Write a record | `cortex log note --summary "<what was done and what you saw>" --idempotency-key <a new word of at least 8 characters>` |

## How to use them

- Ask before you plan, decide or try. Ask a full question in plain words, and read the best hit, not only its title.
- A record is added to, never changed. Write what you saw run, not what you meant to do.
- What you learned and nobody has written down becomes a record, in the same piece of work.
- Put no key, password, token or customer data into a record.
- Run the check that proves the claim, and name its result in the record.
