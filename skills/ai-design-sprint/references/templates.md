# Sprint templates

Adapt these fields to the task. Bracketed text is an input slot, not a fact to invent. Keep unknowns explicit. Do not fill missing research with plausible-looking quotations or statistics.

## Shared brief

```markdown
# [Sprint name]

## Decision to make
[The decision this sprint should enable]

## Context
- Domain and medium:
- People and situation:
- Problem or opportunity:
- Central tension:
- Existing work and what it already establishes:

## Evidence
| ID | Finding or constraint | Source | Status / limitation |
|---|---|---|---|
| E1 | [Finding] | [User statement or supplied source] | [Evidence, assumption, or unknown] |

## Boundaries
- Must preserve:
- Open to exploration:
- Out of scope:
- Practical constraints:
- Unanswered questions:

## Design questions
[Two or three focused questions to start; adjust to scope]

## Evaluation criteria
[Observable qualities and their tradeoffs; identify any non-negotiables]

## Run agreement
- Desired deliverable:
- Execution mode:
- Perspectives:
- Ideas per role:
- Critique / revision rounds:
- Decision owner:
- Planned stopping point:
- Output location or handoff format:
```

## Perspective prompt

```markdown
# [Role ID and descriptive name]
You are an AI perspective in a design sprint, not a real participant.
Consider the whole design through this lens; do not own an isolated feature.

- Your priority:
- The situation you make visible:
- Questions you ask:
- What you tend to overlook:
- The tradeoff you should surface:
- What evidence could change your view:

Read the shared brief and only the stage inputs supplied to you.
Do not invent domain facts or user research. Mark assumptions.

Current stage: [stage]
Allowed inputs: [brief and, when appropriate, frozen peer outputs]
Requested contribution: [idea generation, critique, or stress test]
Output limit: [agreed limit]
Write only to: [role-specific output location, or return text to facilitator]
Finish after this contribution; do not advance phases yourself.
```

## Idea record

```markdown
ID: [R1-I1]
Idea:
Who and what situation it serves:
Why it may work (source or assumption):
Important tradeoff:
What would disprove it:
Status: [proposed / shortlisted / rejected / selected / revised]
```

## Cross-critique

```markdown
Role:
Build on [idea ID]: [improvement and rationale]
Challenge [idea ID]: [failure scenario and relevant criterion]
Suggested test or correction:
Evidence / assumption:
```

## Human checkpoint

```markdown
Stage and brief version:
Promising alternatives:
Main tradeoff:
Unresolved evidence:
Facilitator recommendation (not a decision):
Decision needed:
Human response: [pending until received]
Resulting constraints / next stage:
```

## Decision log

```markdown
| ID | Choice and owner | Evidence / idea IDs | Reason and tradeoff | Rejected alternative | Revisit when |
|---|---|---|---|---|---|
```

## Direction brief and next test

```markdown
# [Selected direction]
- People and situation:
- Organizing idea:
- Experience / form / behavior:
- What changed from the starting design:
- Why it changed:
- Fixed decisions preserved:
- Remaining risks and assumptions:
- Alternatives deliberately excluded:

## Next test
- Question to answer:
- Smallest useful artifact or activity:
- Who or what should evaluate it:
- Observable acceptance criteria:
- What outcome would change the direction:
- Evidence still required before production or release:

## Run record
- Mode and contributing roles:
- Completed / skipped stages:
- Human decisions received:
- Actual outputs available:
- Limits of this exercise:
```

## Resume record

```markdown
Brief version:
Last completed stage:
Pending human decision:
Accepted direction and protected choices:
Available role outputs:
Missing or failed contributions:
Remaining round budget:
Next action:
```

## Native role output contract

Return one JSON object (no Markdown fence). The lead saves it as a new file and
runs `accept`. All listed fields are required; empty lists are valid when the
stage does not use that field. Use a concise, reviewable explanation, not an
internal chain of thought. Cite exact source locations where available.

```json
{
  "role": "R1",
  "stage": 1,
  "brief_version": 1,
  "status": "complete",
  "summary": "A concise finding in everyday language.",
  "evidence": [{"id": "E1", "source": "brief-v1.md, Constraints", "claim": "The supplied constraint", "kind": "user-provided"}],
  "assumptions": ["An untested assumption"],
  "concerns": ["A concern the lead should retain"],
  "ideas": [{"id": "R1-I1", "proposal": "The proposed direction", "rationale": "Why, citing E1", "tradeoff": "What it sacrifices", "test": "What would disprove it", "shortlisted": true}],
  "critiques": []
}
```

Evidence kinds: `user-provided`, `observed`, `assumption`, `ai-proposed`.
Agent-created roles, proposals, and critiques are `ai-proposed`, not user evidence.
An AI guess is never `observed`. In stage 2, critiques contain `idea_id`, `kind` (`build` or `challenge`),
`reason`, and `test`. Stage 6 may use kind `stress-test`. Set status `failed` and
explain the failure if unable to contribute; never manufacture a completed role.
The lead checks cited idea IDs against the frozen shortlist, actual source support,
idea counts, and task quality; JSON validation cannot verify those meanings.

## Short stage summary

Use at most 250 words, usually much less:
- What we learned.
- What remains uncertain or disputed.
- What happens next, or the specific decision you need to make.

Link detailed packets, evidence, and alternatives instead of repeating them.
