# WORKFLOW — how Chris and the AIs work on this repo

> The process, from the human side. Written for Chris, and for any AI working
> here so it knows how tasks move through this repo.
> Works the same on the Mac and on Windows.
> Server address (Tailscale, works at home and away): `100.69.235.22`
>
> **Editing rule:** this file changes only when the process changes. Any AI may
> propose edits; Chris approves them. Current working state lives in
> `SYSTEM/CONTEXT.md`, not here.

---

## Part 1 — The loop (every task)

**1. Save your latest work to GitHub.**
The AIs work from GitHub's version, not from your computer.
In VS Code: Source Control → write a message → **Commit** → **Sync**.
*(Skip if you changed nothing.)*

**2. Create the task on GitHub.**
The issue is the work order; the labels are its rules.
GitHub website → `cine-ia-doctorado` → Issues → New issue. Write the task, add labels:

| Label | Choose one |
|---|---|
| Who works | `ai:claude` or `ai:openai` |
| What kind | `mode:review` (answers as a comment) or `mode:proposal` (writes files) |
| Internet | `web:off` (normal) or `web:verify` (may check sources online) |

Never use `delivery:files`. Note the issue number (**N**).

**3. Connect to the server.**
Open the Mac Terminal (on Windows: PowerShell).
```
ssh caos@100.69.235.22
```
The line now starts with `caos@caos-ubuntu`: you are on the server.

**4. Run the task.**
```
research-run cine N
```
Wait until it says `review completed successfully`.
- **mode:review** → done. Read the answer as a comment on the GitHub issue. Skip to step 7.
- **mode:proposal** → it also says `local branch: proposal/issue-N-claude` (or `-openai`). Continue.

Type `exit` to leave the server.

**5. Bring the proposal to your computer.**
In the Mac Terminal (or PowerShell), go to the thesis folder and lay the proposal over it:
```
cd ~/Documents/GitHub/cine-ia-doctorado
git fetch server
git merge --no-commit --no-ff server/proposal/issue-N-claude
```
(Use `issue-N-openai` if it was OpenAI.) The AI's files now appear in your folders, **not committed**.

**6. Decide, in VS Code.**
Source Control panel → click a file → red/green comparison with your version.
- **Keep everything:** write a message (e.g. `Acepto propuesta #N`) → **Commit** → **Sync**.
- **Drop one file:** right-click it → Unstage Changes → right-click again → Discard Changes. Then Commit + Sync the rest.
- **Drop everything:** in the terminal: `git merge --abort`

**7. Close the issue** on the GitHub website.

> **Golden rule:** always stay on `main`. Never use VS Code's branch picker
> (bottom-left). Switching branches in the middle of steps 5–6 breaks the review.

---

## Part 2 — What each step is for

- **Why Sync first (1):** the server copies the thesis from GitHub. If your latest
  canon is only on your laptop, the AI works on an old version.
- **Why issues (2):** GitHub keeps every task and answer in one place, visible from
  any computer or the phone. Labels tell the orchestrator who works and how.
- **Why no update step (4):** `research-run` first pulls the latest version from
  GitHub into the server's copy, then refreshes the AIs' locked copies from it.
  That's why step 1 (Sync) matters.
- **Why the AI can't touch the thesis:** it works in a locked copy on the server.
  Its result waits there as a "proposal branch" until you bring it over (5) and
  accept it (6). Nothing enters the thesis without your Commit.
- **Why `--no-commit` (5):** it shows you the proposal inside your own folders
  without accepting it, so you can compare and choose file by file.
- **Mac Terminal vs. VS Code terminal:** the same thing. VS Code's just opens
  already inside the project folder (no `cd` needed). Use whichever you prefer.
- **Which computer am I on?** Read the start of the terminal line:
  `…@ChrisCaOss-MacBook-Pro` = Mac · `…@caos-ubuntu` = server.

---

## Part 3 — Coming back after a break (days or weeks)

1. Turn on the server; check Tailscale is on on your computer.
2. In VS Code on the computer you'll use: **Sync** (gets work done on the other machine).
3. Read `CONTEXT.md` (or ask any AI to read it and tell you where things stand).
4. Check both AIs are still logged in (on the server):
   ```
   sudo -u claude-runner /usr/local/bin/caos-claude-stateless \
     --workspace /srv/ai-workspaces/claude/cine-ia-doctorado \
     -p "Responde solo: hola" --permission-mode plan

   sudo -u ai-runner bash -c 'cd /srv/ai-workspaces/openai/cine-ia-doctorado && \
     /home/ai-runner/.local/bin/codex exec --sandbox read-only "Responde solo: hola"'
   ```
   Both should answer **hola**. If one fails, see Part 4.

**Two computers rule:** Sync when you start, Sync when you finish.

---

## Part 4 — When something goes wrong

**"review failed; task remains retryable"** — read the real reason (on the server).
Don't run `research-run` again first: each run rebuilds the AI's work folder.
```
cd /opt/ai-orchestrator
.venv/bin/python - <<'EOF'
import sqlite3
c = sqlite3.connect('/var/lib/caos-ai-orchestrator/state.db')
q = ("SELECT last_error FROM tasks "
     "WHERE repository = 'cine-ia-doctorado' AND github_issue = N")
for (e,) in c.execute(q):
    print(e)
EOF
```

**"OAuth session expired" (Claude logged out)** — on the server:
```
sudo -u claude-runner -i
~/.local/bin/claude
```
Type `/login`, open the link in your browser, paste the code back, `/exit`, then `exit`.
Copy the link **whole**: maximize the window first; if it breaks, paste it into a
blank file, remove spaces and line breaks, then open it.

**Computer can't reach the server ("Operation timed out")** — check the server is
on and Tailscale is on, then: `ping -c 3 100.69.235.22` (Windows: `ping 100.69.235.22`).

**`git merge --abort` says there is no merge** — run `git status` to see leftovers.
- New stray file: `git rm -f path/to/file`
- Changed file back to normal: `git restore --staged --worktree path/to/file`

Goal: `git status` says *nothing to commit, working tree clean*.

---

## Part 5 — One-time setup per computer

Done on the Mac. To do on each Windows desktop (check-up pending):
1. Git and VS Code installed; VS Code signed into GitHub.
2. Git identity:
   ```
   git config --global user.name "CrisCaOs"
   git config --global user.email "84405987+CrisCaOs@users.noreply.github.com"
   ```
3. Clone `cine-ia-doctorado` (VS Code: Git: Clone).
4. SSH key that reaches the server, then in the thesis folder:
   ```
   git remote add server ssh://caos@100.69.235.22/srv/projects/cine-ia-doctorado
   ```
   On the Mac, switch the existing link to the Tailscale address once:
   ```
   git remote set-url server ssh://caos@100.69.235.22/srv/projects/cine-ia-doctorado
   ```
5. **Obsidian** (cards, see `SYSTEM/FICHAS.md`): open the thesis folder as a
   vault (*Open folder as vault*). Then in Obsidian → Settings:
   - Files and links → **Automatically update internal links**: on (renaming a
     card fixes every link to it).
   - Files and links → **Excluded files**: add `Historial` (hidden from
     search and graph, not deleted).
   - Core plugins → **Templates**: on. Templates → **Template folder
     location**: `Plantillas`.
   - Colours (FICHAS §3, `procedencia`): open the **Graph view** → its settings
     (gear) → **Groups** → *New group*, three times: `[procedencia:manuscrito]`
     blue, `[procedencia:fuente]` yellow, `[procedencia:apertura]` green.
     Optional: the community plugin **Supercharged Links** colours card names
     in the sidebar, links and backlinks the same way. Canvas cards are
     coloured by hand (right-click → colour), or automatically when a map is
     generated by an AI or a script.
     In the graph's **Filters** search box: `-path:Plantillas`, so the
     templates don't show as cards.
   Obsidian's own settings folder (`.obsidian/`) is not in Git, so this is
   done once on each computer.
6. **Zotero**: Settings → Advanced → **Linked Attachment Base Directory** =
   this computer's `Dropbox/Library Books` folder. Install **Better BibTeX**
   (Tools → Plugins → gear → Install Plugin From File, the `.xpi` from
   github.com/retorquere/zotero-better-bibtex/releases); citation key formula
   `auth.lower + year`; "Regenerate citation key when item changes" off.
   Done on the Mac 2026-12-06.
7. **Bibliography export — Mac only:** in Zotero, right-click the `Tesis`
   collection → Export Collection… → **Better BibLaTeX**, tick **Keep
   updated** → save as `Bibliografia/tesis.bib` in the thesis folder. Never set
   up this export on a second computer.

---

## Part 6 — Cards (fichas)

What the cards are and their rules: `SYSTEM/FICHAS.md`. This part is the
day-to-day.

**A. Making a card yourself** (from your reading, or a passage NotebookLM
pointed you to):
1. In Obsidian, right-click `Fichas/` (or `Argumentos/`) → **New note**, and
   name it (`F-chion1994-03`, or the next free number: `A-0021 …`).
2. **Cmd + P** → *Templates: Insert template* → choose the card type.
3. Fill it in. For a source card: open the PDF from Zotero, copy the quote
   exactly, write the **printed** page in `pagina` and the PDF's page in
   `pagina_pdf`. A card you checked yourself can go straight to
   `estado: verificado`.
4. Under `## Relación`, type `[[` and pick the argument card.

The three AI tasks below use the usual loop (Part 1) with `ai:claude`,
`mode:proposal`, `web:off`. One AI per task: two AIs would give the same
names and collide. **Claude cannot delete or rename files** in proposal mode
(it only reads, edits and writes); a "rename" by Claude leaves the old file
behind. Give tasks that delete, move or rename files to OpenAI, or remove the
old files by hand during the review (`git rm -f "<pattern>"`, as in #21). After bringing a proposal over (Part 1 step 5), and
before accepting it, run the check on the **server** (FICHAS §9):
```
cd /srv/projects/cine-ia-doctorado
python3 SYSTEM/tools/verificar_manuscrito.py main proposal/issue-N-claude
cd ~
```
It must print `OK: same … words, in the same order.` Anything else: do not
accept; tell Claude (or redo the issue).

**B0. Split the manuscript into section files** (once; FICHAS §9). Issue:

> Tarea: dividir el manuscrito en secciones. Lee `SYSTEM/FICHAS.md` §9.
> Divide cada archivo de `Manuscrito/` (introducción y capítulos 1 a 3) en
> un archivo por sección `##`, más un archivo `apertura-…` para el texto
> anterior a la primera sección de cada capítulo, con los nombres y el
> formato que pide §9. Quita el número de los encabezados de sección
> (`## 2.6. El cine…` → `## El cine…`) y elimina los cuatro archivos
> originales. Crea `Manuscrito/ORDEN.md` con un encabezado `##` por capítulo
> (su título tal como está, con número) y debajo un enlace por sección, en
> el orden actual. No cambies ni una palabra del texto. En las fichas de
> `Argumentos/`, cambia `origen` al archivo de la sección correspondiente.
> No modifiques nada más.

**B1. Paragraph markers, and the 20 existing cards** (once; FICHAS §3, §8).
Issue:

> Tarea: marcas de párrafo. Lee `SYSTEM/FICHAS.md` §3 y §8. En todos los
> archivos de `Manuscrito/` salvo `ORDEN.md`, añade al final de cada
> párrafo, elemento de lista y párrafo citado su marca aleatoria
> (`^k3f9q2`), única en todo el manuscrito. No cambies ni una palabra del
> texto. Después, renombra las fichas de `Argumentos/` de `A-2.6-01…` a
> `A-0001…` en el mismo orden, conservando las palabras del nombre; añade a
> cada una la propiedad `procedencia: manuscrito`; y añade
> a cada una, debajo de la afirmación, la línea `En el texto:` con el enlace
> al párrafo (o párrafos) donde se hace la afirmación, por ejemplo
> `[[el-cine-como-experiencia-mental#^k3f9q2]]`. No modifiques nada más.

**B. Argument cards for a section** (after B1; one section per issue, or a
few short ones together). The planned issues, with their texts ready to
paste, are in `Historial/Materiales/PLAN-FICHAS-ARGUMENTO.md`. Issue, adapted
to the sections:

> Tarea: fichas de argumento. Lee `SYSTEM/FICHAS.md` (§3 y §8) y
> `Manuscrito/que-se-entiende-por-imagen-cinematografica.md`. Escribe en
> `Argumentos/` una ficha de argumento por cada afirmación de esa sección,
> con la plantilla `Plantillas/argumento.md`: `estado: propuesto`, `origen`
> con el archivo, `procedencia: manuscrito` (o `apertura` si el archivo
> empieza por `apertura-`), `propuesta_por` con tu nombre, la afirmación tal como la
> sostiene el texto, la línea `En el texto:` con el enlace a su párrafo
> (`[[que-se-entiende-por-imagen-cinematografica#^k3f9q2]]`), y en «Fuentes
> propuestas» las fuentes que el texto o `Canonicos/REFERENCIAS.md` proponen
> para ella. Numera las fichas a partir del primer número libre en
> `Argumentos/` (`A-0021`, `A-0022`…) y añade unas palabras de la
> afirmación. Si una afirmación ya tiene ficha, no la repitas: añade a esa
> ficha el enlace al nuevo párrafo en `En el texto:`. Una afirmación por
> ficha. No modifiques ningún otro archivo.

Review it as in Part 1 steps 5–6, in Obsidian or VS Code: keep, merge, split,
reword or delete claims before you commit — or accept them all and adjust
later; they stay `propuesto` until you decide. (Card tasks don't touch
`Manuscrito/`, so the server check should simply say OK.)

**C. Asking an AI for source cards from a source** — NOT available yet; needs
the server extraction step (orchestrator `docs/CARDS_PIPELINE.md`). This part
will be completed when it exists.

**D. Verifying a card** (AI cards always arrive `por-verificar`): open the PDF
at `pagina_pdf`, check that the quote is exact, that it means what the card
says in context, and the printed page. Then set `estado: verificado` and fill
`pagina` if it was empty, or `rechazado`.

**E. Updating a claim:** open the argument card and look at its **backlinks**
(bottom right). From the verified source cards there, set its `estado`:
`sostenido`, `parcial`, `contradicho`, `sin-fuente`, or `descartado`.

**F. Maps:** in `Mapas/`, one canvas per chapter. Drag argument cards in order,
source cards beside them, text cards for gaps. Commit maps like any file.

**Two computers rule still applies:** Sync when you start, Sync when you finish.
Obsidian shows whatever is in the folder, so after a Sync the new cards appear
by themselves.
