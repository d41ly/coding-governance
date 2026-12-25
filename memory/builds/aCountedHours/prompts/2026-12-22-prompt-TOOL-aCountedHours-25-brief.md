# Brief — aCountedHours: an agent starts from one line, and the prompt writer finishes its own job

**Serves:** research TOOL-aCountedHours-25 TOOL-aCountedHours-26 TOOL-aCountedHours-27
**Caused-by:** TOOL-aCountedHours-24

## The prompt

> Prompt-writer needs to be analyzed for a solution instead of being retired. The purpose here is for work to be handled (straight away) on the passed context and an agent's function. Is there no way to ensure that prompt-writer does exactly that - receives context it needs from another agent and writes a well-defined fully oriented prompt to pass further on?

> Build a prompt-writer fix first. But what's with the rest of the proposed fixes?

## The brief

### Goal

A role agent starts from two short lines instead of a retyped prompt. The prompt writer reads the context
it is handed, renders the next role's prompt itself, and returns the lines that start that role.

### Items

1. **TOOL-aCountedHours-25, order 1, Tier-2. A spawn by pointer.** `handoff.py render --part pointer`
   prints exactly two lines: the marker line, and a pointer line naming the file and the line its
   `## Task` section starts at, which orders the agent to read from there to the end before it acts.
   `checkHandoffSpawn` in `tools/roles/spawn-guard.js` admits a prompt that is exactly those two lines.
   Every check that today reads the file still runs, in the same order: typed blocks, the file's one
   marker, the task-sha, the open fence, the block fences, the role-sha, the moved facts, the item
   binding, the description and the framing. Only the line-by-line comparison of the prompt with the file
   is replaced, by the comparison of the pointer line with the one the guard derives. A full prompt is
   admitted as before. The build Skill's template and `help/roles.md` show the pointer form.
2. **TOOL-aCountedHours-26, order 2, Tier-2, consumes 25. The prompt writer renders the next prompt.**
   `render --role gov-prompt-writer --for <role>` writes the destination's own render arguments into the
   writer's work order, inside the bytes its task-sha covers. A new verb, `handoff.py frame <the writer's
   own handoff path>`, reads the framing as JSON on stdin, reads those arguments from the file, renders
   the destination and prints its two pointer lines and its description. A framing that fails today's
   checks in `read_framing` or the render is refused with its reason, so the writer corrects it. The
   writer returns the lines as a typed field. The main session then makes one render and two short spawns.
   Only a prompt writer may call `frame`: `tools/hooks/scratch-guard.js` knows the calling agent's type
   and refuses the verb from any other caller, the main session included. `--framed-by` keeps working.
3. **TOOL-aCountedHours-27, order 3, Tier-2, consumes 26. The prompt writer orients the prompt.**
   The role reads the spec, the brief and any previous return its work order names by path, within a
   stated number of tool calls. Its framing gains `open`, a list of entry points, each `<path>` or
   `<path>#<symbol>`, and `frame` refuses one whose path or symbol is not in the tree. The renderer adds
   one derived block to the writer's work order: the commits since the spec's last commit that touch the
   paths under its `### Files touched`, and each of those paths that no longer exists. The writer judges
   that block. A spec that no longer matches the tree returns the refusal arm with the actor `producer`,
   so it reaches the spec writer before a builder starts.

### Acceptance

- The guard's suite shows a two-line prompt admitted, and refuses one with a changed path, line number,
  task-sha or any added text. Each refusal arm is seen red first.
- A file edited after its render is refused under the pointer form as under the full one.
- `frame` run on a real writer's handoff prints two lines that the guard admits unchanged.
- `frame` refuses a bad framing, a missing entry point, and a caller that is not a prompt writer.
- A prompt writer spawned for real by the pointer reads its file first and returns a valid return.
- Unit 25 states the characters typed per spawn before and after, measured on one real handoff.

### Gates

`spawn-guard self-test` · `roles adopter self-test` · `roles catalogue` · `roles render selftest` ·
`roles render wiring` · the scratch-guard suite · `memory hygiene`. The full bar runs once, at the end.

### Non-goals

- The harness route. `unattended-unit.js` and the review harness compose their own prompts.
- Known bug classes and stale-record marks in a prompt. The live build dFurnishedOrders adds both.
- Batching several framings into one call, which is TOOL-dFurnishedOrders-2.
- Any change to `prompts.author` or its default.
- Stopping the pin checks over saved prompt logs, the other half of TOOL-aCountedHours-24.

### Limitations

- The branch of dFurnishedOrders changes `handoff.py`, `spawn-guard.js`, `roles_lib.py` and every role
  file, and is not merged. New behaviour goes into new functions, and edits to shared ones stay small.
- The pointer form adds no way to pass a freeform prompt. A third line, or a word beside the two, refuses.
- `roles_lib.extract_prompt_marker` reads the first record of a transcript, so the marker stays line one.
- Nothing depends on one harness: the pointer is plain text that any harness can pass.

### Reuse

- `handoff.py`: `render_handoff`, `render_for_work_order`, `read_framing`, `render_framing_blocks`,
  `lib.check_authored_lines`, `lib.extract_task_section`'s twin in the guard, `readSectionLead`.
- `render_reference_line` is the existing wording of a file handed by reference (TOOL-dFreeFlow-4).
- Records: TOOL-aOrientedCast-7 (the spawn guard), TOOL-dBoundRoles-4 (the framing cycle),
  TOOL-dFreeFlow-4 (the handoff by reference), TOOL-dReboundCard-3 (`--for` with `--read` misplaces the
  `reads:` list, which unit 26 must not trip over).
- Recall terms used: spawn guard, rendered handoff, task-sha, marker, framing, prompt-writer, framed-by,
  freeform prompt, by reference, direct spawn, retype.

## Drawn from the session

> The spawn guard causes the typing: it only accepts a prompt that repeats, word for word, a file it already checks.
— agent, 2026-12-22, over spawns measured in both builds: 3.0 s per 1,000 characters, r 0.97 to 1.00

## Owner confirmation

Asked: Start building the nine approved changes here?
Answer: Build a prompt-writer fix first. But what's with the rest of the proposed fixes?

Asked: Should the specs get an adversarial review before any code is written?
Answer: No, go straight to code
