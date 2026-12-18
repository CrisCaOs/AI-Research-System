# FICHAS — the card system

> How arguments and sources are recorded as cards in this repo.
> Written for Chris, and for any AI that proposes cards.
> NOT canon. Changes only when the card system changes: AI may propose edits,
> Chris approves them. Agreed with Claude on 2026-12-06.

---

## 1. Why cards

The draft names many sources, but until now none was read for it with an edition
and a page (REFERENCIAS §1). The card system turns the argument into pieces
that can be checked one by one:

1. **Break the draft into claims** → argument cards.
2. **Check each claim against its sources** → source cards linked to it.
3. **See the gaps**: claims well supported, weakly supported, contradicted or
   without any source.
4. **Bring in new sources** for the gaps; a new source may also suggest a new
   claim.
5. **Arrange the claims** into each chapter's argument (maps), then write.

Steps 1–3 go from the draft to the sources; step 4 goes from the sources to
the draft. Both feed the same cards.

The source cards are the *fichas* of the Modelo TIME (Vilchis, 2019):
textual, summary and paraphrase.

## 2. Where things live

| Folder | What | Who writes |
|---|---|---|
| `Manuscrito/` | the manuscript: one file per section, in the order given by `ORDEN.md`; each paragraph with a marker (§8, §9) | Chris; AI may propose |
| `Argumentos/` | argument cards: one claim each | Chris; AI may propose |
| `Fichas/` | source cards: textual, resumen, paráfrasis | Chris; AI may propose |
| `Mapas/` | one canvas (and/or note) per chapter, ordering argument cards | Chris |
| `Plantillas/` | blank card templates | changes only with this file |
| `Bibliografia/tesis.bib` | the thesis bibliography, exported by Zotero | Zotero (Mac only) |

The whole repo is the Obsidian vault. Cards are plain Markdown files: Git,
VS Code, the orchestrator and the AIs see exactly what Obsidian shows.

The canon (`Canonicos/`) stays the authority. Cards are working material:
when the cards show that the argument must change, the change reaches the
canon the usual way (a proposal Chris approves).

## 3. Argument cards (`Argumentos/`)

**Name:** `A-<nnnn> <short claim>`, e.g.
`A-0001 Una película propone una experiencia`. `<nnnn>` is the next free
number in `Argumentos/`, whatever the chapter or section: the name says
nothing about position, so a card can move or be used in several places
without becoming misleading. The number never changes; the words may be
reworded (Obsidian then updates every link). Numbers of deleted cards are
not reused.

**Properties:**

| Property | Values |
|---|---|
| `tipo` | `argumento` |
| `estado` | `propuesto` · `sostenido` · `parcial` · `sin-fuente` · `contradicho` · `descartado` |
| `origen` | where the claim was **first** found (a record, not its current place), e.g. `Manuscrito/el-cine-como-experiencia-mental.md`, or `nuevo` |
| `procedencia` | `manuscrito` (from a section of the manuscript) · `apertura` (from a chapter's opening) · `fuente` (suggested by a source) — shown as colours: blue, green, yellow |
| `propuesta_por` | `Chris` · `Claude` · `OpenAI` · … (who first wrote the card) |

**Body:** the claim in Chris's words (one claim per card), then the line
`En el texto:` with links to every paragraph where the claim is made (§8),
e.g. `En el texto: [[el-cine-como-experiencia-mental#^k3f9q2]]` — one
card may be used in several sections — then `## Fuentes propuestas` (sources the draft or REFERENCIAS names for it, not yet
checked) and `## Notas`.

**Status rules:**
- An AI only ever creates cards as `propuesto`. Only Chris changes `estado`.
- `sostenido` / `parcial` / `contradicho` are decided by Chris from the
  **verified** source cards that link to the claim (shown as backlinks).
- `sin-fuente`: checked, nothing found yet. `descartado`: the argument does not
  need it (keep the file; the record matters).

## 4. Source cards (`Fichas/`)

**Name:** `F-<citekey>-<nn>`, e.g. `F-chion1994-01`. A few words may follow:
`F-chion1994-01 sincresis`.

**Three types (Modelo TIME):**
- `textual` — an exact quote, in the original language.
- `resumen` — a summary of a passage or section, in Spanish.
- `parafrasis` — one idea restated closely, in Spanish, with its page.

**Properties:**

| Property | Values |
|---|---|
| `tipo` | `textual` · `resumen` · `parafrasis` |
| `citekey` | Zotero / Better BibTeX key, e.g. `chion1994`. Must exist in `Bibliografia/tesis.bib`. |
| `pagina` | the **printed** page (or range `"12-18"`) in the edition cited |
| `pagina_pdf` | the page number **of the PDF file**, to find it again |
| `estado` | `por-verificar` · `verificado` · `rechazado` |
| `procedencia` | always `fuente` (yellow) |
| `hecha_por` | `Chris` · `Claude` · `OpenAI` · `NotebookLM+Chris` · … |

**Body:**
- textual: the quote as a blockquote (`> …`), then `Traducción propia:`
- all types: `En mis palabras:` (one or two lines)
- `## Relación`: one line per argument card it bears on, with the link:
  - `apoya [[A-…]]`
  - `apoya en parte [[A-…]]`
  - `matiza [[A-…]]`
  - `contradice [[A-…]]`
  - `sugiere [[A-…]]` (for a new claim the source suggests)

The links are written in the body (not in the properties) so that Obsidian
shows them as backlinks on the argument card.

**Rules:**
- One idea per card.
- Quotes are exact and in the original language. Never invent or "fix" a quote.
  If the wording or the page is uncertain, no card.
- `pagina` is the printed page. PDF and printed pages usually differ; when a
  page cannot be read off the PDF, write `pagina_pdf` only and leave `pagina`
  empty for Chris.
- Every AI card arrives as `por-verificar`. Only Chris, after opening the PDF
  at that page, sets `verificado`. Only verified cards count as support.
- `rechazado`: the card is wrong (keep it if the mistake is instructive,
  otherwise delete it).

## 5. Maps (`Mapas/`)

One canvas per chapter or per section, named by content (e.g.
`Mapas/Lo experimental.canvas`): argument cards in order, source cards beside
them, text cards for gaps and ideas. The same card may appear on several
maps. When an argument is settled, its map is what the order of sections
(`Manuscrito/ORDEN.md`, §9) and the writing follow. Moving a card on a canvas
does not change the card.

## 6. Bibliography and citations

- Zotero holds the whole library; the **`Tesis`** collection holds only this
  manuscript's sources.
- Better BibTeX citation keys: formula `auth.lower + year` (e.g. `chion1994`;
  `a`/`b` for the same author and year). "Regenerate citation key when item
  changes" stays **off**, so keys never change once cards use them.
- The `Tesis` collection is exported from the **Mac only**, with
  *Keep updated*, to `Bibliografia/tesis.bib`. It is committed like any other
  file. (A second export from Windows would collide in Git.)
- PDFs stay in Dropbox under `Library Books/`, never in this repo. Zotero links
  them relative to that folder (Settings → Advanced → Linked Attachment Base
  Directory), on every computer.
- Citation style: Chicago author-date (agreed so far; to confirm with the
  principal tutor). In the text: `[@chion1994, 63]`. Quotations from sources
  in other languages: Spanish translation in the text, marked *trad. propia*,
  original in a footnote; the bibliography lists the edition actually read.

## 7. How AI proposes cards

Through the orchestrator, as a normal `mode:proposal` issue. The cards arrive as
a proposal branch and are reviewed like any other proposal (WORKFLOW Part 6).

- **Argument cards from a draft section** — available now.
- **Source cards from a source** — needs the server extraction step (orchestrator
  `docs/CARDS_PIPELINE.md`). The AI receives the source's text with page
  numbers for that run only; PDFs and extracted text never enter this repo.
  An automatic check (no AI) then reports, on the issue, any card whose
  citekey is not in `tesis.bib`, whose quote is not on the stated page, or whose
  links point to missing argument cards.

The AI never sets `verificado`, never changes an argument card's `estado`, and
never edits the canon from a card task.

## 8. Paragraph markers (`Manuscrito/`)

Every paragraph of the manuscript ends with a short marker, so that cards can
link to the exact paragraph and the paragraph shows, as backlinks, every card
that points to it. In Obsidian's reading view the markers are invisible;
hovering over a link shows the paragraph.

**Form:** a space, `^` and six random lowercase letters and digits, at the
end of the paragraph's last line — the same kind of code Obsidian creates
when you link to a paragraph by hand:
`… y esta investigación las mantiene separadas. ^k3f9q2`

The code says nothing about chapter or section, so a paragraph can move to
another section or file and every link to it keeps working (a link names the
file, so when a paragraph moves to another file, the links to it are updated
in the same change).

**Rules:**
- Every paragraph, list item and quoted paragraph gets a marker. Headings,
  tables and code blocks get none.
- Adding markers never changes a word of the text.
- A marker never changes once given, and is never reused. Codes must be
  unique across the whole manuscript. A new paragraph gets a new code.
- When the manuscript is turned into Word or PDF (Pandoc), the markers are
  removed by that step; they never appear in the thesis.

## 9. Manuscript files (`Manuscrito/`)

The manuscript is kept as **one file per section**, so that sections can be
written, reviewed, moved, added or dropped one by one.

- **File names by content, never by number:** lowercase, words joined by
  hyphens, no accents or ñ, e.g. `el-cine-como-experiencia-mental.md`.
  Names must be unique; if two sections share a title, add a word for the
  subject (`cierre-lo-experimental-y-lo-onirico.md`).
- **Each file starts with its section heading, without number:**
  `## El cine como experiencia mental`. Its `###` subheadings stay inside it.
  Numbers are added automatically when the thesis is built.
- **A chapter's opening paragraphs** (the text before its first section) are
  a file of their own: `apertura-<chapter subject>.md`. They may be dropped
  later when the chapter is rewritten; their argument cards remain.
- **`Manuscrito/ORDEN.md`** gives the order: one `##` heading per chapter
  (the chapter title, with its number), and under it one line per section
  file, as a link: `- [[el-cine-como-experiencia-mental]]`. Rearranging the
  thesis means editing this list. Every section file appears in it exactly
  once.
- **Check after any change made by an AI** (on the server, in the trusted
  clone): `python3 SYSTEM/tools/verificar_manuscrito.py main
  proposal/issue-N-claude` — it confirms that no word changed, only headings'
  numbers and markers, and that `ORDEN.md` lists every file once.

## 10. Colours

Cards are coloured by `procedencia`: **blue** `manuscrito`, **green**
`apertura`, **yellow** `fuente`. In Obsidian the graph colours them
automatically (Graph view → Groups, one group per value; WORKFLOW Part 5).
The community plugin *Supercharged Links* can colour card names in the
sidebar, links and backlinks the same way. Canvas cards keep the colour they
are given: by hand, or set automatically when an AI or a script builds a map
(each canvas card has a colour field: Obsidian's preset `3` is yellow, `4`
green, `5` cyan-blue; an exact colour can be given as `#rrggbb`).

