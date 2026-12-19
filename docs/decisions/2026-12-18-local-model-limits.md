# Local model limits (2026-12-18)

Decided by Chris on 2026-12-18. Written down by OpenCode
(Qwen 4 35B-A3B).

- **OpenCode's per-answer output cap is raised from 8,192 to 16,384 tokens for
  all local models** (server file `~/.config/opencode/opencode.json` of
  `research-agent`; backup `opencode.json.bak-2026-12-18`).
- **Reason:** Qwen 3.8 27B's hidden thinking used the whole 8,192 three times
  and no answer appeared.
- **Trade-off:** a session holds about 65,000 tokens in total (limited by the
  24 GB GPU), so a bigger answer cap means compaction starts earlier (about
  49,000 instead of 57,000).
- **Consequence:** jobs must be small and focused.
- **Still open:** shortening or switching off the models' thinking on the
  server, to look at in part 3e.
- On the same day the project's `opencode.json` got an allowed list of everyday
  safe commands; push and delete stay denied.