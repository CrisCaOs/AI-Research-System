# orchestrator

The orchestrator code: it takes a GitHub issue, runs a paid AI (Claude Code or
Codex) safely on the server, and brings the result back as a branch for Chris
to review. It also holds the reference service — the second evidence option,
where AIs read the PDFs — and the server commands that will become VS Code
buttons. Arrives in part 3f: the code and its tests move here, the server is
pointed at this folder, the tests must pass, and the old
`caos-ai-orchestrator` repo is archived.
