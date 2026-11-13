# Installation details

You need an installed, signed-in Claude Code or Codex app with native subagents available, Python 3.9+
for the installer and record helper, and a writable sprint folder separate from
this repository. No extra Python packages, API keys, MCP server, or agent windows
are required by the skill. App access and model usage are subject to your account.

**Install manually (optional).** The README setup request lets the agent do this for you. To do it yourself, download [this repository](https://github.com/aprilliang/ai-design-sprint) or clone it with Git. Open Terminal in the downloaded repository folder, then run only the command for your agent:

```sh
# Run the command for the app you use:
python3 scripts/install.py claude
python3 scripts/install.py codex
```

These install the whole skill into `~/.claude/skills/ai-design-sprint` or
`~/.agents/skills/ai-design-sprint`. To install for one project instead, append
`--project /absolute/path/to/your-project`. Existing installs are never overwritten.
**Update:** move the existing skill to a backup outside the active skills folder, then install again.

**Uninstall:** remove only the installed skill folder. Sprint records stay separate.

**Avoid duplicate copies.** Keep one active copy per app where possible. Claude gives a personal skill priority
over a project skill with the same name; the installer warns about this conflict.
Move the older personal copy to a backup outside the active skills folder, or explicitly ask the agent to read your
chosen `SKILL.md` by its full path. No existing copy is changed automatically.

**Start a sprint.** Open a new session in your design project's folder. In Claude Code enter
`/ai-design-sprint`; in Codex enter `$ai-design-sprint`. Follow it with your brief
and ask to use native subagents. The lead handles agent handoffs and stops for
human direction. No manual copy-and-paste between agents is needed in native mode.

CLI is the primary integration target. Codex app/IDE sessions with local skill
and subagent support use the same adapter. Plain web chats, Claude Desktop chat,
and cloud-only environments are not claimed as tested local installations.
See [capabilities and prerequisites](capabilities.md) and
[test results](test-results.md) for exact verification status.

---


[Back to the three-step start guide](../README.md#get-started)

## If setup stops

- **Repository shows 404:** check the repository URL and whether your browser can open it. If your agent cannot download it directly, download it through GitHub and give your agent the local folder. Do not paste access tokens into a chat.
- **Agent command not found:** install and sign in to Claude Code or Codex first. This installer installs the skill, not the agent app.
- **Python not found:** install Python 3.9 or newer, then retry. Some Windows setups use `py -3` instead of `python3`; Windows has not been tested here.
- **Permission requested:** approve only the intended setup location, or choose a writable folder. The skill does not bypass your app's permissions.
- **Skill already installed:** follow the update steps above. The installer refuses to overwrite your existing copy.
- **No separate agents available:** ask for the disclosed single-conversation or manual fallback. Installation alone does not enable native agent tools.

Real sprint records should use a durable folder, not a temporary system directory. Keep a backup if you need long-term recovery.
