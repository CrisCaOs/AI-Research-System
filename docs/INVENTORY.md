# Inventory — what is where, and where it goes

Step 1 of the rebuild (`REBUILD-2026-12.md`). 2026-12-17 by Claude
(claude.ai), from the three repos as downloaded today; reviewed by Chris the
same day (answers in §6). Lines marked **check** are confirmed on the server
during step 3.

Where each thing goes:
- **SYS** — `AI-Research-System` (the research system, for any project)
- **SRV** — the server repo (the machine: modes, security, models, health; shared with the Film Studio)
- **PRJ** — stays in the project repo (`cine-ia-doctorado`)
- **HIST** — kept for the record (`history/` in SYS, or the archived repo); nobody reads it day to day
- **DROP** — not needed (nothing is deleted from GitHub: archived repos keep it)

"Moved" means copied into the new repo, tidied, and checked; the old repo is
archived untouched.

---

## 1. `caos-ai-orchestrator`

### Documents

| Path | What it is | Goes to | Note |
|---|---|---|---|
| `docs/research-system/USER-GUIDE.md` | How Chris uses the system | SYS (first file) | |
| `docs/research-system/REBUILD-2026-12.md` | Goal, decisions, order (2026-12-17) | SYS decision log | |
| `docs/research-system/HANDOFF.md` | Where things stand | SYS `STATUS.md` | rewritten short |
| `docs/research-system/MAP.md` | Whole system, every machine | split: system parts → SYS `MAP.md`; machines (§4) → SRV | |
| `docs/research-system/PLAN.md` | Design and decision log v0.7 | SYS decision log (decisions); rest HIST | superseded by REBUILD where they differ |
| `docs/research-system/CHEAT-SHEET.md` | Commands that work | split SYS / SRV | most become VS Code buttons |
| `docs/research-system/README.md` | Index of the above | DROP | replaced by SYS README |
| `SYSTEM/CONTEXT.md` | Orchestrator + server state, dated 2026-11-10 | server facts → SRV; known leftovers → SRV; log → HIST | out of date |
| `docs/README.md` | Index of old docs | DROP | |
| `docs/CURRENT_ARCHITECTURE_OPERATIONS.md` | V3 architecture, 1,032 lines (Qwen Manager, Dream Hotel) | HIST; current facts about how paid jobs run → SYS `docs/paid-jobs.md` (short) | |
| `docs/RESEARCH_SYSTEM_REBUILD.md` | V3 rebuild guide, 1,304 lines | HIST; a short new rebuild guide written in step 3 | |
| `docs/V1_ARCHITECTURE_SECURITY_OPERATIONS.md` | V1 design | HIST | |
| `docs/V2_MANAGER_CONTRACT.md` | Qwen Manager (abandoned) | HIST | |
| `docs/REVIEWER_RUNTIME_POLICY.md` | Safety rules for Claude/Codex workers | SYS (condensed into the rules) | |
| `docs/PHASE_D_REMOTE_ACCESS.md` | SSH/Tailscale/remote access | SRV | check still true |
| `ops/ufw-policy.md`, `ops/tailscale-access-policy.md` | Firewall and Tailscale rules | SRV | |
| `docs/CARDS_PIPELINE.md` | Plan: PDF extraction + AI-made source cards | SYS `docs/ai-reads-pdfs.md` (second evidence option, not built) | alongside the Zotero-highlight path |
| `docs/REFERENCE_SERVICE.md`, `REFERENCE_SERVICE_DEPLOYMENT.md` | Zotero Web API + PDF identity service (built, not deployed) | SYS | kept: second evidence option |

### Code and scripts

| Path | What it is | Goes to | Note |
|---|---|---|---|
| `src/poll_issues_once.py`, `process_tasks_once.py`, `task_state.py`, `claude_adapter.py`, `codex_adapter.py`, `project_registry.py`, `research_shortcuts.py`, `research_health.py`, `manager_cli.py` | The orchestrator: GitHub issue → Claude Code / Codex → branch | SYS `orchestrator/` (moved last) | registry: remove archived projects; projects come from settings |
| `tests/` (115 tests, all pass) | Tests | SYS with the code | |
| `requirements.txt` | Python packages | SYS | |
| `ops/research`, `research-run`, `research-proposals`, `research-reference` | Commands Chris types on the server | SYS `orchestrator/ops/` | to become VS Code buttons |
| `ops/caos-claude-stateless`, `caos-refresh-review-workspaces`, `ops/sudoers/*` (3) | How the orchestrator runs workers safely on the server | SYS `orchestrator/ops/` | installed on the server; belong with the code |
| `src/github_app_auth_test.py`, `github_bot_comment_test.py`, `github_installation_test.py` | One-off set-up checks for the GitHub App (not tests) | SYS `orchestrator/setup-checks/` | |
| `src/file_delivery.py`, `file_delivery_publisher.py`, `install_delivery_files.py` + tests | `delivery:files`: an AI writing files straight onto `main` on GitHub | HIST | never worked: needs GitHub write access, refused on purpose; replaced by proposal branches |
| `src/reference_service.py`, `reference_cli.py` + tests | Reference service code | SYS `orchestrator/` | kept |
| `ops/comfy-switch` | GPU mode switch (ComfyUI / models) | SRV | used by both systems |
| `ops/ssh/00-caos-hardening.conf` | SSH hardening | SRV | |
| `.vscode/tasks.json` | "Pull latest" button | SYS | start of the button set |
| `.gitignore` | | SYS (adapted) | |

**Two evidence options (Chris, 2026-12-17):** (A) Chris reads and
highlights in Zotero — built first; (B) AIs read the PDFs and find passages —
kept for later. The reference service (identifies a Zotero item's PDF on the
server and checks it is the right file) and the cards-pipeline plan are the
start of option B, so they stay in the system.

---

## 2. `caos-ai-workstation` (the steward)

| Path | What it is | Goes to | Note |
|---|---|---|---|
| `tools/caos-health/`, `tools/caos-state/` | Read-only server checks (GPU, services, repos) | SRV | useful for "is the server OK?" button |
| `config/expected-state.json` | What a healthy server looks like | SRV | out of date (Qwen Manager, Dream Hotel) |
| `policy/capabilities.json`, `tools/caos-policy/` | Rule book: READ_ONLY / HUMAN_APPROVAL / FORBIDDEN | SRV (server actions); the principle goes into SYS rules | |
| `tools/caos-run/` | Runs only the read-only checks above | SRV with them | |
| `tools/caos-decide/`, `tools/caos-query/`, `tools/caos-cli/` | Qwen router and summariser (the steward's coordinator) | HIST | the top-down part that drifted |
| `eval/` (routing tests v0.1, v0.2 + results) | Can Qwen route work and keep permissions? | HIST; the lesson → SYS decision log | "models may suggest; permissions come from fixed rules" |
| `README.md` | Steward goal | HIST | |

After the move, the repo is archived.

---

## 3. `cine-ia-doctorado` (the thesis)

| Path | What it is | Goes to | Note |
|---|---|---|---|
| `Canonicos/` (7) | Thesis canon | PRJ | |
| `Manuscrito/` (38) | The manuscript with paragraph markers | PRJ | |
| `Argumentos/` (419) | Argument cards | PRJ | gain a property for what backs them (step 3) |
| `Fichas/`, `Mapas/`, `Tareas/`, `Bibliografia/` | Source cards, maps, tasks, `.bib` | PRJ | READMEs point to SYS rules |
| `Historial/` (Archivo, Materiales, Revisiones) | Thesis history | PRJ | |
| `SYSTEM/CONTEXT.md` | Where the thesis stands | PRJ (rewritten short) | out of date |
| `SYSTEM/DECISIONES-v1.7.md`, `v1.8.md` | Thesis canon decisions | PRJ | |
| `SYSTEM/FICHAS.md` | The card system | split: general rules → SYS `rules/cards.md`; thesis choices (Spanish field names, colours, manuscript markers) → PRJ settings | |
| `SYSTEM/WORKFLOW.md` | How Chris and the AIs work | split: general loop → SYS (and USER-GUIDE); per-computer set-up → SYS; thesis bits → PRJ | |
| `SYSTEM/VOZ.md` | How Chris writes | SYS `author/VOZ.md` | used in every project |
| `SYSTEM/tools/verificar_manuscrito.py` | Checks the manuscript wording didn't change | SYS `tools/` | any project with a manuscript |
| `Plantillas/` (5) | Card and task templates | SYS project template; PRJ keeps its Spanish copies | |
| `AGENTS.md` | Rules for AI agents | split: general → SYS; thesis rules stay | |
| `opencode.json` | Thesis folder permissions for OpenCode | PRJ | |
| `.vscode/tasks.json`, `.gitattributes`, `.gitignore` | Buttons, line endings, ignore list | PRJ, from the SYS template | |
| `README.md` | Short Spanish description | PRJ | |

The thesis repo changes least: it mostly loses its system rules to SYS and
points to them.

---

## 4. The server (from MAP; to confirm on the server in step 3)

| What | Where | Goes to | Note |
|---|---|---|---|
| Orchestrator install | `/opt/ai-orchestrator`, `.venv`, `/var/lib/caos-ai-orchestrator/state.db`, backups in `/home/caos/caos-backups/` | SYS (documented) | path stays until the code moves |
| Trusted clones and worker copies | `/srv/projects/*`, `/srv/ai-workspaces/*` | SYS (documented) | **check**: clones of archived `phd-ai-cinema-system` and `dream-hotel` still there → remove |
| Worker users | `ai-runner` (Codex), `claude-runner` (Claude), `research-agent` (OpenCode) | SYS (documented) | separate users = safety boundary |
| Local models | `caos-models.service`, `/opt/local-llm-runtime/` (new + old llama.cpp), models in `/mnt/2TB_Work/AI-Models` | SRV | |
| Old Qwen Manager | llama-server on `127.0.0.1:8080`, `/srv/models/qwen3.5-9b/` | **check** | running? used by anything (e.g. the `research` console)? keep if useful, else switch off |
| OpenCode web | `opencode-web.service`, `/etc/opencode-web/env` | SYS (documented) | |
| GPU mode switch, ComfyUI, Film Studio user `comfy-agent` | `comfy-switch`, ComfyUI installs | SRV | Film Studio side |
| Security | SSH, UFW, Tailscale, sudoers | SRV | |
| Disks | `/mnt/2TB_Work`, `/mnt/2TB_Comfy` (now 4 TB), `/mnt/8TB`, 2 unmounted | SRV | table out of date |
| Keys and their expiry dates | GitHub App key, fine-grained tokens, Claude token | SRV (dates only, never the keys) | renew before 2027-02-06 |

---

## 5. Knowledge that lives only in claude.ai (to move into the repos)

| Topic | Goes to |
|---|---|
| History of the orchestrator: V1/V2/V3, why the GitHub App stays read-only, why proposals are local branches, bugs found and fixed | SYS decision log + HIST |
| Steward story: Omarchy dropped, Hermes set aside, ARTEX taken as structure only, why the steward drifted | SYS decision log |
| How Chris wants to work (one step per message, buttons not terminal, plain language, date stamp, English with agents) | SYS `USER-GUIDE.md` + `AGENTS.md` |
| Which AI does what (Claude/ChatGPT/NotebookLM/local; one program per company) | SYS rules |
| Zotero set-up (collection `1_Tesis`, Better BibTeX keys, Dropbox `Library Books/`, export to `tesis.bib`) | SYS (general) + PRJ (thesis collection) |
| Argument-card batch recipe (how the B-batches were run; e.g. B7–B13, issues #27–#33) | PRJ `Historial/` |
| Machines (Mac, Windows 3080 without Tailscale, server addresses, drives) | SRV |

---

## 6. Answers (Chris, 2026-12-17)

1. Reference service: **keep** — two evidence options, Chris highlighting (built
   first) and AIs reading PDFs (later).
2. `delivery:files`: **history** — it never worked and was replaced by proposal
   branches.
3. `VOZ.md`: **system**, as Chris's author profile for every project.
4. Old Qwen Manager on port 8080: **check on the server** in step 3; keep only
   if something uses it.
5. Server repo name: **`caos-server`**.

## 7. Repos after the rebuild

Active (Chris's account):
- `AI-Research-System` — the research system
- `caos-server` — the server
- `cine-ia-doctorado` — the thesis (one repo per research project; more later)
- `Claude-Film-Studio` — the filmmaking system (unchanged)

Archive organization: `phd-ai-cinema-system`, `dream-hotel`,
`caos-ai-workstation` (already there); `caos-ai-orchestrator` joins at the end
of step 3, once its code runs from the new repo.
