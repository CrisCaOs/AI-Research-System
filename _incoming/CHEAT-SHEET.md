# Research system — cheat sheet

Only commands that have worked on Chris's machines. One box = one command.
Last update: 2026-12-17.

---

## 1. Open the server tab

From Windows (home network only):
```
ssh caos@192.168.0.161
```
From the Mac (Tailscale, works from anywhere):
```
ssh caos-ubuntu-remote
```
From the Mac at home (home network):
```
ssh caos-ubuntu
```
(Short names from the Mac's `~/.ssh/config`; it also keeps connections alive.)
You should see a prompt ending in `caos@caos-ubuntu:~$`.

If a result ends with `(END)` or `lines 1-2/2`, it is in a viewer: press `q`.

---

## 2. Research or filmmaking mode

The 4090 does one thing at a time. The mode you switch to also becomes the
mode the server starts in after a reboot.

Research mode (local models on, ComfyUI off):
```
sudo comfy-switch models
```
Back to filmmaking (your usual ComfyUI):
```
sudo comfy-switch official
```
What is running now:
```
sudo comfy-switch status
```
Other options: `tavris`, `ltx`, `scail` (other ComfyUI versions), `stop`.

---

## 3. Is the GPU OK?

```
nvidia-smi
```
You should see `NVIDIA GeForce RTX 4090` and `Driver Version: 595.112.07`.

If you see **"Driver/library version mismatch"**, an automatic update changed
the driver. Fix:
```
sudo reboot
```
Wait two minutes, open the server tab again, run `nvidia-smi`.

---

## 4. A paid job through the orchestrator (Claude or Codex)

**a. GitHub (browser):** new issue in the project's repo with the title, text
and labels you were given (for example `ai:claude`, `mode:proposal`,
`web:off`). Note its number.

**b. Server tab** (example: thesis, issue 33):
```
cd /srv/projects/cine-ia-doctorado
```
```
research-run cine 33
```
You should see `review completed successfully`.
```
python3 SYSTEM/tools/verificar_manuscrito.py main proposal/issue-33-claude
```
You should see `OK: same … words, in the same order.` Anything else: stop.

**c. Windows tab or Mac VS Code terminal** (in the thesis folder):
```
git fetch server
```
It asks for your key passphrase.
```
git merge --no-commit --no-ff server/proposal/issue-33-claude
```
You should see `Automatic merge went well; stopped before committing as requested`.

**d. VS Code:** Source Control → look at the files → `+` on any file you
changed yourself → message in English → Commit → Sync.

---

## 5. The local agent (research user, OpenCode)

Server must be in research mode (section 2).

Become the research user (prompt changes to `research-agent@caos-ubuntu:~$`):
```
sudo -iu research-agent
```
Go into the project:
```
cd ~/cine-ia-doctorado
```
A one-line test of OpenCode with the local model:
```
opencode run "Responde solo: hola"
```
You should see `hola`.

Back to yourself:
```
exit
```

Only if the local models' key is ever changed (as yourself, not research-agent):
```
sudo install -o research-agent -g research-agent -m 600 /etc/caos-models/api-key /home/research-agent/.caos-models-key
```

### Talk to OpenCode in the browser

OpenCode's browser version runs on the server by itself (service
`opencode-web`, starts at boot). Server must be in research mode for the
models to answer.

1. Mac Terminal tab (private tunnel; leave it open):
```
ssh -N -L 4096:127.0.0.1:4096 caos-ubuntu-remote
```
Nothing is printed.

2. Browser: `http://localhost:4096`. Log in: user `opencode`, password from
your password manager. Project: `/home/research-agent/cine-ia-doctorado`.
Model picker next to the chat box (11 local models). Tokens: right-hand
**Context** panel.

After changing OpenCode's settings, restart it (as yourself):
```
sudo systemctl restart opencode-web
```
Is it running?
```
systemctl status opencode-web --no-pager
```
You should see `Active: active (running)`.

### If the server stops answering
`ssh` says `Operation timed out` / `Host is down` on both routes, but the
network-port lights are on: the server is frozen. Hold the power button ~10 s,
wait, press once, wait 2 minutes. Then, to see what happened before:
```
journalctl -b -1 -n 40 --no-pager
```

### Bring the agent's work to the Mac (VS Code terminal, thesis folder)
```
git fetch agent
```
Its branches appear as `agent/local/…`. Review and merge them like the
orchestrator's (`server/…`).

---

## 6. Zotero (Mac only)

The collection `1_Tesis` exports itself to the thesis's `Bibliografia/tesis.bib`
whenever it changes. After changing Zotero, VS Code shows `tesis.bib` in
Source Control: stage it with `+`, write a message in English, Commit, Sync.

Check the automatic export: Zotero → Settings → Better BibTeX → Automatic export.

---

## 7. Dates to remember

- **2027-02-06 / 2027-02-08:** GitHub keys of the Film Studio and the
  orchestrator expire. Renew before.
- **2027-12-15:** renew the server's Claude token.
- **2027-12-16:** `research-agent (server)` GitHub key expires.
