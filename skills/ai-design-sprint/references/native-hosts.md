# Native host adapters

Use only the adapter for the current host. Delegate role work explicitly; the
lead collects the results and starts the next stage without asking the user to
copy prompts or open agent windows. Do not run a nested CLI to emulate delegation.

## Claude Code

Keep this skill in the main conversation (no `context: fork` on the lead).
Use the native Agent tool with general-purpose subagents and the perspective
packet from templates.md. Use ordinary fresh subagents, not conversation forks,
for stages 0 and 1. Give each only the shared brief, its role, output contract,
and allowed source excerpts. The lead invokes, waits for, and collects each result.
Use available concurrency; queue additional roles when capacity is reached.
Reuse a role's native agent ID for subsequent stages only if the runtime supports
it. Otherwise spawn a fresh agent with that role's saved packet and allowed inputs.

Do not rely on custom agent files, experimental agent teams, teammate messaging,
or a specific model. Native subagents already return their work to the lead.
Tool approval and account usage limits remain those of the installed host.

## OpenAI Codex

Explicitly use native subagents for separate-role work. Inspect the available
collaboration tools before launch. In runtimes exposing spawn_agent, create
first-round workers with fork_turns="none"; omit model overrides. Give the whole
bounded packet in the task, since a fresh worker cannot see the lead's context.
Use native wait/message/follow-up tools to collect results and issue later work;
close completed workers when the host supports it to free capacity.

Other Codex clients may expose different tool names: use their actual native
interfaces, never invent a callable function. Current documentation describes
subagents in the app, CLI, and IDE. Verify availability in the running session;
installation alone does not prove tool access. Do not write configuration flags
or change permissions to force availability. If fresh contexts cannot be supplied,
disclose that independence cannot be guaranteed and ask about a fallback.

## Shared limits

A separate context is not a separate security boundary. Agents may share file
access. Pass excerpts rather than broad directories for initial exploration,
and instruct workers not to browse peer output or the lead's records. Do not
claim cryptographic or filesystem-enforced blindness. If peer work leaked,
record the contamination and restart the affected role if within budget.

The skill requests and coordinates native tools; it is not a background service.
If the lead stops, resume from disk. A lost native agent ID does not erase its
saved contribution. Headless runs must stop with a pending checkpoint; a terminal
exit code or recommendation is not a human decision.
