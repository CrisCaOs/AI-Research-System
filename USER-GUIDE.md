# AI Research System — User guide

Draft v0.1 · 2026-12-17 · written for Chris, from his side of the screen.
This is the first file of the `AI-Research-System` repo. Every other part of
the system exists to make what is described here work. If a technical change
makes this guide harder to follow, the change is wrong.

Marks: ✅ works today · 🟡 partly · ❌ not built yet

---

## 1. What the system is for

A research system for **writing based on arguments backed by sources that a
human (Chris) checks**. It works in both directions:

- **Verification mode:** you already have arguments (a manuscript, cards);
  the system helps you find and check the passages that support them.
- **Reading mode:** you read sources and mark passages; the system helps turn
  them into arguments and writing.

It works for big, long projects (a thesis) and small, short ones (a talk, an
article). It combines local AI models (free, private) for routine work with
paid AI (Claude, ChatGPT) for hard work. Its memory, rules and tools live in
GitHub repos, so no AI account holds the system, and a local AI can run it.

Rules that never change:
- Every claim can be traced: argument → source card → page in the PDF → Zotero item.
- Only you mark anything as verified or change an argument's status.
- Page numbers come from the PDF (your highlight), never from an AI's memory.
- Every AI line and commit names the model that wrote it.

Language: the system speaks English; research content is in the project's
language (Spanish for the thesis). Mixed language is acceptable.

---

## 2. Your tools — each has one job

You have **two homes**: **Obsidian** for research, **VS Code** for the system.
Everything else is a tool you open for one thing.

| Tool | Its one job | What you do there | State |
|---|---|---|---|
| **Zotero** (+ its PDF reader) | Sources and reading | Add books, read, **highlight**, check pages | ✅ Mac · 🟡 Windows (to check) |
| **NotebookLM** | Asking questions of your sources | "Where does this book talk about…?" → then go to the page in Zotero | ✅ manual |
| **Obsidian** | Thinking and writing (research home) | Read cards, see gaps, link, write | ✅ (colours to fix, §3) |
| **OpenCode** (browser) | Talking to the local AI | Give it routine jobs, ask it about the system | ✅ |
| **VS Code** | Reviewing and controlling (system home) | Review what AIs changed, accept/reject, press buttons for server actions; Claude Code for system work | 🟡 buttons ❌ |
| **GitHub** (browser/phone) | Sending a hard job to Claude or ChatGPT | Write an issue; answer comes back as a branch to review | ✅ (starting a run still needs terminal ❌) |
| Claude / ChatGPT in the browser | Conversation only | Thinking out loud. The system does not live here. | — |

**Both computers do the full job.** Mac and Windows each have Zotero,
Obsidian, VS Code and the project repos, so you can read, highlight, import,
write and review on either. Zotero sync carries the library and highlights;
Dropbox carries the PDFs; Git carries everything else. Two rules: `.bib`
export runs on one machine only (Mac), and sync Git before and after work.

Goal: **no terminal in daily work.** Server mode, starting a paid run,
fetching AI branches and syncing become VS Code buttons. ❌

---

## 3. Cards

Two kinds of card, two kinds of status.

**Argument card** (`Argumentos/`, the claim). Status is your judgement of its
support: `propuesto` → `sostenido` · `parcial` · `sin-fuente` · `contradicho` · `descartado`.

**Source card** (`Fichas/`, the passage from a book, with citekey and page).
Status: `por-verificar` → `verificado`. A card made from your own highlight
can be `verificado` at once, because you chose the passage on the page.

**What backs an argument** (new, to design in the rebuild ❌): not every claim
needs a book. Each argument card gets a property saying what backs it, e.g.
- `fuente` — needs a source (a claim about the world, other authors, history);
- `propio` — your own position or experience (backed by your reasoning and practice);
- `metodo` / `definicion` — method or definition of the thesis;
- not yet sorted.

**Colours** ❌ to fix:
- Today cards are coloured by `procedencia` (blue manuscript, green opening,
  yellow source). The colour groups live in Obsidian's per-computer settings
  (`.obsidian/`, not in Git) — that is why the Mac does not have the Windows
  colours.
- Wanted: colours also when a card is open, not only in the graph; a colour
  for "own position / experience".
- Plan: the system repo keeps the shared Obsidian settings (graph groups, a
  small style file that colours an open card by its properties) and installs
  them on each computer, so Mac and Windows always match.
- To decide: colour by what backs the argument, by status, or both.

---

## 4. Verification mode (the PhD now)

You have a manuscript and 419 argument cards. The work goes **book by book**,
chapter by chapter.

1. **Sort the cards** — the local AI proposes, for each card, what backs it
   (`fuente` / `propio` / …) and flags duplicates; you confirm or correct in
   Obsidian. Only `fuente` cards go on. ❌
2. **Book lists** — the system groups the `fuente` cards by the book they
   name, one list per book. Cards that name no book: ask NotebookLM across
   the whole collection which book to open. ❌
3. **A reading session per book** (you): ✅ tools exist
   - Zotero: check the book's entry is complete (once per book).
   - NotebookLM: paste that book's list; ask where each claim is discussed.
   - Zotero reader: go to each page, **highlight**, and type in the
     highlight's comment the card ID and how it relates:
     `A-0153 apoya` · `matiza` · `contradice`.
   - Check the page number on the highlight. If Zotero shows the PDF page
     instead of the printed one (common in scans), double-click it and type
     the printed page. The import marks any page that looks unchecked.
   - Something new and worth keeping, with no card yet: highlight with no ID.
4. **Highlights become source cards** in Obsidian — citekey, page, link back
   to the PDF, joined to the argument card. Highlights without an ID become
   new cards to sort. You press **Import highlights** (VS Code button, on
   whichever computer you are at, with Zotero open). ❌ (being tested)
5. **Argument status** (you): read the backlinks, set `sostenido` / `parcial`
   / `sin-fuente` / `contradicho` / `descartado`.
6. **Revise the manuscript, chapter by chapter** — not a rewrite: ❌
   - `sostenido`: the paragraph stays; the citation (citekey + page) is added.
     Local AI proposes.
   - `parcial` / `sin-fuente` / `contradicho`: a revision is proposed,
     elaborating and sharpening the argument (paid AI, in your voice, `VOZ.md`).
   - You accept or reject each change in VS Code; a check confirms nothing
     else in the manuscript changed (✅ `verificar_manuscrito.py`).

## 5. Reading mode (new projects, new chapters)

1. Read and highlight in Zotero (NotebookLM to guide you).
2. Highlights become source cards in Obsidian. ❌
3. The local AI suggests which argument cards each passage relates to, or
   drafts new argument cards. You accept or reject the links. ❌
4. You order the arguments (Obsidian; a canvas or an outline).
5. AI drafts the text from your ordered arguments; you revise. ❌

Both modes happen together: while verifying, you will find new passages.

---

## 6. Working with the AIs

| Kind of work | Who | How you start it | How it comes back |
|---|---|---|---|
| Sorting, card bookkeeping, links, citations, checks, status files, answering "where/how" about the system | Local AI | A task in OpenCode | A branch, reviewed in VS Code |
| Critique, argument, prose, revisions in your voice, anything hard | Claude / ChatGPT | A GitHub issue | A branch, reviewed in VS Code |
| Finding where a book discusses something | NotebookLM | You ask | You go to the page |
| Counting, checking formats and links | Scripts (no AI) | Automatic / a button | A report |
| System design, new problems, risky changes | Claude Code (paid) | VS Code | Changes to review |

Every job is a task file in the project (`Tareas/`): what you want
(Objetivo), the plan and your decision, what each AI found (signed).
Results never land directly: you review and merge.

### Working with OpenCode (local AI)

- Start each job in a **new session**; give the whole task in one message.
- **Is it working?** While it works, the send button turns into a square;
  when it is done, it turns back into an arrow. The circle at the top right
  is the memory meter, not an activity sign.
- **If it stops without an answer:** export the session and send it to Claude
  for a look. "length" in the export means an answer hit the size cap.
- **Permission prompts:** everyday safe commands are allowed in
  `opencode.json`; it asks only for unusual ones. Click **Deny** for any
  command that mentions a path outside the project (for example `/` or
  another repo). Never allowed: push, delete.
- **Approving a stage:** use the exact words the task asks for.
- **Models so far:** Qwen 3.8 27B is the careful writer (slower, thinks at
  length); Qwen 4 35B-A3B is fast and good for small jobs.
- **Reviewing its work on the Mac:** in Terminal, in the repo folder,
  `git fetch agent`, then `git merge --no-commit --no-ff agent/local/<branch>`;
  review in VS Code; anything found in review is fixed on the same branch
  before merging — never merge with known leftovers; commit and Sync. Its next
  job pulls the result.

## 7. A session

Start: ❌ buttons
1. Server on; research mode (models).
2. Sync: pull the latest on the machine you use.

Work: research in Obsidian / Zotero / NotebookLM; jobs to the AIs.

End:
1. Commit your changes (VS Code).
2. Fetch and review AI branches; merge what you accept.
3. The local AI updates the project's status file.
4. Server back to filmmaking if needed.

## 8. Big and small projects

Every project = one repo made from the system's project template, plus one
Zotero collection that exports its own `.bib`. A small project (talk, article)
uses a light template: no manuscript machinery, same cards and same rules. ❌

## 9. Where to look

- Where the system stands: `STATUS.md` in the system repo ✅
- Where a project stands: its `CONTEXT.md`
- What is where: `MAP.md` and `docs/INVENTORY.md` in the system repo ✅
- Why things are the way they are: the decision log, `docs/decisions/` in the
  system repo ✅
