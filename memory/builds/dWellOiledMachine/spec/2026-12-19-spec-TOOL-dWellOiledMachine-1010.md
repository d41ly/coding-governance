# TOOL-dWellOiledMachine-1010 — sixteen declaration legs green: registries, catalogues, ledgers and one charter render that did not say what the tree holds

**Status:** CLOSED · rev-1 · 2026-12-20 · node a · Tier-2 · base 0fa8c8abffedf9fbe8ac6a5a88c5bcc81630cbc6 · streams tooling · order 103 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-1010-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-1010-acceptance-ledger.md) | journal | — |
| [2026-12-19-build-TOOL-dWellOiledMachine-1010-widen-90.md](../build/2026-12-19-build-TOOL-dWellOiledMachine-1010-widen-90.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1010-deviation-1647.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1010-deviation-1647.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1010-deviation-1658.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1010-deviation-1658.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-1010-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-1010-adopt-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

Sixteen legs that compare a declaration with the tree were red in the run's gate sweep. Almost every red
is a declaration this build left behind when it moved the thing declared. This unit brings each
declaration up to the tree, and corrects the two places where the leg's own reading is short. It also
repairs a defect the sweep could not show: the committed `AGENTS.md` names the run branch as the default
branch, because it was rendered in a clone.

## 2. Scope (IN)

- **S1** — Roles render wiring. `AGENTS.md` is re-rendered by
  `bash tools/playbook/adopt-playbook.sh --target .` from this worktree, whose `origin/HEAD` is `main`.
  That moves five lines of the region and the `blob` line of `.governance/instructions.lock`. Then
  `python tools/roles/render_agents.py --write` runs; the agent files already say `main`. Observed by AC1.
- **S2** — Annotations, the registry. `tools/memory-tree/marker-words.toml` gains two rows owned by this
  unit. `harness-prompts`: kind `pair`, reader `{prefix}/playbook/render_playbook.py`, read as
  `HARNESS_OPEN` and `HARNESS_CLOSE`. `node`: kind `label`, reader `{prefix}/runtime/secret_scan.py`,
  which composes the Windows credential target the help page prints (§8 F1). The rows
  `resume-schedule-set` and `resume-schedule-default` are deleted. Observed by AC2.
  **Readers:** by name: READER NOT IN TREE, since unit 28 retired both marker comments and the check that
  read them · by value: NO VALUE READERS, because a row is compared only with a word no file carries.
- **S3** — Annotations, the citations. The two in `tools/runtime/resume-tick.test.sh` and the one in
  `tools/runtime/resume-tick.sh` that name a gotcha without its suffix gain `.md`. The three rows of
  `memory/project/annotation-resolve-legacy.txt` keyed on `tools/unattended/resume-tick.sh` and
  `tools/unattended/resume-tick.test.sh`, files unit 28 moved, are deleted. Observed by AC2.
  **Readers:** by name: `tools/memory-tree/annotations.py` and `tools/lib/legacy_ledger.py`, which read
  the ledger by its registration and never these keys · by value: NO VALUE READERS, because each count is
  compared only with a citation that no longer exists at that path.
- **S4** — Roles catalogue. `tools/roles/role-row-schema.toml` gains a `[[field]]` named `hardware`, shape
  `scalar`, beside `budget`, for the key unit 54 added to `tools/roles/role-schema.toml`. Observed by AC3.
- **S5** — Driver populations, in `tools/unattended/unattended.test.sh`. `PARITY_ROWS` gains a row for
  `--request-publish` and one for `--request-check`, each over the key `0123456789ab`. `_rf_matrix` gains
  `lease` and `quiesce`, each with its `run_hostile_verb` case, as §4 "The two hostile verbs" states.
  Observed by AC4.
- **S6** — Layer dependencies. `tools/runtime/kit.toml` gains an `optional` row: part `journal.py`, point
  `point.runtime.reading`, and a fallback saying the word is the journal pocket's directory name and no
  runlog kit is read. Observed by AC5.
- **S7** — Tags, the purposes. Each `[[unit]]` row with no `help` gains one: 90 in
  `tools/hooks/instructions.toml`, 95 in `tools/roles/instructions.toml` and 418 in
  `tools/workflows/instructions.toml` (PINNED 2026-12-19). A `help` is one sentence saying why the line
  exists or what goes wrong without it, and never a restatement of `text` (§8 F2). Observed by AC6.
- **S8** — One-owner. The 403 `unit.harness.` rows of `tools/workflows/instructions.toml` gain
  `owner = "dWellOiledMachine"`, in the same edit as S7. Observed by AC6.
- **S9** — Tags, the citations. Seven code spans in four pages are tag-shaped and name no row. Each is
  reworded so its span is no bare tag, as §4 "The seven spans" lists. Observed by AC7.
- **S10** — Tags, the positional set. The unit `unit.harness.tier2-review.verify-judge-spec.p1` tells an
  agent to re-read "the path and line it names", the positional form the producer check reds. It becomes
  "the `path#symbol` or pinned line it names". `python tools/playbook/render_playbook.py --render-scope messages`
  writes it into `tools/workflows/tier2-review.template.js`, and
  `bash tools/workflows/check-protocol-parity.test.sh --render` into `tools/workflows/tier2-review.js`.
  Then `python tools/playbook/positional.py shrink` takes the stale rows out of
  `memory/project/positional-refs.txt`. Observed by AC7.
- **S11** — Loop stage coverage. `tools/loop/loop.toml` gains two `[[hook]]` rows: `prepare-commit-msg`
  claiming `step.build`, as `commit-msg` does, and `PostToolUse {prefix}/runtime/map-reads.js` claiming
  all five steps, as its `PostToolUse` neighbours do. Observed by AC8.
- **S12** — Core meta-check. The rows `principle.p5`, `principle.p15`, `principle.p27` and
  `principle.p36` of `tools/playbook/core-pending.txt` are deleted: each is enforced now. Observed by AC8.
  **Readers:** by name: `tools/playbook/core.py`, which asks for the deletion
  · by value: NO VALUE READERS, because the list's only other use is that check's own count.
- **S13** — Gate-leg conformance, in `tools/govkit/registry.toml`. The row 'runtime hook-cap fixtures'
  gains an `unguarded_why` (§8 F3). The `purpose` of 'runtime selftest', 88 characters against a limit of
  60, becomes `arms the runtime launcher and each module's own fixture`.
  `python tools/run-gates/leg_factory.py --write` renders `tools/gate-legs.json`, and the same commit
  re-stamps `last-audit` in `memory/guides/SESSION-KICKOFF.md`. Observed by AC9.
- **S14** — Ratchet (both ways). `memory/project/landed-steps.txt` gains the six rows §4 "The six steps"
  lists. Observed by AC10.
- **S15** — Record-kinds, in `tools/memory-tree/record-kinds.toml` and two modules. The `readers` of
  `orientation-cards` loses `task:todo`. The `home` of `health-logs` regains
  `<git-common-dir>/health.log` (§8 F4). `GIT_OWN` in `tools/memory-tree/record_kinds.py` gains
  `MERGE_RR`, git's own rerere file. The `CASE_RUNS` line of `tools/runtime/breaker.py` gains a
  `# census: kept alias-compare` comment: its `journal` is a fixture's case name. Observed by AC11.
  **Readers:** by name: `tools/memory-tree/record_kinds.py`, which grades the reader against the roles'
  `reads:` keys · by value: NO VALUE READERS, because unit 42 retired the one role that read it.
- **S16** — Edge cardinality. The `build-readme` row's `cardinality` gains
  `caused-by = { per-source = "1", per-target = "many" }`, the bounds of `tools/playbook/edges.toml`, for
  the field unit 27 added to that row. Observed by AC11.
- **S17** — Record causes, the drain date. `root-until` on the `build-readme` and `claim` rows moves from
  2026-12-14 to 2026-12-28, and the paragraph of `help/runtime.md` that prints it follows (§8 F5).
  Observed by AC12.
- **S18** — Record causes, the writers. `write_replay_record` in `tools/runtime/progress.py` writes
  `**Caused-by:** TOOL-dWellOiledMachine-46` after its Serves line. The planted heads in
  `tools/runtime/pick.py` and `tools/runtime/session_binding.py` gain `# census: kept cause-writer`
  comments. Observed by AC12.
- **S19** — Policy check. The three owner rows are right and the readers' spelling is what the scan cannot
  see. `tools/runtime/supervise.py` binds `HOLD_CEILING_KEY` and passes the name at both calls.
  `tools/runtime/ledgers.py` binds `SCOPE_KEY`, `CEILING_KEY` and `HARNESS_KEY` on one line each.
  `tools/runtime/resume-tick.sh` spells its call `bash "$top/$d/policy-shim.sh" get runtime.restarts`,
  and the reader CLI's row of `READER_SHAPES` in `tools/policy/check_policy.py` accepts `policy-shim.sh`
  beside `policy.py` (§8 F6). `RC_CASES` gains a `reader-shim` case. Observed by AC13.
- **S20** — Straggler-guard arms, in `.githooks/straggler-guard.test.sh` alone; both hooks are right. §4
  "The two straggler arms" states the edits. Observed by AC14.

## 3. Non-goals (OUT)

- No edit to any CLOSED spec, and no correction of a landed record. §4 "For the main loop" lists those.
- No change to what a leg counts as a finding, but for the two S15 and S19 show are short: `GIT_OWN`
  omits a file git writes, and the policy scan misses the kit's own shell reader.
- No default or inherited `help` for a unit, and no exemption of the message units: each is a new rule.
- No `[[item]]` row for `item.life.request` or `item.life.close`. The loop declares them by their
  transitions, and a row would claim a stage for an owner's verb.
- No re-run of any of the sixteen legs, and no edit to their ceilings.

**Named and left out, as reds of a throwaway clone.** The three R5 growth findings of the roles catalogue
(`gov-builder`, `gov-reuse-scout`, `gov-spec-writer`): `git diff 1d7a9a1e HEAD` over their sources is
empty, and the clone resolved another base. The unclaimed `StopFailure` hook: the rehearsal merge's stray
settings entry, gone at ce47cf6a0.

### Edges

- **consumes-from** external — the gate sweep's printed reds, taken over a clone of this branch at its rehearsal merge
- **hands-off** external — the sixteen legs' exit statuses, which the close's bar observes, since no pass agent may run a leg

## 4. Design

### Evidence

The legs' own commands were not run for this spec: the role guard refuses them to this role. The reds are
the sweep's printed lines. Each cause below was then read in this tree at eb438ba4d, or probed as stated
(verified, unless a line says UNVERIFIED). The sweep ran over a clone at the rehearsal merge 974bdb335 and
not at ce47cf6a0. Its `origin/HEAD` was the run branch, so a red that depends on the base or on the
default branch can differ here.

| Leg | Cause | Fix |
|---|---|---|
| annotations | two new words unregistered, two retired words still registered, three citations without `.md` whose ledger keys name moved files | S2, S3 |
| roles catalogue | `hardware` is in the role schema and not in the row schema | S4 |
| roles render wiring | `AGENTS.md` is wrong, not the four agent files it is compared with | S1 |
| driver populations | four verbs of units 57 and 58 in no population of the suite | S5 |
| layer dependencies | `JOURNAL_DIR = "runlog"` reads as a probe of the kit of that name | S6 |
| tags | 603 units with no `help`, 13 reds on 7 spans, 77 stale positional rows, 2 producers | S7, S9, S10 |
| one-owner | 403 harness units name no owner | S8 |
| loop stage coverage | two hooks of this build claim no stage | S11 |
| core meta-check | four principles enforced since their pending rows were written | S12 |
| gate-leg conformance | one leg with no guard and no reason, one purpose too long | S13 |
| ratchet (both ways) | six landed upgrade steps with no row | S14 |
| record-kinds | one reader key no role reads, one homonym, four records | S15, and the main loop |
| edge cardinality | a field added to `build-readme` without its bounds | S16 |
| record causes | 153 records with no cause, four READMEs of other builds behind an early drain date, three writer sites | S17, S18, and the main loop |
| policy check | three keys read in spellings the scan does not know | S19 |
| straggler-guard arms | two arms written before trusted hooks and before the secret scan | S20 |

Every tags count is PINNED 2026-12-19, over the sweep's log. The brief reads 80 of the tags reds as bare
practice words. They are 79 positional reds; the bare words are printed as warnings. Main holds no unit
without a `help`, so all 603 are this build's, from units 964 to 973.

### The charter render

The template line is `merged to local {{DEFAULT_BRANCH}}`
(`tools/playbook/render_playbook.py#derive_default_branch` reads `refs/remotes/<remote>/HEAD`). At
1d7a9a1e and at 2ebfb6967 the charter says `main`. From ce47cf6a0 on, five lines say
`branch/compassionate-antonelli-90535c`: the merge was rehearsed in a clone of this worktree, whose
`origin/HEAD` is the run branch, and its render was committed. The leg 'playbook render wiring' passed in
that clone and would red here.

Probed in a scratch clone with `origin/HEAD` set to `main`: before the charter is re-rendered,
`render_agents.py --write` writes the branch name into four agent files. After S1's first command, which
moved only `AGENTS.md` and its lock, it prints `unchanged`. So the sweep's own remedy, re-rendering the
agents, would have spread the defect. S1's order is the design, and it runs first in the pass.

### The two hostile verbs

The fixture's conf holds `RUN_CLAIMS="off"`.

- `lease` runs `--lease renew build tRun --witness "$2"`. With the switch off
  `tools/unattended/unattended.sh#run_lease_verb` prints `lease — off` and returns 0 before it reads the
  witness. It needs no exemption, and a named `hit` pins that line, as `card-ref`'s does.
- `quiesce` runs `--quiesce tRun --request "$2"`. `run_quiesce_verb` returns 2 there, so it gains an
  `_rf_exempt` line, `the RUN_CLAIMS switch: off in this conf, so no lease is read and the request id is
  never recorded`, and a `hit` on `RUN_CLAIMS is not on, so no lease is read`.

Both words go after `feed` in the matrix, ahead of the verbs that end the open phase.

### The seven spans

| Page | Span | Becomes |
|---|---|---|
| `help/runtime.md` | `item.life.request` in the `pause` bullet | `--item item.life.request` |
| `help/runtime.md` | `item.life.close` in the close's step 5 | `--item item.life.close` |
| `help/runtime.md` | the scope `unit.compact-instructions` | `scope = ["unit.compact-instructions"]` |
| `help/runtime.md` | `unit.runtime.compact-keep-list` | "The runtime kit's keep-list unit", with no span |
| `help/roles.md` | `repo.house.gov-session` | "A house-rule unit for `gov-session`" |
| `tools/hooks/README.md` | `message.model` | "the `model` of the `message`" |
| `tools/roles/README.md` | `message.model` | "the `model` of its last `message`" |

`tools/playbook/tag_index.py#extract_citations` reads a span only where the whole span is tag-shaped, so a
span holding a space is none.

### The six steps

Each row is the step id, `1`, the full hash of the commit that landed it, and `carried:` with its unit,
TAB-separated, as the rows there are.

| Step | Commit | Unit |
|---|---|---|
| `kickoff-manifest/card-into-binding` | ecdd65510af74215f1dd7b7871c6a3c2efef4777 | TOOL-dWellOiledMachine-38 |
| `roles/gov-session-to-intake` | eb10684b405abaf888cc8aa5cf2bb84234791b9e | TOOL-dWellOiledMachine-42 |
| `runtime/node-salt-to-secret-ref` | 73c5498b3edbe157b3eedd9f4a4a766d11ec87aa | TOOL-dWellOiledMachine-992 |
| `runtime/resume-tick-to-runtime` | 49e8d0c543969383d60bc30c00b1048479a7623f | TOOL-dWellOiledMachine-28 |
| `runtime/unattended-hooks-to-packs` | 49e8d0c543969383d60bc30c00b1048479a7623f | TOOL-dWellOiledMachine-28 |
| `unattended/resume-schedule-retired` | 49e8d0c543969383d60bc30c00b1048479a7623f | TOOL-dWellOiledMachine-28 |

### The two straggler arms

**AC12 of that suite.** It sets the shared `core.hooksPath` to a relative value, runs
`check-wiring.sh --session`, and wants the straggler marked `hooks own-tree`. Since unit 10 that same
command moves a shared value inside a checkout to the trusted copy
(`tools/check-wiring.sh#check_hooks`), before the note is printed. The worktree no longer runs its own
hooks, and the absent mark is true. The inert case left is a linked worktree whose own config names its
own hooks. So the arm sets `extensions.worktreeConfig` in the fixture and `core.hooksPath .githooks` with
`git config --worktree` in the linked worktree, ahead of its commit. It unsets that worktree value before
the arm over an absolute shared value. The comments there that call the relative shared value inert are
corrected. Probed in scratch: the worktree reads `.githooks` while the shared key names another directory,
and reads the shared key after the unset.

**AC7 of that suite.** It wants no `pre-push:` line from a hook with no library beside it. Unit 17's
secret scan prints one line where the runtime kit is absent, and its comment says never silence. The arm
wants every `pre-push:` line of that push to be that one, by `the secret scan did NOT run`, and one such
line to be there.

### For the main loop

These are records or node state, so no pass of this unit writes them.

- Four deviation records, for record-kinds. In `2026-12-17-build-TOOL-dWellOiledMachine-90-deviation-904.md`,
  `-905.md` and `-906.md` under `build/`, `**Departs from:**` wraps its whole value in one code span; the
  form is bare, `TOOL-dWellOiledMachine-90@rev-9 [§4 Files touched]`. In
  `2026-12-18-build-TOOL-dWellOiledMachine-969-deviation-1270.md`, `**After:**` holds a pipe inside a
  regular expression, which the as-built table cannot carry; say it in words.
- This build's records with no `**Caused-by:**`, 153 in the sweep (PINNED 2026-12-19):
  `python tools/memory-tree/record_causes.py --backfill --build dWellOiledMachine` writes them and lists
  under `not backfilled` those that need a hand.
- The `codebase-map/` entry of this node's common git dir, written by the retired lookup from older
  checkouts. `TOOL-dLinkedLibrary-116` left it for the owner, so record-kinds reds on this node, on main
  too, while it is there.
- A clone used for the next sweep needs `origin/HEAD` on `main`, and no render made in one is committed.

### Beside the sibling units

Units 1000 to 1008 and then 1012 build first. Units 1001 and 1006 edit `help/roles.md`,
`tools/roles/README.md` and `tools/gate-legs.json`; 1001 and 1002 edit `tools/loop/loop.toml`; 1001 edits
`tools/runtime/supervise.py`; 1004 edits `tools/runtime/ledgers.py`; 1007 edits `tools/runtime/pick.py`;
and most edit `help/runtime.md`. Every edit here is by row, key or sentence, so each is made on the text
those passes leave. A count in S7 or S8 is the population at this spec's writing; the rule is every row
that lacks the field when the pass runs.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `HOLD_CEILING_KEY` in `tools/runtime/supervise.py` | constant | none |
| `reader-shim`, a key of `RC_CASES` | fixture case | none |

### Files touched (estimate)

- S1: `AGENTS.md`, `.governance/instructions.lock`
- S2, S3: `tools/memory-tree/marker-words.toml`, `tools/runtime/resume-tick.sh`,
  `tools/runtime/resume-tick.test.sh`, `memory/project/annotation-resolve-legacy.txt`
- S4: `tools/roles/role-row-schema.toml`
- S5: `tools/unattended/unattended.test.sh`
- S6: `tools/runtime/kit.toml`
- S7, S8, S10: `tools/hooks/instructions.toml`, `tools/roles/instructions.toml`,
  `tools/workflows/instructions.toml`, `tools/workflows/tier2-review.template.js`,
  `tools/workflows/tier2-review.js`, `memory/project/positional-refs.txt`
- S9, S17: `help/runtime.md`, `help/roles.md`, `tools/hooks/README.md`, `tools/roles/README.md`
- S11: `tools/loop/loop.toml`
- S12: `tools/playbook/core-pending.txt`
- S13: `tools/govkit/registry.toml`, `tools/gate-legs.json`, `memory/guides/SESSION-KICKOFF.md`
- S14: `memory/project/landed-steps.txt`
- S15, S16, S17: `tools/memory-tree/record-kinds.toml`, `tools/memory-tree/record_kinds.py`,
  `tools/runtime/breaker.py`
- S18: `tools/runtime/progress.py`, `tools/runtime/pick.py`, `tools/runtime/session_binding.py`
- S19: `tools/runtime/supervise.py`, `tools/runtime/ledgers.py`, `tools/policy/check_policy.py`
- S20: `.githooks/straggler-guard.test.sh`

**The map renders: none is written.** `memory/map/generated/symbols.json` holds no module constant, and
this unit adds no function, leg, kit, hook or gotcha.

### Alternatives rejected

- **Re-render the agent files, as the sweep's remedy line says.** It makes the pair agree on the wrong
  branch name.
- **Edit the five charter lines by hand.** The lock's digest would not move with them.
- **Mark a straggler in the old arm by reading the hooks path before the move.** The note would then call
  a guarded worktree inert.

## 5. Production-readiness checklist

- security — N/A — no grant, secret read or write path changes. S20 leaves the secret scan's line as it is.
- perf / scale — N/A — the edits are rows and text. The unguarded leg of S13 has a 60 s ceiling and runs
  only under the self-tests switch.
- error / empty / loading states — N/A — no runtime path gains a branch.
- observability — each leg's own red line names what is left.
- risks — 603 hand-written sentences can be padded; AC6 reds a repeated or copied one, and the review
  reads a sample. The order of S1 matters, and §4 "The charter render" says why.
- testing — the criteria in §6 and the arms in §7.
- migration — N/A — six ledger rows record steps that already landed, and no adopter's data moves.
- user docs — `help/runtime.md` for the drain date and four spans, `help/roles.md` for one.

## 6. Acceptance criteria

- **AC1** — When `git grep -c "branch/compassionate-antonelli" -- AGENTS.md .claude/agents` runs, it prints
  nothing. And `python tools/roles/render_agents.py --write` then prints `unchanged`.
  Red when: the charter is rendered where `origin/HEAD` is not the default branch, or the agents are
  rendered before it. Before this unit the first prints `AGENTS.md:5`.
- **AC2** — When `grep -c -E '^word = "(harness-prompts|node)"$' tools/memory-tree/marker-words.toml` runs,
  it prints 2, and the same over `resume-schedule` prints 0. And `grep -c 'tools/unattended/resume-tick'`
  over `memory/project/annotation-resolve-legacy.txt` prints 0, and
  `grep -n -E 'memory/gotchas/(bounded-through|destructive-step)' tools/runtime/resume-tick.sh tools/runtime/resume-tick.test.sh`
  prints only lines that spell `.md`.
  Red when: a row is missing or left, or a citation still names no file.
- **AC3** — When a probe loads `tools/roles/role-schema.toml` and `tools/roles/role-row-schema.toml` with
  `tomllib`, each `key` of the first is a `name` of the second.
  Red when: the role schema gains a key the row schema does not declare, as `hardware` is today.
- **AC4** — When `grep -c -E '^request-(publish|check) \| : \| ' tools/unattended/unattended.test.sh` runs,
  it prints 2. And the `_rf_matrix=` line holds the words `lease` and `quiesce`, each with one case line in
  `run_hostile_verb`.
  Red when: a verb is in the driver's usage and in no population of the suite.
- **AC5** — When a probe loads `tools/runtime/kit.toml` with `tomllib`, one `optional` row has part
  `journal.py`, point `point.runtime.reading` and a non-empty fallback.
  Red when: the row is missing, or names another file than the one that spells the pocket.
- **AC6** — When a probe loads the three `instructions.toml` files S7 names with `tomllib`, every unit row
  has a non-empty `help` and an `owner`, no `help` equals another row's, and none is contained in its own
  row's `text`.
  Red when: a row is skipped, or one sentence is pasted over many. Before this unit 603 rows have no `help`
  and 403 no `owner`.
  figure: both counts are PINNED 2026-12-19, over eb438ba4d.
- **AC7** — When a probe runs `extract_citations` of `tools/playbook/tag_index.py` over the four pages S9
  names, no returned span is one of the seven of §4 "The seven spans". And
  `git grep -c "the path and line it names" -- tools` prints nothing, and a second
  `python tools/playbook/positional.py shrink` leaves `memory/project/positional-refs.txt` unchanged.
  Red when: a reworded span is still a whole tag, or one of the two renders was skipped.
- **AC8** — When `grep -c -E '^key = "(prepare-commit-msg|PostToolUse .*map-reads.js)"$' tools/loop/loop.toml`
  runs, it prints 2. And `grep -c -P '\tprinciple\.p(5|15|27|36)\t' tools/playbook/core-pending.txt`
  prints 0.
  Red when: a hook claims no stage, or an enforced principle is still called pending.
- **AC9** — When `python tools/run-gates/leg_factory.py --check` runs, it exits 0 and prints a `fresh` line.
  And a probe of `tools/govkit/registry.toml` finds no `[[exempt_leg]]` purpose over 60 characters, and a
  non-empty `unguarded_why` on 'runtime hook-cap fixtures'.
  Red when: the registry moves and no render follows, or a purpose is still too long.
- **AC10** — When `python tools/govkit/upgrade_steps.py list --ids > "$SCRATCH/ids.tsv"` runs, and then
  `python tools/lib/legacy_ledger.py compare landed-steps --measured "$SCRATCH/ids.tsv"`, the second prints
  nothing and exits 0.
  Red when: a landed step has no row. Before this unit it prints six `undeclared site` lines.
- **AC11** — When a probe loads `tools/memory-tree/record-kinds.toml` with `tomllib`, no row's `readers`
  holds `task:todo`, the `health-logs` homes hold both `health.log` and `procmon-stamp`, and every row
  whose schema fields hold `caused-by` in any case has that key in its `cardinality`. And `"MERGE_RR"` is
  in `GIT_OWN`, and the `CASE_RUNS =` line of `tools/runtime/breaker.py` ends in its census comment.
  Red when: a field is added to a kind without its bounds, as `caused-by` was to `build-readme`.
- **AC12** — When `grep -c 'root-until = "2026-12-28"' tools/memory-tree/record-kinds.toml` runs, it prints
  2, and `git grep -c "2026-12-14" -- help/runtime.md` prints nothing. And `grep -c` finds
  `**Caused-by:** TOOL-dWellOiledMachine-46` once in `tools/runtime/progress.py`, and
  `census: kept cause-writer` once each in `tools/runtime/pick.py` and `tools/runtime/session_binding.py`.
  Red when: the page and the registry name two dates, or a writer omits the cause its record needs.
- **AC13** — When a probe imports `tools/policy/check_policy.py` and calls `scan_reader_keys(".")`, the
  result holds `runtime.hold-ceiling`, `runtime.restarts` and `runtime.admission-scope`.
  Red when: a reader spells its key where no shape reads it. Before this unit all three are missing
  (PINNED 2026-12-19).
- **AC14** — When `grep -c "config --worktree core.hooksPath .githooks" .githooks/straggler-guard.test.sh`
  runs, it prints 1, and `grep -c "the secret scan did NOT run"` over that file prints at least 1.
  Red when: either arm still wants the behaviour from before unit 10 or unit 17. The arms' own result is
  the suite's, observed at the close.

## 7. Gates

`annotations` · `roles catalogue` · `roles render wiring` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `layer dependencies (the core never depends on an expansion)` · `tags (the resolver's checks)` · `one-owner` · `loop stage coverage` · `core meta-check` · `gate-leg conformance` · `ratchet (both ways)` · `record-kinds` · `edge cardinality (per source and per target, over the merged tree)` · `record causes (causes and orphans over the legacy population)` · `policy check` · `straggler-guard arms` · `playbook render wiring` · `positional (the citation check alone)` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `adopt instructions selftest` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `hook destinations self-test` · `recall floor` · `recall floor arms` · `govkit selftest` · `manifest-check self-test` · `run-gates gov canary` · `govkit refusal join` · `govkit acceptance matrix` · `scratch-guard self-test` · `spawn-guard self-test` · `measure-legs selftest` · `run-gates canary` · `verifier fan-out self-test` · `tier2-review self-test` · `unattended-build self-test` · `review-join self-test` · `policy fixtures`

New arm: tools/policy/check_policy.py · covers AC13 · the `reader-shim` case: one shell file calling `policy-shim.sh` with the planted key, red while the shape reads `policy.py` alone · none
New arm: .githooks/straggler-guard.test.sh · covers AC14 · the linked worktree's own hooks path, and the push with no library beside its hook, both red today · none
New arm: tools/unattended/unattended.test.sh · covers AC4 · two parity rows and two hostile verbs, red as `check-driver-populations.sh` prints them today; the suite itself runs only on the owner's opt-in · none

What these gates do not check: no leg reads whether a `help` is true, only that it is there. The layer
check cannot tell a directory name from a kit name, so S6 declares the pair rather than teaching it. The
policy scan reads a spelling, and a key built at run time stays outside it.

## 8. Open questions

- **F1 — How is `gov:node_salt` made a known word (S2)?** The scan stops at the underscore and reads
  `node`. (a) A `label` row for `node`. (b) Break the name up in the help page and the docstring. (b) hides
  the one string an owner types to find the credential. Recommendation: (a), the registry's own form for a
  composed label.
  RESOLVED (agent, 2026-12-19, delegated): (a), under the run's M3 mandate. widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — How do 603 units get a purpose (S7)?** (a) One sentence each. (b) Let the `unit` namespace fall
  back to `enforced-by` or to a section's default. (c) Exempt units scoped to a message. (b) and (c) change
  what the leg counts, which the brief leaves out, and (b)'s text says what enforces a line, not why it
  exists. Recommendation: (a), as the 14 units of the runtime kit already do.
  RESOLVED (agent, 2026-12-19, delegated): (a), under the run's M3 mandate. widens: none · relaxes: none
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F3 — Does the hook-cap leg take a guard or a reason (S13)?** (a) `unguarded_why`: a guard naming the
  runtime kit would make every live spec whose Files touched trips it name this leg. (b) A guard over the
  kit and each sibling its closure reaches. 33 rows of the registry already give (a)'s reason (PINNED 2026-12-19), and the
  leg is a 60 s replay. Recommendation: (a).
  RESOLVED (agent, 2026-12-19, delegated): (a), under the run's M3 mandate. widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F4 — Where does `health.log` in the common git dir belong (S15)?** Unit 34 moved the log under
  `runlog/`, and `tools/run-gates/run-gates.sh` moves an old file once, while no `health.v0.log` exists. On
  this node one does, and every checkout older than the landing still writes the old path. (a) Home the old
  path in the same row. (b) Delete the file at the close. (b) lasts until the next older checkout writes.
  Recommendation: (a). The row can lose the path once no such checkout is left.
  RESOLVED (agent, 2026-12-19, delegated): (a), under the run's M3 mandate. widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F5 — What clears the four READMEs of `aMutedBox`, `aNamedWedge`, `dFreeFlow` and `dQuickFold` (S17)?**
  They opened on main from 2026-12-14 to 2026-12-16 with no `caused-by`, a key main has never asked for,
  and 226 records hang from them (PINNED 2026-12-19). Unit 27 set the drain at the day its own pass landed
  on this branch, not on main. (a) Move `root-until` past the landing. (b) Write a cause into four landed
  builds' READMEs. (b) invents history. The README writer fills the key whatever the date, so (a) only
  leaves hand-written READMEs ungraded for the days between. 2026-12-28 gives the landing a week; a landing
  after it moves the date again. Recommendation: (a).
  RESOLVED (agent, 2026-12-19, delegated): (a), under the run's M3 mandate. widens: none · relaxes: the
  drain of TOOL-dWellOiledMachine-27 S5, by fourteen days
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F6 — Is the policy key's row or its reader wrong (S19)?** The rows are right: each key has a live
  reader. (a) Respell the two Python readers in a form the scan knows, and teach the shell shape the kit's
  own `policy-shim.sh`. (b) List the three in the unscanned-readers file. (c) Teach the scan a third
  argument and a tuple binding too. The check refuses (b) for a file it scans. (c) is two more patterns for
  two lines. The shim is how a shell caller is told to read a key, so a shape that misses it is short.
  Recommendation: (a).
  RESOLVED (agent, 2026-12-19, delegated): (a), under the run's M3 mandate. widens: none · relaxes: none
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief 2026-12-19-prompt-TOOL-dWellOiledMachine-1010-adopt-brief:
  one item or more per leg, and S1 for the charter render the sweep's clone had hidden.

## 10. Reuse audit

Every seam is the registry, ledger or verb the leg's own remedy names: the `[[marker]]`, `[[hook]]`,
`[[exempt_leg]]`, `[[record-kind]]` and `[[unit]]` rows; `leg_factory.py --write`; `positional.py shrink`;
`adopt-playbook.sh` and `render_agents.py --write`; `legacy_ledger.py compare`; the `# census: kept`
comment; and `record_causes.py --backfill`. Nothing is built beside them. The `optional` rows of
`tools/memory-tree/kit.toml` are S6's model, and the `card-ref` and `mail` lines of the hostile matrix S5's.
`tools/check-wiring.test.sh` already sets a worktree's own hooks path, the form S20 uses. Specs 995, 996 and
998 are the precedent for clearing a leg's reds: 998's F2 deletes an unmeasured ledger row by hand, since no
ledger verb takes one out. The build's reuse scout is
`memory/builds/dWellOiledMachine/build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a.md`.

Recall terms used: `python tools/memory-recall/query.py "clearing a leg's stale declarations: registry rows, pending rows, landed steps, marker words and tag purposes" --terms "stale declaration registry row pending landed-steps marker-words tag-purpose one-owner hostile-matrix trusted-hooks straggler root-until caused-by"`
