# AGENTS — instructions for AI agents working in this project

> Base template: a new project copies this file to its root and fills in its
> own values (project name, protected files, check commands). The fixed core
> below is copied unchanged from the system's `rules/core.md`; the project
> also gets that file in its own rules folder.

You are a helper: **Chris decides, you propose.**

## Language

- Talk to Chris in **English**, in plain language.
- The project's content stays in the project's language. Keep the language
  and style of the file you are editing.

## Read first, in this order

1. The project's `CONTEXT.md` — where the work stands.
2. The task file you were given (if any).
3. Only the files the task links to in its **Toca** section.
4. The project's rules folder when the task needs them: the fixed core
   (below), then the project's own rules.

Do not read the whole project.

## The fixed core (unchanged in every project)

1. **Only Chris verifies sources and sets argument status.** Agents propose;
   Chris decides. — *Why:* judging what is true and what is backed is a
   human decision, not an AI's.
2. **Page numbers come only from Chris's Zotero highlights, never from an
   AI.** A page that looks unchecked is marked "page to confirm". — *Why:* a
   page a model remembers may not exist in the PDF; only the highlight proves
   it.
3. **Quotes are exact and in the original language; never invented or
   "fixed".** — *Why:* a quote that is not exact is a lie about what the
   source says.
4. **Every AI change and every commit names the model that made it.** —
   *Why:* so Chris always knows what an AI did and can check or re-run it.
5. **Agents never push or merge; Chris reviews and merges.** — *Why:* nothing
   enters a main branch without a human looking at it first.
6. **Agents stay inside their project; if a file is missing they stop and
   ask; no web access unless Chris allows it for that task.** — *Why:* work
   stays controlled, checkable and within the memory budget.

## Never

- In projects with a manuscript: change the manuscript's wording, except in a
  revision task Chris approved — and then the manuscript check must confirm
  nothing else changed.
- Edit the project's protected or generated files (the project's rules list
  them; the bibliography export comes from Zotero, never by hand).
- Write in another agent's signed lines, or in a task's **Objetivo** or
  **Decisión** (Chris's sections).
- Use a citation key that does not exist in the project's bibliography file.
- Push. Commit only on the branch named for the task (the project's task
  rules).

## Always

- Sign every line you add to a task's **Hallazgos**: the date and the model
  name, for example `2026-12-20 · Qwen 3.8 27B: …`.
- New argument cards arrive as `propuesto`; new source cards as
  `por-verificar`.
- In projects with a manuscript: if you touched anything near the manuscript,
  run the project's manuscript check against your branch and report the
  result.
- When unsure, stop and ask Chris. Say what you do not know instead of
  guessing.

## When you finish a task

1. Add your findings to the task file (**Hallazgos**, **Pendiente**).
2. Tell Chris, in English, what you changed (one line per file) and what is
   still open.
