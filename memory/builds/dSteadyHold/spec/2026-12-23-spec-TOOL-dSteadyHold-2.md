# TOOL-dSteadyHold-2 — the build-index selftest green: its arms match the renders gen_build_index.py now writes

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · closes TOOL-dTrueNorth-100

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md) | log | TOOL-dSteadyHold-1 TOOL-dSteadyHold-3 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-7 TOOL-dSteadyHold-8 TOOL-dSteadyHold-9 TOOL-dSteadyHold-10 TOOL-dSteadyHold-11 |
| [2026-12-23-build-TOOL-dSteadyHold-2-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-2-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyHold-2-deviation-5.md](../build/2026-12-23-build-TOOL-dSteadyHold-2-deviation-5.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-2-deviation-6.md](../build/2026-12-23-build-TOOL-dSteadyHold-2-deviation-6.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-2-deviation-7.md](../build/2026-12-23-build-TOOL-dSteadyHold-2-deviation-7.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-2-deviation-8.md](../build/2026-12-23-build-TOOL-dSteadyHold-2-deviation-8.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-2-deviation-9.md](../build/2026-12-23-build-TOOL-dSteadyHold-2-deviation-9.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-2-red-fix-2.md](../build/2026-12-23-build-TOOL-dSteadyHold-2-red-fix-2.md) | red-fix | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-2-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-2-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-2-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-2-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-2-fold.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-2-fold.md) | research | — |
| [2026-12-23-review-TOOL-dSteadyHold-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dSteadyHold-1-diff-review-round1.md) | diff-review | TOOL-dSteadyHold-1 TOOL-dSteadyHold-3 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-7 TOOL-dSteadyHold-8 TOOL-dSteadyHold-9 TOOL-dSteadyHold-10 |

<!-- /gen:spec-records -->

## 1. Goal

The daily held job's run 51049694464 reds the build-index selftest at dcfa9270 on 41 arms and then a
traceback. One kit defect causes 34 arms and the traceback: a library-views read that refuses every tree
whose HEAD names no commit. The other seven arms expect renders the generator no longer writes. This unit
fixes the defect and moves the seven arms to the current renders. The five readers S5 adds move an eighth
arm: the `AC1 AC2 AC4` pathspec-mode arm counts every non-exempt `probes23` row, so its wanted literal
reads `probed=9 empty=[] moved=[]` in place of `probed=4`.

## 2. Scope (IN)

The held-step log is `held_build-index_selftest.txt` under the build's scratch `jobs/` folder, read at
writing time. Its counts are PINNED to that log.

- **S1** — `library_views.read_armed_views` answers an unborn HEAD as no view armed, and says so on its
  off line. Today it hands `rev="HEAD"` to the policy reader, which refuses with `HEAD names no
  commit in this repository`, and `gen_build_index.py` raises `library views refused` before it renders
  anything. Observed by AC1.
- **S2** — The 32 V-code arms, `--check reports V<n>` and `--write renders every artifact over a V<n>
  tree` for V1 to V16, the two `V15` and `V16` conf-key arms, and the `FileNotFoundError` on
  `backlogview/memory/backlog/EXMP.md` go green with S1 and no arm edit. Each fixture tree is
  uncommitted, so each met S1's refusal. Observed by AC2.
- **S3** — The month-shard arm `terminal build still appears in its month shard` wants node `a`, the
  fixture's typed `node:`. The shard renders the derived node `t`, the slug's first letter
  (`gen_build_index.py#derive_front_matter`). The arm wants the derived node. Observed by AC3.
- **S4** — The four relation arms read the render `--write` makes: `an edge to a build found nowhere
  renders as not in this tree`, the `AC3` `a pending target renders and never names its ref`, and both
  `AC7` arms. Each calls `plan(t, conf)`, which leaves `create_missing` false, so a README lacking the
  edges pair gains none and the edge text never renders. Each arm calls `plan` with `create_missing`
  true, as `--write` does. The pending-target arm refuses `refs/gov/leases/` in the render, not every
  `refs/gov` ref: the build-routes region now names the build's own card ref,
  `refs/gov/builds/xAlpha/card` (`gen_build_index.py#BUILD_REF_FORMS`), and the arm's claim is that the
  pending target's lease ref is never named. The needle is narrower, so the arm asserts less than it did:
  a render naming a `refs/gov` ref outside the lease prefix no longer reds it. Observed by AC4.
- **S5** — The two `TOOL-dTrueNorth-23 AC5` table arms go green. `scan_glob_readers` finds five readers
  the arm's `probes23` table lacks: `ratchet.read_root_confs`, `record_kinds.check_home`,
  `record_kinds.read_tracked`, `record_origin.check_origin` and `retrofit_progress.derive_progress`.
  Each gains a `probes23` row whose probe calls it over a fixture and answers non-empty, so the
  `AC1 AC2 AC4` arm grades it under the four pathspec modes. A reader the walk names falsely is a
  defect in `scan_glob_readers`, fixed there. Observed by AC5.

## 3. Non-goals (OUT)

- The placed-build scaffold's `status:` key, which is `TOOL-dSteadyHold-3`'s.
- The `front-matter: legacy population unarmed` lines the log repeats; they are not reds.
- Moving `memory.library-views` off the policy reader, or reading it off the working tree.

### Edges

- **hands-off** `TOOL-dSteadyHold-1` — the scaffold arms of the memory-hygiene self-test, which turn
  green on S1 and are that unit's to re-observe.

## 4. Design

S1 is the kit defect. Commit `ad51a0eab7` moved `read_armed_views` in
`tools/memory-tree/library_views.py@f90d39e6ba57` to `tree_lib.read_policy_value(..., rev="HEAD")`, so a
fixture's committed policy file answers. A tree whose HEAD names no commit holds no committed policy
file, so no view can be armed there, and the read is refused rather than answered. The fix asks git
first whether `HEAD` names a commit. Where it names none, the function returns `[]` and the generator
prints its off line with that reason. Every other refusal stays a refusal. The runbook scaffolds
before the first commit, so an adopter's first `--write` meets the same refusal today.

S2 needs no edit. Each V-code fixture is built by `_build_backlog_fixture` and never committed, and the
traceback is the guard arm reading a view file whose `--write` refused.

S3 to S5 are arms whose expectation predates the generator's current output. Each moves to what the
generator now writes, and the output is the generator's intended behaviour by the unit that changed it.
For S3 that unit is `TOOL-dTotalRecall-4` S3, the derived `node`. S4's arms read `plan`, whose
`create_missing` flag is the one asymmetry between `--check` and `--write`. S5's five readers landed
after the table, and the table is asserted both ways on purpose.

The five rows hold under every pathspec mode only once two readers stop inheriting the caller's modes.
Under `GIT_LITERAL_PATHSPECS`, `ratchet.read_root_confs`, `record_kinds.read_tracked` and
`record_kinds.check_home` read empty, because their git calls pass a `:(glob)` pathspec through the
caller's environment. `ratchet.read_root_confs` therefore reads through `tree_lib.read_git_output`, and
`record_kinds.run_git` drops the four `GIT_*_PATHSPECS` variables of `tree_lib.GIT_ENV_LEAKS`
(`tools/memory-tree/record_kinds.py#run_git`). Both readers become stricter: an ambient mode no longer
changes what they read.

### Files touched (estimate)

- `tools/memory-tree/library_views.py`
- `tools/memory-tree/gen_build_index.py`
- `tools/memory-tree/ratchet.py`
- `tools/memory-tree/record_kinds.py`
- `memory/map/generated/symbols.json`, regenerated by the codebase map's write verb for the new
  check_head_born, which the codebase-map freshness gate requires
- `memory/builds/dSteadyHold/build/2026-12-23-build-TOOL-dSteadyHold-2-1-acceptance-ledger.md`, the
  acceptance-ledger log record memory-hygiene check 23 requires of a CLOSED unit

### Alternatives rejected

- Committing each V-code fixture. It hides a refusal an adopter's first scaffold meets, and the
  fixtures would pass over a state the runbook does not reach.
- Listing the five readers as exempt. The table's contract is that every reader is probed, and an
  exemption is the narrowing it refuses.

## 5. Production-readiness checklist

- security — N/A: no write path or surface; S1 narrows a refusal to the one state with nothing to read.
- perf / scale — S1's `check_head_born` runs one `git rev-parse` in each `read_armed_views` call, before
  the policy read. Each verb makes two such calls, one through `read_library_switch` and one through
  `render_library_views`, and an off view runs it once more to choose the off line's reason: up to three
  per verb. Each costs milliseconds, and threading a flag through both callers would add a parameter
  nothing else reads.
- error / empty / loading states — S1 is the empty state: an unborn HEAD answers an empty list, named.
- observability — the off line names an unborn HEAD as its reason.
- risks — a refusal masked as off; S1 tests for no commit before the read and passes every other one.
- testing — AC1 to AC5 are direct probes; the selftest is a held suite, run on the owner's opt-in.
- migration — N/A: no stored shape changes.
- user docs — N/A: the library-views behaviour an adopter reads is unchanged past the first commit.

## 6. Acceptance criteria

- **AC1** — When `gen_build_index.py --write` runs in a fresh repository with no commit, a conf and
  one build README, it exits 0, writes `memory/LIVE.md` and prints the library-views off line.
  Red when: `read_armed_views` reads at `HEAD` as `ad51a0eab7` left it.
- **AC2** — When `gen_build_index.py --check` runs over a V7 tree built by `_build_code_tree(7)` and
  left uncommitted, its output holds `    V7 ` and it exits 1.
  Red when: S1 is reverted.
- **AC3** — When `plan` renders the `closed` fixture, the month shard `2026-08.md` holds the tOne row
  with `t` in its Node cell.
  Red when: the month shard renders the typed `node:` again.
- **AC4** — When `plan(t15, conf15, create_missing=True)` renders the `badedge` fixture, the tOne README
  holds `tGhost (not in this tree)`.
  Red when: the arm calls `plan` with `create_missing` false.
- **AC5** — When `scan_glob_readers` runs over this kit, every name it returns is a key of `probes23`.
  Red when: one of the five readers loses its row.

## 7. Gates

`build-index selftest` · `memory hygiene` · `lexicon naming predicates` · `memory-hygiene self-test` · `policy fixtures` · `govkit selftest` · `tier2-review self-test` · `drift-audit selftest` · `recall floor` · `recall floor arms`

The close runs the bar once. The last three legs are owed by §4's files touched: `ratchet.py` trips the
drift-audit selftest's guard, and the regenerated `symbols.json` trips both recall-floor guards. The
build-index selftest is a held suite: it runs only on the owner's typed
`slow suites:`, and until then it is named owed. No arm is new, so no `New arm:` line is owed.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from the held-step log of run 51049694464 and the code at e0f261ed.
- rev-2 · 2026-12-23 · §1 · §2 S4 · §4 · §5 · §7 · the fold of `2026-12-23-prompt-TOOL-dSteadyHold-2-fold`,
  folding `2026-12-23-build-TOOL-dSteadyHold-2-deviation-5` (§4: `ratchet.read_root_confs` and
  `record_kinds.run_git` drop the pathspec modes), `2026-12-23-build-TOOL-dSteadyHold-2-deviation-6`
  (S4: the pending-target arm refuses the lease prefix), `2026-12-23-build-TOOL-dSteadyHold-2-deviation-7`
  (§1: the eighth arm's `probed=9` literal), `2026-12-23-build-TOOL-dSteadyHold-2-deviation-8` (§5: up to
  three `git rev-parse` calls per verb) and `2026-12-23-build-TOOL-dSteadyHold-2-deviation-9` (§4: the
  symbol map and the acceptance ledger in Files touched). §7 names the three legs the two new
  files-touched paths trip.

## 10. Reuse audit

The seams are `library_views.read_armed_views`, extended in place, `plan`'s `create_missing` flag, the
`probes23` table and the derived-node rule of `derive_front_matter`. Beyond them, no existing seam fits: no
helper in this kit answers whether `HEAD` names a commit for a policy read.

Recall terms used: "why do the records kits' held self-test suites red on the daily held job runner"
--terms "held self-test red daily job runner environment 8.3 TEMP MSYS TMPDIR fixture stale arm"
