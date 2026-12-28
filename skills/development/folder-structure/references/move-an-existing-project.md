# Move an existing project

For a project whose files lie elsewhere. The owner says yes to the list in step 2 before anything moves. Never during a release, and one project at a time.

This is the order for the files of one project. On a server that Kaidera set up, the commands stand in its guide, on the page about moving a project. Moving homes, services, mounts or a whole server onto a data disk is another job, for the administrator of the server: its backup, rights, way back by SSH, mounting before the start and restart without a person are not covered here.

1. **List, change nothing.** Every folder in question with size, last change, owner, and which service, script or link uses its path. Stay on one file system and follow no link out of it. Name a file with keys, never show what is in it.
2. **One word for each path:** `stays`, `moves to <path>`, `archive`, `can be made again`, or `ask`. The owner approves this list. What is not on it is not touched.
3. **Save first.** Commit every repository, also work that is half done, on a branch of its own. Look through the list of files first: no key and no customer data goes into a commit. Push only to the project's own private remote, or, where there is none, make a copy outside the project and read it back. Do the same for a project without Git. Note how to go back.
4. **Make the new folders,** empty, as the map shows. Until step 5 everybody goes on in the old place.
5. **Stop writing, then copy.** Nobody and no program writes into the old place from now on. Save once more, as in step 3, what changed since then. The code comes from Git, documents and plain files are copied with rights and times, sign-ins are made anew. Compare the number of files and their sums.
6. **Switch over.** Change the services, scripts and links that use the old path, and the `AGENTS.md` of the project. Start them and see the normal work run from the new place. Only now it is the place that counts. If something is wrong, go back to the old one, which is still whole.
7. **Archive the source.** Only paths that the list names. Old documents go to `archive/` in a separate documents place or `program/archive/<year>/` in the project folder, with the date in the name. Builds and caches go only when what they were made from is saved and results that must stay lie in the documents place. Look at each path once more right before.
8. **Write it down:** the list, old and new path of each row, the comparison, what is still open.

Two files with the same content or a similar name are a question for the owner, not a reason to remove one.
