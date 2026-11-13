# Supported interfaces and prerequisites

Documentation checked November 12, 2026. Documentation describes capabilities; the separate
[test report](test-results.md) records what actually ran here.

| Interface | Integration | Prerequisites / limits |
|---|---|---|
| Claude Code interactive CLI | Native Agent delegation, lead-controlled chaining | Installed and signed in; Agent tool permitted; local files and Python 3.9+ |
| Codex interactive CLI | Native subagents; explicit skill delegation | Installed and signed in; native tools exposed; local files and Python 3.9+ |
| Codex desktop / IDE | Same local skill when discovered, same native adapter | Host-specific availability and permissions; not every interface tested |
| Headless CLI | Can run bounded stages and save pending decision | Cannot invent an answer to a human checkpoint; resume after a real response |
| Plain chat / unsupported cloud client | Manual or disclosed simulation fallback | No claim of local installation, independent roles, or durable execution |

No custom model server, agent team feature, external chat service, fixed model,
API SDK, or separate API key is required by this implementation. Usage charges and
account limits belong to the host. More roles may consume more tokens. Native
parallelism respects host capacity; sequential isolated subagents are acceptable.

The installer copies to each host's local skill discovery path without modifying
host settings. It refuses existing destinations; updates require a deliberate
backup outside the active skills folder. It does not install or authenticate the host. Claude personal skills take priority over same-named project skills. The installer
warns when it detects this; an exact SKILL.md path avoids loading the wrong copy.
Launch in a separate
design working folder, not the skill checkout. Python is used only for installation
and records, not for launching models.

Sources checked:

- [Claude skills](https://code.claude.com/docs/en/skills): skill folders and invocation.
- [Claude subagents](https://code.claude.com/docs/en/sub-agents): fresh subagents,
  result collection, chaining, and permission behavior.
- [OpenAI local skills](https://learn.chatgpt.com/docs/build-skills): `.agents/skills`
  discovery and local installation.
- [OpenAI subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents):
  current app, CLI and IDE support and explicit delegation through skills.

Availability changes. Probe the running host before claiming independent execution.
A shared filesystem means first-round blindness is procedural, not enforced access
isolation. Structured records preserve explanations and sources, not hidden model
reasoning. Human source references are auditable records, not authentication.
