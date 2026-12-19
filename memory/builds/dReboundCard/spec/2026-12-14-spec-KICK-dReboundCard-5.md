# KICK-dReboundCard-5 — the closing review's seven mediums and one low, batched: the R5 remedy guarded by its own checks, the tree cell's GIT_DIR, the suite floor, the missing arms and the usage line

**Status:** CLOSED · rev-2 · 2026-12-19 · node d · Tier-2 · base c496b0ba · streams kickoff · order 5

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-KICK-dReboundCard-5-1-acceptance-ledger.md](../build/2026-12-14-build-KICK-dReboundCard-5-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-KICK-dReboundCard-5-deviation-10.md](../build/2026-12-14-build-KICK-dReboundCard-5-deviation-10.md) | deviation | — |
| [2026-12-14-build-KICK-dReboundCard-5-deviation-11.md](../build/2026-12-14-build-KICK-dReboundCard-5-deviation-11.md) | deviation | — |
| [2026-12-14-build-KICK-dReboundCard-5-deviation-9.md](../build/2026-12-14-build-KICK-dReboundCard-5-deviation-9.md) | deviation | — |
| [2026-12-15-build-KICK-dReboundCard-5-red-fix-3.md](../build/2026-12-15-build-KICK-dReboundCard-5-red-fix-3.md) | red-fix | — |
| [2026-12-15-build-KICK-dReboundCard-5-widen-3.md](../build/2026-12-15-build-KICK-dReboundCard-5-widen-3.md) | widen | — |
| [2026-12-15-build-KICK-dReboundCard-5-widen-4.md](../build/2026-12-15-build-KICK-dReboundCard-5-widen-4.md) | widen | — |
| [2026-12-19-build-KICK-dReboundCard-1-runlog-325e112e.md](../build/2026-12-19-build-KICK-dReboundCard-1-runlog-325e112e.md) | log | KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-3 KICK-dReboundCard-4 |
| [2026-12-14-prompt-KICK-dReboundCard-5-1-prompt-writer.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-5-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-KICK-dReboundCard-5-2-spec-writer.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-5-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-KICK-dReboundCard-5-3-prompt-writer.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-5-3-prompt-writer.md) | log | — |
| [2026-12-14-prompt-KICK-dReboundCard-5-4-builder.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-5-4-builder.md) | log | — |
| [2026-12-14-prompt-KICK-dReboundCard-5-brief.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-5-brief.md) | research | — |
| [2026-12-19-prompt-KICK-dReboundCard-5-1-prompt-writer.md](../prompts/2026-12-19-prompt-KICK-dReboundCard-5-1-prompt-writer.md) | log | — |
| [2026-12-19-prompt-KICK-dReboundCard-5-2-spec-writer.md](../prompts/2026-12-19-prompt-KICK-dReboundCard-5-2-spec-writer.md) | log | — |
| [2026-12-19-prompt-KICK-dReboundCard-5-fold.md](../prompts/2026-12-19-prompt-KICK-dReboundCard-5-fold.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

Close the eight confirmed findings of the closing diff review of dReboundCard, round 1
(`2026-12-14-review-KICK-dReboundCard-1-closing-diff-review-round1`), as one batched unit, as
`doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` orders for MEDIUM and LOW findings. Each item lands its finding's fix, or the
skeptic's class-level fix where the review judged the proposed one INSTANCE-ONLY (M5, id 6), and
each carries its left-shift gate, a `memory/gotchas/` class, or a stated reason where no gate fits.

## 2. Scope (IN)

The items, by the review's labels, and where each closes:

| Item | Review id | Closed by |
|---|---|---|
| M1 | 1 | S1, S5 |
| M2 | 9 | S1, S5 |
| M3 | 3 | S2, S6 |
| M4 | 4 | S4 |
| M5 | 6 | S7, S8 |
| M6 | 7 | S6 |
| M7 | 8 | S5 |
| L1 | 5 | S9 |

- **S1** — R5's remedy in `check_card_route` (`skills/session-kickoff/manifest-check.sh#check_card_route`)
  is offered only for a brief that passes R5's folder check, is a plain relative path, and names a
  regular file under the tree's root; the remedy is printed quoted, `git add -- '<path>'`; every
  other untracked brief gets the bare `is not a tracked file` refusal, as §4 "R5's remedy" spells
  it. The comment above `check_card_route` says so. Observed by AC1, AC2, AC3, AC4 and AC5.
- **S2** — `derive_head_state` (`skills/session-kickoff/manifest-check.sh#derive_head_state`), given
  a tree argument, runs its three git reads with `GIT_DIR` and `GIT_WORK_TREE` unset, as the read
  that located the tree does. With no argument it keeps its bytes. Observed by AC6.
- **S3** — `help/orientation-card.md`'s sentence on R5's remedy names the quoted command and the
  briefs it is offered for. Observed by AC17.
- **S4** — The suite's `FLOOR_ASSERTIONS` is raised by the rows units 1 to 4 added and by the rows
  this unit adds, with one ledger line for each, as §4 "The floor" counts them. Observed by AC14.
- **S5** — Five R5 arms in the suite's KQ route block, and the RB3 AC1 arm moved to the quoted
  remedy, as §4 "The arms" lists them. Observed by AC1, AC2, AC3, AC4 and AC5, which run the same
  refusals directly over the fixture `F`.
- **S6** — Two arms after the suite's card-file block, over the third worktree of the card clone
  that the suite's DL8 AC7 arm already adds: the tree cell under an exported `GIT_DIR`, and the
  `drift —` cell keeping the hook tree's HEAD. Observed by AC6 and AC7.
- **S7** — Four `--card --rebind` refusal arms after the suite's rebind block: `--build`, a READY
  line with no pair, two READY lines, and an unborn tree; each checks its exit, its words and that
  the card is byte-identical. Observed by AC8, AC9, AC10 and AC11.
- **S8** — One card-store plant, `rebind-door`, that changes the stored card between the rebind's
  pre-check and its door, so the door's `shape ready` and `shape 1` refusals each run. Observed by
  AC12.
- **S9** — The usage header gains the `--card --rebind --session <sid>` line, and a suite arm holds
  the header's `--card` verbs, the parser's and the `--card needs one of` list to one set. Observed
  by AC13.
- **S10** — The two classes the review names as new, `remedy-probe-opens-an-unchecked-path` and
  `remedy-offered-before-the-check-that-refuses-it`, each a `memory/gotchas/` record; and three
  existing records gain this build's instance, as §4 "The classes" states. Observed by AC15.
- **S11** — Two asks filed with `gov_record.py new ask` in `memory/builds/dReboundCard/BACKLOG.md`,
  for the two left-shift gates that belong to another kit's gate, as §4 "The classes" states.
  Observed by AC16.
- **S12** — `memory/guides/SESSION-KICKOFF.md`'s `last-audit` re-stamped, since its `watch:` line
  names `skills/session-kickoff/manifest-check.sh`. NOT OBSERVED by a criterion: the
  `kickoff-manifest ratchet` leg refuses the commit without it.

## 3. Non-goals (OUT)

- `tools/hooks/scratch-guard.js`, `tools/unattended/`, `tools/roles/handoff.py` and
  `tools/run-gates/`, owned by sibling sessions, the self-test budget row
  `tools/run-gates/selftest-budgets.txt` included: a need there is an ask, and
  `TOOL-dReboundCard-6` already holds the budget row's re-measure.
- The card's sections and byte budget, the READY grammar, and the replay's `position —` cell.
- R5's order. The folder check stays after the tracked check, as `KICK-aRoutedQuill-1` placed it;
  only the remedy's guard moves.
- `derive_head_state` called with no argument, and the card's other `CARD_TREE` reads at
  `skills/session-kickoff/manifest-check.sh@9817f6ad:1802` and `skills/session-kickoff/manifest-check.sh@9817f6ad:3085`,
  which the review notes behave the same at the base and names in no item.
- A machine gate in `tools/check-testsuite-counts.sh` or in the memory-tree kit's acceptance-ledger
  check: S11's asks.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

- **consumes-from** external — the code units 1 to 4 landed at `e2b506d8`, CLOSED, which this unit
  corrects in place rather than through their frozen specs.

## 4. Design

### R5's remedy, guarded by the checks that follow it (M1, M2)

Today the untracked arm opens `root "/" brief` with `getline` and appends the remedy when it
returns 0 or more (`skills/session-kickoff/manifest-check.sh@9817f6ad:2489`, the guard at
`skills/session-kickoff/manifest-check.sh@9817f6ad:2493`). The brief is whatever the route grammar
admits (`skills/session-kickoff/manifest-check.sh@9817f6ad:2455`), and the folder arm runs only
when the brief is tracked (`skills/session-kickoff/manifest-check.sh@9817f6ad:2496`).

After this unit the decision has two halves, each where its fact lives:

1. In the awk, the untracked arm opens nothing. It sets a remedy candidate, the brief itself, only
   when all of these hold, and passes it as a fifth verdict field; otherwise the field is empty:
   - the folder check R5 applies next passes: `index(brief, dir "prompts/") == 1 || brief == dir
     "README.md"`, the M2 condition;
   - the brief matches the allow-list `^[A-Za-z0-9._/-]+$`, so no shell metacharacter, quote or
     space reaches the printed command;
   - it does not open with `/`, and it holds no `.` or `..` segment and no empty segment, so it is
     the literal string `git add` stages and R5's `brief in T` test then matches.
2. In bash, after the verdict is read, the remedy is appended only when the candidate is non-empty
   and `[ -f "$ROOT/<candidate>" ]` holds, so a missing path, a directory and a FIFO each keep the
   bare refusal with no awk `getline` semantics involved. The text appended is
   `: it is in this tree untracked, and git add -- '<candidate>' admits it`.

`out` in the awk (`skills/session-kickoff/manifest-check.sh@9817f6ad:2449`) takes an optional fifth
argument and prints it as a fifth TAB field; the read at
`skills/session-kickoff/manifest-check.sh@9817f6ad:2503` reads a fifth variable. R2, R3, R4, R6
and R7 leave it empty. The comment above `check_card_route`
(`skills/session-kickoff/manifest-check.sh@9817f6ad:2414`) drops "R5 opens the brief's path" and
says R5 tests, in bash, whether a plain in-folder brief is a regular file.

### The tree's state read as the tree was located (M3)

`CARD_TREE` is located with both variables unset
(`skills/session-kickoff/manifest-check.sh@9817f6ad:1068`), as the reads at
`skills/session-kickoff/manifest-check.sh@9817f6ad:1094` and
`skills/session-kickoff/manifest-check.sh@9817f6ad:1100` are. `render_tree_cell` then calls
`derive_head_state "$CARD_TREE"` (`skills/session-kickoff/manifest-check.sh@9817f6ad:2002`), whose
three reads at `skills/session-kickoff/manifest-check.sh@9817f6ad:1245` to line 1247 keep an
exported `GIT_DIR`, which overrides `-C`'s discovery. After this unit each of the three command
substitutions opens with `[ -z "${1:-}" ] || unset GIT_DIR GIT_WORK_TREE;`, so a named tree is read
as it was located, and a call with no argument keeps today's environment.

### The floor (M4)

`FLOOR_ASSERTIONS` reads 450 (`skills/session-kickoff/manifest-check.test.sh@cce20a09:2653`), its
newest ledger line KICK-aKeptRoute-3's (`skills/session-kickoff/manifest-check.test.sh@cce20a09:2651`).
Two ledger lines land above it, in the shape of the earlier ones:

- `+15: RAISED by KICK-dReboundCard-1..4`, naming unit 1's tree-cell row, unit 2's rebind block of
  ten rows, unit 3's three RB3 rows and the `pointers-bound` plant's loop row; DERIVED by counting
  the ok-row emitters in `git diff 8eb20618..e2b506d8 -- skills/session-kickoff/manifest-check.test.sh`
  and the plant `skills/session-kickoff/card-store.fixture.sh@9d7c7095:52` added to `--list`.
- `+27: RAISED by KICK-dReboundCard-5`, naming each block of the arms table below; DERIVED as that
  table's row total.

The floor then reads 492, DERIVED as 450 plus 15 plus 27.

### The arms

Every arm below emits ok rows through the suite's own counters: `check_route_refusal`, `run_card`,
`check_eq`, a `cmp` row or the card-store loop. The suite is
`skills/session-kickoff/manifest-check.test.sh`; its counting rows are DERIVED from this table.

| Arm | Item | Where | Rows |
|---|---|---|---|
| R5 over `../card-wt/AGENTS.md`, a file in worktree A outside worktree B: the bare refusal, then no `git add` in the output | M1 | KQ block, after RB3 AC1 | 2 |
| R5 over `$QB/prompts/../prompts/` and the unstaged brief's name: the bare refusal, then no `git add` | M1 | same | 2 |
| RB3 AC1's expected line, the remedy quoted | M1 | the existing row at `skills/session-kickoff/manifest-check.test.sh@cce20a09:1978` | 0 |
| R5 over an untracked file written at `$QB/` outside `prompts/`, removed after: the bare refusal, then no `git add` | M2 | KQ block | 2 |
| R5 over a `prompts/` path naming no file, and over an empty directory made under `prompts/` and removed after: each the bare refusal, then no `git add` | M7 | KQ block | 4 |
| A write from the clone with `GIT_DIR` exported and a payload `cwd` naming the third worktree: exit 0, then the cell names that worktree's branch and HEAD | M3 | after the card-file block | 2 |
| One empty commit in the third worktree, a `drift-history.tsv` planted in the clone's common dir naming the clone's HEAD, a payload write: exit 0, the `drift —` line holds ` · HEAD · `, and the `tree —` line names the worktree's HEAD; the history removed after | M6 | same | 3 |
| `--card --rebind --build x`: exit 2 with `--build is the build card's flag`, then `cmp` | M5 | after the rebind block, `skills/session-kickoff/manifest-check.test.sh@cce20a09:1897` | 2 |
| a copy of the rebound card whose READY line lost its `base <hex>` field: exit 2 with `carries no '<branch> · base <sha>' pair`, then `cmp` | M5 | same | 2 |
| a copy with a second READY line: exit 2 with `holds 2 READY lines`, one line ending `not one; rewrite it with --card --write --session <sid>`, then `cmp` | M5 | same | 3 |
| `git init` with no commit, the rebound card copied into its `.git/orientation/`: exit 2 with `has no commit`, then `cmp` | M5 | same | 2 |
| the plant `rebind-door`, one loop row | M5 | `skills/session-kickoff/card-store.fixture.sh` | 1 |
| the usage header's `--card` verbs equal the parser's, and the `--card needs one of` list equals the parser's | L1 | after the rebind refusals | 2 |

The third worktree is `$TMP/card-wt3` on branch `card-wt3`, which the suite's DL8 AC7 arm already
adds as `CWT3` before the card-file block (`skills/session-kickoff/manifest-check.test.sh@cce20a09:1213`)
and never removes. The two arms run in it, and neither adds or removes a worktree or a branch. No
arm after DL8 AC7 reads `CWT3` but these two, so the card files and owners of worktree B, which the
card-file and owner arms compare, are untouched. The M6 arm's empty commit lands in that worktree
and stays; the `drift-history.tsv` it plants lands in the clone's common dir and is removed after
it, since no earlier arm writes one in the clone.

The M3 arm is red at `e2b506d8`, where the cell names the clone's branch. The M6, M5 and M7 arms
are pins, green at `e2b506d8`; each is red under the staged break its criterion names.

### The plant `rebind-door` (M5, the in-lock door)

The door re-reads the card under the lock and refuses `shape <n>` or `shape ready`
(`skills/session-kickoff/manifest-check.sh@9817f6ad:1943`, the messages at
`skills/session-kickoff/manifest-check.sh@9817f6ad:2661` and
`skills/session-kickoff/manifest-check.sh@9817f6ad:2662`). The plant reaches both, beside the
lock cases `tail-lock` already plants (`skills/session-kickoff/card-store.fixture.sh@9d7c7095:1173`).
After `run_card_append`, it runs two rounds:

1. It plants a live lock at `$R/.git/orientation/t1.lock`, an `owner` and an `until` 600 s ahead, PINNED
   as `tail-lock`'s, so the rebind's door waits.
2. It starts `--card --rebind --session t1` in `$R` in the background, stdin closed, with
   `CARD_LOCK_WAIT=60`, PINNED by the plant, and a `git` shim first on `PATH` that appends its
   argv to a log and execs the real git, as the suite's spawn shim does.
3. It polls the log, for at most 20 s, PINNED by the plant, for a line ending ` status
   --porcelain`. The rebind's first status read is `derive_head_state` at
   `skills/session-kickoff/manifest-check.sh@9817f6ad:2649`, after its last read of the card file,
   so the line is the rendezvous: the pre-check has read the card. A poll that times out is MISSED.
4. It rewrites the card: round one drops the READY line's `base <hex>` field, round two replaces
   the READY line with `READY — none yet`. It copies the result, removes the lock and waits.
5. Held when the rebind exited 2, printed `carries no '<branch> · base <sha>' pair` in round one
   and `reads READY — none yet again` in round two, and the card is byte-identical to the copy.

`rebind-door` joins the `--list` line, so the suite's loop runs it.

### The usage line (L1)

After the `--boundary` entry of the usage header
(`skills/session-kickoff/manifest-check.sh@9817f6ad:36`), one line:
`#   manifest-check.sh --card --rebind --session <sid>   # re-point the stored card's tree — line and
READY branch and base to this tree`. The L1 arm derives three sets from the checker's own text, the
verbs on the parser lines that assign `CARD_VERB`
(`skills/session-kickoff/manifest-check.sh@9817f6ad:220`,
`skills/session-kickoff/manifest-check.sh@9817f6ad:221`), the header's `manifest-check.sh --card
--<verb>` lines, and the `--card needs one of` list
(`skills/session-kickoff/manifest-check.sh@9817f6ad:234`), and compares the second and third with
the first. It reds on a verb missing from any of the three.

### The classes, and the gate each item gets

| Item | Left-shift gate | Class |
|---|---|---|
| M1 | the two M1 R5 arms | new `remedy-probe-opens-an-unchecked-path` |
| M2 | the M2 R5 arm | new `remedy-offered-before-the-check-that-refuses-it` |
| M3 | the GIT_DIR tree-cell arm | `inherited-git-dir-pins-the-work-tree-to-the-cwd` gains its state-read form |
| M4 | stated reason, and the ask below | `floor-left-below-the-arms-it-guards` gains this instance |
| M5 | the rebind refusal arms and `rebind-door`; the ledger rule, the ask below | `observed-by-claim-no-arm-discharges` gains this instance |
| M6 | the drift arm | same record |
| M7 | the two M7 R5 arms | same record |
| L1 | the verb-parity arm | none: the arm is the gate |

Each new record carries the front matter `name`, `description`, `kind: class` and
`universal: false`, and the sections `## Symptom`, `## The instance`, `## The fix`, `## Related`
and `## Gating`. Its anchor is `skills/session-kickoff/manifest-check.sh`, so
`gotchas.py --for-diff` hands it to every review of a diff touching the checker. Its gating
sentence says its instance is gated by the suite's arms named above, and that the class has no
machine gate: no line predicate tells a path read from input apart from one the program built, or
a remedy's guard from the later checks it must clear.

- `remedy-probe-opens-an-unchecked-path` — a refusal decides whether to offer a remedy by opening
  a path taken from the input it refuses, with no containment or shape check first, so the probe
  reads outside the tree, blocks on a FIFO, or offers a command for a path the remedy cannot fix.
  The fix: check containment and shape before any open, test the file type with `-f`, and quote
  what is printed. Related: `unvalidated-arg-reaches-an-agent-shell-line`.
- `remedy-offered-before-the-check-that-refuses-it` — a refusal's remedy is offered by the first
  check that fails, and a later check the same input also fails refuses it again once the remedy
  is followed. The fix: offer a remedy only for input that clears every later check. Related:
  `remedy-probe-opens-an-unchecked-path`.

The three existing records each gain one paragraph naming the review record by its stem and its
item, and a backticked anchor on the file the instance lives in:

- `inherited-git-dir-pins-the-work-tree-to-the-cwd` gains `## The state-read form`: a tree located
  with the variables unset and then read with `git -C <tree>` under an exported `GIT_DIR` answers
  for the repository `GIT_DIR` names. Its `## Its gate` adds that the location-probe leg does not
  read this form, since its predicate asks only `show-prefix`, `show-toplevel` and `show-cdup`
  (`tools/gate-lint/sh_hygiene.py@fadd0860:235`), and that the instance is gated by the suite's
  GIT_DIR arm.
- `floor-left-below-the-arms-it-guards` gains the instance at
  `skills/session-kickoff/manifest-check.test.sh`, and its `## Gating` names the first ask.
- `observed-by-claim-no-arm-discharges` gains the instance: M5 to M7, refusals and red cases
  whose only evidence was a ledger line for a by-hand or scratch-harness observation; its
  `## Its gate` names the second ask.

The two asks, each in the BACKLOG's ask grammar:

- On `tools/check-testsuite-counts.sh`: a range that adds ok rows to a bar self-test and leaves its
  floor literal unchanged passes the leg; dReboundCard-1..4 left 15 rows, DERIVED above, under
  the floor of 450 until review. Accept: the leg reds on such a range. Why not here: a slack-floor
  red moves every suite's contract, as the floor class's gating says, and the gate is another
  kit's.
- On the memory-tree kit's acceptance-ledger check, `tools/memory-tree/check-memory-hygiene.sh`
  check 23: an answer to a refusal or a red case passes when it names a by-hand observation.
  Accept: such an answer names a suite arm and its staged break, or a `seen-red` line, and a
  `New arm:` line's `covers` reaches every clause of the criterion it names. Why not here: the
  ledger grammar is a shared contract every adopter receives, and a rule with no check is
  `rule-stated-with-no-check-that-fails`.

### What this does not check

- A brief that is a symlink under `prompts/` to a file elsewhere: `-f` follows it, the remedy is
  offered, and `git add` stages the link, which R5 then admits.
- `GIT_DIR` on the card's other reads of `CARD_TREE`, named in §3.
- That the suite's measured run stays inside its budget row. The arms add about 180 s, DERIVED
  as eleven checker runs at the 14.8 s per arm, DERIVED from TOOL-dReboundCard-6's figures, plus one
  plant's scratch build; the leg's ceiling of 6480 s, PINNED in `tools/gate-legs.json`, still exceeds the
  measured run of about 4288.5 s, DERIVED in TOOL-dReboundCard-6, with these added.
- Whether every later arm of the suite reads the state an earlier one leaves: the drift history is
  removed, the third worktree and its branch stay with the M6 arm's commit on them, and the full
  run at the close is the evidence.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `rebind-door` | card-store fixture plant | ungraded: a plant name is a `case` label |
| `remedy-probe-opens-an-unchecked-path` | gotcha class record | hygiene checks 17 to 19, through `gotchas.py --check` |
| `remedy-offered-before-the-check-that-refuses-it` | gotcha class record | the same |
| `card-wt3` | suite fixture branch and worktree, DL8 AC7's, reused | ungraded: this unit neither adds nor removes it |
| two ask ids, minted by `gov_record.py`, the next free `TOOL-dReboundCard-` numbers | BACKLOG ask | the memory-tree id grammar |

### Files touched (estimate)

- `skills/session-kickoff/manifest-check.sh`
- `skills/session-kickoff/manifest-check.test.sh`
- `skills/session-kickoff/card-store.fixture.sh`
- `help/orientation-card.md`
- `memory/gotchas/remedy-probe-opens-an-unchecked-path.md`, new
- `memory/gotchas/remedy-offered-before-the-check-that-refuses-it.md`, new
- `memory/gotchas/inherited-git-dir-pins-the-work-tree-to-the-cwd.md`
- `memory/gotchas/floor-left-below-the-arms-it-guards.md`
- `memory/gotchas/observed-by-claim-no-arm-discharges.md`
- `memory/gotchas/INDEX.md`, regenerated by `gotchas.py --write`
- `memory/builds/dReboundCard/BACKLOG.md`, the asks S11 files
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp alone, since its `watch:` line names
  `skills/session-kickoff/manifest-check.sh`
- `memory/map/features/session-kickoff.md`, the feature dossier, claiming the two new gotcha classes,
  since the codebase map's coverage check refuses a class no dossier claims
- `memory/map/generated/CARDS.md`, `memory/map/generated/MAP.md`,
  `memory/map/generated/inventories.json` and `memory/map/generated/symbols.json`, re-rendered by
  `gen_map.py --write` from that claim
- the pass's three deviation records under `memory/builds/dReboundCard/build/`, new:
  `2026-12-14-build-KICK-dReboundCard-5-deviation-9`,
  `2026-12-14-build-KICK-dReboundCard-5-deviation-10` and
  `2026-12-14-build-KICK-dReboundCard-5-deviation-11`
- what `gen_build_index.py --write` re-renders from those records and the two asks, owed in the same
  commit: the records of `memory/builds/dReboundCard/README.md`, this spec's generated records
  block, the dReboundCard row of `memory/LIVE.md`, `memory/backlog/TOOL.md`, and the
  deviation-record count of
  `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-as-built.md`

### Alternatives rejected

- Keeping the awk `getline` probe behind the new guard. It leaves the FIFO block, and the
  directory case rests on gawk returning -1 where another awk returns 0, the M7 consequence; a
  `-f` test in bash decides both with no awk semantics.
- Deciding existence in bash before the awk, the review's "better still". The brief is known only
  once the awk has parsed the route, so a bash pre-pass would be a second reader of the route
  grammar (`[one-fact]`); the test runs after the awk on the candidate it returns.
- Running the folder check before the tracked check, M2's alternative. It changes which refusal an
  untracked brief outside `prompts/` gets, R5's order from `KICK-aRoutedQuill-1`, which no item
  names; the guard closes M2 with R5's verdicts unchanged.
- Unsetting the variables in `derive_head_state` on every call. The callers with no argument read
  the hook's own tree, which no item names.
- A commit in worktree B for the M6 arm, as the finding's fix words it. The arms after the
  card-file block read worktree B's HEAD, its card file and its owner, and the third worktree
  leaves all three as they were.
- The in-lock arms as suite rows holding the lock across a sleep. A fixed sleep places no signal
  (`fixed-sleep-does-not-place-a-signal`); the shim's log is the rendezvous, and the card-store
  fixture is where the lock cases already live and runs alone as a direct check.
- A test-only hook in the checker to pause the rebind. It ships to every adopter, so a seam for
  the suite would be product code with no product use (`[yagni]`).

## 5. Production-readiness checklist

- security — M1 removes an existence probe of any relative path, outside the tree included; the
  printed command now holds only allow-listed characters, quoted. The plant's `git` shim lives in
  the fixture's scratch directory and is on `PATH` for the one rebind it observes.
- perf / scale — one `-f` builtin on R5's refusal path only. The suite gains about 180 s, DERIVED
  in §4 "What this does not check".
- error / empty / loading states — a missing path, a directory, a FIFO, a path outside the tree or
  outside the folder, and a non-plain path each keep the bare refusal.
- observability — the remedy line names the exact quoted command; the usage header names the verb.
- risks — the R5 line's text changes for the remedied case, the quotes added, which a caller
  matching BASE's exact text would see (`shipped-checker-edit-is-an-adopter-contract-change`). The
  suite's other R5 rows grep `is not a tracked file` and `is neither under`, which still print.
- testing — the arms of §4 "The arms" in the suite, one of them a moved row and one the plant
  `rebind-door`; each criterion of §6 runs the unit's own checker or plant directly.
- migration — none.
- user docs — `help/orientation-card.md`, S3.

## 6. Acceptance criteria

The fixture `F` is built in a scratch directory `S`. `A` is `S/a`, a `git clone -q --local` of
this repository checked out at the unit's commit; each red observation named "at `e2b506d8`" runs
the same steps with `git -C A checkout -q e2b506d8` first. `MC` is `bash
skills/session-kickoff/manifest-check.sh`, run in `A`. The card `rb5` is written by `MC --card
--write --session rb5 </dev/null`, and its `READY — none yet` line replaced by `sed -i` with
`READY — dFreeFlow · node d · rb · base <A's HEAD> · Tier-2 · gates run-gates`, so R6 passes, as
the fixture of `KICK-dReboundCard-3` does. `D` is `memory/builds/dFreeFlow/`. `R(b)` is the body
`## route`, `- build: dFreeFlow`, `- unit: TOOL-dFreeFlow-13 · spec
memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-13.md` and `- brief: ` followed by `b`;
that build, unit and spec are tracked at both `e2b506d8` and the unit's commit. `W` is `S/w`, from
`git -C A worktree add -q S/w -b rb5wt`. Each append below reads `R(b)` on stdin into
`MC --card --append --session rb5`, and the card is compared by `cmp` with its copy taken before.

- **AC1** — When the file rb5-outside.md is written in S, beside A, and the append reads R of
  ../rb5-outside.md, it exits 1, prints one line holding `route R5 REFUSED` and that path followed
  by ` is not a tracked file;`, prints no `git add`, and the card is byte-identical.
  Red when: the probe opens the unchecked path; at `e2b506d8` the line holds `it is in this tree
  untracked, and git add -- ../rb5-outside.md admits it`.
  cost: one clone, one card write and one append, about a minute on node d, as unit 3's fixture.
- **AC2** — When `P`, `D` followed by prompts/2026-12-14-prompt-rb5-probe.md, is written in `A`
  and not added, and the append reads R of `D` followed by
  prompts/../prompts/2026-12-14-prompt-rb5-probe.md, the line holds that path followed by ` is not a tracked file;` and the output holds no `git add`.
  Red when: a dot segment passes the guard; at `e2b506d8` the line offers `git add --` for it.
- **AC3** — When the append reads `R(P)`, the line holds `is not a tracked file: it is in this tree
  untracked, and git add -- '` followed by `P` and `' admits it`.
  Red when: the remedy is printed unquoted, as at `e2b506d8`.
- **AC4** — When `D` followed by `2026-12-14-rb5-notes.md` is written in `A` and not added, and the
  append reads `R` of that path, the line holds ` is not a tracked file;` and the output holds no
  `git add`.
  Red when: the remedy ignores the folder check; at `e2b506d8` the line offers `git add --` for a
  brief R5 refuses next.
- **AC5** — When the append reads `R` of `D` followed by prompts/2026-12-14-prompt-rb5-absent.md,
  which names no file, and then `R` of `D` followed by `prompts/rb5-dir`, an empty directory made by
  `mkdir`, each line holds ` is not a tracked file;` and neither output holds `git add`.
  Red when: the `[ -f ]` test in `check_card_route` is staged as `true`. At `e2b506d8` both hold,
  so this criterion is a pin, green there and at the tip, and red only under that break.
- **AC6** — When `printf '{"session_id":"rb5g","cwd":"%s","hook_event_name":"SessionStart"}' S/w |
  GIT_DIR=S/a/.git MC --card --write` runs in `A`, it exits 0, and `grep -m1 '^tree — ' S/a/.git/orientation/rb5g.md` holds
  ` · branch rb5wt · BASE ` followed by `git -C S/w rev-parse HEAD`.
  Red when: `derive_head_state` keeps the exported `GIT_DIR`; at `e2b506d8` the cell names `A`'s
  branch, or `HEAD` while `A` is detached.
- **AC7** — When `git -C S/w commit -q --allow-empty --no-verify -m rb5` has run, the file
  drift-history.tsv in A's .git holds the header `#utc`, `sha`, `base_ref`, `base_sha`, `signal`,
  `state`, `value`, `of`, `key_hash` and one row naming `A`'s HEAD as its `sha`, TAB-separated,
  and `printf '{"session_id":"rb5d","cwd":"%s","hook_event_name":"SessionStart"}' S/w |
  MC --card --write` runs in `A`, the card's `drift —` line holds ` · HEAD · ` and its `tree —` line holds `BASE ` followed by `W`'s HEAD.
  Red when: `render_tree_cell`'s `local` line at `skills/session-kickoff/manifest-check.sh@9817f6ad:1999`
  is staged as `local top=$TOPLEVEL kind`, so `W`'s HEAD leaks into the drift comparison and the
  line reads `not HEAD`. Green at `e2b506d8`: a pin.
- **AC8** — When `MC --card --rebind --build x --session rb5` runs in `A`, it exits 2, prints
  `--build is the build card's flag`, and the card is byte-identical.
  Red when: `rebind:b|` is deleted from the case at
  `skills/session-kickoff/manifest-check.sh@9817f6ad:242`, so the rebind runs and rewrites the card.
  Green at `e2b506d8`: a pin.
- **AC9** — When the card file rb5np.md in A's .git/orientation is `rb5`'s card with its READY line's
  ` · base <hex>` field removed by `sed`, and `MC --card --rebind --session rb5np` runs, it exits 2,
  prints `carries no '<branch> · base <sha>' pair`, and that card is byte-identical.
  Red when: `END { exit bad }` at `skills/session-kickoff/manifest-check.sh@9817f6ad:1886` is
  staged as `END { exit 0 }`, so the rebind writes. Green at `e2b506d8`: a pin.
- **AC10** — When the card file rb5two.md in A's .git/orientation is `rb5`'s card with its READY line appended a
  second time, and `MC --card --rebind --session rb5two` runs, it exits 2, prints a line ending
  `holds 2 READY lines after its startup lines, not one; rewrite it with --card --write --session
  rb5two`, and that card is byte-identical.
  Red when: the pre-check at `skills/session-kickoff/manifest-check.sh@9817f6ad:2645` is deleted,
  so the door's refusal prints instead and its line ends `, and nothing was rebound`. Green at
  `e2b506d8`: a pin.
- **AC11** — When `git init -q S/u` has run, `rb5`'s card is copied to the card file rb5u.md in
  that repository's .git/orientation, and `MC --card --rebind --session rb5u` runs in `S/u`, it exits 2, prints `has no commit`, and
  that card is byte-identical.
  Red when: the unborn check at `skills/session-kickoff/manifest-check.sh@9817f6ad:2652` is deleted,
  so the pair refusal prints in its place. Green at `e2b506d8`: a pin.
- **AC12** — When `bash skills/session-kickoff/card-store.fixture.sh --plant rebind-door` runs from
  the repository root, it exits 0 and prints two `held` lines, one naming `shape ready` and one
  naming `shape 1`, and no `MISSED` line.
  Red when: the `"shape ready")` case at `skills/session-kickoff/manifest-check.sh@9817f6ad:2661` is
  deleted, so `CARD_DOOR_WHY`, reading `shape ready`, falls to the `shape\ *` case and round one
  prints `holds ready READY lines after its startup lines, not one; rewrite it with --card --write
  --session t1, and nothing was rebound`, its row MISSED since it greps the pair refusal's words; or
  `&& [ "$real" = 1 ]` at `skills/session-kickoff/manifest-check.sh@9817f6ad:1943` is deleted, so
  round two prints the pair refusal.
  cost: one plant, a scratch repository and bare remote, a minute or two.
- **AC13** — When `diff <(grep -E '^    1--.*CARD_VERB=' skills/session-kickoff/manifest-check.sh |
  grep -oE '1--[a-z-]+' | cut -c4- | sort -u) <(grep -oE '^#   manifest-check\.sh --card --[a-z-]+'
  skills/session-kickoff/manifest-check.sh | sed 's/.* --card --//' | sort -u)` runs, it prints
  nothing.
  Red when: the header omits a verb; at `e2b506d8` it prints `< rebind`.
- **AC14** — When `grep -n '^FLOOR_ASSERTIONS=' skills/session-kickoff/manifest-check.test.sh` runs,
  it prints `FLOOR_ASSERTIONS=492`, and `grep -c 'RAISED by KICK-dReboundCard-'` over the same file
  prints 2.
  Red when: the floor is left at 450, as at `e2b506d8`.
  figure: 492 is DERIVED in §4 "The floor"; a builder whose counted rows differ writes the counted
  figure and records a deviation.
- **AC15** — When `python tools/memory-tree/gotchas.py --for-paths skills/session-kickoff/manifest-check.sh
  skills/session-kickoff/manifest-check.test.sh` runs, its checklist names
  `remedy-probe-opens-an-unchecked-path`, `remedy-offered-before-the-check-that-refuses-it`,
  `inherited-git-dir-pins-the-work-tree-to-the-cwd`, `floor-left-below-the-arms-it-guards` and
  `observed-by-claim-no-arm-discharges`.
  Red when: a record is absent, or anchors no path the two files match.
- **AC16** — When `git grep -n -e 'check-testsuite-counts.sh' -e 'check-memory-hygiene.sh' --
  memory/builds/dReboundCard/BACKLOG.md` runs, it prints one ask row naming each file.
  Red when: a left-shift gate this unit does not build is left unasked.
- **AC17** — When `git grep -n "git add -- '" -- help/orientation-card.md` runs, it prints the
  sentence naming the quoted remedy, and that sentence names `prompts/` and `README.md`.
  Red when: the page still promises the remedy for every untracked brief.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `manifest-check self-test` · `scratch-guard self-test` · `kickoff-manifest ratchet` · `docs` · `recall floor` · `recall floor arms` · `chain-packet self-test`

The merge bar runs once, at the push boundary. `manifest-check self-test` holds every new arm and
the plant; it is a slow suite, run only on the owner's typed `slow suites:` opt-in and warned owed
without it, and each arm is observed red then green by the direct check its line names.
`scratch-guard self-test` is the other suite whose guard names `skills/session-kickoff/`, held
alike. `kickoff-manifest ratchet` grades the re-stamped manifest, `docs` the page, and `memory
hygiene` the gotcha records and their regenerated index. `chain-packet self-test` is named because
its guard reaches the re-rendered dClosedLoop as-built view; no arm of this unit lands in it.

New arm: skills/session-kickoff/manifest-check.test.sh · covers AC1 · KQ block, R5 over `../card-wt/AGENTS.md`, the bare refusal and no `git add`; red at `e2b506d8`, which offers the remedy · FLOOR_ASSERTIONS, 2 of S4's 27
New arm: skills/session-kickoff/manifest-check.test.sh · covers AC2 · KQ block, R5 over the unstaged brief reached through `prompts/../prompts/`; red at `e2b506d8` · FLOOR_ASSERTIONS, 2 of S4's 27
New arm: skills/session-kickoff/manifest-check.test.sh · covers AC3 · the RB3 AC1 row moved to the quoted remedy; red at `e2b506d8`, which prints it unquoted · none, an existing row
New arm: skills/session-kickoff/manifest-check.test.sh · covers AC4 · KQ block, R5 over an untracked file at `$QB/` outside `prompts/`; red at `e2b506d8`, which offers the remedy · FLOOR_ASSERTIONS, 2 of S4's 27
New arm: skills/session-kickoff/manifest-check.test.sh · covers AC5 · KQ block, R5 over a missing `prompts/` path and an empty directory there; a pin, red with the `[ -f ]` test staged as `true` · FLOOR_ASSERTIONS, 4 of S4's 27
New arm: skills/session-kickoff/manifest-check.test.sh · covers AC6 · after the card-file block, a write with `GIT_DIR` exported naming `card-wt3`; red at `e2b506d8`, whose cell names the clone's branch · FLOOR_ASSERTIONS, 2 of S4's 27
New arm: skills/session-kickoff/manifest-check.test.sh · covers AC7 · after the card-file block, the drift cell over a history naming the clone's HEAD with `card-wt3` a commit ahead; a pin, red with `render_tree_cell`'s HEAD locals removed · FLOOR_ASSERTIONS, 3 of S4's 27
New arm: skills/session-kickoff/manifest-check.test.sh · covers AC8 AC9 AC10 AC11 · after the rebind block, the four refusals in worktree B and an unborn repository; pins, each red under its criterion's staged break · FLOOR_ASSERTIONS, 9 of S4's 27
New arm: skills/session-kickoff/manifest-check.test.sh · covers AC12 · the card-store plant `rebind-door`, which the suite runs from that fixture's `--list`; a pin, red with the door's `shape ready` case deleted · FLOOR_ASSERTIONS, 1 of S4's 27
New arm: skills/session-kickoff/manifest-check.test.sh · covers AC13 · the usage header's `--card` verbs and the `--card needs one of` list each equal the parser's; red at `e2b506d8`, whose header omits `rebind` · FLOOR_ASSERTIONS, 2 of S4's 27

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the brief `2026-12-14-prompt-KICK-dReboundCard-5-brief`
  and the review record `2026-12-14-review-KICK-dReboundCard-1-closing-diff-review-round1`,
  grounded at `c496b0ba`, the work order `2026-12-14-prompt-KICK-dReboundCard-5-2-spec-writer`.
- rev-2 · 2026-12-19 · §2 §4 §6 §7 · S6 AC12 · the built pass's deviation records folded:
  `2026-12-14-build-KICK-dReboundCard-5-deviation-9`, the M3 and M6 arms run in the `card-wt3`
  worktree DL8 AC7 already adds; `2026-12-14-build-KICK-dReboundCard-5-deviation-10`, AC12's first
  staged break prints the `shape\ *` case's words;
  `2026-12-14-build-KICK-dReboundCard-5-deviation-11`, the files touched name the deviation records,
  the map files and the index re-renders, and §7 the leg whose guard they reach. From the fold
  record `2026-12-19-prompt-KICK-dReboundCard-5-fold`.

## 10. Reuse audit

The seams this unit extends, each in the code it corrects: `check_card_route`'s R5 arm and its
verdict read (`skills/session-kickoff/manifest-check.sh#check_card_route`); `derive_head_state` and
the unset pattern its locator already uses; the suite's `check_route_refusal`, `run_card` and
`check_eq` helpers, its card clone and worktrees, and its `FLOOR_ASSERTIONS` ledger; the card-store
fixture's lock planting, as `tail-lock` does it, and its `--list` loop; and the existing gotcha
records `inherited-git-dir-pins-the-work-tree-to-the-cwd`, `floor-left-below-the-arms-it-guards` and
`observed-by-claim-no-arm-discharges`. `python tools/codebase-map/reuse_lookup.py "route brief
refusal remedy untracked path containment check"` ranked generic `check`, `refusal` and `remedy`
names in other kits; its nearest containment helper, `check_contained` in
`tools/govkit/upgrade_steps.py`, is a Python function in a kit this copy-installed checker cannot
import, and the route's awk already holds the folder test. A second probe for the lock rendezvous
ranked generic `write` and `check` names; no existing seam fits beyond the card-store fixture's own
lock cases. `gotchas.py --for-paths` over the three files found no record for either new class;
`unvalidated-arg-reaches-an-agent-shell-line` is the nearest, and the first new record names it.
Recall terms used: route R5 brief remedy refusal untracked git add containment folder check floor arm rebind.
