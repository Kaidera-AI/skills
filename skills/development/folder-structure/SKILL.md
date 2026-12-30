---
name: folder-structure
description: Where every file of a project goes - code, worktrees, builds, caches, temporary files, documents, the ideas list, old versions and keys - and how a project is cleaned up or moved. Use before you create a file or folder, make a worktree, clean up, or move an existing project.
license: CC-BY-4.0
metadata:
  version: "0.16.1"
  author: Kaidera-AI
  source: Kaidera-AI/skills
  authority: The folder rules of your project. On a server that Kaidera set up, that is the page Folders of its guide; where the two differ, the page counts.
  replaces: [folder-organisation, documentation-organisation]
  risk_level: medium
  capabilities_required: ["tool:file_read", "tool:file_write", "tool:code_interpreter"]
  allowed_domains: []
  tags: [files, folders, documents, worktrees, cleaning, moving]
  safety_constraints:
    - Nothing is deleted because of its age.
    - Remove a worktree only with git worktree remove, never with --force.
    - Keys lie only in .env or in the secret store.
---

# Folder structure

Read **Folders** in the project's `AGENTS.md` first. The work and documents places it names count, also for an old project. Without that part:

- **On your own computer:** the project folder is the work place, and its `docs/` and `program/` are the documents place.
- **On a server that Kaidera set up:** work is in `/srv/devvault/<project>`, documents are in `/srv/docvault/<project>`.

Never make up a folder outside these places. The map needs no approval.

Before you write, name, index or move a document, read [Documents](references/documents.md).

## The map

Paths begin at the named place, also when you stand in a worktree. Only what the repository itself keeps, code or documents, is changed in your worktree.

| What | Where |
| --- | --- |
| Repository, `AGENTS.md` and `.agents/skills/` | work |
| Every worktree | work: `_work/worktrees/<repository>/<worker>-<task>/` |
| Build results | work: `_work/builds/` |
| Caches | work: `_work/cache/` |
| A worker's temporary files | work: `_work/temp/<worker>/` |
| Goals, decisions, ideas (`ideas.md`) | documents: `program/management/` |
| Release plans and proofs | documents: `program/releases/` |
| Design and research | documents: `docs/developer/` |
| Setup, running, recovery | documents: `docs/admin/` |
| Guides for users | documents: `docs/user/` |
| Old versions and dated copies | `archive/` in a separate documents place; otherwise `program/archive/<year>/` in the project folder. Date the name. |
| Keys | `.env` at the root of the work place, or your secret store |

## Rules

1. Create project files only in the work and documents places. The project folder may lie in your home folder; loose files in the home folder, in `/` or in `/tmp` may not.
2. Put `/_work/` and `.env` in the repository's `.gitignore`. A file that Git already follows stays in Git: before you write a key, `git ls-files .env` must show nothing. Everything in `_work` can be made again, except work in a worktree that is not committed.
3. Name a worktree in `_work/worktrees` after the worker and task. Its maker removes it when its work is merged.
4. Put temporary files in `_work/temp/<your name>`. Set `TMPDIR` there when a tool takes it. Point `CARGO_TARGET_DIR` to `_work/builds`, and `npm_config_cache`, `PIP_CACHE_DIR` and `UV_CACHE_DIR` to `_work/cache`.
5. Keep a document once in the documents place. Link to it elsewhere. No database, repository or worktree lies there.
6. Keep a code state as a Git branch and an old document as a dated copy in the archive that the map names. Nothing is deleted because of its age.
7. What the owner mentions goes into `program/management/ideas.md` in the documents place in the same turn, in the owner's words. Only the owner closes an idea.
8. Never put a key into `_work`, documents, a commit, a log or a message.

## On a server that Kaidera set up

**Keep work off the system disk.** On a Kaidera Linux server, the system disk holds the operating system, installed programs and a limited system log. Home folders and the system temporary folders are on the data disk. Put project files in the folders named in `AGENTS.md`. Leave home folders for application data. If the server has a fast build disk, put only builds and caches you can recreate on it.

`/srv/docvault` is a mounted share or, on one server without a share, a bound folder of the data disk. Before you write there, run `findmnt --mountpoint /srv/docvault`. If it shows nothing, write no document and say so: a folder with the right name can be there without the share.

### Check where files are

A map that nothing checks is not kept. So, on such a server, a folder guard checks every ten minutes. It uses `/srv/devvault/_server/places.toml` to check the names immediately inside each listed folder. The guard reports what it finds. It never moves or deletes files or stops work. Linux permissions protect the system disk.

- To check now, run `kaidera places check`. It works for the account of the workers, and for an administrator with `sudo`.
- If the report names a misplaced file you own, move it to the appropriate project folder in `AGENTS.md`. Remove it only if you made it and nobody needs it. If it belongs to someone else or you cannot tell who owns it, tell the project lead where it is.
- If a name belongs in that folder permanently, ask the administrator to add its exact name to that folder's `names` list, with the reason.
- Without the guard, use [the example list](references/places.toml) as a checklist. Substitute your own folder paths. Run `ls -A -- "/path/to/folder"` with the actual path and compare the names you see with the list.

## Cleaning up

First look in the work place: `git worktree list`, `du -sh _work/*`.

- Empty `_work/builds` and `_work/cache` only when nobody uses them, what they were made from is saved outside `_work`, and results that must stay lie in the documents place.
- Empty your own `_work/temp/<your name>` when the task is done and nobody uses it. Leave the folders of others alone.
- Remove a worktree with `git worktree remove`. When Git refuses, something in it is not saved: save it, do not force it. Git says nothing about ignored files, for example `.env`: look first with `git status --ignored`.

## Moving

When the documents place changes, old files stay. Put new documents in the new place. Move old files only when the owner asks.

Move a project in the order of [Move an existing project](references/move-an-existing-project.md), after its owner says yes.
