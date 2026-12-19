# How rules work between the system and its projects (2026-12-19)

Decided by Chris on 2026-12-19. Written down by OpenCode (Qwen 3.8 27B).

- **The system keeps the base rules**: the best current version of the rules,
  and the starting point for new projects (this repo's `rules/`).
- **A new project starts with a copy of the base rules.** From then on the
  rules are the project's own: it may keep them or adapt them to its needs.
- **When the base rules improve, existing projects are not changed
  automatically.** Each project may stay as it is, or deliberately adopt some
  improvements; that is a choice, not a duty.
- **A small fixed core of rules stays unchanged in every project** (see
  `rules/core.md`).
- **Each project keeps a rules record**: which version (date) of the base it
  started from, and every change it made to its rules, one line each, with the
  reason.
- **No automatic sync script and no "do not edit" copies.** Copying happens
  once, when a project is created. Reason: rules may differ per project, and a
  project halfway through should not have its rules change under it.
- **The thesis (`cine-ia-doctorado`) keeps its existing rules**; the base
  rules were made from them. It only gets a rules record.
- **Earlier ideas that were considered and dropped:** managed copies updated
  by a script (on demand, or each time a folder is opened in VS Code), and
  giving agents read access to this repo from inside a project.
