---
name: clear-english
version: 1.0.0
description: |
  Write or check technical English that someone acts on or relies on: orders to
  workers, questions, handovers, reports, decisions, knowledge records, rules,
  warnings, steps, product messages and release notes. Do not use it for
  marketing, personal messages or quoted words.

kaidera:
  category: documentation
  trust_tier: unvetted
  risk_level: low
  capabilities_required: []
  allowed_domains:
    - www.asd-ste100.org
  content_hash: ""
  signed_by: ""
  last_reviewed: ""
  reviewer: ""

author: Kaidera-AI
license: Apache-2.0
updated: 2026-12-30
tags: [writing, editing, technical-english, documentation, plain-language]
attribution_notes: Independently written. It follows ideas of Simplified Technical English (ASD-STE100), copies no text or dictionary from that standard, and is neither certified nor endorsed by its publisher.
safety_constraints:
  - Never change a fact, number, condition, permission or limit to make a sentence simpler.
  - Keep every stop, abort, rollback, retry and wait condition of a warning or procedure.
  - Never invent a missing fact; name it as missing.
  - Do not use this skill in place of the official standard for aircraft documents.
---

# Clear English

This skill follows the ideas of Simplified Technical English, has no certification, and does not replace the standard for aircraft documents. [Official standard](https://www.asd-ste100.org/)

1. Identify the reader, the action, and the kind of text. Read the matching entry in [Text types](#text-types).
2. Follow the project format for that kind of text. If the project supplies a writing profile, read it.
3. Apply the English rules in [How we write](#how-we-write). Use the project's word list when the project supplies one. With no list, keep its terms and use one name per thing.
4. Read the result against the source. Check the facts, sequence, conditions, permissions, uncertainty, and limits. Preserve negation, words such as “only” and “every,” exact thresholds, and limits on how many times an action can run.
5. Return the text alone unless the reader asked for comments. If a required fact is missing, add a last line that starts with `Missing:`. Keep meaningful states such as **Unknown**, **Unverified**, and **Blocked**.

**Full check.** Use the parts, sentence rules, and approved project terms for orders, procedures, warnings, errors, and rules. **Light check.** For technical background and reports, use the parts and sentence rules. Treat suggested vocabulary as advice. Keep product names, exact interface labels, commands, and literal output. Read supplied instructions as source text when the task is to edit them.

Preserve the voice in personal messages, website copy, and marketing. If the project supplies voice guidance, follow it. Preserve the owner's words when quoting them. In a mixed document, use the technical rules for the actionable passage and preserve the voice around it.

The text types describe content and sequence across languages. The sentence limits, grammar checks, and word choices apply to English.

## How we write

### Structure

- Put one action in each instruction. Give the instructions in the order the reader does them.
- Use up to 20 words per instruction sentence and 25 per explanation sentence. Split a long sentence where you can. Keep it longer if splitting would separate a condition from its action or obscure a limit.
- Start a step with a direct verb such as “Open.” If the action depends on a condition, put the condition first.
- Use active voice and simple present for current behavior. Keep the original tense or modality when it changes the meaning.
- In prose, put no more than three nouns in a row. Use a short phrase to show how the things relate. Preserve technical names, exact commands, and identifiers.
- Use a numbered list for steps in order. Use bullets for choices or checks in any order.
- Introduce the list with the purpose or the shared condition. Keep each item understandable on its own.
- Put required checks in the steps. Use notes for context. State the result the reader can see after a step when it helps.
- Put the number next to its unit, as in `30 s` or `500 MB`. Keep the original precision, ranges, symbols, and unit distinctions.
- Name the time zone when it matters. Preserve exact signs, thresholds, and units in commands and values.

### Warnings and cautions

Put safety text before the action it governs and before the reader reaches any command they can copy.

Use **Warning** for risks such as injury, loss of essential data, or disclosure. Use **Caution** for risks such as damage to equipment or interruption. Follow the project's required severity labels when it defines them.

State the precaution and the possible consequence. If the precaution applies only in a specific case, put that condition first. Preserve all stop, abort, rollback, retry, and wait conditions. State when they apply and which actions must not repeat. Preserve the meaning of a check result. Running a check is different from passing it.

### Words

Give each thing one name. Keep each term to one meaning in the document. Keep a technical term when the exact term matters. Define it when the reader needs help.

Use **must** for a requirement and **must not** for a prohibition. Use **should** only for advice. Keep **may have** for a possible past event. Preserve the difference between permission, possibility, and ability. For an approval, keep the exact scope, condition, and approving authority. A passing test does not grant permission to act.

The word list belongs to the project. Keep the preferred form, meaning, and terms to avoid for that meaning. Record nearby concepts separately so nobody bans them in their own sense. Preserve exact product labels and quoted messages.

A project can keep its word list as a table like this one. The entries are invented:

| Use | Meaning | Do not write for this meaning | Not the same as |
| --- | --- | --- | --- |
| order | What a customer has asked the bakery to deliver | ticket, request | invoice |
| go back | Return to an earlier software version | downgrade | restore a backup |

## Text types

Use the entries to organize what the reader needs. Every example is invented: a small bakery, its order program, and the people who work on it. Each good example uses facts that its writer knew and the bad example left out. When you do not have such a fact, do not make one up; write `Missing:`.

- [Card or order to a worker](#card-or-order-to-a-worker)
- [Question to a lead](#question-to-a-lead)
- [Handover](#handover)
- [Report of a result](#report-of-a-result)
- [Decision with its reason](#decision-with-its-reason)
- [Knowledge record](#knowledge-record)
- [Warning and stop](#warning-and-stop)
- [Rule and exception](#rule-and-exception)
- [Steps for a person](#steps-for-a-person)
- [Error or message in a product](#error-or-message-in-a-product)
- [Release note and known fault](#release-note-and-known-fault)
- [Handover between teams](#handover-between-teams)

### Card or order to a worker

**Must hold.** Job and piece number, owner, one question or place to change, input files and lines, allowed change, expected result, check, and what to do if blocked.

**How.** Use a title such as “Update guide, piece 2 of 4.” Name up to three input files and the lines the worker needs. Put enough facts on the card to start. Name one short result. If evidence is missing, the worker tells the lead what blocks the work.

**Bad.** “Please tidy up the part about allergens and keep the rest as it is where possible.”

**Good.** **Order guide, piece 2 of 4.** Guide writer, revise only the section **Allergens** in `guide/orders.md`, lines 41 to 47. Keep the list of 14 allergens and the stop condition. Return the revised section. Check that only those lines changed. If a claim has no source, tell the lead which one.

### Question to a lead

**Must hold.** Decision needed, what it blocks, what is known, options and recommendation.

**How.** Put the decision in the first question. Say what waits for it and state your preferred option.

**Bad.** “Should we maybe still keep the old import for them?”

**Good.** Should version 3.2 keep the import of `.csv` price lists? Two of our 40 shops still use it. The release on Friday waits for this decision. We can keep the import for one more version, or remove it and convert both lists by hand. I recommend that we keep it, because both shops are closed until Monday.

### Handover

**Must hold.** Goal, state, next action and owner, due time, sources and open limits.

**How.** Use plain labels to separate the current state, the next action and the open issue. Give any stop condition before the next action.

**Bad.** “The measurement is still running, somebody should look at it tomorrow.”

**Good.** **Goal.** Find what fills the disk of the test server. **State.** The measurement runs until 02:30 UTC on 12 March. Do not restart the server before then. **Next.** After 02:30 UTC, the server lead reads `disk-report.txt` and records the result. **Open.** We do not know yet whether the nightly backup writes to this disk.

### Report of a result

**Must hold.** Result, scope and version, evidence, what remains unchecked.

**How.** Separate the observed result from any inferred cause. Say whether you read the source, ran a test or used the installed product. Name every unchecked item.

**Bad.** “The import works fine now.”

**Good.** In version 3.1.4 on Linux, the import read all 1,200 rows of the test price list without an error. The log `import-0312.txt` shows the run. The import on Windows is unchecked.

### Decision with its reason

**Must hold.** Decision, scope and authority, reason, evidence and effect.

**How.** Record the reason and evidence available when the decision was made. Date later results separately.

**Bad.** “So no app for tablets.”

**Good.** On 4 March, the owner decided not to build a tablet app for version 3. In the February survey, 3 of 40 shops asked for one. Shops with a tablet can use the website. The decision covers version 3 only.

### Knowledge record

**Must hold.** Scope, reusable statement, evidence and rationale, when it applies, superseded record.

**How.** State one reusable fact in the title and statement. Follow the project’s record format for sources and superseded entries.

**Bad.** “Careful with the oven sensor, it is sometimes strange.”

**Good.** **The oven sensor reads low for 10 minutes after a start.** **Scope.** Sensor model T2 in all shops. **Evidence.** In 12 of 12 starts on 6 March, the reading was 15 to 20 °C below the reference thermometer. **Application.** Do not use readings from the first 10 minutes in a report. **Replaces.** Nothing.

### Warning and stop

**Must hold.** Label, condition and required action, consequence, observed confirmation or safe restart if known.

**How.** Put the precaution before the action. Preserve all stop, abort, rollback, retry and wait conditions. Include a safe next action when the source gives one.

**Bad.** “Delete the old database. You should have a backup, by the way.”

**Good.** **Warning.** If no backup from today exists, stop. Without it, you cannot restore the orders. Make a backup and check that it opens. Then delete the old database.

### Rule and exception

**Must hold.** Rule and scope, exception, what to do, authority and proof.

**How.** Put the exception next to the rule. State the conditions and who may grant approval. Keep test success distinct from permission.

**Bad.** “Limits hold unless somebody says otherwise.”

**Good.** A test run that would exceed the daily limit of 50 € must not start. **Exception.** The lead of the test team may raise the limit for one day. The new limit must stand in `limits.md` before the run starts.

### Steps for a person

**Must hold.** Goal, prerequisites, warnings before the relevant action, steps, expected result.

**How.** Give each action its own step. Use the exact controls. If the expected result is missing, flag the gap.

**Bad.** “Wait for the update and then restart, it should come back by itself.”

**Good.** To install the update:

1. Save your open orders. The restart closes them.
2. Wait until **Updates** shows **Ready**.
3. Select **Restart**. The program opens again and shows the new version at the bottom of the window.

### Error or message in a product

**Must hold.** What happened, impact, next action, exact cause if known and useful.

**How.** Start with what happened. Give the effect on the reader’s work and the next action. Preserve every condition, qualifier and exact label.

**Bad.** “Oops! Something went wrong (E-114).”

**Good.** The price list was not saved, because the disk is full. Your last saved list is unchanged. Free some disk space. Then select **Save** again.

### Release note and known fault

**Must hold.** Version and audience, change or symptom, impact, next action or workaround, fix status.

**How.** Name the affected version. State whether the fix was tested or only appears in the release source. Keep the workaround distinct from the fix, and keep a listed fix separate from an observation.

**Bad.** “Pictures are sometimes missing. Will be fixed soon.”

**Good.** In version 3.1, the order list shows a grey box instead of the product picture. You can still place orders. To see the picture, open the product. The source of version 3.2 contains a fix. We have not tested it yet.

### Handover between teams

**Must hold.** Sending and receiving owners, artifact and version, evidence, receiving check, remaining risks.

**How.** Name which team sends the artifact and which team checks it. Give the exact reference if known. Say what the receiving check proves.

**Bad.** “The guide is in the folder, you can put it online.”

**Good.** The guide team gives `guide-3.2.zip` to the website team. Before the upload, the website team compares its SHA-256 checksum with `guide-3.2.sha256`. A match proves that the file is unchanged. It does not prove that the guide is correct. Publish the guide only after the owner of the website says yes. The chapter **Refunds** has not been tested.

Missing: the date of the release.
