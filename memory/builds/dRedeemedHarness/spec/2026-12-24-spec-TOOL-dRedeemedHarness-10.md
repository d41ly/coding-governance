# TOOL-dRedeemedHarness-10 — a close reads its sibling kits from the tree its driver sits in, and the gates-green fixtures answer what it asks

**Status:** CLOSED · rev-3 · 2026-12-25 · node d · Tier-2 · base ecaffd7a · streams tooling · order 9 · ratified 2026-12-24 · advances TOOL-aLevelledCopy-21 TOOL-aBriskPreflight-17 TOOL-aPairedSlots-20 TOOL-aPrimedIndex-15

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-25-build-TOOL-dRedeemedHarness-1-agent-ledger.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-agent-ledger.md) | log | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-reuse-scout.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-reuse-scout.md) | research | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-runlog-b6580b5c.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-runlog-b6580b5c.md) | log | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-10-acceptance-ledger.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-10-acceptance-ledger.md) | journal | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-10-deviation-25.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-10-deviation-25.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-10-deviation-34.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-10-deviation-34.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-10-deviation-35.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-10-deviation-35.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-10-widen-7.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-10-widen-7.md) | widen | — |
| [2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md](../prompts/2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md) | research | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-11 |
| [2026-12-25-prompt-TOOL-dRedeemedHarness-10-1-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-dRedeemedHarness-10-1-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dRedeemedHarness-10-2-spec-writer.md](../prompts/2026-12-25-prompt-TOOL-dRedeemedHarness-10-2-spec-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dRedeemedHarness-10-fold.md](../prompts/2026-12-25-prompt-TOOL-dRedeemedHarness-10-fold.md) | research | — |
| [2026-12-25-prompt-TOOL-dRedeemedHarness-7-fold.md](../prompts/2026-12-25-prompt-TOOL-dRedeemedHarness-7-fold.md) | research | TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-11 |
| [2026-12-25-review-TOOL-dRedeemedHarness-1-diff-review-round1.md](../reviews/2026-12-25-review-TOOL-dRedeemedHarness-1-diff-review-round1.md) | diff-review | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-11 |

<!-- /gen:spec-records -->

## 1. Goal

`--close` runs five sibling-kit readers by a path relative to the working directory. When the driver sits
in another repository than the one it closes, as it does in the suite's fixtures, no reader starts:
`verdict.blocks` reads `every-red`, no red is routed and no ask is filed. This unit names each reader by
the driver's own tree, and mends the four places where a `gates-green` fixture no longer answers what the
close asks.

## 2. Scope (IN)

- **S1** — `tools/unattended/unattended.sh` derives `KIT_ROOT`, the root of the repository the driver
  sits in, once and directly under `KIT_DIR`. Five functions fall back to it when the path the resolver
  printed names no file here: `read_gate_blocks`, `run_verdict_route`, `write_flake_releases`,
  `write_held_asks` and `write_pin_ask`. Observed by AC1 and AC2.
- **S2** — The driver suite gains one helper, `write_generator_stub`, which writes a stand-in index
  generator that answers `--print-front-matter` with a roster family. The inherited-red fixture and
  `build_ln_inherited` call it, so the close finds a family to mint an ask in. Observed by AC3 and AC6.
- **S3** — The inherited-red fixture ignores `__pycache__/` through its own `info/exclude`, so a commit of
  the close's records moves no product state. Observed by AC4.
- **S4** — The four `--decide` arms whose variable ran into the next assignment gain the missing space,
  and the `scoped` arm answers both shas the hook prints. Observed by AC5.
- **S5** — The held-ask block sources the library and loads the slug grammar before it doubles
  `resolve_kit_dir`. Observed by AC7.
- **S6** — The comments in the inherited-red block that say its build names no roster family, or that no
  generator sits where the resolver looks, say what the fixture now holds. Observed by AC3.

## 3. Non-goals (OUT)

- No change to `resolve_kit_dir`, whose relative answer other callers print and join.
- The sites that already fall back, each by a `git rev-parse` of its own, are not rewritten onto
  `KIT_ROOT`.
- `print_drift_delta` and `read_spec_audit_switch` also run a sibling by its relative path. Neither
  belongs to `gates-green`. The drift reader would start on every fixture close and its answer is a
  report only.
- No change to what a red blocks, to the policy key or to the hook's `--decide` answer.
- The deviation filer's arms that `slice_fn` lifts, which stop on an unbound `ROOT`, and the second
  sourcing that meets the read-only `DRIVER_T0_US`. Both are `TOOL-dRedeemedHarness-7`'s, as is the
  one-line `--status` arm of shard 7.
- Shard 7's drift-delta arms stop at the slug grammar, which `TOOL-dRedeemedHarness-1` seeds. Its
  dispatch arms are `TOOL-dRedeemedHarness-9`'s, and shard 8's claim, lease and mail arms are
  `TOOL-dRedeemedHarness-8`'s.
- No kit version move, which the landing's mint makes.

### Edges

- **hands-off** external — the four asks close when driver shards 7 and 8 are green on the daily held job
  at the default branch's tip. That needs the other units' causes fixed too, and it comes after the
  landing.

## 4. Design

### Evidence

`tools/unattended/lib-unattended.sh#resolve_kit_dir` prints a path relative to the repository that holds
the kit. The driver changes directory to the repository it closes. The two are one repository in real use
and two in a fixture. Many readers of the driver allow for that and try the kit's own root when the
relative path names no file. The five of S1 do not.

A probe on 2026-12-24 built the suite's inherited-red fixture in scratch and closed it, with `R` reading
`own-mixed-contended`.

| Driver | What the close printed |
|---|---|
| as shipped | `verdict.blocks reads every-red: policy.py get verdict.blocks … exited 2`, `verdict_flow.py route exited 2, so the reds are not routed`, then the hold line |
| with S1 | `verdict.blocks reads own-mixed-contended: read by policy.py get`, `route  x leg  INHERITED · pass · ask`, `gates-green MET`, phase `LANDING` |

With S1 alone the close still filed no ask: `the build README names no roster family`. The other causes
were each probed the same way.

| Arms | Cause | With the fix |
|---|---|---|
| Every auto-filed ask of the inherited-red and `tLn` fixtures | `read_roster_family` asks the index generator since `TOOL-dTotalRecall-4`, and the fixture holds none; the `tLn` stubs ignored their arguments, so the family read ran the render | `ARCH-tRun-2` and `ARCH-tLn-2` are filed at the SEV owed, and the staged set names them |
| The lap-limit arms | the fixture's kit copies write `__pycache__/`; the arm commits it with the records, so the product state moves and the count restarts at 0 | `laps  4 of 3`, and no bar starts |
| AC1 to AC3 of `TOOL-aFrugalTurnstile-9` | `$ft9_b"STUB_PREPARED=0` is one word, so the answer names the bar `bash bin/bar.shSTUB_PREPARED=0` | the answers are honoured |
| The `scoped` arm among them | the driver wants `scoped <base> <full-base>` since `TOOL-aFrugalTurnstile-16`; the arm gives one sha | `GATE_FULL` reads unset at the bar |
| The held-suite ask | the arm's `resolve_kit_dir` double answers for one file alone, so `load_slug_class` fails inside it | the three rows print |

The bytecode row does not show on node d, whose agent shells set `PYTHONDONTWRITEBYTECODE`. The probe
unset it.

### S1 — the driver

```bash
KIT_ROOT=$KIT_DIR
while [ -n "$KIT_ROOT" ] && [ ! -e "$KIT_ROOT/.git" ]; do KIT_ROOT=${KIT_ROOT%/*}; done
```

This walk is the one several of the driver's functions already carry. It starts no process, so the
spawn-idiom count of the driver does not move. Each of the five functions gains one line after its
resolver call and before its first use, of this shape:

```bash
[ -f "$d/policy.py" ] || d=$KIT_ROOT/$d
```

The test on the left keeps real use as it is. It also keeps the arms whose double prints an absolute
directory. The branch above it, no kit at all, is unchanged and still announced.

### S2 — the stub generator

`write_generator_stub <repository root> <family> [python line]...` writes
`<root>/$MT_KIT_DIR/gen_build_index.py`. On `--print-front-matter` it prints `roster: <family>` and exits
0. On any other argument it runs the lines it was given, and exits 0 when there are none.

| Caller | Lines | Why |
|---|---|---|
| the inherited-red fixture's base commit | `sys.exit(1)` | its arms want the views named as not re-rendered |
| `build_ln_inherited` | none | the render changes no path |
| `build_ln_inherited fail` | write `memory/LIVE.md`, then exit 1 | today's `fail` body |
| `build_ln_inherited delete` | remove the fixture's tracked `OLD.md` view | today's `delete` body |

### S3 to S5

The inherited-red fixture appends `__pycache__/` to its `.git/info/exclude` when it is built, as
`tools/unattended/landing_run.py#build_landing_repo` does.

The `scoped` arm answers `scoped $ip_base $ip_base`, both shas being the fixture's `main`.

The held-ask block runs `. "$HERE/lib-unattended.sh"` and `load_slug_class` above its
`resolve_kit_dir` double. The next block already loads the grammar first, for the same reason.

### Inventory

- `KIT_ROOT`, a shell variable of the driver, which no naming cell grades.
- `write_generator_stub`, cell `sh.function`. `lexicon.py --suggest` answers `OK`.

### Files touched (estimate)

`tools/unattended/unattended.sh` · `tools/unattended/unattended.test.sh` · `memory/project/shell-role.txt` ·
`memory/builds/dRedeemedHarness/build/2026-12-25-build-TOOL-dRedeemedHarness-10-widen-7.md`

Each shell file is held at its recorded count of code lines, and S1 and S2 add to both. So the widen record
raises the driver's row from 13677 to 13681 and the suite's from 19282 to 19294 (PINNED 2026-12-25).

### Alternatives rejected

| Alternative | Why not |
|---|---|
| `resolve_kit_dir` prints an absolute path | its callers print the path in recipes and join it to a fixture's root |
| The real generator in the fixture | it wants a full memory tree, and exits 2 on the first absent registry |
| An owner id in the stub's attribution row, which also yields a family | the deviation filer reads the roster and never that row |

## 5. Production-readiness checklist

- security — `verdict.blocks` is still read at the advertised tip and still falls to `every-red` when the
  reader fails. The reader run is the driver's own sibling.
- perf / scale — a real close runs what it ran before. A fixture close now runs the readers it only failed
  to start, about 2 s more on node d (PINNED 2026-12-24), so shard 8's wall rises.
- error / empty / loading states — a kit that resolves nowhere is announced as before.
- observability — the policy line, the route lines and the ask lines print in fixtures as in real use.
- risks — an arm this unit unblocks can show a further cause; the daily run is what shows it.
- testing — the probes of §6 at the pass, and driver shards 7 and 8 on the daily held job.
- migration — N/A — no stored state changes.
- user docs — N/A — no verb, message or key changes, and no page under `help/` describes the path.

## 6. Acceptance criteria

Each probe builds its fixture from the suite's own setup lines, with the driver outside the fixture's
repository, and starts no suite.

- **AC1** — When a fixture whose `R` declares `own-mixed-contended` and whose stub bar reds one leg
  INHERITED runs `--close`, the output holds `verdict.blocks reads own-mixed-contended: read by policy.py get`,
  `route  x leg  INHERITED · pass · ask` and `gates-green MET`, and no `can't open file` line names
  `verdict_flow.py`, `verdict_backends.py` or `policy.py`.
  Red when: a fallback line is missing, where that reader exits 2.
- **AC2** — When `grep -cE '\|\| [dk]=\$KIT_ROOT/\$[dk]$'` reads `tools/unattended/unattended.sh`, it
  prints 5, one in each function S1 names.
  Red when: one of the five still runs its reader by the relative path alone.
  figure: PINNED by S1's list.
- **AC3** — When the AC1 fixture holds the stub of S2 and `ASKS_CMD` is blank, the close prints the three
  rows of `ARCH-tRun-2`. With the fixture's ask stub declared and the leg aged, it prints
  `filed ask ARCH-tRun-2` at BLOCKER and `the generated views were not re-rendered`.
  Red when: no generator answers, and the close prints `names no roster family`.
- **AC4** — When the lap arm's steps run under `env -u PYTHONDONTWRITEBYTECODE` over a fixture holding
  copies of the run-gates and policy kits, the close after the edited count prints `laps  4 of 3` and the
  stub bar writes no `barenv.txt`.
  Red when: `info/exclude` lacks the line, and the close prints `laps  0 of 3` and runs the bar.
- **AC5** — When an in-place fixture whose `R` declares `GATE_POST_MERGE=local` closes over a hook
  answering `scoped <main> <main>`, the stub bar's `barenv.txt` shows `GATE_FULL` unset; over
  `covered gate-bar-green@1234abcd` no bar runs. `grep -c '"STUB_PREPARED'` over the suite prints 0.
  Red when: the answer runs into the next word, or `scoped` carries one sha, and the bar runs in full.
- **AC6** — When `build_ln_inherited` is lifted with each of its three modes, the close files
  `ARCH-tLn-2`, the bar's `staged` file names the staged `BACKLOG.md`, and `--handoff tLn --code
  owner-landing` over the committed records prints `phase HELD`. The `fail` mode also names
  `memory/LIVE.md`, and `delete` names the removed `OLD.md` view with `-` for its blob.
  Red when: the stub runs its render body on the family read.
- **AC7** — When the held-ask block's setup is lifted and `write_held_asks` meets one red row, it prints
  the ask, the SEV and the KEEP row of `ARCH-tRun-7`.
  Red when: the grammar loads after the double, and the call prints `did not answer --print-slug-re`.

## 7. Gates

Driver shards 7 and 8 are owed their runs. They run on the daily held job, or at the close where the
owner's typed opt-in covers them. No pass runs them. The arms below are red at the base, so the base is
each one's failing case.

`driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `memory hygiene` · `recall floor` · `recall floor arms`

New arm: tools/unattended/unattended.test.sh · covers AC1 AC3 AC4 · the inherited-red block's arms as they stand, over the driver without the `KIT_ROOT` fallbacks · none
New arm: tools/unattended/unattended.test.sh · covers AC5 · the four `--decide` arms, whose answers name another bar at the base · none
New arm: tools/unattended/unattended.test.sh · covers AC6 AC7 · the `tLn` hand-off arms and the held-ask arm, over a fixture with no family or no grammar · none

## 8. Open questions

- **F1 — Is the reader that does not start the driver's defect or the fixture's?** (a) The driver falls
  back to its own tree in the five functions that lack it. (b) Each fixture carries copies of the policy
  and run-gates kits at the relative path. (a) finishes what the driver's other readers already do, and it
  holds for any caller whose working directory is another repository. (b) mends the arms alone, and the
  next reader added goes silent in the same way. RESOLVED (agent, 2026-12-24, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-25 · §4 Files touched (estimate) · folds
  `2026-12-25-build-TOOL-dRedeemedHarness-10-deviation-25`: the shell-role rows of the driver and of its suite
  are widened. No status, criterion label or criterion number moves.
- rev-3 · 2026-12-25 · §4 Evidence · §7 · folds `2026-12-25-build-TOOL-dRedeemedHarness-10-deviation-34`:
  the row on AC1 to AC3 of `TOOL-aFrugalTurnstile-9` now cites that id rather than claiming it. The leg line
  gains the two recall legs that the shell-role row of rev-2 trips. No status, criterion label or criterion
  number moves.

## 10. Reuse audit

Probe result: the seam is the fallback line the driver already carries beside its resolver calls, in
`tools/unattended/unattended.sh#check_gate_laps` for one, joined to the root walk of
`tools/unattended/unattended.sh#run_leg_records`. S1 gives the walk one home and adds the line where it was
missing. For S2 no existing seam fits: the held-ask block writes a stub generator of its own that answers
one build and renders nothing, and `build_ln_inherited` wrote two that answer no question. The one helper
replaces the two. `seed_fixture_kits`, which `TOOL-dRedeemedHarness-1` adds, leaves the generator out of
every fixture on purpose, so it does not serve here.

Recall terms used: resolve_kit_dir KIT_DIR verdict.blocks read_gate_blocks gates-green fixture roster
family generator pre-push decide held red laps
