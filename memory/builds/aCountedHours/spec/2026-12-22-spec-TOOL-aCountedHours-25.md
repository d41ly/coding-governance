# TOOL-aCountedHours-25 — a direct spawn starts from its marker line and one pointer line

**Status:** CLOSED · rev-2 · 2026-12-22 · node a · Tier-2 · base dcfa9270 · streams tooling · order 1 · closes TOOL-aCountedHours-25

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-aCountedHours-25-1-acceptance-ledger.md](../build/2026-12-22-build-TOOL-aCountedHours-25-1-acceptance-ledger.md) | log | — |
| [2026-12-22-build-TOOL-aCountedHours-25-deviation-1.md](../build/2026-12-22-build-TOOL-aCountedHours-25-deviation-1.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-25-deviation-2.md](../build/2026-12-22-build-TOOL-aCountedHours-25-deviation-2.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-25-deviation-3.md](../build/2026-12-22-build-TOOL-aCountedHours-25-deviation-3.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-25-deviation-4.md](../build/2026-12-22-build-TOOL-aCountedHours-25-deviation-4.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md](../build/2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md) | research | TOOL-aCountedHours-26 TOOL-aCountedHours-27 |
| [2026-12-22-build-TOOL-aCountedHours-25-widen-1.md](../build/2026-12-22-build-TOOL-aCountedHours-25-widen-1.md) | widen | — |
| [2026-12-22-build-TOOL-aCountedHours-25-widen-2.md](../build/2026-12-22-build-TOOL-aCountedHours-25-widen-2.md) | widen | — |
| [2026-12-22-prompt-TOOL-aCountedHours-25-1-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-aCountedHours-25-1-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-aCountedHours-25-brief.md](../prompts/2026-12-22-prompt-TOOL-aCountedHours-25-brief.md) | research | TOOL-aCountedHours-26 TOOL-aCountedHours-27 |
| [2026-12-22-prompt-TOOL-aCountedHours-33-fold.md](../prompts/2026-12-22-prompt-TOOL-aCountedHours-33-fold.md) | research | TOOL-aCountedHours-26 TOOL-aCountedHours-27 TOOL-aCountedHours-29 TOOL-aCountedHours-30 TOOL-aCountedHours-31 TOOL-aCountedHours-33 |
| [2026-12-22-review-TOOL-aCountedHours-25-diff-review-round1.md](../reviews/2026-12-22-review-TOOL-aCountedHours-25-diff-review-round1.md) | diff-review | TOOL-aCountedHours-26 TOOL-aCountedHours-27 |

<!-- /gen:spec-records -->

## 1. Goal

The spawn guard admits only a prompt that repeats, line for line, the `## Task` section of a file it
already reads and hashes. So the main session types every prompt out. This unit adds a second legal
prompt of two lines: the marker line, and a pointer line that sends the agent to the file. The guard
runs every check it runs today, and a full prompt stays legal.

## 2. Scope (IN)

- **S1** — `python tools/roles/handoff.py render --part pointer` writes the prompt file as `--part full`
  does and prints exactly two lines, the marker line and the pointer line of section 4. Both come from
  one new function, `render_pointer_prompt`. With `--stdout`, which writes no file, the
  value is a usage error. Observed by AC1 and AC2.
- **S2** — `tools/roles/spawn-guard.js#checkHandoffSpawn` admits a prompt that is exactly those two
  lines. A full prompt still meets the line-by-line comparison. A pointer prompt meets, at the same step,
  a comparison with the pointer line the guard derives from the marker's file. Every other check runs on
  the file in today's order. Observed by AC3, AC4, AC5 and AC6.
- **S3** — `tools/hooks/scratch-guard.js#readWorkOrderAllowance` reads the `### allowance` block from
  the marker's file when the agent's first record is a pointer prompt. Without this, a pointer spawn
  would leave the role's shell writes held to its class alone, with no refusal. Observed by AC7.
- **S4** — A new refusal, message key `hooks.spawn-guard.role-handoff.pointer-line`, for a prompt with no
  `## Task` section that is not the two lines. Observed by AC4.
- **S5** — Each text that tells a session how to spawn names `--part pointer`: the build Skill's
  template and its render, `help/roles.md`, the guard's `route-agent` text, and the hooks kit's texts
  that spell the render command. Observed by AC8.
- **S6** — The characters typed per spawn, before and after, measured on one real handoff. Observed by
  AC9.

## 3. Non-goals (OUT)

- Any change to what the prompt writer does, returns or renders. Units 26 and 27 own that.
- The harness route. A harness composes its own prompts and never meets this check.
- Removing `--part task` or the full prompt. Both stay legal and unchanged.
- `prompts.author`, its default, and the framing check `tools/roles/spawn-guard.js#checkFraming`.
- Any change to `tools/roles/roles_lib.py#extract_prompt_marker`, `check-return`, `read_framing` or
  `agents --handoff`. Each reads the marker from line one of the prompt, where it stays.
- Hashing the prompt file again when the agent stops. Section 5 states the gap.
- A kit version edited by hand. The lander's mint writes it.

### Edges

- **hands-off** `TOOL-aCountedHours-26` — `render_pointer_prompt` and the two-line prompt the guard
  admits, which that unit's `frame` verb prints for the destination role

## 4. Design

### The two lines

```
<!-- gov:handoff role=… build=… unit=… item=… path=<path> role-sha=… task-sha=… -->
Your task is in <path>, from line <n>, its "## Task" line, to the end of the file. Read all of it, in as many reads as it takes, before you act.
```

`<path>` is the marker's own repo-relative path. `<n>` is the 1-based number, in the file, of the first
line that is exactly `## Task`. The pointer line is one unwrapped line. "In as many reads as it takes"
is there because a read tool can return a long file in pages.

The text is spelled twice, inside `render_pointer_prompt` in Python and in `renderPointerLine(rel, line)`
in JavaScript. `render_spawn_name` and `renderSpawnName` are the precedent for a string both
files derive. The adopter suite's arm 6 feeds the renderer's output to the guard, so a drift between the
two refuses there. The kit's shared `messages.json` cannot hold the text: each of its 92 keys (PINNED,
2026-12-22) puts every slot on a line of its own, and this line holds its values inline.

### The renderer

`tools/roles/handoff.py#main` gains `pointer` in the choices of `--part`. After the file is written it
prints `render_pointer_prompt(text)`, a function of the file's text alone, so unit 26 can call it on
another render. It finds the marker with `lib.extract_unfenced_marker` and takes `<path>` from it. It
derives `<n>` with `TASK_HEAD_RE`, the expression `tools/roles/handoff.py#check_handoff` finds the
section by: the count of line feeds before the match, plus one. The stderr lines do not change, so the
description is printed as today.

`--part pointer --stdout` refuses through `ap.error`, exit 2, before anything is rendered, because the
line would name a file that was never written.

### The guard

The form is chosen by one test: whether the prompt holds a `## Task` line. `checkHandoffSpawn` already
computes that as `sent`. The steps, in order, with the changed one marked:

| Step | Reads | Change |
|---|---|---|
| unarmed, agent type, prompt is a string | index, call | none |
| typed blocks of the prompt | prompt | none; a pointer prompt has no section |
| one marker, its role, its path, the file exists | prompt | none |
| typed blocks of the file, the file's one marker equal to the prompt's, a section present | file | none |
| line 1 is the marker line | prompt | none |
| the rest of the prompt | prompt, file | **`sent === null`: the pointer comparison; else today's loop** |
| task-sha, open fence, block fences, role-sha, facts, item binding, description, framing | file, index, card | none |

The pointer comparison, beside the loop it stands in for:

```js
if (sent === null) {
  const pointer = renderPointerLine(m.path, lead + 1)
  if (got.length !== 2 || got[1] !== pointer) return renderRefusal('…role-handoff.pointer-line', { … }, __dirname)
} else { /* today's loop, unchanged */ }
```

`lead` is what `tools/roles/spawn-guard.js#readSectionLead` returned for the file. `got` is the prompt
after today's folding: CRLF to LF, both ends trimmed, each line's trailing whitespace dropped. So the
trailing newline the renderer prints is admitted. A blank line between the two lines, a third line, and
a word added to either line all refuse. A prompt that holds a pointer line and a `## Task` line is
judged as a full prompt, and refuses there.

A file edited after its render refuses as it does today. An edit inside the section moves the task-sha.
An edit above it moves `<n>`, so the pointer line differs. An edit above the section that adds no
line is not seen, as today, and the pointer sends the agent past it.

### The new refusal

The key `hooks.spawn-guard.role-handoff.pointer-line` has the slots `count`, `read`, `want`, `route` and
`author`, in that order. `read` is the prompt's second line cut to 120 characters, or `(end)`. `want` is
the whole line the guard derived. Its unit text in `tools/roles/instructions.toml`:

> BLOCKED by spawn-guard: rule 6 (TOOL-aCountedHours-25) refused this Agent call: the prompt holds no
> `## Task` section, so it must be exactly the two lines `--part pointer` prints, and it is not. Resend
> those lines, or re-render a file changed since. Below, in order: how many lines the prompt holds, what
> its line 2 reads, what line 2 must read, the route that passes, and the `prompts.author` line.

It gets a section in `tools/playbook/templates/hook-message.template.md`, and
`python tools/playbook/render_playbook.py --render-scope messages` renders `messages.json`.

### The allowance

A role agent's shell write is held to the `### allowance` of its work order, which
`readWorkOrderAllowance` reads from the first record of the agent's transcript. Today a prompt with no
`## Task` section answers `{ why }`, and `tools/hooks/scratch-guard.js#checkShellWrites` then admits the
write on its class alone with one witness line. A pointer prompt would take that path.

The change sits at the point where no `## Task` line was found. The prompt's blank ends are trimmed
before its first line is read, because the spawn guard admits a pointer prompt with blank ends. When
that line is the prompt's one marker line, read by `extractHandoffMarker`, a new function
`readPointedTask(marker, starts)` returns the section of the file at the marker's `path`. It tries the
checkout above `CLAUDE_PROJECT_DIR`, then the one above the payload `cwd`, each through
`resolveToplevel`. It returns the first section whose digest is the marker's `task-sha`. The walk that
follows is today's, run over that section.

- No file whose section has that digest: `{ deny }`, naming the path and the digest wanted. A work order
  that cannot be trusted to narrow is refused today for the same reason. The agent cannot widen its own
  allowance by editing the file.
- `from` names the prompt file, so the refusal points at the text that narrowed. `marker` comes from
  that same trimmed first line. So a full prompt led by a blank line also returns its marker, where base
  returned an empty one.
- A prompt with no `## Task` line and no marker on line one keeps today's `{ why }`. A harness child's
  prompt is that case, and `tools/workflows/unattended-build.test.sh` holds an arm on it.

`readWorkOrderAllowance(data, env = process.env)` takes the environment as an optional second
argument, so its callers with one argument keep working.

The digest and the section reader are needed in both hooks. `extractTaskSection` and `buildTaskDigest`
move from `tools/roles/spawn-guard.js` to `tools/hooks/scratch-guard.js` and are exported there.
`spawn-guard.js` calls them through `loadScratchGuard()`, as it calls `readUnfencedLines`.

### Inventory

| Name | Kind | Cell | Lexicon answer |
|---|---|---|---|
| `render_pointer_prompt` | function in `tools/roles/handoff.py` | `py.function` | OK |
| `renderPointerLine` | function in `tools/roles/spawn-guard.js` | `js.function` | OK |
| `readPointedTask` | function in `tools/hooks/scratch-guard.js` | `js.function` | OK |
| `hooks.spawn-guard.role-handoff.pointer-line` | message key | none declared | not graded |
| `pointer` | value of `--part` | none declared | not graded |

Each answer is `python tools/lexicon/lexicon.py --suggest <name> --as <cell>`, run on 2026-12-22.

### The texts

- `tools/roles/SKILL.template.md`: both render commands take `--part pointer`, and the sentence on the
  prompt says it is the two printed lines, unchanged. `bash tools/roles/adopt-roles.sh --scaffold`
  renders `.claude/skills/build/SKILL.md`.
- `help/roles.md`: the "Hand one task to one agent" recipe and step 5 show the pointer form. "What the
  hooks refuse" gains the pointer refusal. The page says that `--part task` still works. It also says
  when to use it: for an agent started in another worktree, which does not hold the file.
- `tools/roles/instructions.toml`, unit `route-agent.said`: the command takes `--part pointer`.
- `tools/hooks/instructions.toml`, the four units that spell `--part task`, and the route line
  `tools/hooks/scratch-guard.js#renderRoleDeny` composes: the same change.
- `tools/hooks/instructions.toml`, the outside-allowance refusal: its list reads the file its allowance was
  read from and the marker its prompt opens with. It read the work order's first record and the marker it
  opens with, and for a pointer prompt the `from` value is the prompt file.
- `tools/roles/README.md` and `tools/hooks/README.md`: the two forms, the allowance's second source, and
  the limits of section 5. The header comments of both hooks and the module text of `handoff.py` too.

### Rollout

Live at the merge, with no switch, since a full prompt is judged as before. The hooks run from the
working tree, so the builder edits `scratch-guard.js` first and `spawn-guard.js` second: the guard
calls exports the first edit adds. For the same reason an adopter takes the hooks and roles kits
together. A roles kit beside an older hooks kit refuses every `Agent` call, through rule 6's own catch.

Branch dFurnishedOrders edits `handoff.py` and one expression of `spawn-guard.js`, and is not merged. The
new behaviour is in new functions, and each shared function changes in one place.

### Files touched (estimate)

- `tools/roles/handoff.py`
- `tools/roles/spawn-guard.js`
- `tools/roles/spawn-guard.test.sh`
- `tools/roles/adopt-roles.test.sh`
- `tools/roles/instructions.toml`
- `tools/roles/messages.json`
- `tools/roles/SKILL.template.md`
- `tools/roles/README.md`
- `.claude/skills/build/SKILL.md`
- `help/roles.md`
- `tools/hooks/scratch-guard.js`
- `tools/hooks/scratch-guard.test.sh`
- `tools/hooks/instructions.toml`
- `tools/hooks/messages.json`
- `tools/hooks/README.md`
- `tools/playbook/templates/hook-message.template.md`
- `memory/map/generated/symbols.json`

The pass commit also holds this unit's acceptance ledger, which AC9 needs, its deviation records, its spec's
status header, and each generated index the pre-commit hook asks for.

### Alternatives rejected

- The marker line alone. The agent would receive a comment and no order to read anything.
- Having the guard rewrite the call's prompt from the file. It ties the kit to one harness's hook
  output, and the brief asks for plain text any harness can pass.
- Admitting blank lines between the two lines. The renderer prints none, and the ask is that one changed
  character refuses.
- Copying the two section functions into `scratch-guard.js`. Two spellings of one hash can drift.

## 5. Production-readiness checklist

- security — The prompt surface narrows: a pointer prompt holds no text a caller chose. The allowance
  read is held to the task-sha (S3). One gap opens. A full prompt fixes the agent's text at the spawn,
  while a pointer is read later, so a file edited between the admission and the agent's read reaches the
  agent unchecked. `tools/roles/handoff.py#render_reference_line` carries the same gap for a spec today.
  The README and the help page state it.
- perf / scale — The guard reads the same file once. A shell write by a pointer-spawned agent reads one
  more small file.
- error / empty / loading states — A missing file refuses at the spawn as today. A file gone or edited
  after the spawn denies the role's shell writes, naming the path.
- observability — The new refusal prints the line it wanted. The allowance refusal names the prompt file.
- risks — An agent may act before it reads the file, since nothing checks that it read. The line orders
  it, and AC10 observes one real agent. An agent in an isolated worktree does not hold an uncommitted
  prompt file, so that spawn uses `--part task`.
- testing — New arms in three suites, listed in section 7. Every criterion but AC10 is a direct probe.
- migration — N/A: no stored shape changes, and handoffs already rendered can be spawned either way.
- user docs — `help/roles.md` (S5).

## 6. Acceptance criteria

The probes of AC1 to AC7 run in a scratch clone under `%TEMP%`, so no prompt file stays in the tree. An
`Agent` payload is JSON on stdin whose `cwd` is that clone and whose `description` is the name the
render printed on stderr.

- **AC1** — When `python tools/roles/handoff.py render --role gov-prompt-writer --for gov-builder …
  --part pointer` runs, stdout is two lines: the file's marker line, and the pointer line of section 4
  whose number is the first that `grep -n '^## Task$'` prints for the written file.
  Red when: the number is counted from the section or from zero, or a third line is printed.
- **AC2** — When the same command runs with `--stdout` added, it exits 2, prints nothing on stdout and
  `git status --porcelain` lists no new file.
  Red when: a pointer to a file that was never written is printed.
- **AC3** — When AC1's stdout is the prompt of a payload piped to `node tools/roles/spawn-guard.js`, it
  exits 0. It exits 0 again with CRLF endings and blank ends.
  Red when: the guard is at base, where the same prompt exits 2 naming prompt line 2.
- **AC4** — When one thing in that prompt is changed, `node tools/roles/spawn-guard.js` exits 2 each
  time. A changed path, a changed line number, a blank line between the two, an added word and a third
  line each name the wanted line 2. A changed `task-sha` is refused by the file-marker check.
  Red when: the comparison is cut out, and the first five exit 0.
- **AC5** — When a word inside the file's `## Task` section is changed after the render,
  `node tools/roles/spawn-guard.js` exits 2 with the `task-sha` refusal. When the spec a `gov-builder`
  handoff was cut from is changed instead, it exits 2 naming that fact's key, since that handoff carries the
  spec's fact line itself. On AC1's prompt writer handoff the pointer and the full prompt both exit 0 after
  the spec moves, as at base: its work order quotes the destination's facts inside a fence, and
  the guard's `checkFactKeys` reads only unfenced lines.
  Red when: the pointer branch returns before the checks below it.
- **AC6** — When the output of `--part task` for the same handoff is the prompt,
  `node tools/roles/spawn-guard.js` exits 0, and with one character of the task changed it exits 2 naming
  the differing prompt line.
  Red when: the full form is judged by the pointer comparison.
- **AC7** — When `readWorkOrderAllowance` is called through `node -e` over a transcript whose first
  record is a pointer prompt, it returns the entries of the file's `### allowance` block and `from`
  names that file. With an entry added to the file by hand it returns `deny`, and with the file removed
  it returns `deny`. Over a full prompt and over a prompt with no marker it answers as at base.
  Red when: the pointer prompt answers `why`, so a write outside the allowance is admitted.
  fixture: a rendered handoff cut for an item, or a planted one whose task holds the block.
- **AC8** — When `grep -rn -- "--part task" tools/roles/SKILL.template.md
  tools/roles/instructions.toml tools/roles/messages.json tools/hooks/instructions.toml
  tools/hooks/messages.json tools/hooks/scratch-guard.js .claude/skills/build/SKILL.md` runs, it prints
  nothing, and the same grep for `--part pointer` prints a hit in each. `help/roles.md` holds both forms.
  Red when: one carrier still sends the session to the long form.
- **AC9** — When `wc -m` counts the output of `--part task` and of `--part pointer` for one real handoff,
  the acceptance ledger states both numbers and the handoff they came from.
  Red when: the ledger repeats the figures below in place of its own.
  figure: DERIVED at observation. PINNED on 2026-12-22 at d6b74e25, on a prompt writer's handoff for this
  unit: 9,057 characters before and 474 after, the second counted on a hand-composed pointer line.
- **AC10** — When the main loop spawns one role agent with the two lines `--part pointer` printed, that
  agent's transcript shows a read of the prompt file before any other tool call, and its record under
  `.git/return-check/` holds no defect.
  Red when: the agent acts on the two lines alone, or its return answers no work order.
  permission: only the main loop can spawn, so it makes this observation after the build pass.

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`spawn-guard self-test` · `scratch-guard self-test` · `roles adopter self-test` · `roles render selftest` · `roles render wiring` · `roles catalogue` · `instruction render (one renderer of record)` · `docs` · `lexicon naming predicates` · `memory hygiene` · `check-wiring self-test` · `hook destinations self-test` · `recall floor` · `recall floor arms` · `verifier fan-out self-test` · `unattended-build self-test` · `review-join self-test` · `policy fixtures`

New arm: tools/roles/spawn-guard.test.sh · covers AC3 AC4 AC5 AC6 · `run_spawn` rows over pointer variants `write_handoff` writes; the admitted row reds against the guard at base, and the refusal rows red with the pointer comparison cut out · FLOOR_ASSERTIONS up by the rows added
New arm: tools/roles/adopt-roles.test.sh · covers AC1 AC2 AC3 · arm 6 feeds the renderer's `--part pointer` output to the guard; one word changed in either spelling of the line reds it · FLOOR_ASSERTIONS and arm 6's two SKIP counts up by the rows added
New arm: tools/hooks/scratch-guard.test.sh · covers AC7 · `run_shell_write` rows over a pointer prompt and its planted file; the out-of-allowance row is admitted by the reader at base · FLOOR_ASSERTIONS up by the rows added

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-22 · initial draft.
- rev-2 · 2026-12-22 · §4 The allowance, The texts, Files touched · AC5 · folds four deviation records, with
  no design change:
  `2026-12-22-build-TOOL-aCountedHours-25-deviation-1` (the blank ends trimmed before line one),
  `2026-12-22-build-TOOL-aCountedHours-25-deviation-2` (AC5's moved spec observed on a builder's handoff),
  `2026-12-22-build-TOOL-aCountedHours-25-deviation-3` (the outside-allowance text),
  `2026-12-22-build-TOOL-aCountedHours-25-deviation-4` (the records and indexes in the commit).

## 10. Reuse audit

No existing seam fits the pointer line itself. `python tools/codebase-map/house_index.py`, run on
2026-12-22, has no row for a prompt handed by path, and a search of `tools/` for `extractTaskSection`
and `buildTaskDigest` finds them only in `spawn-guard.js`. This build has no scout record. The rest
extends what exists:

- `tools/roles/spawn-guard.js#checkHandoffSpawn`, one branch at the comparison, and
  `tools/roles/spawn-guard.js#readSectionLead`, which already gives the line number.
- `tools/roles/handoff.py#main`, one more value of `--part`, and its `TASK_HEAD_RE`.
- `tools/hooks/scratch-guard.js#readWorkOrderAllowance`, `extractHandoffMarker` and `resolveToplevel`.
- `tools/roles/handoff.py#render_reference_line`, whose order to read a whole file before acting is the
  wording this line follows.

One finding differs from the brief. It names the guard as the only reader of the prompt's text.
`readWorkOrderAllowance` reads it too, for the allowance, so S3 is here.

Records read: TOOL-aOrientedCast-7 for the guard, TOOL-aOrientedCast-27 for the name both sides derive,
TOOL-dBoundRoles-7 for the allowance, TOOL-dFreeFlow-4 for the handoff by reference.

Recall terms used: spawn guard, rendered handoff, task-sha, marker, framing, prompt-writer, framed-by,
freeform prompt, by reference, direct spawn, retype, allowance.
