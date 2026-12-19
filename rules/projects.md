# Projects — the procedures for Chris

Part 3c-2a, decided by Chris on 2026-12-19, written down by OpenCode
(Qwen 3.8 27B). The decision behind these procedures is in
`docs/decisions/2026-12-19-project-rules.md`.

## A. Creating a new project

1. Create the repo on GitHub (private).
2. Clone it on the Mac.
3. Copy the template and the base rules into the project:
   - the card and task templates, into the project's templates folder:
     `templates/full/` for a big project, `templates/light/` for a small one;
   - the base rules: this repo's `rules/` into the project's rules folder;
   - the base AGENTS: `templates/AGENTS.md` to the project's root, with the
     project's values filled in.
4. Write the project's rules record (base version = today's date; format
   below).
5. Create the project's Zotero collection and its `.bib` export (from one
   machine only).
6. Give the local AI access: add the repo to research-agent's read-only
   GitHub key, clone it on the server, add the agent remote on the Mac and on
   Windows.
7. Add the project to the list of active projects in this repo's `STATUS.md`.

## B. Adopting a base improvement in an existing project (optional)

1. Read the decision entry for the improvement (this repo's
   `docs/decisions/`).
2. Ask an AI to compare the project's rules with the base and propose the
   change as a branch.
3. Chris decides.
4. If adopted, add a line to the project's rules record (date, what, why).
5. The fixed core (`rules/core.md`) is always adopted.

## The rules record

Where it lives: in the project's rules folder. For the thesis it is
`SYSTEM/RULES-RECORD.md`.

Format: a header with the base version date, then one line per change —
date, what changed, why. For example:

```
Base rules: 2026-12-19
2027-01-10 | changed the card statuses | the project works in English, not Spanish
```
