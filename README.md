# AI Design Sprint

**First edition**

A reusable, human-directed AI skill for exploring complex design problems through multiple perspectives — while keeping the designer in control.

## Get started

Use **Claude Code or Codex**, whichever you already work in. You only need one.

### 1. Ask your agent to install it — once

**Open your agent.** Use Claude Code or Codex:

- **In Terminal:** open Terminal, then enter `claude` or `codex` to start your installed agent. Once its conversation opens, paste the setup request below.
- **In a supported app:** open the agent’s conversation and paste the same request.

Both requests in this guide go into the **agent’s conversation**, not Terminal’s normal command prompt. If the launch command is not found, install and sign in to Claude Code or Codex first. See [prerequisites](docs/capabilities.md).

**Choose how to create your sprint folder:**

- **Let the agent create a folder:** paste the request below as written.
- **Create a folder yourself:** choose a folder on your computer. Replace the folder sentence below with “Use this folder for my sprint work: [folder location].”

**Paste the request below.** If the app first asks for a workspace, select a folder it can access.

```text
Install the AI Design Sprint skill from
https://github.com/aprilliang/ai-design-sprint
for the app we are using now.
Create a separate folder for my sprint work in a durable location you can write to,
outside the skill repository. Tell me where you saved it.

Read the repository’s installation instructions and run its installer for me.
Check prerequisites and verify that the complete skill was installed.
If an older copy exists, preserve it as a backup outside the active skills folder
before updating. Tell me when it is ready and whether I need a new session.
```

**Let the agent handle setup.** It creates or uses your folder, installs the skill, and checks that it worked. You do not need to run commands yourself.

**Respond if asked.** The agent may need permission to download the repository or write the installed files.

**Already installed this version?** Skip to step 2. For an older copy, use the setup request to update it first.

### 2. Start a sprint

**Open a new session.** Use your sprint folder. Ask the agent for help selecting it if needed.

**Paste your brief.** Replace the brackets below:

```text
Use the ai-design-sprint skill to help me explore [problem] for [people].
Keep [constraints or existing decisions]. By the end, I want [deliverable].
Use separate native agents if available, and keep sprint files outside the skill repository.
```

**Skill not found?** Enter `/ai-design-sprint` in Claude Code or
`$ai-design-sprint` in Codex, then send your brief.

### 3. Guide the decisions

**Answer questions and choose a direction.** The agent coordinates the sprint and gives you short summaries. It pauses when it needs your decision.

If separate agents are unavailable, it explains the alternative before continuing.

**Starting another sprint?** Go straight to step 2.

[Installation details and troubleshooting](docs/installation.md) ·
[Optional fuller brief](#optional-give-a-fuller-brief) ·
[Supported apps and prerequisites](docs/capabilities.md)

---

## What is it?

AI Design Sprint is a structured framework I built for exploring a design problem through multiple AI perspectives.

Instead of using AI as a single brainstorming partner, the skill creates a small team of specialized perspectives. Each examines the same problem from a different angle, explores ideas independently, and then challenges the others' thinking to surface competing ideas, assumptions, and tradeoffs.

A Lead Agent facilitates the process, but it doesn't make the final decisions. The designer defines the problem, chooses the perspectives, redirects the sprint at key checkpoints, and decides which ideas move forward.

The reusable unit is the **process**, not a particular set of roles, industry, product vocabulary, or visual style.

---
![AI Design Sprint overview](assets/ai-design-sprint-overview.png)
---

## Why I built it

AI is good at generating ideas quickly, but a single conversation can converge too easily on one direction.

I wanted to explore a different model: **use AI to create structured disagreement.**

The skill separates exploration into distinct perspectives, gives them opportunities to critique one another, and deliberately inserts human decision points before the work converges.

The goal isn't to automate design. It's to help a designer explore a problem more broadly, expose tradeoffs earlier, and make more informed decisions about what to develop and test.

---

## How it works

The sprint follows eight stages:

**Frame → Explore independently → Cross-critique → Reframe → Human direction → Develop → Stress-test → Synthesize**

### 1. Frame

Define the problem, audience, constraints, existing decisions, and desired outcome.

### 2. Explore independently

Each AI perspective examines the whole problem from its own point of view before seeing the others' ideas.

### 3. Cross-critique

Perspectives challenge one another's proposals, revealing assumptions, conflicts, and overlooked constraints.

### 4. Reframe

The Lead Agent connects the discussion and surfaces clearer opportunities, tensions, and unresolved tradeoffs.

### 5. Human direction

The designer decides what to keep, reject, combine, change, or investigate further.

### 6. Develop

The perspectives deepen the selected direction rather than continuing to generate endlessly.

### 7. Stress-test

The emerging direction is challenged against the original brief, constraints, and competing perspectives.

### 8. Synthesize

The sprint ends with a clear direction, rationale, unresolved questions, and recommended next tests.

The human-direction checkpoint is intentional. The system can explore and challenge, but the designer determines where the work goes next.

---

## What it helps you do

- Define a problem, audience, constraints, and desired output.
- Choose perspectives that create useful disagreement.
- Generate ideas independently before sharing them.
- Compare alternatives against your criteria rather than enthusiasm or majority vote.
- Surface assumptions and unresolved tradeoffs.
- Redirect the sprint at a human checkpoint.
- Refine a chosen direction.
- Identify what should be tested next.

---

## Customize the perspectives

Choose **3–5 perspectives** to start, or another number that fits the problem.

Each perspective considers the whole problem from a different angle. They are not separate feature owners.

| Perspective pattern | What it contributes |
|---|---|
| Person experiencing the design | Everyday needs, comprehension, comfort, or use |
| Person facing an overlooked constraint | Situations an average-user framing might miss |
| Maker or delivery practitioner | How the design could be produced or delivered |
| Steward of longer-term consequences | Maintenance, repair, lifecycle, or continued use |
| Creative or critical perspective | Expression, coherence, meaning, or a challenge to convention |

These are starting points, not mandatory roles.

Perspectives should be chosen around the specific tensions in the problem. Their assumptions and blind spots should remain visible rather than treating an AI role as a real participant or accredited expert.

### The Lead Agent

The Lead Agent acts as the facilitator.

It:

- Connects contributions across perspectives.
- Challenges easy agreement.
- Keeps unresolved tradeoffs visible.
- Reframes the discussion when useful.
- Gives the designer concise decisions to make.

**The designer remains the design lead.**

---

## Human-directed by design

The skill is designed to keep human judgment inside the process rather than treating AI output as the final answer.

At the human-direction checkpoint, you can:

- Keep a direction.
- Reject it.
- Combine competing ideas.
- Change the constraints.
- Ask for another round of exploration.
- Redirect the sprint toward a newly discovered question.
- Stop the sprint and investigate something with research or testing.

The AI provides structured exploration and critique. The human decides what survives.

---

## What you receive

Depending on the stages completed, a sprint can produce:

- A shared brief and perspective definitions.
- A traceable idea and critique record.
- Key tensions and tradeoffs.
- Human decisions and their rationale.
- A developed direction.
- Alternatives considered or rejected.
- Unresolved questions.
- A next-test plan appropriate to the medium.

The output is intended to help move a design problem forward — not replace the research, validation, or specialist expertise needed to determine whether a solution actually works.

---

# Using the skill

## Optional: give a fuller brief

The short brief in the start guide is enough. Add this context when it is useful:

```text
I want to explore [problem] for [people and situation].

The tension is [need A] versus [need B].

Keep [constraints or existing decisions].

Avoid [out-of-scope work].

I have [research, references, or existing work].

By the end I want [a concept brief, storyboard, collection direction,
service scenario, prototype specification, or another deliverable].
```

The facilitator uses what you have already provided and asks for missing information one question at a time.

Unknowns can remain labeled assumptions. You do not need a complete research report to begin an exploratory sprint.

Only supply material you are permitted to use in your selected AI environment.

---

## Choose how to run it

- **Use separate agents when available.** The lead gives each perspective the same brief and its own role, collects independent ideas, then shares them for critique. It handles the handoffs for you. Availability and parallel execution depend on your app.
- **Use one conversation as a fallback.** The agent can work through labeled perspectives in sequence. This offers less independence, so it must explain the difference before switching. Manual sessions are another explicit fallback.

No shared chat service is required. See the [run guide](skills/ai-design-sprint/references/run-guide.md) for the detailed process.

---

## Scale the sprint

The eight stages provide the structure, but the sprint does not require a fixed number of ideas, critique rounds, or outputs.

- **Start small.** Try a few ideas per perspective and one critique round.
- **Go deeper where useful.** Expand a promising question without expanding the whole sprint.

The process can be adapted to the amount of time, attention, and evidence available.

If you stop before all eight stages are complete, the output should be treated as an interim sprint record rather than a completed sprint.

---

## Refine an existing design

The skill can also enter an existing project rather than starting from zero.

For example:

```text
Review this existing direction against my brief.

Preserve the current structure and visual language.

Explore interaction alternatives only.

Do not redesign unrelated areas.

End with a decision brief and a testing plan.
```

The skill first records what is **fixed** and what is **open**.

It can then enter at critique or stress-testing rather than repeating the entire eight-stage sprint.

Refinements retain accepted design decisions unless you explicitly reopen them.

---

## Limitations

AI perspectives are reasoning lenses, not real research participants or accredited specialists.

A concept brief is not a tested design.

The evidence required after a sprint depends on what is being designed:

- Physical performance requires physical evidence.
- Service concepts require evaluation with people.
- Interfaces require appropriate usability testing.
- Specialized domains may require expert review.

The skill provides a structure for **exploration, disagreement, critique, and decision-making**. It does not establish that the resulting design works.

Cross-domain effectiveness, measured time savings, and independent-agent performance have not been formally established.

---

## Files

- [SKILL.md](skills/ai-design-sprint/SKILL.md) — instructions the AI follows.
- [Templates](skills/ai-design-sprint/references/templates.md) — shared brief, roles, checkpoints, and decision records.
- [Run guide](skills/ai-design-sprint/references/run-guide.md) — agent handoffs, bounded critique, and restart behavior.

---

## License

[MIT License](LICENSE) You may use, copy, modify, and redistribute the skill, including commercially, while retaining the copyright and license notice. See [license details](docs/license.md).
