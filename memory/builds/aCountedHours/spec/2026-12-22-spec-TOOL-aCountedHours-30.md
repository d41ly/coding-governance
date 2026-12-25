# TOOL-aCountedHours-30 — the drift block reaches the builder's framing alone, and the review's renderer texts and rows are repaired

**Status:** CLOSED · rev-3 · 2026-12-23 · node a · Tier-2 · base dcfa9270 · streams tooling · order 5 · closes TOOL-aCountedHours-30

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-aCountedHours-30-1-acceptance-ledger.md](../build/2026-12-22-build-TOOL-aCountedHours-30-1-acceptance-ledger.md) | log | — |
| [2026-12-22-build-TOOL-aCountedHours-30-deviation-14.md](../build/2026-12-22-build-TOOL-aCountedHours-30-deviation-14.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-30-deviation-15.md](../build/2026-12-22-build-TOOL-aCountedHours-30-deviation-15.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-30-deviation-16.md](../build/2026-12-22-build-TOOL-aCountedHours-30-deviation-16.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-30-deviation-21.md](../build/2026-12-22-build-TOOL-aCountedHours-30-deviation-21.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-30-widen-5.md](../build/2026-12-22-build-TOOL-aCountedHours-30-widen-5.md) | widen | — |
| [2026-12-22-build-TOOL-aCountedHours-30-widen-6.md](../build/2026-12-22-build-TOOL-aCountedHours-30-widen-6.md) | widen | — |
| [2026-12-22-prompt-TOOL-aCountedHours-29-brief.md](../prompts/2026-12-22-prompt-TOOL-aCountedHours-29-brief.md) | research | TOOL-aCountedHours-29 |
| [2026-12-22-prompt-TOOL-aCountedHours-33-fold.md](../prompts/2026-12-22-prompt-TOOL-aCountedHours-33-fold.md) | research | TOOL-aCountedHours-25 TOOL-aCountedHours-26 TOOL-aCountedHours-27 TOOL-aCountedHours-29 TOOL-aCountedHours-31 TOOL-aCountedHours-33 |
| [2026-12-23-prompt-TOOL-aCountedHours-39-fold.md](../prompts/2026-12-23-prompt-TOOL-aCountedHours-39-fold.md) | research | TOOL-aCountedHours-36 TOOL-aCountedHours-37 TOOL-aCountedHours-38 TOOL-aCountedHours-39 |
| [2026-12-22-review-TOOL-aCountedHours-29-diff-review-round2.md](../reviews/2026-12-22-review-TOOL-aCountedHours-29-diff-review-round2.md) | diff-review | TOOL-aCountedHours-29 |

<!-- /gen:spec-records -->

## 1. Goal

The prompt writer is told to refuse a stale spec even when it frames the role sent to repair that spec,
and it reads a unit's own commits as staleness. This unit gives the drift block to a product-writing
destination alone and sets the unit's own commits apart. It also repairs the texts and self-test rows
the closing review found on the renderer side: items H3, M2, M3, M4, M6, L1 and L2.

## 2. Scope (IN)

- **S1** — H3, the destination: `render_handoff` fills `input:spec-drift` only where the `--for` role's
  `writes` is `product`. Observed by AC1.
- **S2** — H3, the commits: `render_spec_drift` lists the commits of the spec's own unit, and the
  declared paths gone by them, under their own headings and nowhere else. Observed by AC2 and AC3.
- **S3** — H3, the texts: the role text says the unit's own commits are no staleness, inside its present
  `budget`. The build Skill, `help/roles.md` step 5 and the kit README say which framing carries the
  block. Observed by AC4 and AC5.
- **S4** — M2, the commands: every spawn command the roles kit prints and every one `help/` documents
  carries `--part pointer`, and each rendered copy follows. Observed by AC6 and AC7.
- **S5** — M2, the check: self-test arm 29 finds every such command, counts the ones it read, and reds
  on one with no `--part pointer`. Observed by AC6.
- **S6** — M3: arm 28 puts the untracked file on disk and adds a tracked file missing from the working
  tree, so each half of the entry-point condition has a row that needs it. Observed by AC8.
- **S7** — M4: one `frame` case records every key `derive_destination_args` can write, and compares the
  destination's task with the `--framed-by` render of the same arguments. Observed by AC9.
- **S8** — M6: arm 27 requires the `### reads` heading, and the spawn guard's suite holds one row that
  admits the headed list and one that refuses the headingless one. Observed by AC10.
- **S9** — L2: two refused `frame` cases, a work order outside `prompts/` and a role absent from the
  catalogue, and one check that every refusal `print_framed_spawn` raises was reached. Observed by AC11.
- **S10** — L1: the kit README states what `derive_destination_args` records. Observed by AC12.

## 3. Non-goals (OUT)

- Everything in `tools/hooks/`, which is TOOL-aCountedHours-29's: items H1, H2, M1, M5 and L3.
- A new behaviour the review does not name. A sibling unit's commit on a declared path is still drift.
- The bare mentions `handoff.py render --role gov-spec-writer` of the loop page and the unattended kit.
  They name a verb and are no command a session can run as it stands.
- An edit to the CLOSED specs 25 to 27. The main loop folds their deviation records after this unit.
- The harness route, `prompts.author` and its default.
- A hand edit of `KIT_ROLES_VERSION`. The lander mints kit versions at the landing.

### Edges

none

## 4. Design

One spec holds seven items because they are one review's batch on one write set, the exception
`doc.build-method#m2-the-spec-set-decompose-detect-classify-act` states.

### Current code

| Fact | Where |
|---|---|
| The block is filled wherever `--for` meets `--input spec=`, whatever the role | `tools/roles/handoff.py#render_handoff` |
| The role catalogue is loaded in the same function, some lines below that fill | `tools/roles/handoff.py#render_handoff` |
| Every commit since the minting one that touches a declared path is listed alike | `tools/roles/handoff.py#render_spec_drift` |
| One reader answers the single unit id a text names, else None | `tools/roles/handoff.py#extract_label_unit` |
| Of the seven roles that read `input:spec`, `gov-builder` alone writes `product` | probe of `load_composition`, 2026-12-22 |
| Both commands of the unframed-spawn refusal lack the flag | `tools/roles/spawn-guard.js#checkFraming` |
| `src/planted.py` is named in arm 28 and never written | `tools/roles/render_agents.py#check_orienting_arm` |
| Every `frame` fixture records `role` and `input.spec` alone | `tools/roles/render_agents.py#check_frame_cases` |
| Arm 27 matches the list with or without its heading | `tools/roles/render_agents.py#check_frame_arm` |

### The destination

The fill moves below the function's own `load_composition` call and gains one condition:
`roles[for_role]["keys"].get("writes") == "product"`. No role name is typed, so a repository's own
product role gets the block too. For any other destination the optional key reads as not supplied, on the
`Not supplied, optional:` line. `--input spec-drift=` stays refused.

### The unit's own commits

The own unit is the first id `LABEL_UNIT_RE` finds in the spec's first line. A commit is the unit's own
where `extract_label_unit` of its subject answers that id. So a subject naming two units is never set
apart, and an error shows a commit as drift rather than hiding it.
A scan of `git log --format=%s` on 2026-12-22 read 4000 commits, PINNED: 193 subjects name two or more
ids, and none of those opens `build(`.

A path gone since is the unit's own deletion where the newest commit that deleted it is the unit's own:
`git log -1 --diff-filter=D --format=%s <minted>..HEAD -- <path>`, under `--literal-pathspecs` and inside
the function's existing `try`. A probe on 2026-12-22 found the right commit for a file deleted, a file
renamed and a folder removed.

With fixture values, the text is:

```
spec spec.md · rev-2 · minted at 1a2b3c4d5e6f · 4 declared path(s)
gone since: 1
- src/old.py
absent then and now: 1
- src/new.py
commits since on a declared path: 2, newest first
- 9f8e7d6 the old file goes
- 8e7d6c5 the reader moved
this unit's own commits, PLAY-aFixture-1: 1, newest first
- 7d6c5b4 build(aFixture): PLAY-aFixture-1 — its own pass
gone by this unit's own commits: 1
- src/own.py
```

- The counts of `gone since` and `commits since` leave the own ones out.
- Each commit list stops at `lib.FRAME_LIST_BOUND` under a whole count. The overflow line of the first
  names the same `git log` command as today and says it lists the unit's own commits too.
- Both own headings print with their `0`. A spec whose first line names no unit id prints one line in
  their place: `this unit's own commits: not told apart — <spec> names no unit id in its first line`.

### The role text

One bullet of `tools/roles/agents/gov-prompt-writer.agent.md` changes, to these words:

```
- `input:spec-drift` handed: if a path the spec cites is gone, or a commit changed what it
  describes, refuse before `frame`: `actor` `producer`, `remedy` naming the spec, what fails, the
  commit or path. One that moved nothing it cites is no refusal, nor are `this unit's own commits`.
  Not handed: frame a stale spec too; note it in `added`.
```

The refusal stands under the handed block alone. With no block, the framed role may be the one that repairs
the spec, so the writer frames a stale spec too and notes it in `added`.

It adds 37 bytes to a static block of 6102, so 6139 of the 6144 the role's `budget` grants, PINNED
2026-12-22 by `render_static_block` and the two bullets' byte counts.

The Skill's sentence on a `producer` refusal gains that framing `gov-spec-writer` carries no drift block, so
that spawn is not refused for the same drift. `help/roles.md` step 5 says the block comes only for a
role that writes product paths, that the unit's own commits stand apart in it, and the same exception.
The kit README's drift paragraph and the module docstring of `tools/roles/handoff.py` say both.

### The spawn commands

A scan of the tracked tree on 2026-12-22 found these commands without the flag:

| Carrier | Change |
|---|---|
| `tools/roles/spawn-guard.js`, `checkFraming` | the `writer` and the `task` string each end ` --part pointer` |
| `tools/roles/kit.toml`, two `[[drive]]` rows | each `handoff.py render --role` command ends ` --part pointer` |
| `help/roles.md`, the receiving session's recipe | the flag appended |
| `help/charter.md`, the `[[drive]]` example | the flag appended, as the row it copies |
| `AGENTS.md` and `help/reference/drive.md` | re-rendered, never typed |

The renders are `render_playbook.py --render-scope charter` and `render_playbook.py --reference`, then
`adopt-roles.sh --scaffold`. The drive line of `gov-builder` is part of its role section, so its
`role-sha` in `.claude/roles.json` moves. Its static block does not, since that block holds no drive line.
`AGENTS.md` grows by two flags, from the 24312 bytes PINNED 2026-12-22. It is over its cap of 23375
today, and `budgets.py resolve` answers `warn` for that cap, so no verdict changes.

`scan_spawn_commands(text, to_line_end)` returns each spawn command of a text, its wrapped lines joined.
A command opens at `handoff.py render --role `. It ends at the first closing backtick, closing quote at a
line's end, blank line or next `handoff.py`. In a `.js` file it ends at the line's end, since a template
literal nests backticks. It is a spawn command where it carries `--build` or `--framed-by`, and
no `--stand-in`. That test leaves out bare mentions and both synopses, which list `--stand-in`. A trial of
these rules over the files arm 29 reads found 15 commands, 8 of them without the flag, all in the
table's carriers and none a false report, PINNED 2026-12-22.

`check_spawn_commands_arm`, arm 29, reads every `.md`, `.toml`, `.js`, `.json`, `.py` and `.sh` file under
the kit directory except a `*.test.sh`. It reads every `help/` page too where the checkout holds
`help/roles.md`. It reds on:

1. a command with no `--part pointer`, naming its file and line;
2. no command read from any one of `kit.toml`, `SKILL.template.md`, `spawn-guard.js` and, where present,
   `help/roles.md`, with the whole count in the message;
3. a planted text whose flagless command is not reported, or whose bare mention is.

The plants are composed at run time, so the arm's own source holds none. The rendered agent files, Skill
and charter are held to their sources by their own render legs, so the arm does not read them.

### The rows

- **Arm 28, H3.** For each role of the real catalogue that reads `input:spec`, the fixture catalogue holds
  one of the same name with its real `writes`, reading `input:spec`. The arm renders the writer for each
  over the drifted spec. The roles handed `### input:spec-drift` equal the roles whose `writes` is
  `product`, and neither that set nor its rest is empty. The fixture spec's title names `PLAY-aFixture-1`,
  since the slug grammar does not read `fxFix`. It declares a fourth path, `src/own.py`, which a commit
  naming that id deletes. A later commit naming `PLAY-aFixture-12` touches a declared path and stays drift.
- **Arm 28, M3.** After the last `write_commit`, `src/planted.py` is written and never added, and a
  committed `src/lost.py` is unlinked. `- src/lost.py` joins the refused entries.
- **M4.** `handoff.py` gains the constant `DESTINATION_KEYS`: `role`, `input`, `item`, `allowance`,
  `card`, `upstream`, `read`, in today's order. `derive_destination_args` builds its value by walking
  it, so no key outside it is recorded. `check_recorded_arguments` runs in arm 25's fixture, whose item
  declaration and `--read` budget are already bound. There the conf declares `ROUTED_PATHS`, the
  declaration's allowance class is `product`, and the builder also reads `card:route?`. The case binds
  `roles.handoff-inputs` to `content`, so `card:route` is cut from the card file. Under `reference`, the
  default, it is derived from the build, unit and spec, and a dropped `card` would leave the arm green.
  The writer is rendered with all of `--item`, `--allowance`, `--upstream`, `--read`, `--card` and a
  `spec`. The recorded keys equal `DESTINATION_KEYS`. The `## Task` `frame` writes equals the one
  `--framed-by` writes for the same arguments and framing, the file's own name aside.
- **Arm 27, M6.** The needle becomes `\n### reads\n\nreads:\n- record:fx#section.goal 12 B\n`.
- **Spawn guard, M6.** Two variants of the suite's `fact` handoff, whose last block is fenced. One appends
  the headed list and is admitted. The other appends the list with no heading and is refused with the
  text of `hooks.spawn-guard.role-handoff.fence-extra`.
- **Spawn guard, M2.** The `spawn-unframed` route row expects the `writer` command through its
  `--part pointer`, and one new row expects the `task` command through its own.
- **L2.** `outside-prompts` is the writer's handoff copied to the build's `build/` folder with its path and
  task-sha made consistent, refused with `is not under`. `absent-role` is a copy under `prompts/` whose
  recorded role is `gov-absent`, refused with `no role 'gov-absent' with a body in the catalogue`. A
  third, `no-open`, is a framing with no `open`, so that every refusal has a case in this one loop.
- **L2, the class.** For that loop, `print_framed_spawn` is wrapped to note the line it raised from. Every
  `raise` statement `ast` finds in its source must hold one noted line, and there must be at least one,
  so a refusal added later reds until a case reaches it.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `scan_spawn_commands`, `check_spawn_commands_arm`, `check_recorded_arguments`, `run_frame_routes` | functions, `tools/roles/render_agents.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `DESTINATION_KEYS` | constant, `tools/roles/handoff.py` | none |

`run_frame_routes` renders one framing by both routes. The two-route comparison of `check_frame_cases` moved
into it, and `check_recorded_arguments` calls it too, so the second instance is no copy.

### What it does not check

- That a commit whose subject names no unit id is the unit's own. It is listed as drift.
- That a prompt writer judges the block well.
- A spawn command outside the roles kit and `help/`, or one a program assembles in pieces. The hooks kit's
  refusal texts carry the flag today, and nothing here holds them to it.

### Files touched (estimate)

- `tools/roles/handoff.py`
- `tools/roles/render_agents.py`
- `tools/roles/spawn-guard.js`
- `tools/roles/spawn-guard.test.sh`
- `tools/roles/kit.toml`
- `tools/roles/agents/gov-prompt-writer.agent.md`
- `tools/roles/SKILL.template.md`
- `tools/roles/README.md`
- `help/roles.md`
- `help/charter.md`
- `help/reference/drive.md`
- `AGENTS.md`
- `.governance/instructions.lock`
- `.claude/agents/gov-prompt-writer.md`
- `.claude/roles.json`
- `.claude/skills/build/SKILL.md`
- `memory/map/generated/symbols.json`

The commit also holds this unit's ledger, its deviation records, its spec's status header, and each generated
index the pre-commit hook asks for.

dFurnishedOrders edits `tools/roles/handoff.py` on an unmerged branch. In shared functions this unit moves one
fill inside `render_handoff` and changes one return line of `derive_destination_args`.

### Alternatives rejected

- **The exception in the role text alone.** The role has 42 bytes free, PINNED 2026-12-22.
  A rule in prose is also what the review found contradicting the documented remedy.
- **Naming `gov-builder` in the condition.** The `writes` class is what makes a destination build from the
  spec, and a repository's own product role has it too.
- **An own commit as any subject that contains the id.** A sibling's subject that mentions this unit would
  then be hidden from the writer.
- **A list of carrier files for arm 29.** A new carrier would go unread. The kit directory and `help/`
  are walked, and four known carriers only prove the walk reads.
- **The spawn-command check as a rule of `check_roles.py`.** That leg grades an adopter's own role tree,
  and these texts are the kit's.

## 5. Production-readiness checklist

- **security** — No new write path. Subjects are read by one pattern and stay inside the block's fence.
  Paths reach git after `--` under `--literal-pathspecs`.
- **perf / scale** — One `git log` call per path gone since. A destination that writes no product path
  now costs no drift measurement.
- **error / empty / loading states** — The `unarmed` and `unmeasured` lines stand. A spec with no unit id
  gets its own line, and each zero is printed.
- **observability** — The block still sits in the writer's committed handoff, own commits included.
- **risks** — A stale spec framed for a tester or a reviewer is no longer flagged. Those roles act on work
  already built, and the spec's own repair is the case this unit frees.
- **testing** — One new arm, four arms extended and three new guard rows, §7.
- **migration** — None. A handoff rendered before this unit stays valid, and `frame` reads the same JSON.
- **user docs** — `help/roles.md`, `help/charter.md`, the drive page and the kit README.

## 6. Acceptance criteria

AC1 to AC3, AC6 and AC8 to AC11 are observed by calling one arm function from a Python probe run in
`tools/roles`, with `state = {"n": 0, "fail": []}` and `roles_lib.read_policy_setting` bound to answer
None, as `run_selftest` binds it. Each call must end with an empty `fail` and `n` above zero. Each
`Red when:` is staged by patching the named function in that probe, and the arm must then fill `fail`.

- **AC1** — When `check_orienting_arm` renders the writer over the drifted spec for every catalogue role
  that reads `input:spec`, the renders for `gov-spec-writer` and `gov-reviewer` hold no
  `### input:spec-drift` block and the one for `gov-builder` holds one.
  Red when: the `writes` condition is dropped, or no role is left on one side of it.
- **AC2** — When `render_spec_drift` reads the fixture spec, the commit naming `PLAY-aFixture-1` stands
  under `this unit's own commits` alone, the path it deleted under `gone by this unit's own commits`
  alone, and the commit naming `PLAY-aFixture-12` under `commits since on a declared path`.
  Red when: every commit is listed alike, or the id is matched as a prefix.
- **AC3** — When the fixture spec's first line names no unit id, `render_spec_drift` prints the
  `not told apart` line and lists every commit as drift.
  Red when: it prints a zero, which claims a measurement no one made.
- **AC4** — When a probe measures `render_static_block` for `gov-prompt-writer` over the built kit, the
  count is at most 6144, and `grep -c "unit's own commits" .claude/agents/gov-prompt-writer.md` prints 1.
  `grep -c "no drift block" .claude/skills/build/SKILL.md help/roles.md` prints at least 1 for each file.
  Red when: the bullet is appended to and not replaced, or a rendered copy is stale.
  figure: 6144 is the role file's own `budget`, PINNED at base.
- **AC5** — When the main loop spawns a real `gov-prompt-writer` for `gov-spec-writer` over a spec whose
  declared path was deleted after its rev was minted, the return's `outcome` is `framed`.
  Red when: the writer returns `refused` with `actor` `producer`.
  cost: one medium-effort agent.
  permission: the main loop's own observation, since a unit pass spawns no agent.
  fixture: a scratch build folder the main loop makes and removes; the tree holds none today.
- **AC6** — When `check_spawn_commands_arm` runs over the built tree, it reports no command without
  `--part pointer`, and its count of commands read is above zero for each of its four known carriers.
  Red when: the flag is cut from either `[[drive]]` row or either `checkFraming` string, or
  `scan_spawn_commands` returns nothing.
- **AC7** — When `grep -c "render --role .*--part pointer" AGENTS.md help/reference/drive.md` runs, each
  file prints 2, and the same `grep` over `help/charter.md` prints 1.
  Red when: a `[[drive]]` row moved and its render did not.
- **AC8** — When `check_orienting_arm` frames in turn a file on disk that git does not track and a
  tracked file missing from the working tree, `frame` exits 1 naming each.
  Red when: `path not in tracked` is cut from `check_entry_points`, which reds the first, or the
  `is_file()` half is cut, which reds the second.
- **AC9** — When `check_frame_arm` runs `check_recorded_arguments`, the recorded JSON's keys equal
  `DESTINATION_KEYS`, and the two routes' `## Task` sections are equal.
  Red when: any one of `item`, `allowance`, `card`, `upstream` and `read` is dropped from
  `print_framed_spawn`, or a key joins `DESTINATION_KEYS` and no case carries it.
- **AC10** — When `check_frame_arm` runs, arm 27 finds the list under `### reads`. When
  `tools/roles/spawn-guard.js` is given the headed variant as an `Agent` payload, it exits 0. Given the
  headingless one, it exits 2 with the `fence-extra` text.
  Red when: `render_handoff` writes the list with no `### reads` line.
- **AC11** — When `check_framing_arm` runs, `outside-prompts`, `absent-role` and `no-open` each exit 1
  naming their fault, with `prompts/` unchanged, and every `raise` of `print_framed_spawn` was reached.
  Red when: either condition is cut from `print_framed_spawn`, or a refusal is added with no case.
- **AC12** — When a probe prints `derive_destination_args` for `gov-tester` and for `gov-builder`, each given
  a `question`, a `spec` and an allowance with no item, the first records `question`, the second does not,
  and neither records `allowance`. The README's cycle paragraph says the same, calls `### destination` a
  block of its own, and says `upstream` is kept only where the destination reads it.
  `grep -c "but the prompt writer's own" tools/roles/README.md` prints 0.
  Red when: the README still says the block closes `### reads`, or that `question` is never recorded.

## 7. Gates

`memory hygiene` · `lexicon naming predicates` · `roles catalogue` · `roles render wiring` · `roles render selftest` · `roles adopter self-test` · `spawn-guard self-test` · `check-wiring self-test` · `recall floor` · `recall floor arms` · `govkit selftest` · `unattended-build self-test` · `policy fixtures` · `docs` · `instruction render (one renderer of record)`

The legs after `spawn-guard self-test` are owed by the touched files: a guard each trips, or a rendered page.

New arm: tools/roles/render_agents.py · covers AC1 AC2 AC3 AC8 · `check_orienting_arm`, arm 28's destination loop, own commits and two entry-point rows, staged by the cuts those criteria name · none
New arm: tools/roles/render_agents.py · covers AC6 · `check_spawn_commands_arm`, arm 29, staged by a flag cut from one `[[drive]]` row · none
New arm: tools/roles/render_agents.py · covers AC9 AC10 · `check_recorded_arguments` in arm 25 and arm 27's needle, staged by one `args.get` cut and by the heading cut · none
New arm: tools/roles/render_agents.py · covers AC11 · the three refused cases and the raise check of arm 24, staged by each condition cut · none
New arm: tools/roles/spawn-guard.test.sh · covers AC6 AC10 · the headed and headingless rows, staged by swapping the two variants, and the second route row, staged by the flag cut from `checkFraming` · `FLOOR_ASSERTIONS`, by the three rows added

No pass runs a suite. The main loop observes each arm red on its staged break and green restored.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-22 · initial draft, from `2026-12-22-prompt-TOOL-aCountedHours-29-brief` item 2 and
  `2026-12-22-review-TOOL-aCountedHours-25-diff-review-round1`.
- rev-2 · 2026-12-22 · §4 The rows, Inventory, Files touched · folds three deviation records, with no design
  change:
  `2026-12-22-build-TOOL-aCountedHours-30-deviation-14` (the card case hands its inputs as content),
  `2026-12-22-build-TOOL-aCountedHours-30-deviation-15` (one helper renders by both routes),
  `2026-12-22-build-TOOL-aCountedHours-30-deviation-16` (the records in the commit).
- rev-3 · 2026-12-23 · §4 The role text · folds one deviation record, with no design change:
  `2026-12-22-build-TOOL-aCountedHours-30-deviation-21` (a stale spec is refused only where the drift block
  was handed).

## 10. Reuse audit

No reuse scout record of aCountedHours exists: `house_index.py --slot` answered `not searched` for this
unit. No existing seam fits the spawn-command scan: nothing in the tree reads a printed command for its
flags. Every other item extends code named here by path. The own-commit test is `extract_label_unit` and
`LABEL_UNIT_RE` in `tools/roles/handoff.py`. The destination test is the `writes` key `load_composition`
already returns there. The rows extend `check_orienting_arm`, `check_frame_cases` and `check_frame_arm` in
`tools/roles/render_agents.py`, over `build_fixture`, `run_handoff_verb` and `write_agent_transcript`.

`extract_unit_ids` in `tools/memory-tree/routed_commits.py` also reads ids from a text. It needs a family
pattern built from the conf, and the roles kit already has its own reader, so it is not called.

`gotchas.py --for-paths` over the touched files selects `own-commit-read-as-drift`, answered by S2, and
`fixture-passes-by-finding-nothing`, answered by the counts arm 29 and the destination loop require. It
also selects `two-answers-to-one-question`, answered by the one key constant and the re-rendered copies.

Recall terms used: spec-drift prompt-writer framing gov-spec-writer own-commit drift staleness render-handoff part-pointer spawn-command drive-rows selftest-arm
