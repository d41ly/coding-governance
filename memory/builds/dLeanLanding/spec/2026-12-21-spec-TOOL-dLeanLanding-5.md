# TOOL-dLeanLanding-5 — the closing review's five standing minors: two refusal branches armed, floors and budget rows raised to the arms, the one-pass arm, and spec 2's subjects line corrected

**Status:** CLOSED · rev-2 · 2026-12-21 · node d · Tier-2 · base 8350e9ec · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-21-build-TOOL-dLeanLanding-1-runlog-68acad84.md](../build/2026-12-21-build-TOOL-dLeanLanding-1-runlog-68acad84.md) | log | TOOL-dLeanLanding-1 TOOL-dLeanLanding-2 TOOL-dLeanLanding-3 TOOL-dLeanLanding-4 |
| [2026-12-21-build-TOOL-dLeanLanding-5-1-acceptance-ledger.md](../build/2026-12-21-build-TOOL-dLeanLanding-5-1-acceptance-ledger.md) | log | — |
| [2026-12-21-build-TOOL-dLeanLanding-5-deviation-10.md](../build/2026-12-21-build-TOOL-dLeanLanding-5-deviation-10.md) | deviation | — |
| [2026-12-21-build-TOOL-dLeanLanding-5-disposition-1.md](../build/2026-12-21-build-TOOL-dLeanLanding-5-disposition-1.md) | disposition | — |
| [2026-12-21-build-TOOL-dLeanLanding-5-red-fix-1.md](../build/2026-12-21-build-TOOL-dLeanLanding-5-red-fix-1.md) | red-fix | — |
| [2026-12-21-build-TOOL-dLeanLanding-5-widen-6.md](../build/2026-12-21-build-TOOL-dLeanLanding-5-widen-6.md) | widen | — |
| [2026-12-21-prompt-TOOL-dLeanLanding-5-1-prompt-writer.md](../prompts/2026-12-21-prompt-TOOL-dLeanLanding-5-1-prompt-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dLeanLanding-5-2-spec-writer.md](../prompts/2026-12-21-prompt-TOOL-dLeanLanding-5-2-spec-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dLeanLanding-5-brief.md](../prompts/2026-12-21-prompt-TOOL-dLeanLanding-5-brief.md) | research | — |
| [2026-12-21-prompt-TOOL-dLeanLanding-5-fold-spec-writer.md](../prompts/2026-12-21-prompt-TOOL-dLeanLanding-5-fold-spec-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dLeanLanding-5-fold.md](../prompts/2026-12-21-prompt-TOOL-dLeanLanding-5-fold.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

The closing diff review of dLeanLanding left five items standing at round 2: M1, M2, L1, L2 and L3 of
`memory/builds/dLeanLanding/reviews/2026-12-21-review-TOOL-dLeanLanding-1-diff-review-round1.md`.
Each is a check that cannot fail on the break it exists for, or one sentence that contradicts the
built code. This unit gives every refusal branch, floor, budget row and branch-naming S-line the
build added a check that fails when it breaks, corrects the sentence here, and files the bug class
round 1's finding 3 found. No line of the driver or the bar runner changes, because the review
judged their behaviour correct.

## 2. Scope (IN)

- **S1** — M1. The h9b arm's fake generator in `tools/unattended/unattended.test.sh` gains two
  `FAKE_LISTING` modes. `count` prints every listed row but the first, under an `examined` line that
  counts them all. `late` prints the whole listing, then exits 3. The arm's AC4 loop runs over
  `fail bad count late`, and each new mode also asserts its own failure reason.
  Observed by AC1 and AC2.
- **S2** — M2. Every assertion floor the build's arms outgrew is raised by the count those arms add,
  counted by reading, each raise under a RAISED comment naming this unit and the unit whose arms it
  counts. In `tools/unattended/unattended.test.sh`, the effective `FLOOR_ASSERTIONS` and
  `FLOOR_SHARD_8` rise by h9b's nineteen for TOOL-dLeanLanding-1, then by this unit's own ten. In
  `tools/run-gates/run-gates.test.sh`, `FLOOR_ASSERTIONS` rises by block 9e4's seven for
  TOOL-dLeanLanding-2. The floor fields that spec 1 and spec 2 declared as `none` are corrected in
  §4 of this spec. Observed by AC3 and AC4.
- **S3** — L1. In `tools/run-gates/selftest-budgets.txt`, the row of every suite the build's arms
  grew is re-priced by its RAISED form, a direct proxy of the added calls times 1.5. The four rows
  are `unattended driver selftest shard 8/8`, `run-gates canary`, `leg-factory selftest` and
  `routed-commits selftest`. Observed by AC5.
- **S4** — L2. One arm on the tLn fixture closes with `--override gates-green --reason r` while
  `demo-item` is unattested. It asserts that the early refusal line is absent and that one check-13
  line names `demo-item`. `seed_gates_run` takes an optional run-state file, so the arm seeds the
  tLn record, and its three callers keep the tRun record. Observed by AC6.
- **S5** — L3. This line corrects spec 2's S3, which said the subjects travel in a file. As built,
  `scan_leg_warnings` starts one Python process for all its distinct subjects, and the subjects
  travel on that process's stdin, one per line. One answer line per subject comes back in
  `$WORK/warn.units`. Spec 2 itself is CLOSED and is not edited. Observed by AC7.
- **S6** — The bug class `timestamp-units-mixed-in-one-comparison`, round 1's finding 3 and the
  left-shift of M3, is filed as one record under `memory/gotchas/`. It is claimed in the run-gates
  dossier, and the gotcha index and the codebase map are re-rendered. Observed by AC8.
- **S7** — No line of `tools/unattended/unattended.sh` or `tools/run-gates/run-gates.sh` changes.
  Every staged break below is made in the working tree and reverted before the commit.
  Observed by AC9.

## 3. Non-goals (OUT)

- No change to the shipped behaviour of the unattended driver or the bar runner (brief D2).
- No edit to specs 1 to 4, which are CLOSED (brief D3). The corrections M2 and L3 owe them live in
  S2, S5 and §4 here.
- No left-shift gate of the review is built. Each is its own mechanism and its own unit, and none is
  in the brief's items. They are listed here so the close can file or match them:
  - M1's extension of `harness arms (fail branches armed or pinned)` to a function's refusal table.
  - M2's diff of counted call sites against a floor's RAISED ledger. The backlog already holds this
    ask as TOOL-aMendedFleet-113, aimed at `tools/check-testsuite-counts.sh`.
  - L1's extension of `every held leg is budgeted, every budget row resolves` to a range that grows a
    suite and leaves its row unchanged.
  - L2's rule that an S-line naming a branch cites a criterion whose fixture enters that branch.
  - L3's fold-time check of each S-line against its design section and the built code.
- No floor is raised on a suite without one. `leg_factory.py --selftest` and
  `routed_commits.py --selftest` grew cases and declare no assertion floor: a grep of both files for
  `FLOOR` finds only prose about trailer floor keys.
- No further review round. This unit is the review's exit (brief non-goals).
- Nothing under `tools/roles/`, `tools/playbook/` or `tools/gate-lint/`, which dGradedGrowth holds.
- M3 and H1 are closed by unit 3's fix pass, commit `0d34180e6d`, and are out of this spec but for
  the bug class S6 files.

### Edges

none

## 4. Design

Every citation below was read at HEAD `bc671804`. The driver and the bar runner are blobs `9d466e07`
and `e5769c39`, the same blobs the review read. The driver suite is blob `cb32f9f2`. The run-gates
suite is blob `1d91126b`, after unit 3's fix pass.

### M1 — the listing's two unarmed refusal branches (S1)

`load_ask_listing` refuses in four places (`tools/unattended/unattended.sh#load_ask_listing`). An
empty stdout returns the stream verdict. A non-zero exit after a non-empty stdout returns
`the declared ask generator exited $rc after ${RB_TOOK}s`. A `BAD` line returns the projection
refusal. An `examined` line that is missing, doubled or wrong returns
`the listing's examined line does not count its $n row(s)`. The h9b arm's loop
(`tools/unattended/unattended.test.sh@cb32f9f2:17472`) runs `fail`, which reaches the first, and
`bad`, which reaches the third. Nothing reaches the second or the fourth.

The fake generator (`tools/unattended/unattended.test.sh@cb32f9f2:17408`) changes in two places, and
only when no `--ready` is passed, so `read_ask_back` reads every candidate back as today:

- `count`: inside the `END` loop, the first row that passes the filters is counted in `c` and not
  printed. The `examined` line still prints `c`, so it counts one row more than the listing holds.
  This is the review's `examined\t<c+1>` with the missing row made real. A truncated listing then
  reads as complete when the check is gone, so the staged break also files a duplicate ask.
- `late`: after the `awk` that prints the listing, the generator exits 3.

The loop becomes `for h9b_m in fail bad count late`. Its three assertions run for each mode, and a
`case` on the mode sets `h9b_why` for the two new modes only:

| Mode | `h9b_why`, read after `as before: ` on the failure line |
|---|---|
| `count` | `the listing's examined line does not count its` |
| `late` | `the declared ask generator exited 3 after` |

Where `h9b_why` is set, one more `hit` asserts the failure line with that reason. This ties each mode
to its own branch, so a fake that reached another branch would not pass for it. `h9b_why` joins the
arm's closing `unset` line. The loop then counts twelve assertions in place of six, so the arm adds
eight (DERIVED: two modes, three shared assertions and one reason `hit` each).

Why each staged break turns red, traced over the arm's rows `alpha,alpha two,beta,gamma,beta`. The
fixture lists ARCH-tOld-1, -3, -4 and -5, which are not CLOSED, and the fake prints them in that order
(`tools/unattended/unattended.test.sh@cb32f9f2:17386`):

- The examined-count block deleted, under `count`: the listing reads without ARCH-tOld-1, so `alpha`
  finds no listed ask and files a third tRun ask. The failure-line count reads 0, not 3, and the
  filed count reads 3, not 2.
- The `rc != 0` line deleted, under `late`: the full listing reads, so the failure-line count reads 0
  and its reason `hit` misses. The filings are today's.
- Under either break, `fail` and `bad` stay green, because neither reaches the deleted line.

### M2 — the floors the arms outgrew (S2)

The floors stand at `FLOOR_ASSERTIONS=4425` (`tools/unattended/unattended.test.sh@cb32f9f2:26268`),
`FLOOR_SHARD_8=1511` (`tools/unattended/unattended.test.sh@cb32f9f2:26590`) and `FLOOR_ASSERTIONS=619`
(`tools/run-gates/run-gates.test.sh@1d91126b:399`). Each count below was made by reading the blob:

| Arm | Where | Counted assertions | Credited to |
|---|---|---|---|
| h9b | region eight, inside `if in_shard 8` from line 15819 to 18155 of `cb32f9f2` | 19: AC1 three `hit` and two `same`, AC2 the same, AC3 two `hit` and one `same`, and the AC4 loop's two `same` and one `hit` run twice | TOOL-dLeanLanding-1 |
| h9b's two new modes (S1) | the same loop | 8 | TOOL-dLeanLanding-5 |
| the one-pass arm (S4) | region eight, inside `if in_shard 8` from line 24243 to 25605 of `cb32f9f2` | 2 | TOOL-dLeanLanding-5 |
| 9e4 | top level of the run-gates suite, `tools/run-gates/run-gates.test.sh@1d91126b:4128` to 4134 | 7 `check_hv_value` calls, each `n=$((n+1))` (`tools/run-gates/run-gates.test.sh#check_hv_value`) | TOOL-dLeanLanding-2 |

The h9b count agrees with the diff. `git diff -U0 5de5f342..bc671804` adds forty-six `hit`, `miss`
and `same` lines and one `n=$((n+1))` to the driver suite (DERIVED, by grep). One of the forty-six
replaces a removed `miss` that now passes `BAR_OVR`, so forty-six counted lines are new. Unit 4's
RAISED comment credits thirty of them, which leaves h9b's sixteen lines. Three of those sit in a loop
of two passes, so nineteen execute.

The raises, in the order the comments are written:

| Floor | Raise | Comment names |
|---|---|---|
| unattended `FLOOR_ASSERTIONS` | 4425 -> 4444 -> 4452 -> 4454 | this unit for TOOL-dLeanLanding-1's h9b; then this unit's S1 modes; then its S4 arm |
| unattended `FLOOR_SHARD_8` | 1511 -> 1530 -> 1538 -> 1540 | the same three, each "see FLOOR_ASSERTIONS" as the file's earlier shard lines read |
| run-gates `FLOOR_ASSERTIONS` | 619 -> 626 | this unit for TOOL-dLeanLanding-2's 9e4 |

Each comment says its count was made by reading and that no suite ran. The run-gates comment follows
that file's `<from> -> <to>, <unit>: <arm>'s <count>` form. The driver suite's comments follow its
`RAISED <from> -> <to> by <unit>: ...` form.

**Spec 1's and spec 2's floor fields, as built.** Spec 1's `New arm:` line for h9b ends `· none`, and
spec 2's line for 9e4 ends `· none`. Each arm added counted assertions to a floored suite, so each
field should read: `FLOOR_ASSERTIONS` and `FLOOR_SHARD_8` rise by nineteen for h9b, and the run-gates
`FLOOR_ASSERTIONS` rises by seven for 9e4. This spec carries that correction, and S2 makes the raises.

**What the raise does not check.** A floor is a minimum. Where a host executes more assertions than
the floor counts, deleting h9b or 9e4 can leave the count at or above the raised floor. The driver
suite's own comment says shard floors are minimums that arms added on top cannot red. Whether the
raised floor reds on each staged break is the close's measurement (AC3, AC4). A staged break that
stays green is a deviation the close records, not a pass.

### L1 — the budget rows the arms grew (S3)

The population is derived, not typed: `git diff --stat 5de5f342..bc671804 -- tools/` names the
build's product files. Four of them carry suite cases that the build grew:

| Suite file | What grew | Budget row |
|---|---|---|
| `tools/unattended/unattended.test.sh` | region eight only: unit 1's h9b with its fixture and fake generator, unit 4's seven `build_ll_fixture` builds and nine `--close` runs, and this unit's two modes and one-pass arm. The other hunks pass `BAR_OVR` to arms that already ran, and add no call. | `unattended driver selftest shard 8/8` |
| `tools/run-gates/run-gates.test.sh` | arm 1a's control pair, block 9e4's two warn scans, section 9x's bars | `run-gates canary` |
| `tools/run-gates/leg_factory.py` | three `exclusive` plants in `run_selftest` | `leg-factory selftest` |
| `tools/memory-tree/routed_commits.py` | two `--selftest` arms of the many-path form over the existing fixture | `routed-commits selftest` |

**The pick: the RAISED form, a direct proxy.** A measured reading of the shard or the canary runs a
slow suite, which needs the owner's typed `slow suites:` opt-in, so it is not this pass's. The proxy
can be taken in the pass by running the added calls alone by direct CLI. Each row's reading field
gains one entry, written in the row's own style, which:

- names TOOL-dLeanLanding-5 and the blocks it prices;
- states the proxy's reading with its node, base and date, PINNED;
- multiplies by 1.5, ceils the product, and adds it to the budget;
- ends with `re-price from the main loop's first reading of the leg alone`.

A block whose calls cannot be timed alone is priced as an ESTIMATE with its arithmetic, as the
shard-8 row's earlier entries are. The row stays four TAB-separated fields, with its argv field as it
was.

### L2 — the one-pass arm for a gates-green override (S4)

`verb_close` wraps the early pass in `if ! is_overridden gates-green`
(`tools/unattended/unattended.sh@9d466e07:15551`). A close that overrides `gates-green` reaches the
guard only when `check_inherited_override` admits the override. That needs a `gates-run` fact naming
a run record at HEAD that reads `tree_clean yes` and `tree_moved no`, and whose every attribution row
reads INHERITED (`tools/unattended/unattended.sh#check_inherited_override`). The tLn bar stub writes a
GREEN record with no attribution, so the arm seeds the record. `seed_gates_run`
(`tools/unattended/unattended.test.sh#seed_gates_run`) writes exactly such a record under
`git rev-parse --git-dir`, which is the directory `resolve_sidecar_dir` derives
(`tools/unattended/lib-unattended.sh#resolve_sidecar_dir`). It types the tRun record's path twice.

`seed_gates_run` takes an optional first argument, the run-state file, which defaults to
`memory/builds/tRun/RUN.md`. Its three callers pass nothing and read as today. This extends the seam
rather than writing a second seeding block.

The arm sits after unit 4's AC6 and before `rm -rf "$ln_root"`:

1. `build_ll_fixture -`, so demo-item is the one unmet item.
2. `cd "$ln_root/repo"`, then `seed_gates_run "$LN_R"`, then a `cd` back. Both happen in the suite's
   own shell, never in a subshell, so a failure in `add_facts` keeps its `st=1`. The fact is not
   committed, because a commit would move HEAD off the seeded head.
3. `out=$(run_ln "$LN_NB" --close tLn --override gates-green --reason r)`.
4. `miss "$out" "$LL_REFUSED"`.
5. `same "TOOL-dLeanLanding-5 L2 a gates-green override runs one pass, which names demo-item once"`
   over `grep -cF -- "$LL_DEMO"` of the output, expecting `1`.

With the guard removed, the early pass skips `gates-green` as overridden, finds demo-item unmet, and
prints the refusal line, so the `miss` reds. The `same` proves the close reached the judgement and
was not refused earlier at check 83. **What it does not check:** a close whose every item is met
judges each item twice without the guard, and prints nothing different, so that half of S4 of spec 4
stays unobserved.

### L3 — spec 2's S3, as built (S5)

Spec 2's S3 (`memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-2.md@915b5ee2:36`)
says the subjects "travel in a file, one per line". Its own section "How the subjects travel"
(`memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-2.md@915b5ee2:117`) and the
built code send them on stdin. The runner pipes `printf '%s\n' "${subjs[@]}"` into the one python
(`tools/run-gates/run-gates.sh@e5769c39:6124`), whose stdout goes to `$WORK/warn.units`
(`tools/run-gates/run-gates.sh@e5769c39:6181`). S5 above is the corrected line. The review record,
which spec 2's generated records region already lists, is where a reader of spec 2 meets L3.

### The bug class (S6)

The record is `memory/gotchas/timestamp-units-mixed-in-one-comparison.md`, a `kind: class`, with
front matter at column 0:

| Key | Value |
|---|---|
| `name` | `timestamp-units-mixed-in-one-comparison` |
| `description` | one predicate compares timestamps read in two units, nanosecond integers beside seconds, so one half of the comparison always holds and the check reduces to its other half |
| `kind` | `class` |
| `universal` | `false` |
| `cause` | `logic` |
| `language` | `any` |
| `platform` | `any` |
| `from` | `2026-12-21-review-TOOL-dLeanLanding-1-diff-review-round1#M3` |

The body has four sections. The symptom. Where it bit: section 9x's AC4 awk compared field 6 of a
`.leg` row, which runleg writes in nanoseconds, with `$EPOCHREALTIME` readings in seconds, naming
`tools/run-gates/run-gates.test.sh` and `tools/run-gates/run-gates.sh` in backticks so the record
derives its anchors. The fix: read every bound from one source in one unit, and assert a shared
magnitude before comparing, as unit 3's fix pass asserts nineteen-digit integers. The gating: no
machine gate, and the record is the checklist entry. No gate key is written, so the class reads
`ungated`.

The claim: `memory/map/features/run-gates.md`, whose globs hold `tools/run-gates/run-gates.sh`, gains
`timestamp-units-mixed-in-one-comparison.md` at the end of its `gotcha-classes` list. Then
`python tools/memory-tree/gotchas.py --write` renders `memory/gotchas/INDEX.md`, and
`python tools/codebase-map/gen_map.py --write` renders the map's generated files.

### Inventory

| Minted | Kind | Graded by |
|---|---|---|
| `count`, `late` | values of the suite's `FAKE_LISTING` | none declared |
| `h9b_why` | shell global of the suite, unset at the arm's end | none declared |
| `timestamp-units-mixed-in-one-comparison` | `record.gotcha` | `gotchas.py --check` |

No function is minted. `seed_gates_run` keeps its name and gains an optional argument:
`lexicon.py --suggest seed_gates_run --as sh.function` answered OK on 2026-12-21.

### Files touched (estimate)

- `tools/unattended/unattended.test.sh` — the h9b fake generator, its loop and `unset` line, and
  `run_h9b`'s `local` line, which gains `ROOT="$h9b_dir"` (§7); the one-pass arm; `seed_gates_run`'s optional argument; two floors and their RAISED comments.
- `tools/run-gates/run-gates.test.sh` — `FLOOR_ASSERTIONS` and its comment.
- `tools/run-gates/selftest-budgets.txt` — the four rows of §4's L1 table.
- `memory/gotchas/timestamp-units-mixed-in-one-comparison.md` — new.
- `memory/gotchas/INDEX.md` — its render.
- `memory/map/features/run-gates.md` — the claim.
- `memory/map/generated/CARDS.md`, `memory/map/generated/MAP.md` and
  `memory/map/generated/inventories.json` — their render.
- `memory/builds/dLeanLanding/build/2026-12-21-build-TOOL-dLeanLanding-5-1-acceptance-ledger.md` —
  the unit's acceptance ledger.
- The generated regions of the build README and of this spec, which the pre-commit hook renders.

No path the kickoff manifest's `watch:` line names is touched
(`memory/guides/SESSION-KICKOFF.md`), so its `last-audit` stamp does not move.

### Alternatives rejected

- (a) M1's `count` mode as the review's literal `examined\t<c+1>` over every row. Rejected: with the
  check deleted, the complete listing reads correctly and only the failure-line count reds. A missing
  row makes the staged break file the duplicate the review names as the consequence.
- (b) M1's two modes as an arm of their own. Rejected: the AC4 loop already holds the fixture, the
  rows and the three shared assertions, and the review's judged fix adds both modes to it.
- (c) L2 over the tRun fixture, where `seed_gates_run` already works. Rejected: that fixture leaves
  four items unmet, while tLn leaves demo-item alone. The skeptic's judged fix names tLn.
- (d) L2 with a second seeding block for tLn. Rejected by [reuse]: `seed_gates_run` gains one argument.
- (e) Amending spec 1's and spec 2's §7 floor fields and spec 2's S3 in place, as the review's fixes
  said. Rejected by brief D3: specs 1 to 4 stay CLOSED and unchanged.
- (f) Re-pricing shard 8 alone. Rejected: the skeptic judged that fix INSTANCE-ONLY.
- (g) Folding the class into `overlap-judged-from-the-invocation-interval`. Rejected: that class is a
  queue wait inside the timed window, while this one is two units in one predicate.

## 5. Production-readiness checklist

- security — N/A — test fixtures, comments, budget rows and records only; no write path or surface.
- perf / scale — shard 8 gains one fixture build, one `--close` run and two h9b passes. The other
  three suites do not change in this unit. Each grown row is re-priced (S3).
- error / empty / loading states — the two new modes exercise the listing's refusal states. An empty
  listing with `examined 0` stays a read with no rows, which unit 1's ledger observed.
- observability — each new mode's failure line names its reason. Each raise names its unit and count.
- risks — a floor is a minimum, so a raised floor may still not red a deleted block on a host that
  executes more (§4). The close measures it.
- testing — the two new arms of §7, each observed red on its staged break by a direct probe, then in
  the suite at the close on the owner's opt-in.
- migration — none: no record format, conf key or verb changes.
- user docs — none: no user-facing behaviour changes, so no page under `help/` moves.

## 6. Acceptance criteria

Each criterion is observed in the pass by a direct probe of the unit's own code, never by a suite. As
unit 1's and unit 4's ledgers did, the probe builds the arm's fixture at a short path under the temp
root, sources the driver whole as the suite does, and lays the arm's doubles over it. The suite arms
are owed their RED-then-GREEN run at the close, on the owner's typed `slow suites:` opt-in.

- **AC1** — When the h9b rows `alpha,alpha two,beta,gamma,beta` are filed under `FAKE_LISTING=count`,
  `load_ask_listing` returns 1 with `AL_STATE` failed. The output holds three failure lines, each
  opening `the declared ask generator's listing did not read` and giving the reason
  `the listing's examined line does not count its`. The tRun backlog holds two SEV rows, beta and
  gamma, and the second beta reuses ARCH-tRun-1.
  Red when: the `if [ "$exn" != 1 ] || [ "$exv" != "$n" ]` block is deleted. The listing then reads
  without ARCH-tOld-1, no failure line prints, and `alpha` files a third tRun ask.
- **AC2** — When the same rows are filed under `FAKE_LISTING=late`, the output holds three failure
  lines whose reason opens `the declared ask generator exited 3 after`. The tRun backlog holds the
  same two SEV rows, and the second beta reuses ARCH-tRun-1.
  Red when: the `if [ "$rc" != 0 ]` line is deleted. The listing then reads and no failure line prints,
  while `fail` and `bad` stay green.
- **AC3** — When `grep -n -e FLOOR_ASSERTIONS= -e FLOOR_SHARD_8= tools/unattended/unattended.test.sh`
  runs, the effective `FLOOR_ASSERTIONS` line reads 4454 and `FLOOR_SHARD_8` reads 1540. Above each
  are three RAISED comments naming TOOL-dLeanLanding-5, one per count of §4's M2 table.
  Red when: a raise is left out or counted short, so a floor stays below the arms in region eight.
  figure: PINNED, counted by reading at blob `cb32f9f2` plus this unit's ten.
  permission: whether each raised floor reds with h9b deleted needs a run of shard 8. That run is a
  slow suite, so it is owed at the close on the owner's opt-in, and §4 says what it does not check.
- **AC4** — When `grep -n '^FLOOR_ASSERTIONS=' tools/run-gates/run-gates.test.sh` runs, it reads 626,
  under a comment `619 -> 626, TOOL-dLeanLanding-5` crediting TOOL-dLeanLanding-2's block 9e4 with its
  seven `check_hv_value` assertions.
  Red when: 9e4's seven stay uncounted, so deleting the block leaves the canary above its floor.
  figure: PINNED, counted at blob `1d91126b`, lines 4128 to 4134.
  permission: the canary's staged-break run with 9e4 deleted is owed at the close on the opt-in.
- **AC5** — When `grep -n 'TOOL-dLeanLanding-5' tools/run-gates/selftest-budgets.txt` runs, it names
  four rows: `unattended driver selftest shard 8/8`, `run-gates canary`, `leg-factory selftest` and
  `routed-commits selftest`. Each row's budget is its budget at `bc671804` plus its new entry's proxy
  times 1.5, ceiled. Each row still splits into four TAB-separated fields under `awk -F'\t'`.
  Red when: a suite the build grew keeps its row's pre-build budget, or a row loses a field.
  figure: the four rows DERIVED from `git diff --stat 5de5f342..bc671804 -- tools/` and a read of each
  changed file for added cases.
- **AC6** — When `--close tLn --override gates-green --reason r` runs over `build_ll_fixture -` with
  `seed_gates_run "$LN_R"` and demo-item unattested, the output holds no
  `unattended: --close refused before the merge bar` line, and `grep -cF` of the demo-item text
  prints `1`. Then `grep -n 'seed_gates_run' tools/unattended/unattended.test.sh` names the three bare
  calls and the one that passes `$LN_R`.
  Red when: the `if ! is_overridden gates-green` guard is removed with its body kept, so the early
  pass runs and prints the refusal line.
- **AC7** — When `grep -n 'warn.units' tools/run-gates/run-gates.sh` runs, it names the redirect of
  the one python's stdout, whose stdin is the `printf '%s\n' "${subjs[@]}"` pipe. S5 of this spec
  states that order. `git diff --exit-code bc671804 -- memory/builds/dLeanLanding/spec/2026-12-20-spec-TOOL-dLeanLanding-2.md`
  exits 0.
  Red when: the corrected line names a subjects file, or a line of spec 2 changes.
- **AC8** — When `python tools/memory-tree/gotchas.py --for-paths tools/run-gates/run-gates.test.sh`
  runs, its checklist names `timestamp-units-mixed-in-one-comparison`. Then
  `grep -c 'timestamp-units-mixed-in-one-comparison.md' memory/map/features/run-gates.md memory/map/generated/inventories.json`
  prints a count of at least 1 for each file.
  Red when: the record derives no anchor on the suite, a front-matter value is refused, or no dossier
  claims the class.
- **AC9** — When `git diff --exit-code bc671804 -- tools/unattended/unattended.sh tools/run-gates/run-gates.sh`
  runs after the pass, it exits 0.
  Red when: a staged break, or any edit, is committed to either file.

## 7. Gates

`driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `adopt program selftest` · `adopt instructions selftest` · `govkit selftest` · `recall floor` · `recall floor arms` · `run-gates turnstile` · `run-gates adopter e2e` · `run-gates run-log line` · `harness arms (fail branches armed or pinned)` · `every held leg is budgeted, every budget row resolves` · `codebase-map coverage + freshness` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)`

The legs before `harness arms` are owed because their guards name a file this unit edits. The
driver suite is not a bar leg: the kit's self-tests left the bar by the owner's ruling of
2026-08-23 (`tools/unattended/README.md`). At the base, AC1 and AC2 are green over the shipped driver
and red only on their staged breaks, and the same holds for AC6. Beside the two `FAKE_LISTING` modes,
the loop, its `case` and the `unset` line, the S1 change to h9b declares `ROOT="$h9b_dir"` local in
`run_h9b` (`tools/unattended/unattended.test.sh#run_h9b`). `init_bounded` passes `"$ROOT"` to every
bounded start (`tools/unattended/unattended.sh@9d466e07:331`), and under `--shard 8/8` alone no line
before h9b sets it. Without the local, every generator start fails as a DEAD PROBE and no mode reaches
its branch. With it, the four modes read as §4 states. The local follows the ac15 arm, which holds
`ROOT` the same way, and adds no assertion. Each break is staged in the working
tree, observed by the pass's direct probe, and reverted before the commit (S7). The floors of AC3 and
AC4 are observed red on their staged breaks only by the suites, at the close.

New arm: tools/unattended/unattended.test.sh · covers AC1 AC2 · h9b's AC4 loop over `count` and `late`; its failing cases are the examined-count block deleted, which reds `count`'s line and filing counts, and the `rc != 0` line deleted, which reds `late`'s line count, `fail` and `bad` green under both · `FLOOR_ASSERTIONS` 4444 -> 4452 and `FLOOR_SHARD_8` 1530 -> 1538
New arm: tools/unattended/unattended.test.sh · covers AC6 · the gates-green one-pass arm after unit 4's AC6, over `build_ll_fixture` and `seed_gates_run "$LN_R"`; its failing case is the `if ! is_overridden gates-green` guard removed with its body kept, which prints the refusal line · `FLOOR_ASSERTIONS` 4452 -> 4454 and `FLOOR_SHARD_8` 1538 -> 1540

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-21 · initial draft from the brief `2026-12-21-prompt-TOOL-dLeanLanding-5-brief` and
  the round-1 review record `2026-12-21-review-TOOL-dLeanLanding-1-diff-review-round1`, grounded at
  `bc671804`.
- rev-2 · 2026-12-21 · §7 · §4 Files touched · folds `2026-12-21-build-TOOL-dLeanLanding-5-deviation-10`:
  `run_h9b` declares `ROOT="$h9b_dir"` local beside the two new modes.

## 10. Reuse audit

No reuse scout record of dLeanLanding names this unit, so the `reuse-first` probe is this
writer's own. The seams this unit extends, each by path: the h9b fake generator and its AC4 loop in
`tools/unattended/unattended.test.sh`, which gain two modes; `seed_gates_run` in the same file, which
gains one argument rather than a second seeding block; unit 4's `build_ll_fixture`, reused as built;
the floor ledgers' RAISED comment forms and the budget rows' RAISED entry form, each followed as the
file writes it. The recall query returned `budget-row-not-remeasured-after-added-arms`, which is L1's
class and is followed here, and TOOL-aMendedFleet-113, which is M2's left-shift and stays its own ask.
The gotcha `overlap-judged-from-the-invocation-interval` is the nearest class, and §4 says why the new
one is separate.

Recall terms used, through `python tools/memory-recall/query.py "a suite arm for an unarmed refusal branch, an assertion floor raised for arms another unit added, a budget row re-priced, timestamps in mixed units" --terms "refusal branch fake generator FAKE_LISTING examined count assertion floor RAISED FLOOR_SHARD budget row re-priced nanoseconds EPOCHREALTIME seed_gates_run gates-green override"`:
refusal branch fake generator FAKE_LISTING examined count assertion floor RAISED FLOOR_SHARD budget row re-priced nanoseconds EPOCHREALTIME seed_gates_run gates-green override
