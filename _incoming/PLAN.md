# Research system plan (local-first agents)

Version 0.7 · 2026-12-16 · status: BUILDING (set-up part B in progress)
Owner: Chris. Current state: `HANDOFF.md`. Whole system: `MAP.md`.

Change from v0.6 (2026-12-16): moved from the claude.ai Project into this repo
(source of truth now here). One program per AI company (OpenCode = local,
Claude Code = Anthropic, Codex = OpenAI). One system: steward + orchestrator +
research user, merged by adding. Many academic projects, not only the PhD.
Work assigned by kind of model (§7a). Local models at 65,536 context.
Earlier: v0.6 ARTEX memory structure, task layer `Tareas/`, Zotero as only
source identity, roles; v0.5 SYSTEM/CONTEXT.md as memory; v0.4 memory in the
repo; v0.3 Hermes set aside, Film Studio pattern.

---

## 1. Goal

Do more academic-research work with local AI models, so paid tokens (Claude,
ChatGPT) are kept for the hard, important tasks. Agents do the work; Chris
gives instructions, answers questions, approves what needs approval, and
reviews results. Not the goal: a router that only decides which model gets a
task.

Second goal (2026-12-16): the system must not depend on one AI account. Its
knowledge lives in repos; eventually a local model maintains the routine
parts of the system itself (see §7a).

---

## 2. Models to copy

### Film Studio (how the agent runs)

| Film Studio | Research system |
|---|---|
| Limited user (`comfy-agent`) running Claude Code | Limited user (`research-agent`) running OpenCode on local models |
| ComfyUI, Blender (work by hand too) | Obsidian, Zotero, VS Code (work by hand too) |
| Light tables (combine outputs) | The project repo (also the Obsidian vault) |
| Claude (paid) | Local models by default; paid AIs for hard work (§7a) |

### ARTEX (how memory and roles are structured)

ARTEX is an offensive-security agent framework (July 2026; abused by threat
actors per Microsoft, Nov 2026). **Nothing of its software is installed or
copied.** Only its structure is taken:
- Two kinds of memory: shared, stable knowledge, and a separate per-task
  exploration record (goals, findings, hints).
- Links and de-duplication kept by a program, not by the model.
- Agents remember nothing; all state is in the shared memory, so any model can
  continue the work.
- Planner hands out work, workers do it and write back, a human steers.
Not taken: autonomous re-planning, its tools, its software stack. Here: bounded
rounds, human approval, plain Markdown in the repo.

---

## 3. What the repos already give us

- **Shared knowledge** in `cine-ia-doctorado`:
  - `Manuscrito/`: 37 section files, 381 paragraph markers, `ORDEN.md`.
  - `Argumentos/`: 419 argument cards, all `propuesto`. Statuses:
    `propuesto · sostenido · parcial · sin-fuente · contradicho · descartado`
    (only Chris changes them).
  - `Fichas/`: source cards (textual · resumen · paráfrasis), `citekey`,
    `pagina`, `pagina_pdf`, `por-verificar → verificado` (only Chris).
    Designed; folder still empty.
  - Links: source cards point to argument cards (`apoya · apoya en parte ·
    matiza · contradice · sugiere`); Obsidian shows them as backlinks.
  - Rules: `SYSTEM/FICHAS.md`. Day-to-day: `SYSTEM/WORKFLOW.md` Part 6.
- **Program-kept links:** `SYSTEM/tools/verificar_manuscrito.py` (built).
  Card check script (no AI) designed in this repo's `docs/CARDS_PIPELINE.md`,
  not built.
- **Bibliography:** `Bibliografia/tesis.bib` exists since 2026-12-16
  (Better BibTeX auto-export of Zotero collection `1_Tesis`, 20 books).
- **Working memory:** `SYSTEM/CONTEXT.md` (long; out of date, see §10).
- **Local model service:** see `MAP.md` §4 (llama.cpp router, port 8081, key
  file, 65,536 context with q8 cache, model table).
- **Orchestrator:** server cannot push; proposals arrive as server branches;
  `research-run` stays manual. Modes map onto roles: `mode:review` = critic,
  `mode:proposal` = worker.
- **Steward lesson** (archived `caos-ai-workstation`, routing test v0.2): Qwen
  9B/27B chose the right worker 94–100% but sometimes downgraded "needs
  approval" to "read-only". → A local model may suggest; **permissions come
  from fixed rules, never from the model.**

---

## 4. Memory design

### 4.1 Knowledge (stable, shared)
As in §3. Changes only through proposals Chris merges; statuses only by Chris.

### 4.2 Sources: Zotero is the only identity
1. Ranking: the "Fuentes propuestas" lines of the argument cards (205 cards
   name ~130 sources as free text; 214 name none) are used **only** to decide
   which sources to add first. Rough count: Flusser 2000 (12 cards), Pickering
   1995 (9), Gunning 2004 (8), Halperin 2025, Livingston 2005, Manovich 2001 (7 each).
2. Chris adds them to the Zotero collection (thesis: `1_Tesis`, Mac);
   Better BibTeX key `auth.lower + year`.
3. The collection exports itself, kept updated, to `Bibliografia/tesis.bib`
   (Mac only; other machines get it through Git).
4. A source card is made only for a key that exists in the `.bib`. The
   passage is found by NotebookLM or another AI; the card arrives
   `por-verificar`; Chris checks the page in the PDF and sets `verificado`.
   Page numbers never come from a model's memory.
5. Argument cards get support only through source cards.
No `Fuentes/` folder.

### 4.3 Task layer: `Tareas/`
One file per piece of work. Replaces GitHub issues as the task record.
- Name: `T-<nnnn> <short subject>`; number never changes, never reused.
- Template `Plantillas/tarea.md`. Properties: `tipo: tarea`, `estado`
  (`abierta · en-curso · en-revision · cerrada · abandonada`), `abierta_por`,
  `inicio`, `cierre`, `issues`, `ramas`, `uso_pago`.
- Sections: **Objetivo** (Chris) · **Plan** (signed proposals + **Decisión**
  by Chris) · **Pasos** (each names role and model) · **Hallazgos** (dated,
  signed, append-only) · **Descartado** · **Pendiente** · **Toca** (links).
- Only Chris writes Objetivo and Decisión; nobody edits another AI's lines; a
  closed task is not edited again.
- GitHub issues become only the trigger for the orchestrator.

### 4.4 CONTEXT.md
Becomes one screen: where things stand, open tasks (links), pointers to rules.

### 4.5 Check script (no AI)
Paragraph markers exist; citekeys exist in the `.bib`; no duplicate cards; no
`verificado` without Chris; task files valid.

### 4.6 What an agent reads
Short CONTEXT.md → its task file → only what "Toca" links to. A few thousand
words, which fits the local models' 65,536-token context.

---

## 5. A research day

1. Server on; `sudo comfy-switch models`.
2. Anything edited on Windows/Mac is committed and synced first.
3. `sudo -iu research-agent`; go into the project's clone; pull.
4. Start OpenCode; it reads the instruction file, CONTEXT.md, open tasks.
5. Chris picks or opens a task (Objetivo). Plan round (§7). Chris writes Decisión.
6. Local model does the approved steps; hard steps go to a paid model through
   the orchestrator.
7. Wrap-up: Hallazgos / Pendiente in the task file, one line in CONTEXT.md,
   checks, commit on `local/<date>-<task>`.
8. On Mac/Windows: fetch the research user's branch, review, merge, sync.
9. `sudo comfy-switch official` when done.

---

## 6. The local agent: OpenCode

Decided 2026-12-16: OpenCode is the only local program, used only with local
models (it is model-neutral; not OpenAI's). Claude Code = Anthropic and
Codex = OpenAI, both in the orchestrator. Qwen Code and Claude-Code-on-Qwen
were tried and dropped (the latter failed on the 27B chat template:
"System message must be at the beginning").

### Settings (two layers, for many projects)
- **Shared** (`~research-agent/.config/opencode/opencode.json`): provider
  `caos` (127.0.0.1:8081/v1, key from `{file:~/.caos-models-key}`),
  `enabled_providers: ["caos"]` (no online models), `autoupdate: false`, the
  working local models with 65,536 context, no internet (`webfetch`,
  `websearch` deny), nothing outside the project (`external_directory` deny),
  `git push` and `rm` denied, other commands ask.
- **Per project** (`opencode.json` in the project repo): that project's
  folder rules. Thesis: `Argumentos/`, `Fichas/`, `Tareas/` allow; `Canonicos/`,
  `Bibliografia/`, `Manuscrito/` deny; other edits ask.
- OpenCode permissions: allow / ask / deny per tool, with path or command
  patterns.

### Memory inside OpenCode
Sessions saved per folder, not read across sessions. Long-term memory =
instruction file + repo.

### Instruction file
Short `AGENTS.md` in each project repo: read CONTEXT.md first, then the task
file; follow the project's rules; sign lines with the model name; never edit
protected folders; run the checks before committing. Points to existing files.

### Open: paid models inside OpenCode
Decided against for now (no mixing). Paid models only through the orchestrator.

---

## 7a. Work by kind of model (Chris, 2026-12-16)

| Kind of work | Who |
|---|---|
| Shaping the argument, deep critique, writing/rewriting prose, whole manuscript at once, anything hard | Paid: Claude (Claude Code) / OpenAI (Codex), via the orchestrator |
| Finding passages in sources for a claim | NotebookLM — a tool Chris uses, not an agent (no API for questions). Chris checks the page in the PDF. |
| Managing files, cards, docs housekeeping, simple repetitive work, anything touching private drives | Local models (OpenCode) |
| Counting, checking formats/links | Scripts (no AI) |

- Gemini (general model) ≠ NotebookLM (product for answering from your own
  sources). Gemini in the agent pool stays deferred.
- Router: an AI that suggests where a task goes is possible later (front-door
  chat), using this table; it only suggests, Chris approves, permissions stay
  fixed rules.
- Local model maintaining the system (goal): realistic for documented,
  routine work (answering where/how from these docs, keeping MAP / HANDOFF /
  CHEAT-SHEET / CONTEXT current, read-only checks, guiding documented
  procedures). New problems, design decisions and risky changes (installs,
  services, sudo) stay with a paid model. Learn by real everyday use.
- Future local-AI projects (not priorities): music .mp3 library (duplicates,
  metadata, folders — mostly existing tools like MusicBrainz Picard); DAZ
  library scripts (review/fix); academic papers library (sort by subject, own
  Zotero/Obsidian). All need read access to drives → own permission design.

## 7b. One system

Steward (`caos-ai-workstation`, archived), orchestrator and research user are
ONE system, merged by adding, not rewriting:
1. System docs live in this repo (`docs/research-system/`). No code touched.
2. Later, the steward's parts move in as their own folders: rule book
   `policy/capabilities.json` (READ_ONLY / HUMAN_APPROVAL / FORBIDDEN = the
   permission guard), read-only inspection tools (`caos-health`,
   `caos-state`), routing test set + results.
3. Orchestrator code changes only on a branch with its tests passing.
4. Server users stay separate: one limited user per worker (Claude's,
   Codex's, `research-agent`). Separate users and keys are the safety boundary.

Why the steward drifted: built top-down (coordinator first). Now bottom-up:
agent pool → guard → front door.

## 7. Roles (draft)

Principles: roles are separate from models; no model verifies its own work;
permissions are fixed rules; bounded rounds (plan → Chris decides → workers run).

| Role | Does | Who (default) | May write |
|---|---|---|---|
| Director | Objetivo, Decisión, `verificado`, card `estado`, merges, canon | Chris only | everything |
| Planner | Proposes a plan | Local AI first draft | Plan section |
| Critic | Challenges the plan or a result | Local checklist first; paid final review | Plan / comment |
| Worker | Does one approved step | Local AI; paid for hard steps | Own branch |
| Finder | Passage and page for a claim | NotebookLM (manual) or another AI | fichas `por-verificar` |
| Checker | Mechanical checks | Script | nothing |
| Reporter | Hallazgos, Pendiente, CONTEXT line | Local AI | task file, CONTEXT.md |

Decided 2026-12-15: local AI drafts plans, paid AI critiques; three-way
planning only for bigger tasks or ones touching the argument; two layers of
critique (local checklist, then paid final review once per task, mandatory
when the argument is touched); night runs only for approved, bounded steps.

---

## 8. Permissions

- `research-agent`: limited user, no sudo, no password; one clone per project
  in its home; branches `local/<date>-T-<nnnn>`; cannot push (read-only key;
  add each new project repo to the same key).
- Dropbox `Library Books/`: read-only when needed.
- Never edits (thesis): `Canonicos/`, `Bibliografia/tesis.bib`, the wording of
  `Manuscrito/`.

---

## 9. Risks

Academic integrity: invented quotes/pages (cards stay `por-verificar`, pages
from the PDF, Chris verifies); silent manuscript changes (`verificar_manuscrito.py`
on every branch); authorship blurred (every line and commit names the model);
model versions change (record them); interpretations looking settled
(statuses, Chris-only `verificado`).
Things that break: stale copies (pull first); merge conflicts (one task area
at a time); GPU switch mid-session; context size; expiring keys (see MAP);
tool updates (update on purpose).
Weaknesses: "doing more locally" not measured (`uso_pago` tally); more pieces
to maintain; terminal-based tools; orchestrator's Claude shares Chris's
subscription limit.

---

## 10. Out-of-date docs — first work for the local agent

cine-ia-doctorado:
1. CONTEXT.md "Next:" still says B2–B13 (cards done).
2. CONTEXT.md "Current state" far over one screen.
3. Docs call the Zotero collection `Tesis`; it is `1_Tesis`. Docs that said
   `tesis.bib` exists are now right.
4. CONTEXT Pending lists done items (§2.6 pilot; Obsidian on Windows and Mac;
   `.bib` export).
5. WORKFLOW Part 5 Obsidian: excluded files should be `Historial`.
6. WORKFLOW still to gain: line-endings fix, commit-message tip, stray
   Obsidian files check, staging with +.

caos-ai-orchestrator:
7. "Current state" dated 2026-11-10.
8. "Steward plan" section older than this plan.
9. Says `phd-ai-cinema-system` is unarchived; it and `dream-hotel` are archived.
10. Disk table: `/mnt/2TB_Comfy` is now a 4 TB SSD; 81% figure stale.
11. `DEFAULT_PROJECT` still the retired repo.

---

## 11. Build order

0. ✅ 2026-12-15: checks.
1. Set-up: see `MAP.md` §5 (A and B done 2026-12-16/17).
2. First use: Task 1 with OpenCode — proves the system end to end.
3. Two weeks of real use with the `uso_pago` tally; then decide the front
   door, steward parts, extras.

---

## 12. Open questions

- One front door: an `ai:local` label so the orchestrator also starts
  OpenCode, or a chat (with Telegram) that suggests routes. Decide after real use.
- Anthropic usage on an API key? Monthly limit?
- Can a local model plan and critique usefully? (planted-error test)
- DeepSeek 32B: per-model context size possible on the new llama.cpp? Or just
  remove it (14B works).
- Kimi Linear 48B-A3B: worth trying? (all other Kimi models far too big)
- Gemini: when, and as what?

---

## 13. Decision log

- 2026-12-08: Not going back to Omarchy.
- 2026-12-08: Goal is local models doing real work, not only routing.
- 2026-12-08: Hermes set aside; Film Studio pattern with a local agent.
- 2026-12-08: Persistent memory lives in the repo, not in any AI's own memory.
- 2026-12-08: No building until the plan is clear and understood.
- 2026-12-15: ARTEX as reference for structure and memory only.
- 2026-12-15: Task layer `Tareas/`; GitHub issues only trigger orchestrator runs.
- 2026-12-15: Zotero is the only identity of a source; no `Fuentes/` folder.
- 2026-12-15: Folder and file names stay in Spanish (in the thesis repo).
- 2026-12-15: Local AI drafts plans, paid AI critiques; two layers of
  critique; no model checks its own work; night runs only for approved steps.
- 2026-12-16: NVIDIA driver left unheld (accepted risk; fix = reboot).
- 2026-12-16: Zotero collection `Tesis` renamed `1_Tesis`; auto-export to
  `Bibliografia/tesis.bib` from the Mac.
- 2026-12-16: Set up first, then the test as first real use.
- 2026-12-16: One program per AI company, never mixed: OpenCode = local
  models; Claude Code = Anthropic; Codex = OpenAI (orchestrator). Qwen Code
  and Claude Code removed from `research-agent`.
- 2026-12-16: Local models' context 65,536 with q8 KV cache; 7 of 8 models
  load; DeepSeek R1 32B left out.
- 2026-12-16: Many academic projects, not only the PhD: one repo + one Zotero
  collection/.bib per project; OpenCode settings shared + per project.
- 2026-12-16: Target architecture = Chris's diagram (MAP §2).
- 2026-12-16: Work assigned by kind of model (§7a).
- 2026-12-16: One system — steward + orchestrator + research user merged by
  adding, in this repo; server users stay separate.
- 2026-12-16: System documents move into this repo (`docs/research-system/`),
  so the system does not depend on one AI account.
- 2026-12-16: OpenCode settings in two layers (shared + per project);
  thesis `AGENTS.md` + `opencode.json` in the repo; agents talk to Chris in
  English, thesis content stays Spanish.
- 2026-12-16: Chris works with OpenCode in the browser (`opencode web` via SSH
  tunnel), not the terminal chat. To harden: keep-alive, service, password.
- 2026-12-16: `caos` added to group `research-agent` so the Mac can fetch the
  agent's branches (remote `agent`).
- 2026-12-16: Model refresh evening planned: llama.cpp update, Qwen4-35B-A3B;
  remove DeepSeek R1 Distill.
- 2026-12-17: Gemma 4 26B-A4B and Devstral Small 2 24B added (9 models in
  OpenCode). OpenCode web runs as a service with a password. Mac SSH
  keep-alive. Server freeze noted (one-off unless it repeats).
- 2026-12-17: Model refresh: new llama.cpp (26c4f74) in its own folder, old
  kept for rollback; Qwen4-35B-A3B and DeepSeek R1 Distill 14B added (11
  models in OpenCode). Default stays Qwen 3.8 27B until compared on real work.
