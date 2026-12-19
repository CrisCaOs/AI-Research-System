# Status

Where the rebuild stands. Short. Kept current at the end of every job.
Last update: 2026-12-19 — part 3c underway; 3c-2b done on branch (including
Chris's six corrections), awaiting review (OpenCode, Qwen 3.8 27B).

## Done

- **Step 0** (2026-12-17) — goal, decisions and order
  (`docs/decisions/REBUILD-2026-12.md`) and the user guide (`USER-GUIDE.md`).
- **Step 1** (2026-12-17) — inventory of the three repos, the server and
  claude.ai memory (`docs/INVENTORY.md`), reviewed by Chris.
- **Step 2** (2026-12-17) — Zotero highlight test through Zotero's local
  connection: text, comment, printed page, link. Done on the Mac; the Windows
  check happens in part 3g.
- **Part 3b** (2026-12-18, merged by Chris) — the skeleton and core documents
  of this repo.
- **Part 3c-2a** (2026-12-19, merged by Chris) — how rules work between the
  system and its projects: the decision
  `docs/decisions/2026-12-19-project-rules.md`, the fixed core
  `rules/core.md`, the procedures `rules/projects.md`, the `rules/README.md`
  list and the `AGENTS.md` reading order.
- **Part 3c-fixes** (2026-12-19, merged by Chris) — fixes to `rules/cards.md`
  (the part 3d note, what cards are coloured by, the `1_Tesis` collection,
  the translation line), new rules and a memory-budget section in
  `AGENTS.md`, an OpenCode subsection in `USER-GUIDE.md`, and the decision
  entry `docs/decisions/2026-12-18-local-model-limits.md`.
- **Part 3c-1** (2026-12-18, merged) — the general card rules
  (`rules/cards.md`, from the thesis's `SYSTEM/FICHAS.md`), the full template's
  card templates (`templates/full/`, from the thesis's `Plantillas/`), the
  manuscript check (`tools/verificar_manuscrito.py`) and `VOZ.md`
  (`author/VOZ.md`).
- **OpenCode set-up for this repo** (2026-12-18): research-agent has its own
  clone, read-only GitHub access, no web, cannot push; Chris fetches its
  branches with the remote named `agent`.

Notes: step 4 (the local-AI handoff test) is no longer a separate step — the
rebuild itself is done by OpenCode with local models, so it is the test.
`_incoming/` is removed once part 3c no longer needs it.

## In progress

- **Part 3c** (2026-12-18) — the shared system material moves out of
  `cine-ia-doctorado` into this repo. 3c-1, 3c-fixes and 3c-2a are done and
   merged (above). **3c-2b** is done on branch
   `local/2026-12-19-3c2b-workflow` (two commits: the files, then Chris's six
   corrections), awaiting review: the general workflow
  `rules/workflow.md` (the loop with its two routes — the local AI and the
  paid AIs), the task rules `rules/tasks.md`, the base
  `templates/AGENTS.md`, the light template `templates/light/`, the updated
  procedure A in `rules/projects.md`, and the related docs. The thesis keeps
  its own rules and gets a rules record (decision 2026-12-19). Next: the rest
  of the full template (manuscript structure, maps, bibliography, history).

## Active projects

- `cine-ia-doctorado` (the thesis) — started before the base rules existed;
  it keeps its existing rules and its rules record is still to be written.

## Next — the parts of step 3, each working on its own

| Part | What |
|---|---|
| **3c** | The system rules move out of `cine-ia-doctorado` into this repo: the general card rules (`SYSTEM/FICHAS.md`), the general workflow (`SYSTEM/WORKFLOW.md`), the templates (`Plantillas/`), the manuscript check (`verificar_manuscrito.py`), the general parts of its `AGENTS.md`, and `VOZ.md` (Chris's author profile). The thesis keeps its own rules and gets a rules record (decision 2026-12-19). |
| **3d** | The shared Obsidian settings (colour groups, a style that colours an open card), the new card property for what backs an argument, the VS Code buttons. |
| **3e** | The new server repo `caos-server`: the server tools and documents. |
| **3f** | The orchestrator code moves into this repo, the server is pointed at it, its tests must pass, the old orchestrator repo is archived. |
| **3g** | The Windows set-up: Zotero connection, Python, clones. |

After the rebuild: **step 5**, the bookkeeping tools (card sorting, book
lists, the Zotero highlight import, link suggestions, citations into the
manuscript, checks), and **step 6**, the small-project test (a talk or an
article from the light template).
