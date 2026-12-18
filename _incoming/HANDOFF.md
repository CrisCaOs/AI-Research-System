# Handoff — where things stand

Last update: 2026-12-17, 16:55 UTC (10:55 Mexico City): step 0 of the rebuild
(direction change). Before that: set-up session and model refresh.
Read this first, then `MAP.md` for the full picture.

## Done in this session (2026-12-16)

- **Mac up to date:** thesis repo synced; Obsidian vault + settings; Zotero
  collection `1_Tesis` auto-exports `Bibliografia/tesis.bib`.
- **Local models:** context 65,536 with compact (q8) context memory; 7 of 8
  models load (table in MAP). DeepSeek R1 32B does not fit.
- **`research-agent`:** limited user with its own thesis clone and read-only
  GitHub key.
- **OpenCode** (the only local program): local models only, no internet, no
  push, nothing outside the project (fence tested), 7 models selectable.
- **Thesis repo (B4):** `AGENTS.md` (agent rules, incl. "talk to Chris in
  English, thesis content in Spanish"), `opencode.json` (thesis folder rules),
  `Tareas/`, `Plantillas/tarea.md`. OpenCode follows them (tested: answers in
  English, refuses to touch `Manuscrito/` even when "authorized").
- **B5:** Mac remote `agent` → research-agent's clone; `git fetch agent` works.
- **B6:** OpenCode in the browser, as a service (`opencode-web`, starts at
  boot, password, user `opencode`). From the Mac: one tunnel line + bookmark
  `http://localhost:4096` (CHEAT-SHEET §5). Token meter: right-hand **Context** panel.
- **Mac SSH keep-alive** added (`Host *` block in `~/.ssh/config`).
- **Server froze** ~00:48 UTC 2026-12-17 (no errors logged; likely power or
  hardware); hard restart ~02:10 UTC. Watch for a repeat.
- **New models added and tested:** Gemma 4 26B-A4B (141 t/s, 18.1 GB) and
  Devstral Small 2 24B (46 t/s, 19.7 GB).
- **Model refresh (2026-12-17 night):** new llama.cpp (commit 26c4f74) built
  in a separate folder `/opt/local-llm-runtime/llama.cpp-2026-12`; the old one
  stays for rollback (MAP §4). Added **Qwen4-35B-A3B** (148 t/s, 20.5 GB) and
  **DeepSeek R1 Distill 14B** (90 t/s, 15.5 GB). OpenCode lists **11** local
  models; default still Qwen 3.8 27B. Kimi: all models far too big (only
  Kimi Linear 48B-A3B maybe, untested).
- `docs/README.md` points to `research-system/`; MAP lists the existing Zotero
  reference service.
- **Docs moved** to this repo (`docs/research-system/`) — no dependence on one
  AI account.

## Server state to know right now

- If not switched back yet: server is in **research mode** and would boot in
  research mode. To go back to filmmaking: `sudo comfy-switch official`.

## Next session, in order

**Direction changed 2026-12-17:** see `REBUILD-2026-12.md` (goal, decisions,
new order) and `USER-GUIDE.md` (the target system from Chris's side). The old
list below that line is replaced; T-0001 is dropped.

1. **Step 1 — inventory** of the three repos, the server and claude.ai memory
   (layer + keep / move / archive). Chris reviews.
2. **Step 2 — test:** Zotero highlight with comment → Obsidian source card
   (correct page and link).
3. **Step 3 — rebuild** in Claude Code (VS Code, Mac): new repo
   `AI-Research-System`, server repo, PhD trimmed.
4. Small items still open: Windows `agent` remote; Windows Obsidian
   Excluded files → `Historial`; renew GitHub keys before 2027-02-06.

## Learned about the local agent

- Speed: ~19–55 s per `opencode run` (fresh start each time); in a browser
  session only the first answer pays the start-up cost. Best for jobs you
  start and leave, not quick chat.
- OpenCode's own instructions take ~8,100 tokens of every conversation;
  ~50,000 remain for work. Each session starts empty; local cost is $0.
- Models copy the language they're spoken to in; `AGENTS.md` now fixes English.

## Dates

- 2027-02-06 / 2027-02-08: GitHub keys of the Film Studio and the
  orchestrator expire. Renew before.
- 2027-12-15: renew the server's Claude token. 2027-12-16: `research-agent
  (server)` GitHub key expires.

## How Chris wants to work

- Less system engineering, more research and filmmaking. Keep the big picture
  (MAP) in view, not only the next step.
- He does not keep system docs himself; the AI working on the system updates
  this file at the end of each session (he commits it).
- Plan first, then one step per message, waiting for "done".
- Terminal only when unavoidable: one command per box, real values, say what
  he should see. VS Code buttons where possible.
- Each reply starts with the date and time (UTC and Mexico City).
- Commit messages in English. New conversation per piece of work.
