# Cards — the card system

> How arguments and sources are recorded as cards in a project repo.
> Written for the author, and for any AI that proposes cards.
> This file changes only when the card system changes: AI may propose edits,
> the author approves them. Project-specific settings are listed at the end.

## 1. Why cards

The card system turns an argument into pieces that can be checked one by one:

1. **Break the draft into claims** → argument cards.
2. **Check each claim against its sources** → source cards linked to it.
3. **See the gaps**: claims well supported, weakly supported, contradicted or
   without any source.
4. **Bring in new sources** for the gaps; a new source may also suggest a new
   claim.
5. **Arrange the claims** into each chapter's argument (maps), then write.

Steps 1–3 go from the draft to the sources; step 4 goes from the sources to
the draft. Both feed the same cards.

Source cards come in a small fixed set of types the project chooses.

## 2. Where things live

A project keeps one folder per kind of thing:

| Folder | What | Who writes |
|---|---|---|
| manuscript folder | the manuscript: one file per section, in the order given by the order file; each paragraph with a marker (§8, §9) — projects with a manuscript only | the author; AI may propose |
| argument-cards folder | argument cards: one claim each | the author; AI may propose |
| source-cards folder | source cards: one idea each | the author; AI may propose |
| maps folder | one canvas (and/or note) per chapter, ordering argument cards | the author |
| templates folder | blank card templates | changes only with this file |
| bibliography | the project's bibliography, exported by Zotero | Zotero |

The whole repo is the Obsidian vault. Cards are plain Markdown files: Git,
VS Code, the orchestrator and the AIs see exactly what Obsidian shows.

Where a project has a canon, the canon stays the authority and cards are
working material: when the cards show that the argument must change, the
change reaches the canon the usual way (a proposal the author approves).

## 3. Argument cards

**Name:** a stable number plus a short claim, e.g. `A-0001 <short claim>`.
The number is the next free one in the argument-cards folder, whatever the
chapter or section: the name says nothing about position, so a card can move or
be used in several places without becoming misleading. The number never
changes; the words may be reworded (Obsidian then updates every link). Numbers
of deleted cards are not reused.

**One claim per card**, in the author's words.

**Properties** (the project names them and their values): a **type** (this is
an argument card), a **status**, an **origin** (where the claim was first found
— a record, not its current place), a **provenance** (where the card came from:
the manuscript, a chapter opening, or a source), and **who first wrote the card**.

**Body:** the claim, then a line with links to every paragraph where the claim
is made (§8) — one card may be used in several sections — then a *proposed
sources* section (sources the draft names for it, not yet checked) and a
*notes* section.

**Status rules:**
- An AI only ever creates cards as *proposed*. Only the author changes the
  status.
- The *supported* / *partly supported* / *contradicted* statuses are decided by
  the author from the **verified** source cards that link to the claim (shown
  as backlinks).
- *No source yet*: checked, nothing found yet. *Discarded*: the argument does
  not need it (keep the file; the record matters).

> Part 3d adds a property recording the **kind of backing** an argument has
> (for example: a source; the author's own position or experience; method;
> definition). It does not record which source cards support it; that is shown
> by the backlinks.

## 4. Source cards

**Name:** a prefix, the citekey, and a number, e.g. `F-chion1994-01`; a few
words may follow.

**Types** (a small fixed set the project chooses — the thesis uses three):
- **the quote type** — an exact quote, in the original language.
- **the summary type** — a summary of a passage or section, in the project's
  language.
- **the paraphrase type** — one idea restated closely, in the project's
  language, with its page.

**Properties** (the project names them and their values): a **type**; a
**citekey** that must exist in the project's `.bib`; the **printed page** (or a
range) in the edition cited; the **PDF page**, to find it again; a **status**;
a **provenance**; and **who made the card**.

**Body:**
- the quote type: the quote as a blockquote (`> …`), then a translation line,
  if the project translates quotes (the thesis does)
- all types: an *in my words* line (one or two lines)
- a *relation* section: one line per argument card it bears on, with the link

**Relation words:** the relation line uses a small fixed set of relation words
the project chooses (the thesis: *apoya*, *apoya en parte*, *matiza*,
*contradice*, *sugiere* — the last for a new claim the source suggests).

The links are written in the body (not in the properties) so that Obsidian
shows them as backlinks on the argument card.

**Rules:**
- One idea per card.
- Quotes are exact and in the original language. Never invent or "fix" a quote.
  If the wording or the page is uncertain, no card.
- The **printed** page is canonical. PDF and printed pages usually differ; when
  a page cannot be read off the PDF, leave the printed-page property empty and
  mark it *page to confirm* for the author — never guess a page.
- Every AI card arrives as *to verify*. Only the author, after opening the PDF
  at that page, sets *verified*. Only verified cards count as support.
- *Rejected*: the card is wrong (keep it if the mistake is instructive,
  otherwise delete it).

## 5. Maps

One canvas per chapter or per section, named by content: the argument cards in
order, the source cards beside them, and text cards for gaps and ideas. The
same card may appear on several maps. When an argument is settled, its map is
what the order of sections (§9) and the writing follow. Moving a card on a
canvas does not change the card.

## 6. Bibliography and citations

- Zotero holds the whole library; the project keeps **its own collection** for
  this project's sources only.
- Citation keys are stable: a fixed formula, and "regenerate the key when the
  item changes" stays **off**, so a key never changes once a card uses it.
- The collection is exported from **one machine only** (a second export would
  collide in Git), *keep updated*, and committed like any other file.
- PDFs stay out of the repo (the project's book folder); Zotero links them
  relative to that folder, on every computer.
- The citation style is agreed per project. In the text: `[@citekey, page]`.
  The bibliography lists the **edition actually read**.

## 7. How AI proposes cards

An AI never edits cards in place; it **proposes** them and the author reviews.
There are two routes:

1. **A paid AI through the orchestrator** — as a normal `mode:proposal` issue;
   the cards arrive as a proposal branch and are reviewed like any other
   proposal.
2. **A local AI (OpenCode)** — on its own local branch; the author reviews and
   merges.

Either way, the work is one of two kinds:
- **Argument cards from a draft section.**
- **Source cards from the author's Zotero highlights**, each with the page the
  author checked.

> An older route — the AI receiving a source's extracted text with page
> numbers from a server extraction step — has been **replaced by the Zotero
> highlight import** and is no longer used.

An **automatic check (no AI)** reports, on the proposal, any card whose citekey
is not in the project's `.bib`, whose quote is not on the stated page, or whose
links point to missing argument cards.

The AI never sets a source card *verified*, never changes an argument card's
status, and never edits the canon from a card task.

## 8. Paragraph markers (projects with a manuscript)

Every paragraph of the manuscript ends with a short marker, so that cards can
link to the exact paragraph and the paragraph shows, as backlinks, every card
that points to it. In Obsidian's reading view the markers are invisible;
hovering over a link shows the paragraph.

**Form:** a space, `^` and six random lowercase letters and digits, at the end
of the paragraph's last line — the same kind of code Obsidian creates when you
link to a paragraph by hand: `… end of paragraph. ^k3f9q2`.

The code says nothing about chapter or section, so a paragraph can move to
another section or file and every link to it keeps working (a link names the
file, so when a paragraph moves to another file, the links to it are updated in
the same change).

**Rules:**
- Every paragraph, list item and quoted paragraph gets a marker. Headings,
  tables and code blocks get none.
- Adding markers never changes a word of the text.
- A marker never changes once given, and is never reused. Codes must be unique
  across the whole manuscript. A new paragraph gets a new code.
- When the manuscript is turned into Word or PDF (Pandoc), the markers are
  removed by that step; they never appear in the final document.

## 9. Manuscript files (projects with a manuscript)

The manuscript is kept as **one file per section**, so that sections can be
written, reviewed, moved, added or dropped one by one.

- **File names by content, never by number:** lowercase, words joined by
  hyphens, no accents; names must be unique (if two sections share a title, add
  a word for the subject).
- **Each file starts with its section heading, without number;** its
  subheadings stay inside it. Numbers are added automatically when the document
  is built.
- **A chapter's opening paragraphs** (the text before its first section) are a
  file of their own. They may be dropped later when the chapter is rewritten;
  their argument cards remain.
- **The order file** gives the order: one heading per chapter (the chapter
  title, with its number), and under it one line per section file, as a link.
  Rearranging the document means editing this list. Every section file appears
  in it exactly once.
- **Check after any change made by an AI:** the manuscript check script
  confirms that no word changed — only the headings' numbers and the markers —
  and that the order file lists every file exactly once.

## 10. Colours

What cards are coloured by is a **project choice** (the thesis currently
colours by **provenance**; part 3d may change this to what backs the argument,
the status, or both). In Obsidian the graph colours them
automatically (Graph view → Groups, one group per value); a community plugin
can colour card names in the sidebar, links and backlinks the same way. Canvas
cards keep the colour they are given — by hand, or set automatically when an AI
or a script builds a map (each canvas card has a colour field: a preset number,
or an exact `#rrggbb`).

## Thesis settings — the example project

The general rules above are instantiated by the thesis (`cine-ia-doctorado`)
as follows; every project sets its own:

- **§1 Why cards** — the card system exists because the draft names many
  sources, but until now none was read with an edition and a page; the three
  source-card types are the Modelo TIME's (Vilchis, 2019): *textual*, *resumen*,
  *parafrasis*.
- **§2 Where things live** — `Manuscrito/`, `Argumentos/`, `Fichas/`, `Mapas/`,
  `Plantillas/`, `Bibliografia/tesis.bib` (exported by Zotero from the Mac
  only); the canon is `Canonicos/`.
- **§3 Argument cards** — names `A-<nnnn>` (four digits); properties
  `tipo`/`estado`/`origen`/`procedencia`/`propuesta_por`; six statuses
  `propuesto · sostenido · parcial · sin-fuente · contradicho · descartado`;
  provenance `manuscrito` (blue) / `apertura` (green) / `fuente` (yellow); body
  labels `En el texto:`, `## Fuentes propuestas`, `## Notas`; `propuesta_por`
  `Chris · Claude · OpenAI · …`.
- **§4 Source cards** — names `F-<citekey>-<nn>` (two digits); types
  `textual`/`resumen`/`parafrasis`; properties `tipo`/`citekey`/`pagina`/
  `pagina_pdf`/`estado`/`procedencia`/`hecha_por`; statuses
  `por-verificar · verificado · rechazado`; relation words *apoya · apoya en
  parte · matiza · contradice · sugiere*; body labels `Traducción propia:`,
  `En mis palabras:`, `## Relación`; `procedencia` always `fuente` (yellow);
  `hecha_por` `Chris · Claude · OpenAI · NotebookLM+Chris · …`; the citekey
  must exist in `Bibliografia/tesis.bib`; pages come from Chris's Zotero
  highlights.
- **§5 Maps** — `Mapas/`, e.g. `Mapas/Lo experimental.canvas`; the section
  order is `Manuscrito/ORDEN.md`.
- **§6 Bibliography and citations** — the `1_Tesis` collection; key formula
  `auth.lower + year` (`a`/`b` for the same author and year); exported from the
  Mac only to `Bibliografia/tesis.bib`; PDFs in Dropbox `Library Books/`;
  Chicago author-date (to confirm with the principal tutor); in the text
  `[@chion1994, 63]`; foreign-language quotes: Spanish translation in the text
  marked *trad. propia*, original in a footnote.
- **§8 Paragraph markers** — example `… y esta investigación las mantienen
  separadas. ^k3f9q2`; markers are stripped when the manuscript is built to
  Word/PDF.
- **§9 Manuscript files** — `Manuscrito/`; example names
  `el-cine-como-experiencia-mental.md`, `apertura-<subject>.md`; order file
  `Manuscrito/ORDEN.md`; check `python3 SYSTEM/tools/verificar_manuscrito.py
  main proposal/issue-N-claude` (on the server, in the trusted clone).
- **§10 Colours** — blue `manuscrito`, green `apertura`, yellow `fuente`;
  Obsidian graph groups; the *Supercharged Links* plugin; canvas presets
  `3` = yellow, `4` = green, `5` = cyan-blue.
