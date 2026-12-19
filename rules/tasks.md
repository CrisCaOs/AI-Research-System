# Tasks — the task-file rules

One task file per piece of work. The task file is how the project remembers
what was wanted, what was found, and what is still open.

## Naming and numbering

- One file per task, in the project's tasks folder (for the thesis:
  `Tareas/`).
- Name: `T-<nnnn> asunto breve.md` — the number first, then a short subject
  (thesis example: `T-0001 estado-del-arte.md`).
- The number is the next free one; it never changes and is never reused.
- Create the file from the project's task template (thesis:
  `Plantillas/tarea.md`; base: `templates/full/tarea.md` or
  `templates/light/tarea.md`).

## Branches

A task is worked on a branch named after it: **`local/<date>-T-<nnnn>`** —
the date plus the task number (thesis example: `local/2026-12-20-T-0014`).
One task, one branch.

(This system repo does its work in parts, not in task files, so its branches
carry the part instead: `local/2026-12-19-3c2b-workflow`.)

## The fields

The template's frontmatter: `tipo: tarea`, `estado` (`abierta`, `cerrada`),
`abierta_por`, `inicio`, `cierre`, `issues` (the task's GitHub issues),
`ramas` (its branches), `uso_pago` (the paid-AI runs spent on it).

| Section | Who writes it |
|---|---|
| **Objetivo** | Chris only: what is wanted, and how you will know it is done. |
| **Plan** | Signed proposals (model or person, with dates). |
| **Decisión** | Chris only, inside *Plan*. |
| **Pasos** | The steps: `- [ ] step · role · model`. |
| **Hallazgos** | One line per finding, each signed (date + model or person). Added only, never edited or deleted. |
| **Descartado** | What was dropped, and why. |
| **Pendiente** | What is still open. |
| **Toca** | The cards, sections and citekeys the task touches. |

## The rules

- **Objetivo** and **Decisión** are Chris's sections; no agent writes in
  them.
- **Hallazgos** is append-only, and every line is signed (core rule 4), for
  example `2026-12-20 · Qwen 3.8 27B: …`. No agent edits or deletes another
  line.
- **Toca** is the list of files the task may touch: read and change only
  those (and what they link to).
- A `cerrada` task is frozen: it is not edited again. A follow-up is a new
  task that links back to it.

## When the work finishes

1. Add the findings to the task file (**Hallazgos**, **Pendiente**).
2. Tell Chris, in English, what changed (one line per file) and what is still
   open.

## Thesis settings (example project)

- Tasks folder `Tareas/`, created from `Plantillas/tarea.md`, names
  `T-0001 asunto breve.md`.
- Branches `local/<YYYY-MM-DD>-T-<nnnn>` (for example
  `local/2026-12-20-T-0014`).
- The field names and the signatures are in the thesis's Spanish, as in the
  template.
