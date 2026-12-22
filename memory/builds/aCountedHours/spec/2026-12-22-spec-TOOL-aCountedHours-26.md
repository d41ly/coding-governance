# TOOL-aCountedHours-26 — the prompt writer renders the next role's prompt and returns the two lines that start it

**Status:** CLOSED · rev-2 · 2026-12-22 · node a · Tier-2 · base dcfa9270 · streams tooling · order 2 · closes TOOL-aCountedHours-26

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md](../build/2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md) | research | TOOL-aCountedHours-25 TOOL-aCountedHours-27 |
| [2026-12-22-build-TOOL-aCountedHours-26-1-acceptance-ledger.md](../build/2026-12-22-build-TOOL-aCountedHours-26-1-acceptance-ledger.md) | log | — |
| [2026-12-22-build-TOOL-aCountedHours-26-deviation-5.md](../build/2026-12-22-build-TOOL-aCountedHours-26-deviation-5.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-26-deviation-6.md](../build/2026-12-22-build-TOOL-aCountedHours-26-deviation-6.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-26-deviation-7.md](../build/2026-12-22-build-TOOL-aCountedHours-26-deviation-7.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-26-widen-3.md](../build/2026-12-22-build-TOOL-aCountedHours-26-widen-3.md) | widen | — |
| [2026-12-22-prompt-TOOL-aCountedHours-25-brief.md](../prompts/2026-12-22-prompt-TOOL-aCountedHours-25-brief.md) | research | TOOL-aCountedHours-25 TOOL-aCountedHours-27 |
| [2026-12-22-prompt-TOOL-aCountedHours-33-fold.md](../prompts/2026-12-22-prompt-TOOL-aCountedHours-33-fold.md) | research | TOOL-aCountedHours-25 TOOL-aCountedHours-27 TOOL-aCountedHours-29 TOOL-aCountedHours-30 TOOL-aCountedHours-31 TOOL-aCountedHours-33 |
| [2026-12-22-review-TOOL-aCountedHours-25-diff-review-round1.md](../reviews/2026-12-22-review-TOOL-aCountedHours-25-diff-review-round1.md) | diff-review | TOOL-aCountedHours-25 TOOL-aCountedHours-27 |

<!-- /gen:spec-records -->

## 1. Goal

A framed spawn costs the main session two renders, because only the prompt writer's return reaches the
renderer and only the main session calls it. This unit gives the prompt writer the renderer: it frames
the task, renders the destination and returns the two lines that start it. The main session makes one
render and two short spawns, and a framing the renderer refuses goes back to the agent that wrote it.

## 2. Scope (IN)

- **S1** — `render --role gov-prompt-writer --for <role>` writes one `### destination` block into the
  writer's `## Task`, inside the bytes its task-sha covers. The block holds the destination's own
  render arguments as one line of JSON, and the `frame` command to run. Observed by AC1.
- **S2** — The verb `handoff.py frame <the writer's handoff path>`. It reads the framing as JSON on
  stdin and the arguments from the file, renders the destination, writes its handoff file, and prints
  the two pointer lines of TOOL-aCountedHours-25 on stdout and the description on stderr.
  Observed by AC2 and AC3.
- **S3** — `frame` refuses, writing nothing, a framing `--framed-by` would refuse, and a writer's
  handoff it cannot trust. One function grades the framing for both routes. Observed by AC4 and AC5.
- **S4** — `checkFrameCaller` in `tools/hooks/scratch-guard.js` refuses a command that runs `frame`
  from any caller whose type is not `gov-prompt-writer`, the main session included.
  Observed by AC6.
- **S5** — The role text and the return template of `gov-prompt-writer`: it finishes by running the
  named command, corrects a refused framing, and returns the typed fields `spawn` and `description`.
  Observed by AC7 and AC10.
- **S6** — The `reads:` list of a `--read` render gets its own `### reads` heading, so the spawn guard
  admits a prompt carrying one, the destination's that `frame` renders included. Observed by AC8.
- **S7** — The driver's side: the build Skill, `help/roles.md`, both kit READMEs and the spawn guard's
  framing refusal name the new route first and `--framed-by` as the fallback. Observed by AC9.

## 3. Non-goals (OUT)

- The pointer lines and their admission by the spawn guard, which are TOOL-aCountedHours-25's.
- Entry points, the block of moved paths and the stale-spec refusal, which are TOOL-aCountedHours-27's.
- Removing `--framed-by`. It stays as it is, and serves the cases §4 names.
- A framing over several destinations in one call, which is TOOL-dFurnishedOrders-2.
- Any change to `prompts.author`, its default, or `checkFraming` in the spawn guard.
- The harness route, whose scripts compose their own prompts.
- A hand edit of a kit version. The lander mints versions at the landing.

### Edges

- **consumes-from** `TOOL-aCountedHours-25` — `render_pointer_prompt(text)`, which takes the prompt
  file's text alone and returns both lines, and the two-line prompt the guard admits. Without them
  `frame` has nothing short to print.
- **hands-off** `TOOL-aCountedHours-27` — the `frame` verb, the framing JSON it reads, the recorded
  arguments with their `input` map, and the one call site where both routes place a framing.

## 4. Design

### Current code

| Fact | Where |
|---|---|
| `--for` shows the writer the destination's work order, and records none of the arguments that made it | `tools/roles/handoff.py#render_for_work_order` |
| That render drops an input the destination does not read, the rows file it does not read, and an allowance with no item | `tools/roles/handoff.py#render_for_work_order` |
| The framing is graded in the tail of the function that finds the transcript | `tools/roles/handoff.py#read_framing` |
| `render_handoff` takes a framing only as an agent id | `tools/roles/handoff.py#render_handoff` |
| A population past the bound is cut, and its last line names the writer's transcript | `tools/roles/handoff.py#render_framing_blocks` |
| A file's marker, path and both hashes are re-derived by one function | `tools/roles/handoff.py#check_handoff` |
| A command's heads, past launchers, prefixes and substitutions, have one reader, and heredoc bodies are blanked | `tools/hooks/scratch-guard.js#scanCommandHeads` |
| The role-gate arm knows the caller by `agent_type`, which the main session does not carry | `tools/hooks/scratch-guard.js#checkRoleGate` |
| The hooks admit `frame` from the writer today, its framing in a quoted heredoc | probe of the hook over a payload, 2026-12-22 |

### The recorded arguments

`derive_destination_args` returns the destination's render arguments, and `render_for_work_order`
renders from the same value, so what the writer reads and what `frame` renders cannot differ:

| Key | Value | Kept when |
|---|---|---|
| `role` | the `--for` slot | always |
| `input` | the `--input` map, less every input the destination does not read | not empty |
| `item` | the `--item` tag | given |
| `allowance` | the `--allowance` paths | an item is given, since a render with none refuses them |
| `card` | the `--card` value | given |
| `upstream` | the rows file | given and read by the destination |
| `read` | the `--read` keys | given |

Build and unit are not repeated: they are the writer's own marker's, and one build and unit serve both.
Paths are recorded as given, and a relative one is read from the repository root, as `render` reads it.
The writer's `question` is recorded only where the destination reads `input:question` too.

`render_destination_block` writes the block, authored text in the `material` slot, after the handed
blocks. The JSON is one ASCII line opening with `{`, so no value in it can stand as a heading, a fact
line, a marker or a fence:

```
### destination

{"role": "gov-builder", "input": {"spec": "memory/builds/xFix/spec/s.md"}}

When the framing is ready, run this with it on stdin as one JSON object:
python tools/roles/handoff.py frame memory/builds/xFix/prompts/2026-12-22-prompt-X-1-1-prompt-writer.md
```

The command names the kit's own path and the file being rendered. `render_handoff` therefore derives
its output path before it composes the blocks, where today it derives it after.

### The verb

`print_framed_spawn(root, memory_root, charter_path, path, text)` runs these steps. A refusal is exit 1,
step 6's one exception aside, with `handoff: ` lines on stderr and nothing written:

1. `check_handoff` over the path. A file edited since its render is refused with that function's lines.
2. The marker's role is `gov-prompt-writer`, and the path is under that build's `prompts/` folder.
3. `read_destination_args` reads the JSON of the one `### destination` heading outside every fence in
   `## Task`. None, more than one, or a line that is no JSON object is refused, saying to render the
   prompt writer again with `--for`.
4. `check_framing_return` grades the text on stdin.
5. A population longer than `roles_lib.FRAME_LIST_BOUND` is refused, naming its count and the bound. The
   refusal tells the writer to return the framing itself, so the driver renders with `--framed-by`,
   which names the transcript that holds the full list.
6. `render_handoff` renders the destination with the recorded arguments and the graded framing. Any
   refusal of that render is printed as it stands. A refused `--read` set exits 2, as in `render`.
7. The file is written, `render_pointer_prompt`'s two lines are printed on stdout, and stderr carries
   the render's notes and its `handoff: description — <name>` line.

`render_pointer_prompt(text)` is unit 25's function, called as that unit shipped it. It takes the prompt
file's text alone and derives both lines from it, the marker line and the pointer line. It already stands
outside `main`, whose `--part pointer` branch calls it too, so no derivation moves and both callers compose
the two lines once.

`Framed by:` names the writer's own path and task-sha, so `checkFraming` admits the spawn unchanged.

`check_framing_return(text, root, work_order, said)` is the tail of `read_framing`, moved: the return
template, the refusal arm, `outcome` `framed`, both `job` and `nostop`, and `check_authored_lines` over
every field of `FRAMING_FIELDS`. `said` opens each refusal: the `--framed-by` id on the old route,
`frame` on the new one. `read_framing` calls it, so there is one rule for two routes.

`render_handoff` gains one keyword, `framed`, the `(fields, answers, transcript)` triple `read_framing`
returns today. With it, no transcript is read. Everything after that point is shared, so a framing
is placed at one call site whichever route it took.

### The caller check

`checkFrameCaller(cmd, data)` returns null at once unless the command text holds both `handoff.py` and
the word `frame`. It then walks `scanCommandHeads` with `inline`, `reserved` and the tool's name, so a
substitution, an `if` and a `bash -c` body are read. An entry whose head's basename is `handoff.py` and
whose next word is `frame` is the verb. The call is admitted only when `data.agent_type` is
`gov-prompt-writer`.

It runs in `main`'s shell branch, for Bash and PowerShell, after the role-gate arm and before the
shell-write arm. A throw refuses, for every caller: only a command naming both words can reach the walk,
so a defect cannot block other work. The refusal renders `hooks.scratch-guard.frame-caller`. It names
the caller and the command, and the route: render the prompt writer with `--for`, spawn it, and
spawn the role with the lines it returns. The text is one unit in `tools/hooks/instructions.toml`, one
section of the hook-message template, and one `refusal` row of `tools/hooks/scratch-guard.fragment.json`
whose `remedy` is that route and whose `actor` is `driver`.

### The role

The return template becomes `outcome:framed, job:text?, population:text?, added:text?, nostop:text?,
spawn:text?, description:text?`. `spawn` is the two lines, joined by a newline. Two shapes of `framed`
are legal: `spawn` with `description`, and `job` with `nostop` for the `--framed-by` route.

The body changes in these sentences and no others:

- What it does: it frames the task, and it renders that task through `frame`. The one file its pass
  adds is the handoff the verb writes.
- How it ends: run the command under `### destination`, the framing in a quoted heredoc. Return
  `spawn` and `description` exactly as printed, and no framing field.
- A refusal naming a framing field: correct that field and run the command again. A second refusal
  naming the same field, or one no framing can answer, is the refusal arm, its `remedy` the line printed.
- A refusal that says to return the framing itself: return `job`, `nostop` and the rest.

The `never` entry on writing a file is reworded to except the handoff `frame` renders. The body is
rewritten to fit: `budget` stays 6144, and the static block measures 5932 bytes, PINNED 2026-12-22 from
the render's own `load-set` note.

### The `reads:` list

`--read` places `reads:` with no heading, so where the block before it is fenced, `checkBlockFences`
reads the list as text after that block's fence and refuses the spawn (TOOL-dReboundCard-3). A probe on
2026-12-22 over a real `--for gov-builder --read` render showed the refusal, and none once the list
opened with `### reads`. The one line of `render_handoff` that composes the list gains that heading. The
writer's own list stays where it is, and `frame` hands the destination its own from the recorded keys.

### When `--framed-by` still serves

A population over the bound, a writer's handoff rendered before this unit, and a harness that runs no
`scratch-guard.js` and wants its main session to hold the render. The driver takes it whenever the
return holds `job` and no `spawn`.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `derive_destination_args`, `render_destination_block`, `read_destination_args`, `check_framing_return`, `print_framed_spawn`, `write_prompt_file` | functions, `tools/roles/handoff.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `check_frame_cases`, `run_handoff_verb` | functions, `tools/roles/render_agents.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `checkFrameCaller`, `renderFrameDeny` | functions, `tools/hooks/scratch-guard.js` | the lexicon's `js.function` cell (`--suggest`: OK) |
| `frame` | verb of `handoff.py` | none |
| `### destination`, `### reads` | block headings | none |
| `spawn`, `description` | return fields of `gov-prompt-writer` | none |
| `hooks.scratch-guard.frame-caller` | message key, its rule `frame-caller` | none |

`write_prompt_file` is the shared tail of both render routes. `renderFrameDeny` composes the refusal for a
refused caller and for a throw. `check_frame_cases` holds the arm's cases, and `run_handoff_verb` runs one
verb for them.

### What it does not check

- A call the scan cannot see: the module imported by a script, a renamed copy, a verb built at runtime.
  The check stops forgetting, as every arm beside it does. A machine with no hook has no caller check.
- That the writer's lines are the ones `frame` printed. The spawn guard refuses altered ones.
- That a source is unchanged between the writer's render and `frame`. The destination's facts are cut
  fresh by `frame`, so the framing may answer older text, as on the `--framed-by` route today.

### Files touched (estimate)

- `tools/roles/handoff.py`
- `tools/roles/render_agents.py`
- `tools/roles/agents/gov-prompt-writer.agent.md`
- `tools/roles/spawn-guard.js`
- `tools/roles/instructions.toml`
- `tools/roles/messages.json`
- `tools/roles/SKILL.template.md`
- `tools/roles/README.md`
- `tools/hooks/scratch-guard.js`
- `tools/hooks/scratch-guard.test.sh`
- `tools/hooks/scratch-guard.fragment.json`
- `tools/hooks/instructions.toml`
- `tools/hooks/messages.json`
- `tools/hooks/README.md`
- `tools/playbook/templates/hook-message.template.md`
- `help/roles.md`
- `.claude/agents/gov-prompt-writer.md`
- `.claude/roles.json`
- `.claude/skills/build/SKILL.md`
- `.claude/hook-packs.json`
- `memory/map/generated/symbols.json`

`.claude/hook-packs.json` mirrors the fragment's refusal rows. The commit also holds this unit's ledger, its
deviation records, its spec's status header, and each generated index the pre-commit hook asks for.

dFurnishedOrders edits `render_handoff` on an unmerged branch and does not touch `read_framing`, read
from its diff on 2026-12-22. The shared lines this unit edits in `render_handoff` are the new keyword,
the framing read, the moved output path, the one block appended and the `### reads` heading.

### Alternatives rejected

- **`spawn` typed `list`.** `extract_return_object` reads a template holding a `list` field from JSON
  alone, so every `key: value` return `--framed-by` reads today would be refused.
- **`frame` finding the writer's transcript**, so a long population is cut as today. It would scan every
  agent transcript of the session to learn its own caller, for a case the kept route already serves.
- **The caller check in `handoff.py`.** The script cannot see who called it. The hook can.
- **The arguments in the marker line.** Every marker reader in two kits would change with it, and
  the marker sits outside the bytes the task-sha covers.

## 5. Production-readiness checklist

- **security** — One new write path: an agent whose class is `none` causes one file under its own
  build's `prompts/` folder. The renderer composes and names that file. The framing passes the
  checks it passes today, the arguments come from bytes the task-sha covers, and no caller but the
  writer reaches the verb through a hooked shell. An allowance is the one the driver recorded.
- **perf / scale** — One render moves from the main session to the writer. The guard adds one text
  test to a shell call, and the walk only where both words appear.
- **error / empty / loading states** — Empty stdin is refused as a return with no object. A missing
  block names the re-render. A refused call leaves no file.
- **observability** — Both handoffs stay on record, joined by the `Framed by:` line, and the
  arguments are readable in the writer's.
- **risks** — A writer that loops on a refusal. The role text ends it at the second refusal of one field.
- **testing** — Two arms, §7, each seen red by the main loop.
- **migration** — None. A writer's handoff rendered before this unit has no block, and `frame` says to
  render it again. `--framed-by` still reads its return.
- **user docs** — `help/roles.md`, step 5 of "How a task reaches an agent", the receiving session's
  paragraph and "What the hooks refuse", with both kit READMEs.

## 6. Acceptance criteria

A pass cannot type `frame` in a shell once S4 stands, and no builder is a prompt writer. AC1 to AC5 are
therefore probed in process: a Python script in the scratchpad calls `handoff.main([...])`, or
`render_agents.check_framing_arm(state)` with `state = {"n": 0, "fail": []}`, which must end with an
empty `fail` and `n` above zero.

- **AC1** — When `render --role gov-prompt-writer --for gov-builder` runs with a `question`, a `spec`, an
  `--item`, an `--allowance` and a `--read`, the file holds one `### destination` heading outside every
  fence, whose JSON carries those arguments and no `question`. `handoff.py check <file>` passes, and
  after one character of that JSON is changed it names `task-sha`. With no `--item` the JSON carries no
  `allowance`.
  Red when: the block is added after the section is hashed, or an argument is left out.
- **AC2** — When `frame` is given that file and a good framing, stdout is exactly two lines, stderr
  carries `handoff: description — `, and the destination's file exists. Its `## Task` section equals the
  one `render --framed-by` gives for the same arguments and framing, the prompt file's own name aside.
  Red when: `frame` drops one recorded argument, or prints the section and not the pointer.
- **AC3** — When `tools/roles/spawn-guard.js` is given an `Agent` payload whose `prompt` is those two
  lines, whose `description` is the printed name and whose type is the destination, it exits 0.
  Red when: the `Framed by:` line names any path or task-sha but the writer's.
  fixture: a real render in this worktree, both files deleted by the probe.
- **AC4** — When `frame` is given in turn no `nostop`, a field the template does not name, a `job` with
  a `### allowance` line, `outcome` `refused`, empty stdin, a population of thirteen entries, a
  handoff edited after its render, a `gov-builder` handoff, and a writer's handoff with no
  `### destination`, it exits 1 naming the fault, and the `prompts/` folder is unchanged.
  Red when: any one of the nine renders, or a refusal leaves a file.
  figure: thirteen is one past `roles_lib.FRAME_LIST_BOUND`, DERIVED from that constant.
- **AC5** — When `render --framed-by` reads a return holding `job` and `nostop`, it renders as before
  this unit. A return holding only `spawn` and `description` is refused, naming `job` and `nostop`.
  Red when: `read_framing` no longer reaches `check_framing_return`.
- **AC6** — When `tools/hooks/scratch-guard.js` is given a payload running `handoff.py frame`, it exits 0
  for `agent_type` `gov-prompt-writer`. It exits 2, its last line `rule — frame-caller`, for no
  `agent_type`, for `gov-builder` and for `general-purpose`. It does so for the plain command, for one
  inside `$( )`, for one inside `bash -c`, and for the PowerShell tool. `handoff.py render`,
  `handoff.py check` and a `grep` for the words `handoff.py frame` exit 0 from the main session.
  Red when: the check returns null for a caller with no `agent_type`, or matches the text and not the head.
- **AC7** — When `roles_lib.check_return` grades `{"outcome": "framed", "spawn": "a\nb", "description":
  "c"}` for `gov-prompt-writer`, it returns no defect. The `load-set` note of a writer's render reads no
  more than the role's `budget`, and `grep -c "handoff.py frame\|### destination" .claude/agents/gov-prompt-writer.md`
  prints at least 1.
  Red when: the body is appended to and not rewritten, or the agent file is stale.
  figure: the `budget` is 6144, PINNED at base.
- **AC8** — When the writer is rendered with `--for gov-builder --read <key>`, and `frame` then renders the
  builder, `tools/roles/spawn-guard.js` admits both prompts, and the builder's task carries `### reads`
  with that key.
  Red when: the list is written with no heading, which the same probe shows refused at base.
- **AC9** — When `grep -c "handoff.py frame" help/roles.md tools/roles/README.md tools/hooks/README.md`
  runs, each file prints at least 1. `.claude/skills/build/SKILL.md` tells the driver to spawn the role
  with the lines the prompt writer returned. The spawn guard's refusal of an unframed builder names that
  route before `--framed-by`.
  Red when: a page still orders two renders, or the Skill was not re-rendered.
- **AC10** — When the main loop renders a real `gov-prompt-writer` for a role, spawns it by its pointer
  and spawns the role with the lines it returned, both spawns are admitted, and the main session ran
  `handoff.py render` once.
  Red when: the writer returns a framing and no `spawn`, or the lines are refused.
  cost: two agents.
  permission: the main loop's own observation, since a unit pass spawns no agent.

## 7. Gates

`memory hygiene` · `lexicon naming predicates` · `roles catalogue` · `roles render selftest` · `roles render wiring` · `roles adopter self-test` · `spawn-guard self-test` · `scratch-guard self-test` · `docs` · `instruction render (one renderer of record)` · `check-wiring self-test` · `hook destinations self-test` · `recall floor` · `recall floor arms` · `verifier fan-out self-test` · `unattended-build self-test` · `review-join self-test` · `policy fixtures`

New arm: tools/roles/render_agents.py · covers AC1 AC2 AC4 AC5 · `check_framing_arm`, whose fixture gains the `frame` cases, staged by a `check_framing_return` that returns the fields ungraded · none
New arm: tools/hooks/scratch-guard.test.sh · covers AC6 · the payload rows of AC6, staged by `checkFrameCaller` returning null · `FLOOR_ASSERTIONS`, by the rows added

The legs after `docs` are owed by the guards the touched files trip. No pass runs a suite. The main loop
observes each arm red on its staged break and green restored.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-22 · initial draft, from `2026-12-22-prompt-TOOL-aCountedHours-25-brief` item 2.
- rev-2 · 2026-12-22 · §3 Edges · §4 The verb, Inventory, Files touched · folds three deviation records, with
  no design change, and corrects each mention of unit 25's functions to what that unit built, by item 8 of
  `2026-12-22-prompt-TOOL-aCountedHours-33-fold`:
  `2026-12-22-build-TOOL-aCountedHours-26-deviation-5` (`frame` prints through unit 25's one function),
  `2026-12-22-build-TOOL-aCountedHours-26-deviation-6` (the mirror and the records in the commit),
  `2026-12-22-build-TOOL-aCountedHours-26-deviation-7` (the four helpers).

## 10. Reuse audit

The seam is the framing cycle of TOOL-dBoundRoles-4, scouted in
`2026-10-25-build-TOOL-dBoundRoles-1-reuse-scout-b.md`, whose row names `render_handoff` as the place
authored text enters. No scout record of aCountedHours exists. This unit extends `read_framing`,
`render_for_work_order` and `render_handoff` in `tools/roles/handoff.py`, and calls `check_handoff`,
`render_framing_blocks` and `derive_answers_value` unchanged. The caller check reuses `scanCommandHeads`
and `buildBaseName` in `tools/hooks/scratch-guard.js`, and takes its place beside `checkRoleGate`.

The recall query found TOOL-dReboundCard-3, whose defect still stands at base and is closed by S6, and
TOOL-dBlankedReceipt-4, a framing returned through the hand-back tool, which the typed lines avoid because
no renderer reads them from a transcript.

`gotchas.py --for-paths` over the two scripts selects `two-answers-to-one-question`, answered by the one
grading function and the one argument deriver, and `fixture-passes-by-finding-nothing`, answered by the
`n` above zero that the probe requires.

Recall terms used: agent_type role-gate scratch-guard frame framing prompt-writer work-order refusal main-loop spawn-guard gov-prompt-writer framed-by handoff
