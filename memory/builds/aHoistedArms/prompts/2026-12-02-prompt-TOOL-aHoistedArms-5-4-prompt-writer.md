**Serves:** log TOOL-aHoistedArms-5
**Caused-by:** TOOL-aHoistedArms-5

# gov-prompt-writer handoff — TOOL-aHoistedArms-5

<!-- gov:handoff role=gov-prompt-writer build=aHoistedArms unit=TOOL-aHoistedArms-5 item=- path=memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-5-4-prompt-writer.md role-sha=05124eca6a8e task-sha=6ff88f9f7d0d -->

## Role

[.claude/agents/gov-prompt-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are the prompt writer of a governed loop. You serve the cycle, not an item: the driver hands you
its details of one item another role is about to act in, and that role's resolved work order, and you
frame the task that role is handed.

You are not acting in the item in this pass. The role you frame for does the work, and you write
nothing to the repository. The renderer reads your return from your transcript and places each field
in the destination's task as its own block, so the driver retypes none of it.

How you frame:

- Read the driver's details under `input:question` and the destination's work order under
  `input:work-order`: its role, every input it is handed, its allowance and its return template.
- Compose the destination's task from those two alone. Point at a handed fact by its block heading or
  its key, as the work order spells it, rather than retyping it: the destination is handed that block
  too, verbatim.
- `job` is the task itself in the destination's terms: what it does, and to what. `population` names
  the members the job covers where they are a set. `added` holds what the details add to the work
  order, each stated once. `nostop` says when the job is complete, so the destination keeps on until
  then.
- Keep each field short, one fact in one place, with every id and path spelled as the driver gave it.
  A field holds prose alone: no heading, fact, marker or framing line.
- Where a detail the task needs is absent or contradicts the work order, return the refusal arm, its
  `remedy` naming what is missing.

Done means `job` and `nostop` carry the task, and every field carries the driver's details and the
work order and nothing else.

Return exactly the shape your task block or the driver's schema names: `framed` with `job`, `nostop`
and any of `population` and `added`, or the refusal arm. Leave the owner's wider prose out of what you
write and return.

## Never

- writes a product or spec path — enforced by scratch-guard.js role arm
- runs a gate — enforced by scratch-guard.js role-gate arm
- writes a file in the repository — unenforced: its tools hold no Write or Edit
- performs the task it frames — unenforced: the role it frames for acts in the item
- adds a requirement the driver did not hand it — unenforced: the framing carries the driver's details and the work order alone
- retypes a handed fact — unenforced: the destination's task already hands every fact the work order holds

## Ceiling

- tools: Read, Grep, Glob, Bash
- writes: none
- gate legs: none

## Return

Return one object holding these fields, in this order: outcome (one of framed); job (text, optional); population (text, optional); added (text, optional); nostop (text, optional).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).
[/.claude/agents/gov-prompt-writer.md]

## Task

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: aHoistedArms
- unit: TOOL-aHoistedArms-5 · spec memory/builds/aHoistedArms/spec/2026-12-02-spec-TOOL-aHoistedArms-5.md
- brief: memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-5-brief.md
[/.claude/orientation-card.md]
[memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-5-4-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aHoistedArms`, unit `TOOL-aHoistedArms-5`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:c63bb74f82a5 class=claimed -->

Build TOOL-aHoistedArms-5 from its spec and commit it: the twelve parity rows, the ten hostile-matrix rows and their exemptions, and the floor raises in tools/unattended/unattended.test.sh. No driver suite run; the main loop observes the checker's exit 0 and each arm RED at the close.

### input:work-order

<!-- gov:fact key=cmd:1cfd166137ad:024c4075de74 class=witnessed -->

`````
## Role

You are a software engineer building ONE unit of a larger build: the one your task names, from its
spec. You are not designing in this pass: the spec is the design and you follow it. You are not
running any gate either: gates are the main session's, at the merge or push threshold.

Read the spec whole before you touch code, and the brief your task names. Where the code and the
spec disagree, the spec is not yours to rewrite: return without a commit, naming what in the spec is
wrong and what you found, and whoever dispatched you has the spec revised. A divergence is reported,
and the spec stays as you found it. A fork you meet is resolved by `principle.p18` with its fork
record, or held as `handoff.py owner-question --kind fork` answers.

Before your first product edit, check that the spec can be built as written, and spend minutes on
it, not the pass. Probe each claim it makes about current code against the tree: every path,
symbol, flag, line and behaviour it cites. Cross-read its scope, design and acceptance for two
statements that cannot both hold. Check that its files-touched list holds every path the change and
the commit hooks will need, such as a sibling's spec, a decision record or a kickoff manifest's
re-stamp. Report every check that fails in one divergence.

How you build:

- Write only the paths your unit declared, and stage them by name: other units' work may share the
  worktree.
- Reuse before you add: extend the seam the spec's reuse audit names. Ask the repository's naming
  lexicon before you name a new function.
- Verify with a fixture or a probe of the code you changed: a `python -c` or `node -e` call, or your
  unit's own CLI over a scratch fixture. The naming lexicon is the one gate you run; a hook refuses
  the rest. A criterion only a gate or a suite can observe is named in your return, with each new
  arm whose RED-first observation the close owes, and the main loop runs them at the close (the
  build method's M6).
- Bound every command with the tool's timeout. A probe or cleanup that does not return within its
  bound is skipped and named.
- Author shell and script edits with the edit tools: a working copy may hold CRLF.
- Commit as a new commit, with the unit id in the subject and the trailers the build method and the
  charter facts you were given require.

Done means the change is committed, every criterion is observed or named as owed, and the bug-class
checklist M6 names was run over your commit and acted on.

Return exactly the shape your task block or the harness names: `committed` with its commit, or
`returned` with why, and in `checks` each check that ran and the gate it stands in for. Leave the
owner's wider prose, the build's other units, and anything your spec does not name out of what you
write and return.

## Never

- edits a spec beyond its status header — enforced by scratch-guard.js role arm
- writes a product path while no routed unit is buildable — enforced by scratch-guard.js write gate
- runs a gate, a suite or a --selftest beyond the naming lexicon — enforced by scratch-guard.js role-gate arm
- resolves a divergence by editing the spec or by building the intersection — unenforced: the role arm admits a status edit, and a divergence is returned instead
- reports a failed check in a dispatch of its own — unenforced: every failed check goes in one divergence
- stages everything in the tree — unenforced: other units' work may share the worktree, so paths are staged by name
- re-runs or waits on a probe past its bound — unenforced: an overrun probe is skipped and named
- authors a shell or script edit with a heredoc — unenforced: a heredoc mangles backslashes, and a working copy may hold CRLF
- amends a commit — unenforced: every pass is a new commit

## Ceiling

- tools: Read, Grep, Glob, Bash, Write, Edit
- writes: product, in ROUTED_PATHS
- gate legs: lexicon naming predicates

## Return

Return one object holding these fields, in this order: outcome (one of committed, returned); commit (a sha, optional); why (text, optional); checks (a list).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

### Drive

- build · gov-builder — a unit whose spec is READY: `python <prefix>/roles/handoff.py render --role gov-builder --build <slug> --unit <id>`

## Task

### Practices at build

- [yagni] delete rather than disable
- [reuse] call the existing helper, never a copy of it
- [consistency] follow the convention in place, and gate any you can
- [core] data changes additively, with a default and an upgrade step
- [derive] generate the value, never type it beside what it describes
- [one-fact] point at the owner, or gate the two against each other
- [spec] no product code before its spec is committed
- [verify] exercise this change before claiming it works
- [small] merge to the default branch often
- [isolate] each unit works in its own worktree
- [reconcile] reconcile shared records additively, and re-render a generated index
- [ids] never a shared counter, never a renumber
- [memory] record only what cannot be derived
- [docs] a user-facing change updates its help page in the same unit
- [security] validate once at the write boundary, and keep secrets out of files, memory and chat
- [portable] text IO names its encoding, LF on execution-sensitive files, temps unpredictable, interpreters through the resolver
- [tokens] bound every output
- [tools] read a tool's refusal rather than routing around it
- [roles] building runs in a role agent

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: aHoistedArms
- unit: TOOL-aHoistedArms-5 · spec memory/builds/aHoistedArms/spec/2026-12-02-spec-TOOL-aHoistedArms-5.md
- brief: memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-5-brief.md
[/.claude/orientation-card.md]

This handoff is for build `aHoistedArms`, unit `TOOL-aHoistedArms-5`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:code`.

### input:spec

<!-- gov:fact key=record:memory/builds/aHoistedArms/spec/2026-12-02-spec-TOOL-aHoistedArms-5.md@8cda53e95cc0 class=claimed -->

````
# TOOL-aHoistedArms-5 — the merged driver's twelve unrowed verbs and ten undriven free-text verbs

**Status:** INPROGRESS · rev-1 · 2026-12-02 · node a · Tier-1 · base b87a784d3 · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aHoistedArms-5-1-spec-writer.md](../prompts/2026-12-02-prompt-TOOL-aHoistedArms-5-1-spec-writer.md) | log | — |
| [2026-12-02-prompt-TOOL-aHoistedArms-5-2-prompt-writer.md](../prompts/2026-12-02-prompt-TOOL-aHoistedArms-5-2-prompt-writer.md) | log | — |
| [2026-12-02-prompt-TOOL-aHoistedArms-5-3-spec-writer.md](../prompts/2026-12-02-prompt-TOOL-aHoistedArms-5-3-spec-writer.md) | log | — |

<!-- /gen:spec-records -->

## 1. Goal

The merge of origin/main at `b87a784d3` brought twelve driver verbs with no `PARITY_ROWS` row and
ten free-text verbs outside `_rf_matrix`, so `tools/unattended/check-driver-populations.sh` exits 1
and aHoistedArms cannot land without a red leg on main's declarations bar. This unit rows the
twelve, drives the ten through the hostile-value matrix, and raises the suite's floors by the
assertions it adds, so the checker exits 0.

## 2. Scope (IN)

- **S1** — `PARITY_ROWS` in `tools/unattended/unattended.test.sh` gains the twelve rows of §4's
  parity table, inserted after the `path-tokens` row and before the `no conf, rc 2` row, in that
  order. Observed by AC1 and AC2.
- **S2** — `run_hostile_verb` gains the ten rows of §4's matrix table, inserted after the `wake)`
  row and before the `rescope)` row, each label padded to the column the rows share. Observed by
  AC4 and AC9.
- **S3** — `_rf_matrix` gains the same ten words in the same order, inserted after `wake` and before
  `rescope`, and stays one `_rf_matrix="..."` line. Observed by AC1 and AC3.
- **S4** — `_rf_exempt` gains seven rows, one per verb §4's matrix table marks exempt, each naming
  the check that refuses the one-line form first. The comment above the list gains one line saying
  a verb the fixture keeps dark, or short of its record, is listed by that check. Observed by AC5
  and AC9.
- **S5** — After the `record-round` liveness `hit`, on the same `bcopen`, eight `hit` lines drive
  the one-line form through each exempt verb's row and through `card-ref`'s, each asserting the
  refusal or off line §4's matrix table names. Observed by AC6, AC7 and AC9.
- **S6** — `FLOOR_ASSERTIONS` rises 4207 -> 4358, `FLOOR_SHARD_1` 702 -> 738 and `FLOOR_SHARD_2`
  200 -> 315, each under a RAISED line naming TOOL-aHoistedArms-5 and the count's sources. Observed
  by AC8 and AC9.

## 3. Non-goals (OUT)

- No edit to `tools/unattended/unattended.sh` or to `tools/unattended/check-driver-populations.sh`.
- No build of TOOL-aHoistedArms-4, and none of its four minors, the `rescope)` padding included.
  Its S6 pins were read at `76d287f9e`, before the merge lowered both, and this unit moves the same
  pins first, so that unit's build counts from the pins it finds.
- No driver suite run by the pass. The suite is slow, and its shards run only on the owner's typed
  opt-in, at the close.
- No `RUN_CLAIMS="on"` fixture inside the matrix. `register`, `mail` and `entry-claim` stay dark
  under the matrix's conf, and their value guards with the switch on are not driven here. That is a
  follow-up for whoever wants the matrix to reach a remote write.
- One row per verb, on its first free-text flag, as TOOL-aHoistedArms-3 ruled. No row drives
  `--recommend --reason`, `--register problem`, `--mail` other than `post`, `--card-ref lookup`, or
  `--feed print` and `--feed rebuild`.
- No edit to `tools/run-gates/selftest-budgets.txt` and no kit version bump by hand.

## 4. Design

### What the code does today

Read at `b87a784d3`: the driver's blob `c1ca48df`, the suite's `169a3f47`, the checker's `803e3ab3`.

- The checker's parity member test is `tools/unattended/check-driver-populations.sh@803e3ab3:92`,
  `| <verb> ` anywhere in a `PARITY_ROWS` line. Its matrix member test is `:98`, the verb as a word
  of the `_rf_matrix=` line. Its parity awk does not find a verb row that closes the block (`:57`),
  which is TOOL-aHoistedArms-4's S3, so no new row may be the block's last line.
- The verb lines are `tools/unattended/unattended.sh@c1ca48df:146` and `:149`, 49 words. The usage
  probe matches 28 verbs. The twelve unrowed and the ten undriven verbs are the brief's, and a text
  probe of the checker's own expressions at `b87a784d3` printed exactly those 22 misses.
- `PARITY_ROWS` opens at `tools/unattended/unattended.test.sh@169a3f47:2553`. The `path-tokens` row
  is `:2593` and the first conf row `:2594`. Each row runs twice from a reset tree and adds three
  `same` (`:2606` to `:2608`). The block sits inside `if in_shard 1; then` from `:2531` to `:3772`.
- `run_hostile_verb` is `:4713`, its `wake)` row `:4730`, and `_rf_matrix` `:4741`. After each call
  the loop's default arms add three assertions where the run-state file exists: the phase-line
  `same`, the carriage-return `n`, and the `*)` phase `same` (`:4798` to `:4817`). The exit-status
  loop adds one per matrix verb (`:4830`), the exemption-member loop one per exempt verb (`:4842`),
  and the `record-round` liveness `hit` sits after a `bcopen` at `:4848`. All of it is inside
  `if in_shard 2; then`, `:3781` to `:5460`. `same`, `hit` and `miss` each add 1 to `n` (`:348` to
  `:350`).
- The suite's conf ships `RUN_CLAIMS="off"` (`:484`) and exports
  `CLAUDE_CODE_SESSION_ID=fixture-session` (`:724`). No arm above `:4741` names a `refs/gov/` ref,
  so `--feed check` there reads an empty cache. That is a text read, UNVERIFIED by a run.
- `FLOOR_ASSERTIONS=4207` is `:25901`, `FLOOR_SHARD_1=702` is `:26053`, and `FLOOR_SHARD_2=200` is
  `:26103`, each under the merge's LOWERED line.

### The parity rows (S1)

Each row is `label | setup | argv`, the argv true to the verb's usage line. The parity table grades
agreement between the two sides, never the exit, so the expected exit is read from code and not
asserted.

| row | expected exit, from code |
|---|---|
| `trigger \| : \| --trigger tRun --subject s --cause owed` | 1, no run-state file (`unattended.sh#run_trigger`) |
| `recommend \| : \| --recommend tRun --stage build` | 0 or 1, UNVERIFIED (`unattended.sh#run_recommend`) |
| `fix-pass \| : \| --fix-pass tRun --unit ARCH-tRun-1 --reds 1` | 1, no run-state file (`unattended.sh#run_fix_pass`) |
| `exhausted \| : \| --exhausted tRun` | 1, no run-state file (`unattended.sh#run_exhausted`) |
| `register \| : \| --register decision tRun i F1 x.md` | 2, `register — off` (`unattended.sh#write_register`) |
| `mail \| : \| --mail post tRun --to tRun --kind note --subject s x.md` | 2, `mail — off` (`unattended.sh#write_mail_post`) |
| `card-ref \| : \| --card-ref write tRun --message x.md` | 0, `card-ref — off` (`unattended.sh#write_card_ref`) |
| `request \| : \| --request x.md` | 2, the file is not readable (`unattended.sh#write_request_record`) |
| `request-draw \| : \| --request-draw 0123456789ab --cause route-back --item i` | 2, no request record (`unattended.sh#run_request_draw`) |
| `entry-claim \| : \| --entry-claim tRun --request 0123456789ab` | 2, RUN_CLAIMS is not on (`unattended.sh#run_entry_claim`) |
| `request-consent \| : \| --request-consent 0123456789ab` | 1, relayed (`unattended.sh#check_request_consent`) |
| `feed \| : \| --feed check` | 0, no cached ref and no feed file (`unattended.sh#check_feed`) |

The `\|` in the table is markdown escaping. The suite rows carry a bare `|`.

### The matrix rows (S2 to S5)

Each row carries the hostile value in the verb's first free-text flag. Every verb runs on the run
`bcopen` opened for the form, after `wake` and before `rescope`, and none of the ten moves the
phase or deletes the run-state file, so each takes the loop's three default arms per form.

| verb | `run_hostile_verb` row | one-line form | exempt row, and S5's `hit` |
|---|---|---|---|
| `trigger` | `run --trigger tRun --subject "$2" --cause owed` | 0: the subject is matched against review rows and never written | not exempt |
| `recommend` | `run --recommend tRun --stage "$2"` | 1, measured | `check 37: the --stage is held to plan, design, build, test and deploy before any record is written`; hit `is none of plan, design, build, test and deploy` |
| `fix-pass` | `run --fix-pass tRun --unit "$2" --reds 1` | 1: the unit is not id-shaped | `check 37: the --unit is held to the driver own unit-id spelling before any row is parked`; hit `--fix-pass names a unit that is not id-shaped by the driver's own spelling` |
| `register` | `run --register decision tRun "$2" F1 memory/builds/tRun/README.md` | 2: the switch | `the RUN_CLAIMS switch: off in this conf, the verb prints register — off before it reads a word`; hit `register — off` |
| `mail` | `run --mail post tRun --to tRun --kind note --subject "$2" memory/builds/tRun/README.md` | 2: the switch | `the RUN_CLAIMS switch: off in this conf, the post prints mail — off before it reads a word`; hit `mail — off` |
| `card-ref` | `run --card-ref write tRun --message "$2"` | 0: the switch, reading nothing | not exempt; hit `card-ref — off` |
| `request` | `run --request "$2"` | 2, measured | `the value is the request file path, and a path that is not a readable file has no content key to derive`; hit `request — not written · the request file is not readable` |
| `request-draw` | `run --request-draw 0123456789ab --cause route-back --item "$2"` | 2: no request record | `the request it draws on has no record and no kept text, so the item is never read`; hit `not drawn · no request record and no kept text` |
| `entry-claim` | `run --entry-claim tRun --request 0123456789ab --pieces "$2"` | 2: the switch | `the RUN_CLAIMS switch: off in this conf, the claim is refused before it reads a word`; hit `claim not written — RUN_CLAIMS is not on` |
| `feed` | `run --feed check "$2"` | 0: the path is read, nothing is written | not exempt |

The exempt reasons carry no apostrophe, so `_rf_exempt` stays one single-quoted string. The seven
rows follow the `record-round` row, and the closing `'` moves to the last of them. The comment line
S4 adds, below the list's existing header:

```bash
# ---- A verb the fixture keeps dark, or short of its record, is listed by the check that refuses it
# ---- first, and a named `hit` after these arms pins that refusal (TOOL-aHoistedArms-5).
```

S5's eight lines follow the `record-round` `hit` at `:4849`, under one comment line, each in the
form `hit "$(run_hostile_verb <verb> 'yes\nphase: LANDED')" "<text>"`. None of the eight writes a
byte, so they share that `bcopen`.

### The count (S6)

DERIVED from the blocks' own lines at `169a3f47`, no suite run:

| source | count |
|---|---|
| region one: 12 parity rows x 3 `same` | 36 |
| region two: 10 verbs x 3 forms x 3 default arms | 90 |
| region two: the exit-status loop, one per new matrix verb | 10 |
| region two: the exemption-member loop, one per new exempt verb | 7 |
| region two: S5's eight `hit` | 8 |
| **total** | **151** |

The 90 assume the run-state file exists after each call, which is read from code: `bcopen` writes
it, and no new verb removes it. The RAISED lines, each directly above its assignment:

```bash
# RAISED 4207 -> 4358 by TOOL-aHoistedArms-5: the merged driver's twelve parity rows, 36 region-one
# `same`, and its ten matrix verbs, 115 region-two assertions - 90 across the loop's three forms, 10
# in the exit-status loop, 7 in the exemption-member loop and S5's 8 `hit`. Counted off the diff's
# lines; no suite ran, and its RED-first observation is the close's.
```

```bash
# RAISED 702 -> 738 by TOOL-aHoistedArms-5: the same 36 region-one parity assertions, see FLOOR_ASSERTIONS.
```

```bash
# RAISED 200 -> 315 by TOOL-aHoistedArms-5: the same 115 region-two matrix assertions, see FLOOR_ASSERTIONS.
```

If another unit moves a pin first, each raise applies to the pin as found, and the RAISED line
names that from-value.

### What the arms do not check

- The parity rows grade in-process against process agreement. A row whose two sides disagree is a
  driver finding the close files, never a reason to drop the row.
- `register`, `mail` and `entry-claim` are exempt on the RUN_CLAIMS switch, and `request-draw` on a
  missing record. Their matrix rows prove the value is never read under this conf, not that the
  value is refused. Fixtures elsewhere in the suite drive the switched-on paths, and this unit does
  not audit how fully.
- `card-ref` passes the exit-status arm by its off line. S5's `hit` makes that explicit, so a
  default flipped to on reds the hit, not silently the write.
- `trigger` and `feed` write nothing, so the default arms read a file they did not touch. The
  exit-status arm is their liveness: a refusal on either reds it, being non-exempt.
- No arm drives `--recommend --reason`, which reaches the record factory. Its line-feed refusal is
  graded by the arm at `tools/unattended/unattended.test.sh@169a3f47:9704`, outside the matrix.
- The one-line exit of `trigger`, `fix-pass`, `register`, `mail`, `card-ref`, `request-draw`,
  `entry-claim` and `feed` is read from code, not measured: each needs the suite's fixture or a
  conf with the switch off. The repository's own conf has it on, so no pass runs those verbs here.

### Inventory

No file, function, flag or key is minted. The new parity labels and matrix rows are the verb names.

### Files touched (estimate)

- `tools/unattended/unattended.test.sh`

### Alternatives rejected

- **A `RUN_CLAIMS="on"` fixture with a bare origin inside the matrix.** It would drive the three
  dark verbs to a remote write, but brief item 2 names the exemption form for a value no hostile
  form reaches, and the matrix's single shared run cannot host a claims fixture without its own
  setup branch.
- **A non-hex key in the `request-draw` rows, refusing before any remote read.** The value under
  test is `--item`, and the key's refusal would name the key, not the precondition the item sits
  behind.
- **A new row as the block's last line.** The checker at `803e3ab3` does not find it, as
  TOOL-aHoistedArms-4's S3 records.

## 5. Acceptance criteria

The probes run from the worktree root. A scratch copy `$K` is a fresh `mktemp -d` holding
`tools/unattended/check-driver-populations.sh` and its three inputs.

- **AC1** — When `bash tools/unattended/check-driver-populations.sh` runs at the unit's commit, it
  exits 0 and prints
  `driver-populations: parity 49 verb(s) rowed · matrix 28 free-text verb(s) driven`, then the
  init-block count.
  Red when: any of the twelve rows or ten matrix words is absent, and it exits 1 naming that verb.
  figure: 49 and 28 are DERIVED from the verb lines and the usage table at `c1ca48df`.
- **AC2** — When the loop below runs, it prints twelve lines `<verb> 1 1`: each new row, deleted
  once from a copy, makes the checker exit 1 naming that verb.
  ```bash
  for v in trigger recommend fix-pass exhausted register mail card-ref request request-draw \
      entry-claim request-consent feed; do
    K=$(mktemp -d); cp tools/unattended/check-driver-populations.sh tools/unattended/unattended.sh \
      tools/unattended/unattended.test.sh tools/unattended/.unattended.conf.example "$K"/
    sed -i "/^$v | : | --$v /d" "$K/unattended.test.sh"
    o=$(bash "$K/check-driver-populations.sh"); rc=$?
    echo "$v $rc $(grep -c "the verb --$v has no row" <<<"$o")"; rm -rf "$K"; done
  ```
  Red when: a row's label or argv differs from §4's table, so the `sed` deletes nothing and the
  line reads `<verb> 0 0`.
- **AC3** — When the AC2 loop runs over the ten matrix verbs with the edit
  `sed -i "/^_rf_matrix=/s/ $v / /"`, grepping `the free-text verb --$v is not in _rf_matrix`, it
  prints ten lines `<verb> 1 1`.
  Red when: a word sits at either end of the line or is misspelt, so the edit removes nothing.
- **AC4** — When the probe below runs, it prints `done` alone. With any one of the ten new rows
  deleted from a copy of the suite and `f` pointed there, it prints `CASE MISS <verb>` for that
  verb.
  ```bash
  f=tools/unattended/unattended.test.sh; body=$(sed -n '/^run_hostile_verb()/,/^}/p' "$f")
  for v in $(sed -n 's/^_rf_matrix="\(.*\)"$/\1/p' "$f"); do
    [ "$(grep -cE "^ +$v\) +run --$v " <<<"$body")" = 1 ] || echo "CASE MISS $v"; done; echo done
  ```
  Red when: a matrix word has no row, so the suite's exit-status arm would print `recorded no exit
  status` at the close.
- **AC5** — When `sed -n "/^_rf_exempt='/,/'\$/p" tools/unattended/unattended.test.sh | cut -d'|' -f1`
  runs, it prints nine verbs, `_rf_exempt='brief` first, then `record-round`, `recommend`,
  `fix-pass`, `register`, `mail`, `request`, `request-draw` and `entry-claim`, and each is a word of
  the `_rf_matrix=` line. `grep -c 'listed by the check that refuses it' tools/unattended/unattended.test.sh`
  prints 1.
  Red when: a reason carries an apostrophe and closes the string early, or the closing `'` stays on
  the `record-round` row so the range stops there.
- **AC6** — When
  `grep -cE '^hit "\$\(run_hostile_verb (recommend|fix-pass|register|mail|card-ref|request|request-draw|entry-claim) ' tools/unattended/unattended.test.sh`
  runs, it prints 8, and each such line sits after the `record-round` `hit` and before the next
  `bcopen`.
  Red when: a `hit` is missing, or sits after the next `bcopen`, where it would drive a fresh run.
- **AC7** — When
  `bash tools/unattended/unattended.sh --recommend aHoistedArms --stage 'yes\nphase: LANDED'` runs,
  it exits 1 printing `is none of plan, design, build, test and deploy`. When
  `bash tools/unattended/unattended.sh --request 'yes\nphase: LANDED'` runs, it exits 2 printing
  `request — not written · the request file is not readable`. `git status --porcelain` is unchanged
  after both.
  Red when: either refusal moves behind a precondition, so its exemption names a check the value no
  longer meets first.
  fixture: the worktree itself. Both were measured at writing, at `155cdaa93`. No other verb of the
  ten is safe to probe here: the repository's conf turns RUN_CLAIMS on.
- **AC8** — When `grep -nE '^FLOOR_(ASSERTIONS|SHARD_1|SHARD_2)=' tools/unattended/unattended.test.sh`
  runs, it prints the shadowed `FLOOR_ASSERTIONS=675` line unchanged, then `FLOOR_ASSERTIONS=4358`,
  `FLOOR_SHARD_1=738` and `FLOOR_SHARD_2=315`, the line above each of the last three a RAISED line
  naming TOOL-aHoistedArms-5.
  Red when: a pin is left unchanged, or raised by a count other than §4's.
  figure: 36, 115 and 151 are DERIVED from §4's count table.
- **AC9** — When the close runs the driver suite's shards 1 and 2 on a frozen clone at the unit's
  commit, neither prints a FAIL line naming a verb of S1 or S2, and each PASS line's executed count
  is at least its new floor. On a second frozen clone with the ten words taken out of `_rf_matrix`,
  shard 2 prints `FAIL the exemption list names --recommend, which the matrix does not drive`, and
  its executed count is exactly 100 lower.
  Red when: a row's call refuses for a reason other than the one §4 names, or the difference is not
  100. The 100 is the 115 less the seven exemption-member passes and S5's eight `hit`, which still
  run.
  permission: the driver suite runs only from the main loop, on the owner's typed opt-in. No pass
  runs it.
  cost: two shard-2 runs and one shard-1 run on node `a`, minutes each, UNVERIFIED.
  figure: 100 is DERIVED from §4's count table.

## 6. Gates

`driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `harness arms (fail branches armed or pinned)` · `shell hygiene (a loop fed by a command substitution)` · `lexicon naming predicates` · `spec tokens (the pass's own spec)`

New arm: tools/unattended/unattended.test.sh · covers AC9 · the twelve parity rows and the ten matrix verbs' arms, staged RED by taking the ten words out of `_rf_matrix` on a frozen clone, where the exemption-member loop reds and the count falls by 100 · `FLOOR_ASSERTIONS` 4207 -> 4358, `FLOOR_SHARD_1` 702 -> 738, `FLOOR_SHARD_2` 200 -> 315

The pre-commit hook runs at the unit's commit. The close runs the bar once, and the driver suite only
on the owner's typed opt-in.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-02 · initial draft from brief `2026-12-02-prompt-TOOL-aHoistedArms-5-brief`, items
  1 to 3, on the owner's "Fix the gaps first". Grounded at `b87a784d3`.

## 9. Reuse audit

The seams are the suite's own: `PARITY_ROWS` and its row loop
(`tools/unattended/unattended.test.sh@169a3f47:2553`), and `run_hostile_verb`, `_rf_matrix` and
`_rf_exempt` (`tools/unattended/unattended.test.sh@169a3f47:4713`), with TOOL-aHoistedArms-3's
`record-round` and `wake` cases as the model: a row per verb, an exemption naming its check, and a
liveness `hit` after the exemption arms. No existing seam fits beyond these.
`tools/codebase-map/reuse_lookup.py` "a parity row and a hostile-value matrix case for a driver
verb" returned only name-stem matches (`rows`, `row`, `drive`). Recall's first hit was
TOOL-aSmoothedDispatch-10, the ask TOOL-aHoistedArms-3 closed, its third that unit's spec, and its
second TOOL-dDeclaredLoop-14, the precedent for a verb joining both the table and the matrix.

Recall terms used: `python tools/memory-recall/query.py "a driver verb with no parity row or hostile-value matrix case" --terms "PARITY_ROWS run_hostile_verb _rf_matrix _rf_exempt parity row hostile-value matrix exemption one-line form FLOOR_SHARD_2 RAISED"`
````

### card:route

<!-- gov:fact key=record:card/992c1296-5e0b-4545-bf18-7a6964ddf939@6ee8a89070a5 class=claimed -->

```
- build: aHoistedArms
- unit: TOOL-aHoistedArms-5 · spec memory/builds/aHoistedArms/spec/2026-12-02-spec-TOOL-aHoistedArms-5.md
- brief: memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-5-brief.md
```

### brief:non-goals

<!-- gov:fact key=record:memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-5-brief.md@89e1b7747a29 class=claimed -->

```
No change to `tools/unattended/unattended.sh` or to the checker. No build of TOOL-aHoistedArms-4. No driver suite run.
```

### allowance

- tools/unattended/unattended.test.sh

### return

outcome:committed|returned, commit:sha?, why:text?, checks:list
`````
[/memory/builds/aHoistedArms/prompts/2026-12-02-prompt-TOOL-aHoistedArms-5-4-prompt-writer.md]
