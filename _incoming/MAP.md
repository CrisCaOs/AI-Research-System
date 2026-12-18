# Research system — the map

The whole system on one page. Last update: 2026-12-17 (late).
Legend: ✅ working · 🟡 partly / out of date · ❌ not done · ❓ unknown

---

## 1. What it is for

Chris decides and writes. AI helps with the work, each kind of AI with the
work it is good at (`PLAN.md` §7a). All memory lives in repos, so any AI can
pick up the work and nothing depends on one AI account.

**Many projects:** the research system serves many academic projects; the
PhD (`cine-ia-doctorado`) is the current big one. Each project = its own repo
(same folder pattern) + its own Zotero collection exporting its own `.bib`.

The research cycle (thesis):
1. Claims from the manuscript → argument cards (`Argumentos/`). ✅ 419 cards, `propuesto`
2. Sources → Zotero `1_Tesis` → `Bibliografia/tesis.bib`. 🟡 20 books, auto-export working, collection to review
3. Passages with pages → source cards (`Fichas/`), checked by Chris in the PDF. ❌
4. Cards linked, gaps visible in Obsidian → rewriting. ❌

---

## 2. Target architecture (Chris's diagram, 2026-12-16)

- **Chris** — objectives, decisions, approval.
- **Research System** (many academic projects):
  - **One front-door chat**, reachable from **Telegram** on his phone. ❌ later
  - **Agent pool** — each program only with its own company's models:
    - Claude (Anthropic) → Claude Code, in the orchestrator ✅
    - OpenAI → Codex, in the orchestrator ✅
    - Local models → OpenCode, as user `research-agent` ✅ (rules pending)
    - Gemini → deferred
  - **GitHub: shared memory, one repository per project.**
  - **Software Chris works in:** Obsidian · Zotero · VS Code. NotebookLM is
    a tool here too (finding passages), not an agent.
- **Film Studio** (Claude Code, MCP) → ComfyUI · Light Tables. Parallel, separate.

One system, merged by adding: this repo (`caos-ai-orchestrator`) holds the
system's documents and, later, the steward's rule book and inspection tools.
Server users stay separate (one limited user per worker) — that is the
safety boundary.

---

## 3. The parts

| Part | What it does | Where | State |
|---|---|---|---|
| Thesis repo `cine-ia-doctorado` | Thesis + its memory (CONTEXT.md, cards, tasks) | GitHub; clones on Mac, Windows, server | ✅ (CONTEXT.md out of date) |
| Orchestrator `caos-ai-orchestrator` | Paid jobs: GitHub issue → Claude Code / Codex → branch. Also holds these docs. | Server | ✅ |
| Local models (`caos-models`) | llama.cpp router, 12 models, one loaded at a time | Server, port 8081 | ✅ 65,536 context, 11 of 12 load |
| OpenCode | Local agent, works in its own copy of each project; browser version as a service | Server, user `research-agent` | ✅ rules, service, password |
| `research-agent` user | Limited user for the local agent | Server | ✅ |
| Obsidian | Repo as vault: links, backlinks, canvas | Mac, Windows | ✅ |
| Zotero + Better BibTeX | Only identity of a source; exports `.bib` | Mac | ✅ (collection to review) |
| PDF library | Dropbox `Library Books/` | Dropbox | ✅ |
| Zotero reference service | Read-only Zotero Web API + verified local PDFs on the server (`/srv/research-library`), for later source-card stages. See `docs/REFERENCE_SERVICE.md` | Server (orchestrator) | 🟡 V1 foundation; extraction not built |
| Task files `Tareas/` | One file per job | Thesis repo | ✅ folder + template (no task yet) |
| Agent instructions `AGENTS.md` + `opencode.json` | Rules every agent reads first; thesis folder rules | Thesis repo | ✅ |
| Steward parts (rule book, inspection tools, routing tests) | Permission guard + safe system checks | archived `caos-ai-workstation` → to move here | ❌ later |

---

## 4. Each machine

### Mac (MacBook Pro M1) — where Chris writes
- Thesis clone `~/Documents/GitHub/cine-ia-doctorado` ✅ (VS Code fetches by itself).
- Remote `server` = `ssh://caos@100.69.235.22/srv/projects/cine-ia-doctorado`
  (orchestrator's clone, via Tailscale) ✅. Remote `agent` =
  `ssh://caos@100.69.235.22/home/research-agent/cine-ia-doctorado` ✅ (2026-12-16).
- Obsidian: thesis vault ✅; settings: auto-update links, Excluded files =
  `Historial`, Templates = `Plantillas`. `.obsidian/` ignored by Git.
- Zotero ✅: base directory Dropbox `Library Books/`; Better BibTeX keys
  `auth.lower + year`; collection `1_Tesis` (renamed from `Tesis`, 20 books)
  auto-exports (Better BibTeX, Keep updated, on change) to
  `Bibliografia/tesis.bib`. Mac only. Each Zotero change shows in Source
  Control: commit it. TO DO: review the collection; fill missing author/year
  before source cards exist (fixing them changes the key).

### Windows desktop (RTX 3080)
- Thesis clone `~\Documents\GitHub\cine-ia-doctorado` ✅, remote `server` ✅,
  `.gitattributes` line-endings fix ✅.
- Obsidian vault ✅. 🟡 Excluded files still `Archivo`, `Revisiones`,
  `Materiales` → change to `Historial`.
- No Zotero (not needed). Server via home network `ssh caos@192.168.0.161`.
- ❌ Remote `agent` still to add:
  `ssh://caos@192.168.0.161/home/research-agent/cine-ia-doctorado`.

### Ubuntu server (RTX 4090)
- Mode switch: `comfy-switch` (`official`, `tavris`, `ltx`, `scail`, `models`,
  `stop`, `status`). The chosen mode also becomes the boot mode.
- Orchestrator + `research-run` ✅; one-year Claude token (renew before 2027-12-15).
- NVIDIA driver 595.112.07 (CUDA 13.2), from Ubuntu packages, not held,
  automatic security updates on (accepted; if "version mismatch" → reboot).
- **Local models** `caos-models.service`:
  - `/etc/systemd/system/caos-models.service`, start command ends (line 20):
    `-c 65536 --cache-type-k q8_0 --cache-type-v q8_0`. Backup of the
    original: `caos-models.service.bak-2026-12-16`.
  - llama.cpp: since 2026-12-17 the service runs the new build
    `/opt/local-llm-runtime/llama.cpp-2026-12` (commit 26c4f74, CUDA 13.3,
    arch 89; lines 11 and 13 of the unit). The old build stays in
    `/opt/local-llm-runtime/llama.cpp`. **Rollback:** copy
    `caos-models.service.bak-2026-12-17` back over the unit, then
    `sudo systemctl daemon-reload` and `sudo systemctl restart caos-models`.
  - Listens on `127.0.0.1:8081`; needs a key, read from
    `/etc/caos-models/api-key` (drop-in `auth.conf`).
  - Models (in `/mnt/2TB_Work/AI-Models`), tests of 2026-12-16/17 at 65,536:

    | Model name (exact) | Memory of 24,564 MiB | Tokens/s | Note |
    |---|---|---|---|
    | `gpt-oss-20b-MXFP4` | 13,124 | 237 | |
    | `Qwen3.5-35B-A3B-Q4_K_M` | 22,128 | 199 | (175 on old llama.cpp) |
    | `GLM-4.7-Flash-Q4_K_M` | 21,272 | 170 | |
    | `Qwen_Qwen3.5-9B-Q4_K_M` | 7,936 | 133 | |
    | `Ministral-3-14B-Instruct-2512-Q8_0` | 23,902 | 58 | before q8 cache |
    | `Qwen3.8-27B-Q4_K_M` | 21,050 | 45 | default; (22,756 before q8 cache) |
    | `gemma-4-31B-it-Q4_0` | 22,908 | 43 | loads only with q8 cache |
    | `gemma-4-26B-A4B-it-UD-Q4_K_M` | 18,144 | 141 | added 2026-12-17; replaces 31B? |
    | `Devstral-Small-2-24B-Instruct-2512-UD-Q4_K_XL` | 19,744 | 46 | added 2026-12-17 (agent work) |
    | `Qwen4-35B-A3B-UD-IQ4_XS` | 20,544 | 148 | added 2026-12-17; two-part folder; needs new llama.cpp |
    | `DeepSeek-R1-Distill-Qwen-14B-Q4_K_M` | 15,510 | 90 | added 2026-12-17 (reasoning) |
    | `DeepSeek-R1-Distill-Qwen-32B-Q4_K_M` | — | — | does not fit; left out; removal candidate |

- **`research-agent`** (uid 1005, own group only, no password, no sudo):
  - Reach it: `sudo -iu research-agent`.
  - Clone `/home/research-agent/cine-ia-doctorado` (HTTPS, read-only key
    stored by Git's credential store). Git author `research-agent (local AI)`
    <research-agent@caos-ubuntu.local>. Cannot push.
  - Private copy of the models' key: `~/.caos-models-key` (600). Refresh if
    the key changes.
  - OpenCode 1.19.6. Shared settings `~/.config/opencode/opencode.json`:
    only local provider `caos`, autoupdate off, 11 models at 65,536, edits ask,
    `git status/diff/log` allowed, `git push` and `rm` denied, other commands
    ask, no webfetch/websearch, nothing outside the project (tested). Each
    project adds its own `opencode.json` in its repo. Claude Code and Qwen
    Code were installed and removed (2026-12-16).
  - User `caos` is in group `research-agent` (read access to its home, for
    `git fetch agent`). Its key files stay owner-only.
  - Browser version runs as service `opencode-web` (`/etc/systemd/system/opencode-web.service`,
    user research-agent, `opencode web --hostname 127.0.0.1 --port 4096`,
    enabled at boot, restarts on failure). Password in
    `/etc/opencode-web/env` (root only, 600); login user `opencode`. Restart it
    after changing OpenCode settings: `sudo systemctl restart opencode-web`.
- Disk `/mnt/2TB_Work`: 1.9 TB, ~1.7 TB free. `model-downloads/` = waiting
  folder for downloads (move complete files into `AI-Models/`).
- **Freeze 2026-12-17 ~00:48 UTC:** server stopped answering (no log lines
  after 00:48:20, no errors), hard restart ~02:10 UTC. Likely power dip or
  hardware hang; watch for a repeat (then: UPS, crash capture).

### GitHub keys (fine-grained)
- `caos-server` — orchestrator, read (thesis + orchestrator). Expires **2027-02-08**.
- `comfy-agent film skills` — Film Studio, push to Studio repo. Expires **2027-02-06**.
- `research-agent (server)` — thesis only, Contents + Metadata read-only. Expires **2027-12-16**.

---

## 5. Order to finish

A. Mac up to date — ✅ done 2026-12-16.
B. Local-agent side — ✅ done 2026-12-16/17 (B1 context, B2 user, B3 OpenCode +
   rules, B4 thesis repo files, B5 Mac remote, B6 browser as a service with
   password; Mac SSH keep-alive). Open: Windows `agent` remote.
C. First real use: T-0001 (update thesis CONTEXT.md) with OpenCode in the browser.
M. Model refresh — ✅ done 2026-12-17 (new llama.cpp, Qwen4, DeepSeek 14B, Gemma
   26B-A4B, Devstral). Open: remove DeepSeek 32B and maybe Gemma 31B.
D. Research: review `1_Tesis`, rank sources, source cards, Obsidian.
E. Later: steward parts into this repo; front-door chat + Telegram; template
   repo for new research projects.
