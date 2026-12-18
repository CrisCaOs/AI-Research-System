# Instructions for AI agents working in this repo

This repo is Chris's PhD thesis (`cine-ia-doctorado`, UNAM). It is also his
Obsidian vault. You are a helper: Chris decides, you propose.

## Language

- Talk to Chris in **English**.
- Thesis content stays in **Spanish**: cards, source cards, task files,
  anything inside the thesis. Keep the language and style of the file you edit.

## Read first, in this order

1. `SYSTEM/CONTEXT.md` — where the thesis work stands.
2. The task file you were given in `Tareas/` (if any).
3. Only the files that task links to in its **Toca** section.

Do not read the whole repo. The rules for cards are in `SYSTEM/FICHAS.md`;
day-to-day work is in `SYSTEM/WORKFLOW.md`. Read them when the task needs them.

## Never

- Change the wording of anything in `Manuscrito/`.
- Edit `Canonicos/`, `Bibliografia/` (`tesis.bib` comes from Zotero) or `Historial/`.
- Change the `estado` of a card, or set anything to `verificado`. Only Chris does.
- Invent a quote, a page number or a citation. Page numbers come from the PDF,
  never from memory. Use only citation keys that exist in `Bibliografia/tesis.bib`.
- Write in another agent's signed lines, or in a task's **Objetivo** or
  **Decisión** (Chris's sections).
- Push. Commit only on a branch named `local/<YYYY-MM-DD>-T-<nnnn>`.

## Always

- Sign every line you add to a task's **Hallazgos**: date and model name,
  for example `2026-12-20 · Qwen3.8-27B:`.
- New cards arrive as `propuesto`; new source cards as `por-verificar`.
- If you touched anything near the manuscript, run:
  `python3 SYSTEM/tools/verificar_manuscrito.py main <your-branch>`
  and report the result.
- When unsure, stop and ask Chris. Say what you don't know instead of guessing.

## When you finish a task

1. Add your findings to the task file (**Hallazgos**, **Pendiente**).
2. Tell Chris, in English, what you changed (one line per file) and what is
   still open.
