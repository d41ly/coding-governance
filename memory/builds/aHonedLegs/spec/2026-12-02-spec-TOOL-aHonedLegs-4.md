# TOOL-aHonedLegs-4 — the render self-test starts its fixture children concurrently and reads each result in today's order

**Status:** CLOSED · rev-1 · 2026-12-02 · node a · Tier-1 · base d2b98b96 · streams tooling · order 2 · closes TOOL-aHonedLegs-1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-build-TOOL-aHonedLegs-3-2-two-leg-design.md](../build/2026-12-02-build-TOOL-aHonedLegs-3-2-two-leg-design.md) | research | TOOL-aHonedLegs-3 TOOL-aHonedLegs-5 |
| [2026-12-02-build-TOOL-aHonedLegs-4-1-acceptance-ledger.md](../build/2026-12-02-build-TOOL-aHonedLegs-4-1-acceptance-ledger.md) | log | — |
| [2026-12-03-build-TOOL-aHonedLegs-3-agent-ledger.md](../build/2026-12-03-build-TOOL-aHonedLegs-3-agent-ledger.md) | log | TOOL-aHonedLegs-3 TOOL-aHonedLegs-5 |
| [2026-12-02-prompt-TOOL-aHonedLegs-4-brief.md](../prompts/2026-12-02-prompt-TOOL-aHonedLegs-4-brief.md) | research | — |
| [2026-12-03-review-TOOL-aHonedLegs-3-closing-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aHonedLegs-3-closing-diff-review-round1.md) | diff-review | TOOL-aHonedLegs-3 TOOL-aHonedLegs-5 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `govkit acceptance matrix` spends nearly all of its wall inside the installed
`render_playbook.py --selftest`, which starts 66 fixture children one after another: 1999.8 s of
child time in 2125 s elapsed (PINNED, measured 2026-12-02 from 11:26Z in a copy of the scratch
install, contended, quoted in the unit's brief). This unit starts the same children under a bounded
worker count and reads each result at the arm that reads it today, so every line the self-test
prints, their order and its exit stay byte-identical.

## 2. Scope (IN)

- **S1** — A module-level `run_fixture_children(commands)` in `tools/playbook/render_playbook.py`
  starts one child per command under a bounded worker count and returns one future per command,
  keyed by the command's own argv. Observed by AC1 and AC2.
- **S2** — `run_selftest` builds the commands of its four child groups ahead of the overlay arm,
  calls `run_fixture_children` once, and each of the four arms reads its own child's result in
  place of its `subprocess.run` call. The arms, their order, their expressions and the `not run`
  line stay where they are. Observed by AC3, AC4 and AC5.

## 3. Non-goals (OUT)

- No change to any plant row, expected exit or needle, to `tools/playbook/fixtures/row_kind.py`,
  `tools/playbook/fixtures/composition.py`, `tools/playbook/overlay.py` or `tools/playbook/pins.py`.
- No change to a child's argv, encoding, stdin or its 600 s timeout. (PINNED, `timeout=600` in the self-test)
- No cache, hold, guard, waiver, exemption, skipped plant, narrowed population or moved ceiling.
- No edit of `tools/govkit/matrix.py` or `tools/gate-legs.json`.
- No in-process call in place of a child process.
- No new arm inside the self-test. Its closing line prints the arm count, read at
  `tools/playbook/render_playbook.py@83c6f13257f27fa659e94b2cad16234dc1c3d11d:3577`, so a new arm
  would change the bytes this unit holds fixed.
- No concurrency for the self-test's in-process arms, and no child started before the place the
  overlay child starts today.
- No shared pool primitive under `tools/lib/`. The file ships to adopters and imports the standard
  library only.
- No bump of `KIT_PLAYBOOK_RENDER_VERSION`: the lander mints a kit version, as
  `tools/memory-tree/check-verdict-epoch.sh@f12c180078fe53a11f80b19efad35cb6bc28c860:515` prints,
  and this build lands nothing.

## 4. Design

### What is there today

`tools/playbook/render_playbook.py#run_selftest` starts its fixture children at four sites, each a
`subprocess.run` with the same keywords: `capture_output=True, text=True, encoding='utf-8',
errors='replace', stdin=subprocess.DEVNULL, timeout=600`. No site passes `cwd` or `env`. The
line numbers below are at blob `83c6f13257f27fa659e94b2cad16234dc1c3d11d` of that file.

| Site | Line | Command | Children |
|---|---|---|---|
| overlay | 3218 | `[sys.executable, <kit>/overlay.py, '--fixture']` | 1 |
| pins | 3226 | `[sys.executable, <kit>/pins.py, '--fixture']` | 1 |
| row kind | 3330 | `[sys.executable, <kit>/fixtures/row_kind.py, '--plant', *argv]` | one per row |
| composition | 3377 | `[sys.executable, <kit>/fixtures/composition.py, '--plant', *argv]` | one per row |

The row-kind table holds 55 rows and the composition table 11 (DERIVED: count the tuples of the two
`for` tables at lines 3242 and 3365). Two row-kind rows, `front-matter-rows` and
`front-matter-refused`, print a `not run` line and start no child where no roles kit resolves, at
line 3327. That is the scratch install's case, and it is why the brief's profile counts 53.

Each arm reads its result through `check_arm`, which prints only on a failure, at line 2885.
Between line 3216 and line 3382 the function runs no in-process arm and changes no environment
variable or working directory: it holds the four sites, one `resolve_kit_dir` read and the two
tables.

A child that times out, or cannot start, raises out of `subprocess.run`. No site catches it, so
today it leaves `run_selftest` as a traceback at its own arm, after the lines of every earlier arm.

### The helper

```python
FIXTURE_JOBS_MAX = 8

def run_fixture_children(commands):
    """One child per command, started in list order under a bounded worker count. Returns
    {tuple(command): future}, in list order; each future holds its own child's result."""
```

1. It refuses a list holding one command twice with `ValueError`, naming the command. Two equal
   keys would start one child for two arms, and the child count would fall silently.
2. It opens `concurrent.futures.ThreadPoolExecutor(max_workers=min(FIXTURE_JOBS_MAX, os.cpu_count() or 1))`.
3. It submits `subprocess.run` for each command, in list order, with the six keywords above.
4. It calls `pool.shutdown(wait=False)` and returns the dict.

The timeout clock of a child starts when its worker starts it, as `subprocess.run` runs inside the
worker. On a one-processor host the pool has one worker and the children run in today's order.

`concurrent.futures` joins the file's module-level imports. The helper touches no shared state:
each child already works in its own throwaway repository.

### The call in the self-test

At the place the overlay child starts today, `run_selftest` does three things in this order.

1. It resolves `roles_kit` and `no_roles`, the read that sits at line 3238 today.
2. It binds the two tables to names and builds one command list: overlay, pins, each row-kind row
   in table order, each composition row in table order. A row-kind row that prints `not run`
   contributes no command.
3. It calls `run_fixture_children` once and keeps the dict.

Each arm then replaces its `subprocess.run(...)` expression with
`children[(<its own command>)].result()`. Nothing else in an arm moves. The row loop keeps its
`not run` print and its `continue` ahead of the lookup, so the line prints at its place and the
skipped row looks up nothing. The last composition arm has read every future before the
`--answers` arm that follows it begins, so no child runs beside an in-process arm.

A future's `.result()` raises what its child's `subprocess.run` raised. A timeout or a failed start
therefore surfaces at the arm of its own child, after the lines of every earlier arm, with the
same exception type and message as today. The traceback's frames differ, since they pass through
`concurrent.futures`. Children already queued when a traceback leaves the function run to their
ends before the process exits; stdout and the exit code are as today.

### Inventory

| Name | Kind | Where |
|---|---|---|
| `run_fixture_children` | function | `tools/playbook/render_playbook.py` |
| `FIXTURE_JOBS_MAX` | constant | `tools/playbook/render_playbook.py` |

### Files touched (estimate)

- `tools/playbook/render_playbook.py`

### Alternatives rejected

- A list of results zipped against the rows. The skipped rows make the zip the place a result
  slides to the next arm; a lookup by the arm's own argv cannot slide.
- A pool opened at the top of `run_selftest`. In-process arms redirect stdout and build targets
  while children would be starting, and the children are where the seconds are.
- A new arm in the self-test that checks the pairing. It moves the closing line's count and adds
  child processes, both of which this unit holds fixed; AC1 probes the helper directly instead.
- An arm that catches a timeout and prints `arm FAIL`. It changes today's bytes for that case.

## 5. Acceptance criteria

- **AC1** — When `python -c "import sys; sys.path.insert(0, 'tools/playbook'); import render_playbook as r; c = [[sys.executable, '-c', 'import sys, time; time.sleep(int(sys.argv[1]) / 4); print(sys.argv[2])', str(3 - i), str(i)] for i in range(4)]; d = r.run_fixture_children(c); print([d[tuple(k)].result().stdout.strip() for k in c] == list('0123'), list(d) == [tuple(k) for k in c])"`
  runs at the repository root, it prints `True True`. The later commands finish first, so a
  pairing by completion order fails it.
  Red when: the same probe reading `list(d.values())[::-1]` against `c`, the results reversed,
  prints `False` first.
- **AC2** — When the probe of AC1 passes `c + c[:1]`, a list holding one command twice, it raises
  `ValueError`; and `grep -c "min(FIXTURE_JOBS_MAX, os.cpu_count() or 1)" tools/playbook/render_playbook.py`
  prints 1, with `FIXTURE_JOBS_MAX = 8` on its own line.
  Red when: the duplicate list returns a dict of four futures, or the bound reads no host count.
- **AC3** — When the old and the new `render_playbook.py --selftest` run in one copy of a scratch
  install, the old file put back between the two runs, stdout, stderr and the exit code of the two
  runs are byte-identical.
  Red when: one line, the place of a `not run` line, or the closing arm count differs.
  cost: the old run took 2125 s (PINNED, 2026-12-02, contended, the brief's profile).
  permission: the main loop's observation; a builder pass starts no self-test.
  fixture: a copy of the scratch install `govkit.py apply` wrote; the main loop holds one.
- **AC4** — When the new `render_playbook.py --selftest` runs in that copy with
  `run_fixture_children` wrapped to hand back the futures in reversed order against the same keys,
  it prints at least one `arm FAIL` line and exits non-zero.
  Red when: the reversed run prints `render_playbook.selftest OK`, so no arm reads its own child.
  permission: the main loop's observation, as AC3.
- **AC5** — When the main loop's profile wrapper counts the children the new
  `render_playbook.py --selftest` starts in that copy, the count per child kind equals the old
  run's, and the elapsed wall is lower than the old run's.
  Red when: a kind's count moves, or the wall does not fall.
  permission: the main loop's observation, from the wrapper that produced the brief's profile.
  figure: both are DERIVED at observation time against the old run in the same copy; the brief's
  profile counted 53, 11, 1 and 1 in 2125 s. (PINNED, the brief's profile)

## 6. Gates

`govkit acceptance matrix` · `playbook render selftest` · `playbook render wiring` · `lexicon naming predicates` · `portability (the interpreter floor, run for real)` · `gate-leg conformance` · `policy fixtures`

This unit adds no arm and moves none, so it carries no arm-home line. The close runs the bar once.
The self-test's own run is a slow suite: the main loop starts it for AC3, AC4 and AC5 on the
owner's typed opt-in, and a builder pass verifies with AC1 and AC2 alone.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-02 · initial draft.

## 9. Reuse audit

`python tools/codebase-map/reuse_lookup.py "run fixture child processes concurrently under a
bounded worker count"` names no shared pool or child-runner helper among its candidates, so no
existing seam fits a new shared primitive, and none is built. The unit extends
`tools/playbook/render_playbook.py`'s own `run_selftest` in place, with its `check_arm` and its two
plant tables. `concurrent.futures.ThreadPoolExecutor` is used directly, as
`tools/memory-tree/deviation_join.py` uses it since TOOL-aHonedLegs-3 and as
`tools/playbook/tag_bundle.py` uses it inside this kit. The decision-record query below printed no
answer at writing time, so no prior record is cited from it; regrounding re-runs it from the terms
line.

Recall terms used: render_playbook selftest fixture plant row_kind composition subprocess
concurrent ThreadPoolExecutor worker matrix wall
