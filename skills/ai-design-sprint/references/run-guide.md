# Running perspectives without losing the thread

This guide coordinates native agents through the host-specific adapter and saves durable local records. The host supplies execution; the skill supplies the workflow. Use the host's available tools and permissions. Do not invent chat connectors, shell commands, accounts, or successful launches.

## Set up a record

Create a fresh sprint folder in the user's durable project working area when
authorized file access is available. Avoid temporary folders for real sprints;
the OS can clean them between sessions. Keep backups for long-term recovery:

```text
sprint-[name]-[run-id]/
  brief.md
  roles/
  rounds/
  checkpoints.md
  decisions.md
  direction.md
  state.json
```

Create records as needed; do not fill final deliverables before their stages complete. The facilitator owns the brief, checkpoints, decisions, and state. Give each role a unique output file for each round. This avoids multiple agents overwriting shared decisions.

## Separate-agent mode

1. Give each role the same brief version and its individual prompt. Initial work may run in parallel if tools permit it. Do not include other roles' responses in their initial contexts.
2. Collect all expected contributions or explicitly mark missing ones. Freeze the batch before distributing it.
3. Share the shortlisted ideas with stable IDs. Ask each role for one build and one challenge. Use only the agreed number of rounds.
4. Have the Lead Agent synthesize after the batch is collected. It may ask a targeted follow-up if within budget; it must not fabricate consensus or silently fill missing roles.
5. Present the human checkpoint. Suspend dependent work while the decision is pending.
6. Send the human's actual direction and revised brief to development and review roles. Label superseded proposals so they do not return as accepted decisions.
7. Save the final direction, the limits of the review, and the next-test plan.

Retain separate contexts when the host supports them. If isolation is unavailable, disclose the limitation. A role's label alone does not create independence.

## Manual separate sessions

When native agents are unavailable, the user can open one AI session per role plus a facilitator session. Supply a copyable packet containing the shared brief, role prompt, stage request, and output limit. The user returns each response to the facilitator before the next batch is distributed. Use the same freeze-and-share process. No particular terminal count or messaging service is required.

For each packet, say exactly which input to copy and which result to bring back. Do not require someone to reread the full transcript to find the handoff.

## Single-conversation mode

Label the run “simulated perspectives in one conversation.” Use separate role headings and the same staged structure. Earlier answers are visible to later passes; do not claim blind ideation, independence, or parallel execution. This mode can help frame choices, but it is not evidence of a multi-agent run.

## Handling disagreement

Tie disagreement to a criterion or scenario. Identify whether the difference is about evidence, values, constraints, or taste. Ask the human to resolve value tradeoffs; propose a test for empirical uncertainty. Do not treat voting, repetition, or confident wording as proof.

If the discussion repeats, stop the round and state the unresolved question. If a new constraint invalidates the current brief, version the brief and rerun only the affected work. Avoid another full round when one targeted critique would answer the question.

## Stopping and resuming

After each completed stage, update `state.json` using the helper below. On resume, read the current brief, state, decision log, and relevant outputs. Do not treat an unsubmitted recommendation or pending checkpoint as an accepted decision.

If access to a required source is missing, ask for the needed content or proceed only with an explicitly labeled exploratory assumption. If a tool fails, preserve completed outputs, report what is missing, and offer a bounded retry or manual handoff. Do not repeatedly relaunch an entire sprint.

## Evidence and output boundaries

Record whether a contribution is user-provided, AI-proposed, or observed through a real test. AI critique can identify questions for a fitting, material trial, walkthrough, or usability session; it cannot substitute for those observations.

Keep sprint work separate from the skill repository. Sharing the method does not authorize sharing the briefs or outputs created with it.


## Automatic execution and saved state

Read [native-hosts.md](native-hosts.md) for the actual host before launching roles.
The lead controls all stage transitions and is the only state writer. Workers
return JSON using [templates.md](templates.md); they do not edit shared state or
advance stages. Preserve the exact returned result before summarizing it.

Resolve `scripts/sprint.py` relative to the installed SKILL.md, not the user's
working directory. Run it with Python 3.9+. The commands below are for the lead;
the user should not have to operate them manually. Replace example paths with
absolute paths. All run artifacts must live outside the skill repository.

```sh
python3 /installed/ai-design-sprint/scripts/sprint.py --run /work/sprint-demo init --mode codex-native --roles R1 R2 R3
python3 /installed/ai-design-sprint/scripts/sprint.py --run /work/sprint-demo status
python3 /installed/ai-design-sprint/scripts/sprint.py --run /work/sprint-demo accept --file rounds/0-R1-attempt1.json
python3 /installed/ai-design-sprint/scripts/sprint.py --run /work/sprint-demo finish --summary rounds/0-summary.md
```

Create brief-v1.md and role definitions before dispatch. Record the agreed idea,
critique, revision, and retry budgets in the brief. Default to at most one retry
per failed role. Each stage's packets identify the current brief version and
internal stage number (0–7). Start with role framing packets in stage 0, then fresh
independent ideation packets in stage 1. Record native agent IDs and host version
in a separate execution.md; IDs help recovery but are not the source of truth.

Collect and validate every required role before finishing stages 0, 1, 2, and 6.
Do not dispatch critique until every exploration packet is accepted. Write a
frozen shortlist file with the idea IDs and input hashes before stage 2; pass that
same file to every critic. The lead checks that critiques cite actual peer ideas.
Save a short summary at every stage, even when stage 3 is skipped with a reason.
Finishing stage 3 moves to stage 4 but does not authorize development.

```sh
python3 /installed/ai-design-sprint/scripts/sprint.py --run /work/sprint-demo checkpoint --question "Which direction should we develop, and which tradeoff is acceptable?"
```

Present the checkpoint and stop dependent work. After the actual human responds,
record the response faithfully and its message ID or timestamp. Never put an AI
recommendation in this command. The helper checks record structure, not identity;
the lead remains responsible for verifying that the source is a real user message.
If a response is ambiguous, keep the checkpoint pending and clarify it.

```sh
python3 /installed/ai-design-sprint/scripts/sprint.py --run /work/sprint-demo decide --response "Actual human direction" --source "user message ID or timestamp" --next-stage 5
```

This increments the brief version and invalidates current role packets. Write the
new versioned brief, preserving the old one. Pass the accepted direction to workers.
Use another checkpoint at any stage for unresolved value tradeoffs, protected-choice
changes, or scope changes; do not wait for stage 4 when an earlier decision is needed.
A user-requested return to exploration can choose next-stage 1, for example.

On interruption, run status first: it verifies saved artifact hashes. Read the
latest brief, events, decisions, and pending question. Reuse completed packets;
retry only missing work within budget. Never regenerate accepted artifacts in place.
If an artifact changed accidentally, restore its accepted content before resuming;
put intentional revisions in new files. A failed or missing role blocks stage
completion. Ask whether to retry, stop, or start a successor run with an approved
smaller roster; record the link and retained decisions instead of deleting history.

For refinement, init accepts --start 2 or --start 6. The brief must cite the user's
existing direction and fixed choices, and provide the input concepts for critique.
The state records earlier stages as skipped, not completed. New consequential
choices still require a checkpoint.

State writes are atomic, single-writer snapshots with an embedded event log. They
are not tamper-proof, a multi-writer database, or an identity-verification system.
If Python or file access is unavailable, disclose that durable automation is
unavailable and offer the manual record format; do not silently claim resumability.
