# Rebuild by OpenCode with local models (2026-12-18)

Decided by Chris on 2026-12-18. This entry updates the rebuild decisions in
`REBUILD-2026-12.md` (decision 2, the rebuild tool) and settles the open
question of the server repo name (§6). Written down by OpenCode
(Qwen4-35B-A3B-UD-IQ4_XS).

- **The rebuild is done by OpenCode with local models on the server** (user
  `research-agent`), not by agent software on Chris's computers. Chris prefers
  not to install AI agent software (Claude Code, desktop apps) on his Mac or
  Windows; when an agent touches files, it is fenced to one folder.
- **research-agent's GitHub key stays read-only:** agents never push; Chris
  fetches their branches, reviews and pushes. Reason: on a free GitHub
  account, branch protection is not enforced on private repos, so a key that
  can push could write straight to main.
- **Web access for agents is off for the rebuild;** later, research tasks may
  get "ask each time".
- **Claude in the browser** plans, writes the task for each part, reviews
  results, and fixes what OpenCode cannot; this should be needed less and less.
- **The server repo is named `caos-server`** (this was still open in
  `REBUILD-2026-12.md`).
- **The parts of step 3 are 3b to 3g**, as listed in `STATUS.md`; step 4 merges
  into step 3.