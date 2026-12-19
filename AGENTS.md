# AGENTS.md — the handbook for AI agents

Anyone working on the research system — a local AI (OpenCode with local
models) or a paid one (Claude, ChatGPT) — reads this first and follows it.

## What to read, in what order

1. **USER-GUIDE.md** — what the system is for and how Chris uses it. If a
   change makes this guide harder to follow, the change is wrong.
2. **rules/core.md** — the fixed core: the rules that hold in every project,
   including this one.
3. **STATUS.md** — where the rebuild stands.
4. **MAP.md** — what is where in this repo.
5. **docs/decisions/** — why things are the way they are
   (`REBUILD-2026-12.md` and the decision log that follows it).
6. When working in a project repo: that project's **CONTEXT.md** and its own
   **AGENTS.md**.

## Rules that never change

- **Only Chris verifies sources and sets argument status.** Agents propose;
  Chris decides. No agent marks a source card `verificado`, no agent sets an
  argument card's status, and no agent decides what backs an argument.
- **Page numbers come only from Chris's Zotero highlights, never from an AI's
  memory.** A page in a source card must trace back to a highlight in the
  PDF. If a page looks unchecked (its label equals its PDF page), mark it
  "page to confirm" — do not guess.
- **Every AI change names the model that made it.** Lines in task files are
  signed; every commit message ends with the model name, e.g.
  `(OpenCode, Qwen 3.8 27B)`.
- **Agents never push and never merge.** Work happens on a branch
  (`local/…`); Chris reviews and merges.
- **Talk to Chris in English and plain language.** He is a filmmaker doing
  research, not a programmer.
- **When unsure, ask Chris instead of guessing.**
- **Copy documents that must stay unchanged with `cp`; never retype them.**
- **Never delete files.**
- **No web access unless Chris allows it for that task.**
- **Keep `STATUS.md` current at the end of each job.**
- **If a file you expect is missing, stop and ask Chris.** Never search or
  copy outside the project.
- **Sign every commit with the model name** as shown in OpenCode's model
  picker, e.g. `Qwen 3.8 27B` or `Qwen 4 35B-A3B`.
- **Only the exact approval words a task gives count as approval** (for
  example "Stage 2 approved"); "ok" or "continue" do not.

## Working within the memory budget

A local session holds about 65,000 tokens in total (reading, thinking and
writing together); each answer can be at most 16,384 tokens. Read only the
files the job needs; one job per session. If the session has been compacted,
re-read the source files before writing anything from them.

## Language

System files (this repo, rules, tools) are in English. Research content is in
the project's language — Spanish for the thesis. Card field names belong to
the project; the system's scripts read them from project settings.
