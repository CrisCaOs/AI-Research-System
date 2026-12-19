# Core rules — fixed in every project

These rules are the fixed core. Every project keeps them unchanged. A project
may **add** rules to these, but it never **removes or weakens** them.

1. **Only Chris verifies sources and sets argument status.** Agents propose;
   Chris decides. — *Why:* judging what is true and what is backed is a human
   decision, not an AI's.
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
