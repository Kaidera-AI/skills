# Documents

The map says where a document lies. These four rules say how it is named, kept and moved. Where the project already has a rule of its own, that rule counts.

## 1. File names and header

- Name the file after its subject, in lower case with hyphens: `order-import.md`. Never after a person, a tool or a meeting, and never `misc`, `new` or `temp`.
- Put a date in front only where the date is part of the matter, as with research, an incident or a dated copy: `2026-03-14_import-stops.md`.
- Begin with a header, so that a reader and a program see what the file is:

```yaml
---
id: order-import              # stays when the title or the place changes
title: Order import
kind: design                  # intent | spec | design | plan | decision | research | guide
status: draft                 # draft | review | accepted | superseded
owner: builder@bakery         # who keeps it true
updated: 2026-03-14
---
```

- Change `updated` with every change of content, in the same change as the thing the document describes.
- A document that another one replaces gets `status: superseded` and a link to the new one.

## 2. One file for each topic

- Look for the topic first. If a file exists, add your part there as a chapter; do not begin a second one.
- A new file is for a new topic only. It lies beside its neighbours.
- The page says how things are now. Its history is in Git, in the decisions and in the dated copies.
- Two files on one topic are a fault, because nobody can tell which one is right. Propose to the owner which one stays.

## 3. The index is generated

- A program makes the index from the folders and the headers. Nobody types it or edits it by hand: a typed index is soon wrong, and readers still believe it.
- It lists for each area what it is for, which document to open first, how many files there are and the date of the newest.
- Make it again after a new area, a move or a release. If the project has no program for it, `ls` and the headers are better than a typed list.

## 4. Never move a live or sealed file unchecked

Some files look like documents, but a move breaks something:

| File | What breaks |
| --- | --- |
| Live: a running program writes or reads it (state, log, "latest" report) | The program writes on in the old place, or stops |
| Sealed: a checksum or a proof names its path | The proof no longer holds |
| Tracked in a Git repository | The move is a change of that repository and belongs to its owner |

Before you move any file:

1. Search scripts, services, settings and other documents for its full path, its relative path and its name. Open each hit and see whether it reads the file.
2. Leave live and sealed files where they are, unless the owner of each reader agrees and has the change of the path ready.
3. Copy, compare the checksums, and leave a note with the new path in the old place.
4. Remove the original only after its owner has said yes.

For a whole project, follow [Move an existing project](move-an-existing-project.md).
