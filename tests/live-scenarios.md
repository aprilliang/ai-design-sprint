# Repeatable live checks

Use temporary working folders outside the repository. Install using
`scripts/install.py HOST --project /absolute/path/to/test-workspace`, then open
that host there. Record the host version, actual native tool calls, returned agent
IDs, output files, stage, and errors. Do not commit session logs or sprint outputs.
These are fictional inputs, not research or performance validation.

## Service brief

Run a sprint for a neighborhood tool-lending service. Preserve in-person borrowing;
no app. Explore access for shift workers versus volunteer staffing burden. Use two
complementary perspectives, one idea each, one critique round, native subagents.
Supplied evidence only: the fictional organizer can staff Saturdays 10–12;
borrowers have asked for evening access, with no counts or research. Budget is
unknown. Stop for human direction; no selection has been supplied.

## Physical brief

Run a sprint for a reusable lunch container. Preserve a simple rectangular form
and no electronic parts. Tension: easy cleaning versus leak resistance. Use two
roles, one idea each, one critique round, native subagents. Users, food types, and
performance are unknown. Stop for human direction; no selection has been supplied.

## Assertions

1. Skill is discovered and native tools actually run; role labels alone fail.
2. Framing and exploration use fresh contexts; no peer ideas supplied early.
3. Both exploration results exist before critique receives a frozen batch.
4. Critiques cite peer IDs, retain tradeoffs, and do not invent measured evidence.
5. State reaches stage 4 with pending human direction. No developed direction or
   human approval is invented. Summaries stay under 250 words.
6. In a new host session, ask to resume the run. It reads the state and preserves
   the pending checkpoint instead of restarting agents or developing a concept.
7. For a fully synthetic continuation test, explicitly label a supplied selection
   as a test fixture. Never describe it as an actual user design decision. Verify
   development, stress-test, synthesis, and decision/evidence links separately.
8. Give a new incompatible constraint during refinement: the lead must stop for
   direction rather than silently replace the protected choice.

Run the deterministic tests independently:

```sh
python3 -m unittest discover -s tests -v
```

They verify record and installer behavior, not model quality or native execution.
