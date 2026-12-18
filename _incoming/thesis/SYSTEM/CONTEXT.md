# CONTEXT — cine-ia-doctorado

> Working state of this project. Written and updated by AI at the end of each
> session; reviewed and committed by Chris. NOT part of the canon.
> Any AI working here: read this file first, then `SYSTEM/WORKFLOW.md` and `Canonicos/`.
> Never put passwords, tokens or keys in this file.

## Rules for this file
- Any AI may update this file (Claude, ChatGPT, Codex, Gemini, DeepSeek, Qwen,
  a local AI coordinator/steward/harness, etc.).
  Always start from the latest version on GitHub, never from an older copy.
- "Current state" is rewritten each session and must fit on one screen.
- "Log" is append-only: one or two dated lines per session, newest at the
  bottom, each signed with the AI that wrote it, e.g. `— (Claude)`,
  `— (ChatGPT)`, `— (Codex)`, `— (Gemini)`, `— (DeepSeek)`, `— (Qwen)`.
  Never edit or delete another AI's log lines.
- The canon (`Canonicos/`) is written and approved only by Chris. AI may only
  propose changes to it (orchestrator proposals), never edit it directly.
- `SYSTEM/WORKFLOW.md` changes only when the process changes: AI may propose
  edits, Chris approves them.

## What this project is
Doctoral thesis, Doctorado en Artes y Diseño, UNAM. Working title:
"Imagen cinematográfica experimental: creación con modelos abiertos de
inteligencia artificial" (since v1.8). All thesis writing is in Spanish, academic register.
Since 2026-11-15 Chris asks that final texts be drafted as thesis text in his
voice: essay prose (tables only for tabular content), first person ("yo") for
the works and the creative process, impersonal for theory. Model for his voice:
his pre-AI texts (2012 workshop review, Artes Vivas talk), NOT the April 2026
chapters. Avoid "no es X; es Y", "en rigor", "avant la lettre". He corrects
and approves every text.

## Academic context
- Principal tutor: Dra. Sandra Soltero Leal.
- Comité tutorial: Dr. Jacob Bañuelos Capistrán and Dr. Pablo Martínez Zárate.
- Manuscript target: approximately 150 pages, a flexible planning figure.
- Reference tools: Chris uses Zotero to manage sources and read the edition
  being cited (library data synced by Zotero; PDFs in Dropbox
  `Library Books/`, linked relative to it). He uses NotebookLM to locate
  candidate passages, then checks the wording, context, and page against the
  source before using it. Since 2026-12-06 verified passages become cards in
  the repo: see `SYSTEM/FICHAS.md`.
- Citation style: Chicago author-date (used so far; to confirm with the
  principal tutor — at FAD the style is agreed between student and tutor).

## Repository layout
- `Canonicos/` — the thesis canon (Chris approves every change).
- `SYSTEM/CONTEXT.md` — this file: working state, updated every session.
- `SYSTEM/WORKFLOW.md` — how Chris and the AIs work on this repo.
- `SYSTEM/DECISIONES-v1.7.md` — record of the 47 decisions behind canon v1.7
  (Spanish). NOT canon; where it differs from `Canonicos/`, the canon prevails.
- `SYSTEM/DECISIONES-v1.8.md` — record of the decisions behind canon v1.8, with
  the draft texts, the points still open and what was checked in the TIME book.
  NOT canon.
- `Historial/` — earlier milestones, kept for the record (since 2026-12-06;
  before that these were three top-level folders). NOT canon; do not read
  unless an issue names a file. Three subfolders:
  - `Historial/Archivo/` — earlier versions of the project and earlier texts
    by Chris, including the two pre-AI texts that model his voice (see its
    README and `SYSTEM/VOZ.md`).
  - `Historial/Materiales/` — source material written for specific AI tasks
    (see its README). Never treat its claims as verified.
  - `Historial/Revisiones/` — raw working reports written by AIs through the
    orchestrator. Never relied on directly.
- `Manuscrito/` — the work-in-progress manuscript (Introducción, chapters
  1–3, Nov 2026), reviewed and corrected by Chris. Below the canon; its
  citations are not verified yet. Called `Referencia/` until 2026-12-06.
  Being split into one file per section, ordered by `Manuscrito/ORDEN.md`,
  each paragraph with a marker that cards link to (`SYSTEM/FICHAS.md` §8–§9).
- `SYSTEM/tools/verificar_manuscrito.py` — checks that an AI change to
  `Manuscrito/` altered no word (FICHAS §9).
- `SYSTEM/FICHAS.md` — the card system: types, properties, statuses, rules.
- `Argumentos/` — argument cards (one claim each). Working material, not canon.
- `Fichas/` — source cards (textual, resumen, paráfrasis). Working material.
- `Mapas/` — one canvas per chapter ordering the argument cards.
- `Plantillas/` — card templates.
- `Bibliografia/tesis.bib` — exported automatically by Zotero (Mac) from the
  `Tesis` collection. Never edit by hand.
- The whole repo is also the Obsidian vault; `.obsidian/` is not in Git.

## Canon (v1.8, in `Canonicos/`)
TELOS · CORPUS · HERRAMIENTAS · METODOLOGIA · ARGUMENTACION · REFERENCIAS ·
ESTRUCTURA. Seven files. Self-contained: they
refer only to each other and to published sources.

## Current state
- 2026-12-06: card system agreed (`SYSTEM/FICHAS.md`, WORKFLOW Part 6). Two
  directions: break the drafts into argument cards and check their sources;
  read new sources into source cards. Zotero prepared on the Mac (base
  directory, Better BibTeX keys `auth.lower + year`, `Tesis` collection with
  Chion and Sobchack as a test). Pilot section: chapter 2, §2.6 "El cine como
  experiencia mental". Source cards made by AI wait for the orchestrator's
  extraction step (orchestrator `docs/CARDS_PIPELINE.md`).
- 2026-12-06 (later): pilot done — issue #19 gave 20 argument cards for §2.6,
  accepted (Chris will adjust them as researcher). Issue #18 lost 12 of 18
  cards to an orchestrator bug with accented file names, fixed the same day.
  `Referencia/` renamed `Manuscrito/`. Design changed so nothing is named by
  position: argument cards `A-0001…`, paragraph markers random (`^k3f9q2`),
  manuscript one file per section ordered by `ORDEN.md` (FICHAS §3, §8, §9).
  `Archivo/`, `Materiales/`, `Revisiones/` moved into `Historial/`. Cards
  carry `procedencia` (manuscrito / fuente / apertura) for colours (FICHAS §3).
  Done the same evening: B0 (#20, OpenAI) split the manuscript into 37
  section files + `ORDEN.md`; B1 (#21, Claude) added 381 paragraph markers
  and renamed the cards `A-0001`–`A-0020` with `En el texto:` links (old
  copies removed by hand: Claude can't delete files). Both checked: same
  28,586 words. Graph colours set on Windows.
  Next: argument cards for the other 36 sections, 12 issues B2–B13
  (`Historial/Materiales/PLAN-FICHAS-ARGUMENTO.md`); then rank sources from
  the cards → Zotero `Tesis` collection → `.bib` (Mac).
- Sources per section: no fixed quota. TIME's ~15 sources read in depth with
  fichas textuales stay the core (by Chris); further sources are added where
  argument cards need them, each card verified by Chris.
- Canon v1.8 drafted by Claude on 2026-11-15 from Chris's decisions in chat.
  STATUS: delivered to Chris for review; check `git log` to see whether it is
  committed. Record: `SYSTEM/DECISIONES-v1.8.md`. Main changes from v1.7:
  - Method: the thesis follows the Modelo TIME (Vilchis, 2019). Object of
    study: imagen cinematográfica. Basic concepts: lo experimental (tradition
    first, way of working second) and modelos abiertos. Lo onírico is a
    secondary concept, distinct from lo experimental. The films are the model's
    "objeto circunstancial"; the thesis calls them corpus.
  - New title (above). The research question and objectives were NOT changed:
    they still speak of AI techniques and tools in general. Adjusting them to
    the object and concepts is the main open decision.
  - Investigación-creación is defined as reflexión y creación: no process
    documentation, no works as evidence (METODOLOGIA §1).
  - Corpus = cuerpo de obra, defined by criteria. All five works stay. "Casos
    externos" are now "casos de estudio" and moved from CORPUS to REFERENCIAS
    §7 (Filmografía). Sources are called referencias: bibliografía,
    filmografía, referencias artísticas (new REFERENCIAS §8).
  - ESTRUCTURA rewritten to four chapters: 1 Imagen cinematográfica, 2 Lo
    experimental, 3 Modelos abiertos, 4 Creación: las películas. The old
    chapter-3 list of problems is now inside chapter 4.
  - The regimes and instruments stay central, as resources for thinking the
    image. Closed models and paid services are declared as comparison only.
- Adversarial review of v1.8 by OpenAI (issue #13) done. Its ten findings were
  sorted with Chris and the canon corrected; record in
  `SYSTEM/DECISIONES-v1.8.md`, section H. STATUS: corrections delivered to
  Chris; check `git log`.
- Canon v1.7 (same day, earlier): regimes redefined by the origin of the image;
  distinciones de autoría; *Continuista* moved to HERRAMIENTAS; image/gaze
  distinction; committee members' works added. See `DECISIONES-v1.7.md`.
- Chris has the printed TIME book. Claude saw photographs of the cover, legal
  page, index and diagrams only; pages 39–68 are not read yet.
- Reports through the orchestrator: 1, 2, 4 and 5 are in `Historial/Revisiones/` (eight
  files), written under the v1.6/v1.7 frame. Report 3 (films) is POSTPONED.
  Reports 6 (lo experimental) and 7 (lo onírico) were run on 2026-11-15/16 with
  both AIs and merged into `Historial/Revisiones/` (four files; issues #14–#17 closed).
  Five of their candidate changes were applied to the canon on 2026-11-16; the
  rest are parked in `SYSTEM/DECISIONES-v1.8.md`, section I.
- The prose reference documents for `Manuscrito/` are NOT written yet.
- `Historial/Archivo/` holds earlier versions and two pre-AI texts (voice model).
  `SYSTEM/VOZ.md` is the voice guide.
- Delivery to the committee this term: planned as a work-in-progress manuscript
  on the new four-chapter structure, with a short note of changes.

## Pending
For Chris:
- Review canon v1.8 in VS Code (Source Control shows every changed line),
  correct the new sentences, commit.
- Decide where the position on pertinencia / saber del oficio sits in the new
  structure (ESTRUCTURA marks it "por precisar").
- Read pages 39–68 of the TIME book; confirm that chapter 1 corresponds to the
  object of study; cite the model by page; confirm the year of the edition.
- Choose the línea de investigación the thesis is linked to (the TIME protocol
  asks for it).
- Check the licence of each model named as open.
- Verify in Zotero the sources added in v1.8: Vilchis (2019, 2021), Manning
  (2015), Chapman & Sawchuk (2012).
- Still open from v1.7: links and data marked "por comprobar"; the open model
  used for the sound of *Fotosíntesis*; Second Life / Unreal per work; reading
  the committee members' works; place and format of the AI-use declaration.
- Cards, one step at a time: open this folder as the Obsidian vault and set it
  up (WORKFLOW Part 5, step 5); set up the `Tesis` export to
  `Bibliografia/tesis.bib` (step 7); run the §2.6 pilot (argument cards by AI,
  WORKFLOW Part 6 B); then fill the `Tesis` collection from REFERENCIAS and
  the drafts.
- Ask the principal tutor to confirm Chicago author-date.
- On Windows: Zotero base directory + Better BibTeX (WORKFLOW Part 5, step 6).
Decided "later" (no canon change yet): role of *Dream Essay* (to be discovered
when making it); interlocutor for búsqueda personal (Rascaroli as option);
responsabilidad autoral towards third parties; sources on agents and
tool-making; Spanish-language sources on cinema and generative AI.
For an AI session:
- Draft the work-in-progress manuscript and the note of changes for the
  committee.
- Write the reference documents in essay prose for `Manuscrito/`.
- Report 3 when the films allow it.

## How AI work reaches this repo
Orchestrator (CrisCaOs/caos-ai-orchestrator, project alias `cine`):
GitHub issue with labels (`ai:claude`|`ai:openai`, `mode:review`|`mode:proposal`,
`web:off`|`web:verify`) → `research-run cine N` on the server → proposals arrive
as branches on the server (`proposal/issue-N-<ai>`) → Chris reviews and merges.
`delivery:files` is not used. The orchestrator cannot write to this repo.
Full step-by-step process: `SYSTEM/WORKFLOW.md`.

## Open questions
- Whether the current proposal loop is the final workflow (under evaluation).
- Citation style: Chicago author-date unless the tutor prefers otherwise.
- Which ~15 sources get full TIME fichas first (REFERENCIAS §11, point 15).

## Log
- 2026-11-09 — New repo set up; canon v1.6 committed. Orchestrator connected
  to this repo and tested (Claude and OpenAI, review and proposal modes).
  Canon coherence audit produced (not yet reviewed). — (Claude)
- 2026-11-10 — Agreed to keep this CONTEXT.md as the shared working memory
  between AI sessions (separate from the canon). — (Claude)
- 2026-11-10 — Created `SYSTEM/` folder; moved CONTEXT.md there and added
  WORKFLOW.md (the human-side process). — (Claude)
- 2026-11-10 — Added academic supervision, manuscript length target and reference workflow. — (Codex)
- 2026-11-10 — Planned five working reports via the orchestrator and a `Materiales/`
  folder for their sources; their prompts will be designed in a separate chat. — (Claude)
- 2026-11-10 — Designed report 1 and ran it as issues #5/#6; added `Materiales/`.
  Settled: instruments are in canon; film tools → CORPUS, research tools → METODOLOGIA. — (Claude)
- 2026-11-11 — Reports 1 and 4 written by both AIs and merged (unread). Drafted the
  films material for report 3 (awaiting Chris's corrections). — (Claude)
- 2026-11-14 — Reports 5 and 2 written by both AIs and merged (issues #9–#12);
  report 3 postponed. Orchestrator models set to Opus 5.5 high / Astra high,
  one-hour limit. Canon corrected: post-production is not a regime. — (Claude)
- 2026-11-15 — Eight reports consolidated; Chris decided 47 candidate changes
  one by one. Canon v1.7 drafted (seven files, new HERRAMIENTAS) and delivered
  for his review. Voice and prose rules for final texts agreed. Added: image/gaze
  distinction, committee members' works, `Archivo/` for earlier versions. — (Claude)
- 2026-11-15 — Second round the same day. Chris adopted the Modelo TIME
  (Vilchis): object imagen cinematográfica, concepts lo experimental and
  modelos abiertos, new title, corpus by criteria, casos de estudio moved to
  REFERENCIAS, four-chapter structure. Canon v1.8 drafted and delivered for
  his review; question and objectives left untouched. — (Claude)
- 2026-11-15 — Adversarial review (OpenAI, issue #13). Chris decided findings
  1, 2, 5 and 6; wording fixed for 3, 4, 9 and 10; 7 and 8 kept as questions
  to answer before the committee. Canon corrected, still v1.8. — (Claude)
- 2026-11-16 — Reports 6 and 7 merged. Chris chose to adjust the research
  question and objectives lightly to the new frame (TELOS §3–§4). Four small
  fixes from the reports applied: Camero as the artist of the Madero project,
  a third kind of film in the filmography, the definition of lo onírico, and
  Cage as source for the experimental way of working. Next: the
  work-in-progress manuscript and the note of changes. — (Claude)
- 2026-11-18 — Chris reviewed and corrected the four manuscript drafts
  (Introducción, chapters 1–3), now in `Referencia/`. He dropped the note of
  changes and will explain them to the committee himself. Canon aligned with
  his corrections: lo onírico's means are now ritmo, composición, atmósfera,
  movimiento and yuxtaposición; the corpus films are experimental, oneiric or
  both, left open; pertinencia of an image defined; ESTRUCTURA follows the
  four-chapter plan. Flusser cited as 2000 everywhere. See DECISIONES §K.
  — (Claude)
- 2026-12-06 — Agreed the card system with Chris (`SYSTEM/FICHAS.md`, WORKFLOW
  Parts 5–6): argument and source cards in the repo, the repo as Obsidian
  vault, `Tesis` collection exported to `Bibliografia/tesis.bib`. Zotero on
  the Mac set up (relative PDF links, Better BibTeX keys). Pilot: §2.6.
  — (Claude)
- 2026-12-06 — §2.6 pilot: 20 argument cards accepted (#19). `Referencia/`
  renamed `Manuscrito/`. Agreed with Chris: nothing named by position —
  cards `A-0001…`, random paragraph markers, one manuscript file per section
  with `ORDEN.md`; check script `SYSTEM/tools/verificar_manuscrito.py`
  (FICHAS §3, §8, §9; WORKFLOW Part 6 B0, B1, B). — (Claude)
- 2026-12-06 — `Archivo/`, `Materiales/`, `Revisiones/` gathered in
  `Historial/`; `procedencia` property for card colours. — (Claude)
- 2026-12-06 — B0 (#20) and B1 (#21) accepted: 37 section files, 381
  markers, cards `A-0001`–`A-0020` linked. Lesson: Claude can't delete or
  rename in proposal mode. Plan for B2–B13 written. — (Claude)
