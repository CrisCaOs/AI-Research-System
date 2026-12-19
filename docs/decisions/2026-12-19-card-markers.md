# Decision — the argument-card model: location, origin, backing and markers

Date: 2026-12-19. Decided by Chris, written down with Claude (browser).
Part 3d of the AI-Research-System rebuild. The thesis (`cine-ia-doctorado`)
is the project that uses it first; its values (in Spanish) are given here.

## Why

With 200+ argument cards, the colours by origin in the whole-vault graph no
longer tell Chris what he needs: which claims are backed, which still need
checking, which are contradicted, which rest on his own experience or
position. One status per card cannot say that either: a claim can be
verified by one author and contradicted by another, or verified and then
discarded.

## Two principles

1. **Keep information, even redundant, never contradictory.** No existing
   property is removed. Every property has one meaning, written below, and
   the consistency rules say how redundant fields must agree.
2. **Nothing is left "to decide later".** Everything here is decided. A
   later change is a normal change, logged in the project's rules record.

## The argument card

| Property | Meaning | Thesis values |
|---|---|---|
| `origen` (kept) | the file where the claim was **first** found (a record) | a manuscript file, or `nuevo` |
| `procedencia` (kept, one value added) | how the claim was **born**; colours the graph | `manuscrito` · `apertura` · `fuente` · `propia` (new) |
| `En el texto:` (kept) | **where** the claim is used in the manuscript | links to paragraphs, as many as needed |
| `respaldo` (new, list) | what **backs** the claim now | `fuente` · `experiencia` · `posicion` — several allowed; empty list = nothing yet |
| `Marcas:` line (new): the **markers** | the **work status**, at a glance: tags written in the card's text, on one line under `En el texto:`, e.g. `Marcas: #verificado #contradicho` | `#sin-respaldo` · `#por-verificar` · `#verificado` · `#contradicho` · `#propia` · `#descartado` — several allowed |
| `estado` (kept, meaning narrowed) | only whether **Chris has reviewed** the card | `propuesto` (made by an AI, not yet reviewed) · `revisado` |
| `propuesta_por` (kept) | who first wrote the card | as now |

`estado` says `revisado`, not `aceptado`: a reviewed card can still be
discarded, and "accepted" would contradict the `descartado` marker.

Source cards do not change: their `estado` (`por-verificar` · `verificado` ·
`rechazado`) is about one quote, not about a claim, and does not overlap.

## The markers

Why a line in the text and not a `tags` property: Obsidian cannot give each
value of a property its own colour with a style file (the values carry no
name a style file can target), but it can colour each tag written in the
text. Decided the same day, before any file was built.


| Marker | Colour | Meaning |
|---|---|---|
| `sin-respaldo` | red | nothing backs the claim yet: a gap |
| `por-verificar` | yellow | at least one source is proposed or linked but not verified |
| `verificado` | green | at least one **verified** source card supports it (`apoya` or `apoya en parte`) |
| `contradicho` | purple | at least one **verified** source card contradicts it (`contradice`) |
| `propia` | blue | backed by Chris's experience or position |
| `descartado` | grey | Chris does not use the claim; the card is kept for the record |

Who sets them (core rule 1): **Chris.** One mechanical exception: a card an AI
proposes arrives with `por-verificar` if it lists proposed sources, otherwise
`sin-respaldo` — the same way new source cards arrive as `por-verificar`.
Only Chris adds `verificado`, `contradicho`, `propia` and `descartado`.

## Consistency rules (so redundant fields never disagree)

1. `sin-respaldo` ⇔ `respaldo` is empty. It never appears with
   `por-verificar`, `verificado`, `contradicho` or `propia`.
2. `propia` ⇔ `respaldo` contains `experiencia` or `posicion`.
3. `por-verificar`, `verificado` or `contradicho` ⇒ `respaldo` contains
   `fuente`.
4. `procedencia` (how it was born) and `respaldo` (what backs it now) may
   differ: a claim born in the manuscript may be backed by a source and by
   experience. That is not a contradiction.
5. The *partly* of `apoya en parte` lives in the source card's relation line;
   the marker is `verificado`.

## Where each tool shows what

| Tool | Job |
|---|---|
| Open card | all the markers, as coloured labels (the `Marcas:` line + a small style file) |
| Bases view | the work lists: cards filtered and sorted by marker |
| Local graph | one card's connections |
| Canvas maps | the order of the argument, per chapter |
| Whole-vault graph | occasional overview, coloured by `procedencia`: `manuscrito` blue, `apertura` green, `fuente` yellow, `propia` red |

## Files (thesis)

- `SYSTEM/obsidian/marcas.css` — the style file that colours the markers. It
  lives in Git; on each computer it is copied once into the vault's
  `.obsidian/snippets/` and switched on (Settings → Appearance → CSS
  snippets), because `.obsidian/` is not in Git.
- `Vistas/Argumentos.base` — the Bases file, in Git, with four views:
  *Por verificar*, *Sin respaldo*, *Contradicho*, *Todas*.
- `Plantillas/argumento.md` — gains `respaldo: []` in its properties, keeps
  `estado: propuesto`, and gets the line `Marcas: #sin-respaldo` under
  `En el texto:`.
- Graph groups (per computer, WORKFLOW Part 5): add `[procedencia:propia]`
  red; set all four groups on the Mac (they are missing there).

## Converting the existing cards

Done by a **script** (mechanical, no AI judgment), written by OpenCode,
reviewed by Chris chapter by chapter, like any branch:

| Old `estado` | New `estado` | Marker added |
|---|---|---|
| `propuesto` | `propuesto` | `por-verificar` if *Fuentes propuestas* lists a source, else `sin-respaldo` |
| `sostenido` | `revisado` | `verificado` |
| `parcial` | `revisado` | `verificado` |
| `contradicho` | `revisado` | `contradicho` |
| `sin-fuente` | `revisado` | `sin-respaldo` |
| `descartado` | `revisado` | `descartado` |

The markers are written as the `Marcas:` line under `En el texto:`.
`respaldo` is set to `[fuente]` when the card lists proposed sources or has a
marker that implies one, otherwise `[]`. Nothing else in the card changes.
The script prints a count per old value, so the result can be checked.

## Order of work

1. **Display test** (before touching 200 cards): OpenCode writes
   `marcas.css`, `Argumentos.base` and the new template; Chris adds markers by
   hand to two or three cards and checks the colours in the open card and the
   Bases view on the Mac.
2. **Rules:** the thesis updates `FICHAS.md` §3 and §10, `WORKFLOW.md` Part 5
   and Part 6 E, and logs the change in `SYSTEM/RULES-RECORD.md`.
3. **Conversion:** the script, run one chapter at a time, each reviewed.
4. **Base rules:** `AI-Research-System` adopts the general version in
   `rules/cards.md` (§3, §10), its templates and `obsidian/`, with the thesis
   values as the example.
