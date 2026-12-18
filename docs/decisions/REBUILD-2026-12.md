# Rebuild — goal, decisions and order (2026-12-17)

Agreed between Chris and Claude (claude.ai) on 2026-12-17. Step 0 of the
rebuild. Supersedes the "Next session" list in `HANDOFF.md` and the build
order in `PLAN.md` §11. `PLAN.md` stays as the record of earlier decisions.
The user's view of the target system: `USER-GUIDE.md` (first file of the new
repo).

## 1. Why

Stepping back from the to-do list showed:
- The system was built around **who runs** (users, models, OpenCode,
  permissions), not around **the path the main work follows**. The core of the
  research cycle — passages with pages backing the arguments — had no working
  path: 419 argument cards, 0 source cards.
- Three repos mix three layers: research system, server operations (shared
  with the Film Studio), and project content. Chris has lost track of what is
  where and why.
- Most knowledge of the system lives in claude.ai memory, not in the repos.

## 2. Goal (Chris's words, with agreed additions)

A research system designed for **writing based on arguments backed by sources
that a human (Chris) checks**. It works in both directions: Chris writes
arguments and the system helps find supporting passages in the PDFs
(verification mode); Chris finds arguments in the PDFs and the system helps
write them (reading mode). It works for long, big projects (a thesis) and
short, small ones (a talk, an article). It combines local and paid AI models.
Tools: Zotero, Obsidian, VS Code, NotebookLM, OpenCode. GitHub holds shared
memory, system rules, scripts and canon files.

Added:
- Every claim traceable: argument → source card → page → Zotero item. Only
  Chris verifies. Every AI line and commit names its model.
- Local by default, paid for hard work, usage recorded.
- No dependence on one AI account; the system can be run and maintained by a
  local AI from its repo.
- Project-agnostic: the system is designed apart from the projects it serves.

## 3. Decisions

1. **Repos:** build new, move in only what is chosen (not rebuild from
   scratch, not disentangle in place).
   - `AI-Research-System` (new): goal, rules, card format, workflows, project
     templates (big and small), tools and checks, `AGENTS.md` handbook for
     agents, inventory, status; later the orchestrator code.
   - A new **server repo** (name to choose): `comfy-switch`, firewall, SSH,
     model service, health tools (steward). The server also serves the Film
     Studio, so it is not part of the research system.
   - `cine-ia-doctorado`: thesis content only, following the template.
   - `caos-ai-orchestrator` and `caos-ai-workstation`: archived as they are.
     The orchestrator code moves last (the server runs it from `/opt/ai-orchestrator`).
2. **Rebuild tool:** Claude Code in VS Code on the Mac. Chris reviews the
   changes as diffs. Day-to-day running later: OpenCode with local models.
3. **Language:** system in English, research in the project's language
   (Spanish for the thesis). Card field names belong to the project; the
   system's scripts read them from project settings. The 419 cards are not
   renamed.
4. **Evidence path:** Chris reads and **highlights in Zotero**; highlights
   carry the page. NotebookLM is a manual tool for finding where a book
   discusses something. Highlights become source cards in Obsidian. No vector
   database, no PDF extraction or AI page-finding unless a need appears.
   Chris keeps the reading for himself on purpose: that is where he takes in
   the sources.
5. **PhD = verification mode:** sort the cards (what backs each: source /
   own position or experience / method / definition) → book lists → one
   reading session per book (comment in each highlight: card ID + `apoya` /
   `matiza` / `contradice`) → source cards → Chris sets argument status →
   manuscript revised chapter by chapter (citations added; weak paragraphs
   elaborated and sharpened; not a rewrite).
6. **Cards:** new property for what backs an argument (name and values to
   settle in the rebuild). Colours visible when a card is open, not only in
   the graph; a colour for own position/experience. Shared Obsidian settings
   (graph groups, style file) kept in the system repo and installed on each
   computer — `.obsidian/` is not in Git, which is why the Mac lacks the
   Windows colours.
7. **Handoff to a local AI:** the system repo is written for an agent to run
   it; everything that lives only in claude.ai memory moves into it.
8. **User guide first:** `USER-GUIDE.md` is the first file of the new repo and
   the test for every later decision.
9. **Two homes:** Obsidian for research, VS Code for the system. No terminal
   in daily work: server mode, paid runs, fetching AI branches become VS Code
   buttons.
10. T-0001 (update thesis CONTEXT.md) dropped; CONTEXT updates happen in step 3.
11. **Both computers do the full job** (Mac and Windows): read, highlight,
    import, write, review. Every tool and script must work on both. Only the
    `.bib` export stays on one machine (Mac). (added 2026-12-17)
12. **Highlights → source cards by our own script**, reading Zotero's built-in
    local connection (Zotero 7+, "Allow other applications on this computer to
    communicate with Zotero"), not by an Obsidian plugin. The archived Zotero
    Integration plugin and ZotLit (needs a newer Obsidian installer, Zotero 10
    only in beta) were considered. The script lives in `AI-Research-System`,
    runs from a VS Code button on either computer, writes cards in the
    project's own format. ZotLit may come back later as an optional comfort
    (side panel, citing while writing). (added 2026-12-17)

## 4. Order

| Step | What | Sessions (rough) |
|---|---|---|
| 0 | This file + `USER-GUIDE.md` draft | 1 ✅ 2026-12-17 |
| 1 | Inventory: every folder and doc in the three repos, the server, and claude.ai memory → layer (system / server / project / history) → keep, move or archive. Chris reviews. | 1–2 |
| 2 | Test: Zotero highlight (with comment) read through Zotero's local connection: text, comment, printed page, link | 1 ✅ 2026-12-17 (Mac; Windows checked in step 3) |
| 3 | Rebuild: `AI-Research-System` (written for agents), server repo, PhD trimmed, shared Obsidian settings, VS Code buttons; orchestrator code moved last; old repos archived. In parts that each work on their own. | 5–8 |
| 4 | Local-AI handoff test: OpenCode with local models runs and answers about the system from the new repo | 2–3, then ongoing |
| 5 | Bookkeeping tools: card sorting, book lists, highlights → cards, link suggestions, citations into the manuscript, checks | 2–4 |
| 6 | Small-project test: a talk or article from the light template | 1–2 |
| 7 | Later: front-door chat + Telegram, model clean-up, automation | — |

Alongside (Chris, not system work): sort and review argument cards; complete
`1_Tesis` entries (author/year) before source cards exist; reading sessions
once step 2 works.

## 4a. Step 2 result (2026-12-17, Mac, Zotero 10.0.11)

Three highlights in Chion, *Audio-Vision* (`chion1994`), read through
`http://localhost:23119/api/users/0/items?itemType=annotation`:
- **Text:** exact (`annotationText`). ✅
- **Comment:** exact (`annotationComment`, e.g. `A-0001 apoya`); case varies
  (`Matiza`) → the script ignores case. ✅
- **Printed page:** `annotationPageLabel`. Zotero found no printed numbers in
  this PDF (a scan with two book pages per PDF page), so it gave the PDF page
  (21, 19, 14 instead of 8, 5, XXV). After Chris edited each highlight's page
  number in the reader (double-click the number), the label read 8, 5, XXV. ✅
  Rule: when a highlight's label equals its PDF page (`pageIndex` + 1), the
  script marks the card "page to confirm". Zotero's "renumber all pages" does
  not work on two-page scans.
- **Link back:** `zotero://open-pdf/library/items/<PDF key>?page=<pageIndex+1>&annotation=<highlight key>`
  opens Zotero at the highlight (tested). ✅
- **Citekey:** not in the highlight; the script follows `parentItem` (the PDF)
  to its book and reads the citekey. To build in step 5.
- Browsers are blocked from Zotero's local connection on purpose; programs
  must send the header `Zotero-Allowed-Request: 1`. Reads need no key.

## 5. Found in the three repos (input for the inventory)

- **cine-ia-doctorado:** mostly thesis content (`Canonicos/`, `Manuscrito/`,
  `Argumentos/`, `Fichas/`, `Mapas/`, `Bibliografia/`, `Historial/`,
  `Tareas/`, `CONTEXT.md`, `DECISIONES-*`). System parts inside it: most of
  `SYSTEM/FICHAS.md` and `WORKFLOW.md`, `Plantillas/`, the `AGENTS.md`
  pattern, `SYSTEM/tools/verificar_manuscrito.py`. `VOZ.md` belongs to Chris
  as author (useful across projects).
- **caos-ai-orchestrator:** research-system code (orchestrator, adapters,
  reference service; 115 tests pass), server operations (`ops/`: comfy-switch,
  firewall, SSH, Tailscale, sudoers), and several generations of docs
  (`SYSTEM/CONTEXT.md` dated 2026-11-10, `CURRENT_ARCHITECTURE_OPERATIONS.md`
  with Qwen Manager and Dream Hotel, `docs/research-system/`). Registry still
  lists archived `phd-ai-cinema-system` as default.
- **caos-ai-workstation:** server inspection tools (`caos-health`,
  `caos-state`, `expected-state.json`), permission rule book
  (`policy/capabilities.json`), routing test (Qwen 9B/27B). Research-relevant:
  only the rule-book idea and the routing lesson (models may suggest;
  permissions come from fixed rules).

## 6. Open

- Name of the server repo.
- Card property for what backs an argument: name and values.
- Colour scheme: by what backs the argument, by status, or both.
- Windows Zotero: base directory set to Dropbox `Library Books/`? sync on?
  (checked in step 2)
- Dates: GitHub keys of Film Studio and orchestrator expire 2027-02-06 / 02-08.
