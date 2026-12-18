# Status

Where the rebuild stands. Short. Kept current at the end of every job.
Last update: 2026-12-18 — part 3b fixes (OpenCode, Qwen4-35B-A3B-UD-IQ4_XS).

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
- **OpenCode set-up for this repo** (2026-12-18): research-agent has its own
  clone, read-only GitHub access, no web, cannot push; Chris fetches its
  branches with the remote named `agent`.

Notes: step 4 (the local-AI handoff test) is no longer a separate step — the
rebuild itself is done by OpenCode with local models, so it is the test.
`_incoming/` is removed once part 3c no longer needs it.

## Next — the parts of step 3, each working on its own

| Part | What |
|---|---|
| **3c** | The system rules move out of `cine-ia-doctorado` into this repo: the general card rules (`SYSTEM/FICHAS.md`), the general workflow (`SYSTEM/WORKFLOW.md`), the templates (`Plantillas/`), the manuscript check (`verificar_manuscrito.py`), the general parts of its `AGENTS.md`, and `VOZ.md` (Chris's author profile). The thesis repo is then changed to point to them. |
| **3d** | The shared Obsidian settings (colour groups, a style that colours an open card), the new card property for what backs an argument, the VS Code buttons. |
| **3e** | The new server repo `caos-server`: the server tools and documents. |
| **3f** | The orchestrator code moves into this repo, the server is pointed at it, its tests must pass, the old orchestrator repo is archived. |
| **3g** | The Windows set-up: Zotero connection, Python, clones. |

After the rebuild: **step 5**, the bookkeeping tools (card sorting, book
lists, the Zotero highlight import, link suggestions, citations into the
manuscript, checks), and **step 6**, the small-project test (a talk or an
article from the light template).
