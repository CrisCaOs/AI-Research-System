# Workflow — how Chris and the AIs work on a project

The day-to-day process for a project: how work gets done, how it gets
reviewed, and how things are set up. It works the same on the Mac and on
Windows. The thesis (`cine-ia-doctorado`) is the example project; its own
values (server, alias, folders, check commands) are listed at the end.

Editing rule: this is the process, so it only changes when the process
changes. An AI proposes a change, Chris decides (see `projects.md`,
procedure B). The working state of a project never goes here — it goes in
that project's `CONTEXT.md`.

## Part 1 — the loop

Which kind of job goes where:

- **Local AI (OpenCode)** — the routine, well-defined work: making cards,
  mechanical edits, bookkeeping, running the checks. It runs on the server,
  as its own limited user, in its own copy (clone) of the project. You reach
  it in the browser, through a private tunnel.
- **Paid AI (Claude or ChatGPT, through the orchestrator)** — the hard work:
  critique, argument, prose. It works on the server too, in a separate locked
  copy.

The label scheme below belongs to the paid-AI route only.

### Route a — the local AI (OpenCode)

1. **Save the latest work to GitHub** (Commit + Sync). Skip if there is
   nothing to commit.
2. **In the browser, in the project's OpenCode, open a new session** and give
   it the whole task in one message. One task per session.
3. **The AI works in its own clone, on a branch of it, and commits there.**
   It never pushes.
4. Chris: in the project folder,
   `git fetch agent` + `git merge --no-commit --no-ff agent/<branch>`.
5. **Review it in VS Code**: red and green, file by file. Keep it, fix it
   (on the same branch, before you commit), or drop it. To drop one file:
   right-click → *Unstage Changes* → right-click → *Discard Changes*. To drop
   everything: `git merge --abort`.
6. **Commit and Sync.**

### Route b — the paid AIs (orchestrator)

1. **Save the latest work to GitHub** (Commit + Sync). Skip if there is
   nothing to commit.
2. **Make a GitHub issue** and give it its labels:

   | Label | What it means | Values |
   |---|---|---|
   | `ai:` | which AI does the work | `ai:claude`, `ai:openai` |
   | `mode:` | what it does | `mode:review` (reads and answers, no branch) · `mode:proposal` (works and proposes a branch) |
    | `web:` | may it use the internet | `web:off` (the default) · `web:verify` (it may check sources online) |
3. **On the server:** `ssh` in, go to the project's server folder, and run
   `research-run <alias> <N>` (N = the issue number). Wait for `review
   completed successfully`.
   - `mode:review`: the answer comes back as a comment on the issue. Read it;
     there is nothing to merge.
   - `mode:proposal`: the AI's work comes back as a branch on the server
     (named in the output).
4. Chris: in the project folder, `git fetch server` +
   `git merge --no-commit --no-ff server/<branch>`.
5. **Review it in VS Code** exactly as in route a.
6. **Close the issue.**

### The golden rule

**Stay on `main`.** The AI's work always arrives as a branch. You merge it
with `--no-commit`, look, and only then commit. You never switch to the AI's
branch and never use the branch picker.

**Projects with a manuscript:** before you commit a proposal that touched
the manuscript, run the project's manuscript check (the command is in the
project's settings, e.g. at the end of this file). It must say the manuscript
is the same as before, word for word.

## Part 2 — what each step is for

- **Sync first.** The AI works from what is on GitHub. If your latest work
  is not pushed, the AI works from an old version.
- **One task per session / one issue per run.** The AI gets the whole job in
  one message, so it does not half-remember the rest.
- **Why there is no update step (route b).** `research-run` pulls the latest
  from GitHub first. You sync, and that is the update.
- **Why the AIs cannot touch the project.** Both AIs work on the server, in
  their own copies — the local AI in its own clone, the paid AIs in the
  locked copy — and each only on a branch of that copy. The result waits as
  a branch until you bring it over and accept it.
- **Why `--no-commit`.** It puts the AI's work inside your own folders so you
  can read it in VS Code, without accepting it yet.
- **Terminal or VS Code terminal — the same thing.** The VS Code terminal
  just opens already inside the project folder (no `cd` needed), so use
  whichever you like.

## Part 3 — after a break (a day, a week, a month)

1. **Turn the server on, in research mode** (both routes: the local models
   only answer in research mode), and make sure Tailscale is up.
2. **(Route a)** Open the tunnel in a terminal tab (it prints nothing; leave
   it open), then open OpenCode in the browser. The exact lines are in the
   project's settings.
3. **Sync** in VS Code (Commit + Sync) — it picks up work done on the other
   computer.
4. **Read `CONTEXT.md`** — or open a new session and ask an AI to read it and
   tell you where things stand.
5. **(Route b)** Check the paid AIs are still logged in on the server; a
   one-word test on each (in the project's settings). If one fails, Part 4.

**The two-computers rule.** Work on one computer at a time. At the start and
at the end of a session, Commit + Sync, so the other computer starts clean.

## Part 4 — when something goes wrong

- **"review failed; task remains retryable" (route b).** Read the real reason
  in the orchestrator's state before running it again — do not just retry:
  each run rebuilds the AI's work folder. (The exact query is in the
  project's settings.)
- **A paid-AI session expired (route b).** Log in again on the server.
  (The procedure is in the project's settings.)
- **The server is not reachable.** Check the server is on and Tailscale is
  up; then `ping` the server from the laptop.
- **`git merge --abort` says there is no merge (either route).** The merge
  already finished. `git status` to see what is left, `git rm -f` the stray
  new files, `git restore --staged --worktree` the changed ones. The goal is
  a clean tree.

## Part 5 — one-time set-up, per computer

Do this once on each computer.

1. **Install Git and VS Code;** sign in to GitHub inside VS Code.
2. **Set your Git identity** (global `user.name` and `user.email`).
3. **Clone the project's repo.**
4. **Add the remotes the project needs** (the server's copy for route b; the
   agent's clone for route a), on each computer.
5. **Obsidian:** open the project folder as a vault. In Settings: auto-update
   internal links; exclude the project's history folder; turn the Templates
   plugin on and point it at the project's templates folder; in the graph,
   add a group per card origin and keep the templates folder out of the
   graph. `.obsidian/` is not in Git, so this is done once per computer.
6. **Zotero:** set the linked-attachments base directory; install Better
   BibTeX and set its citation-key formula; turn "regenerate citation key"
   off; and in Settings → Advanced, tick **"Allow other applications on this
   computer to communicate with Zotero"** — the Zotero highlight import needs
   it.
7. **The bibliography export, on one machine only:** in Zotero, right-click
   the project's collection → Export Collection → format Better BibLaTeX,
   tick *Keep updated*, and save it as the project's `.bib`. Never set this
   up on a second machine — the export comes from one place.

## Part 6 — cards, the day-to-day

The card rules live in the project's card-rules file (the base version is
`rules/cards.md` in this repo; for the thesis it is `SYSTEM/FICHAS.md`). This
part is just the routine around them.

- **A — make cards yourself.** New note in the project's card folder with its
  naming scheme, insert the project's template, fill it in. A source card:
  open the PDF from Zotero, copy the quote exactly, and write the printed
  page and the PDF page. A card you check yourself may go straight to
  *verified*. Link the argument card in its relation section.
  One AI per card-production task — two AIs making cards in the same folder
  give them the same names.
- **D — verify the AI's cards.** They arrive as *to verify*. For each: the
  PDF at the stated PDF-page field, the quote exact, the quote says what the
  card says in context, the printed page. Then *verified* (and the printed
  page) or *rejected*.
- **E — update an argument's status.** Open the argument card, look at the
  backlinks, and set its status from the verified source cards that reach it
  (supported, partly supported, contradicted, no source yet, or discarded).
- **F — the maps (projects with maps).** One canvas per chapter or section.
  Drag the argument cards in order, the source cards beside their arguments,
  a text card for a gap to fill. Save the map in the project and commit it
  like any other file.

The two-computers rule still applies; Obsidian shows the folder, so the cards
appear on the other computer after you Sync.

## Thesis settings (example project)

- Repo `cine-ia-doctorado`. Tailscale server `100.69.235.22`; orchestrator
  alias `cine`; server folder `/srv/projects/cine-ia-doctorado`;
  `git remote server` = `ssh://caos@100.69.235.22/srv/projects/cine-ia-doctorado`;
  `git remote agent` = `ssh://caos@100.69.235.22/home/research-agent/cine-ia-doctorado`
  (research-agent's clone — `git fetch agent`); `ssh caos@100.69.235.22`.
- **Server mode:** the 4090 does one thing at a time. Research mode (local
  models on, ComfyUI off): `sudo comfy-switch models`; back to filmmaking:
  `sudo comfy-switch official`; what is running now: `sudo comfy-switch
  status`. The mode you switch to is the one the server boots in.
- **Route a:** OpenCode runs on the server as user `research-agent` (its
  clone: `/home/research-agent/cine-ia-doctorado`), as the service
  `opencode-web`. From the Mac: a tunnel tab
  `ssh -N -L 4096:127.0.0.1:4096 caos-ubuntu-remote` (prints nothing; leave
  it open), then the browser `http://localhost:4096`, user `opencode`,
  password from the password manager.
- **Route b:** `research-run cine <N>`; proposal branches
  `proposal/issue-N-claude` or `proposal/issue-N-openai`; labels `ai:claude`
  · `ai:openai`, `mode:review` · `mode:proposal`, `web:off` · `web:verify`.
- **Part 3, login test** (on the server; both should answer `hola`; if one
  fails, Part 4):
  ```
  sudo -u claude-runner /usr/local/bin/caos-claude-stateless \
    --workspace /srv/ai-workspaces/claude/cine-ia-doctorado \
    -p "Responde solo: hola" --permission-mode plan

  sudo -u ai-runner bash -c 'cd /srv/ai-workspaces/openai/cine-ia-doctorado && \
    /home/ai-runner/.local/bin/codex exec --sandbox read-only "Responde solo: hola"'
  ```
- **Part 4, exact:** the real error is in the orchestrator state,
  `sqlite3 /var/lib/caos-ai-orchestrator/state.db` (`last_error` of the
  task). Claude session expired: `sudo -u claude-runner -i`,
  `~/.local/bin/claude`, `/login` (open the link in the browser, paste the
  code back, `/exit`, then `exit`); copy the link whole — if it looks broken,
  paste it into a blank file and remove the spaces and line breaks.
- **Folders:** `Fichas/` (source cards `F-<citekey>-<nn>`), `Argumentos/`
  (`A-<nnnn>`), templates in `Plantillas/`, history in `Historial/`,
  manuscript in `Manuscrito/` (one file per section, `ORDEN.md`, paragraph
  markers `^xxxxxx`).
- **Manuscript check (before committing a proposal that touched
  `Manuscrito/`):** on the server,
  `python3 SYSTEM/tools/verificar_manuscrito.py main proposal/issue-N-<ai>` —
  it must print `OK: same … words, in the same order.`
- **Card rules:** `SYSTEM/FICHAS.md`. Part 6 names in the thesis: source-card
  status `por-verificar · verificado · rechazado`; printed page `pagina`,
  PDF page `pagina_pdf`; relation section `## Relación`; argument status
  `estado`: `sostenido · parcial · contradicho · sin-fuente · descartado`.
  Graph colour by `procedencia`: `manuscrito` blue, `fuente` yellow,
  `apertura` green.
- **Zotero:** base directory `Dropbox/Library Books`; citation keys
  `auth.lower + year`; the `1_Tesis` collection exports to
  `Bibliografia/tesis.bib`, on the Mac only.
- **One-off tasks** 6B0, 6B1 and 6B, and the paid-AI limit that Claude
  cannot delete or rename in proposal mode, stay in the thesis's own
  `SYSTEM/WORKFLOW.md`.
