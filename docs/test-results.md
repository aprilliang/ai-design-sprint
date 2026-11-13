# Verification results

November 12–13, 2026, macOS. The live tests used a fictional tool-lending service and bounded runs with two roles, one idea per role, and one critique round.

| Interface | Initial session | Fresh session with synthetic direction |
|---|---|---|
| Claude Code 2.1.282 | Fresh project install, native framing and exploration, frozen peer critique, saved human checkpoint | Produced synthesis and next-test plan, with a consequential decision still pending. Verified 14 saved output hashes. |
| Codex CLI 0.167.0-alpha.3.2 | Fresh project install, native framing and exploration, frozen peer critique, saved human checkpoint | Produced synthesis and next-test plan, with a consequential decision still pending. Verified 14 saved output hashes. |

Before continuation, both initial runs saved a pending human decision and left the decision log empty. The Claude read-only resume returned the pending question and preserved the run. The first Codex read-only resume hit an account usage limit. The continuation tests supply a fictional decision to exercise the workflow. Both fresh sessions verified saved state and used native roles for stress testing. A later checkpoint can hold formal completion while preserving the written synthesis.

Claude accepted initial role packets on the first attempt. Codex used bounded retries for schema corrections and to restore the no-app constraint, then completed peer critique. A separate Claude session without delegation or shell tools explained manual and single-conversation options and asked before switching modes.

All 14 automated tests passed on macOS, including fresh personal and project installs, safe update refusal, output integrity, failure recovery, checkpoints, fallback records, and rejection of empty stage summaries. The skill format validator also passed. The live runs began before the license metadata and empty-summary guard were added. The final package was checked separately with the updated installer and tests.

## Limits

- Live runs used macOS CLI print/exec and local project installs. Interactive UI discovery, the full agent-assisted download from private GitHub, Windows, Linux, desktop/IDE interfaces, and cloud sessions were not exercised in this pass.
- Agent access and usage limits depend on the host. Separate contexts share filesystem access. Independent exploration relies on the workflow's input boundaries.
- The state helper is single-writer. It checks recorded output hashes. The lead checks evidence and whether the human supplied a decision.
- Synthetic exercises check workflow behavior. Real user research, cross-domain effectiveness, and time savings remain unmeasured.

See [repeatable test scenarios](../tests/live-scenarios.md) and [supported interfaces](capabilities.md).
