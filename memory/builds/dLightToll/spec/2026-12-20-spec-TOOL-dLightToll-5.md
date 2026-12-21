# TOOL-dLightToll-5 — a dispatch checks its own build's packet alone, and the whole-tree check runs the packets side by side

**Status:** CLOSED · rev-2 · 2026-12-20 · node d · Tier-2 · base 5de5f342 · streams tooling · order 5 · closes TOOL-dLinkedLibrary-125

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dLightToll-1-agent-ledger.md](../build/2026-12-20-build-TOOL-dLightToll-1-agent-ledger.md) | log | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-6 |
| [2026-12-20-build-TOOL-dLightToll-1-baseline.md](../build/2026-12-20-build-TOOL-dLightToll-1-baseline.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-6 |
| [2026-12-20-build-TOOL-dLightToll-1-timings.md](../build/2026-12-20-build-TOOL-dLightToll-1-timings.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-6 |
| [2026-12-20-build-TOOL-dLightToll-5-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dLightToll-5-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dLightToll-5-deviation-3.md](../build/2026-12-20-build-TOOL-dLightToll-5-deviation-3.md) | deviation | — |
| [2026-12-20-build-TOOL-dLightToll-5-deviation-4.md](../build/2026-12-20-build-TOOL-dLightToll-5-deviation-4.md) | deviation | — |
| [2026-12-20-build-TOOL-dLightToll-5-widen-2.md](../build/2026-12-20-build-TOOL-dLightToll-5-widen-2.md) | widen | — |
| [2026-12-20-build-TOOL-dLightToll-5-widen-5.md](../build/2026-12-20-build-TOOL-dLightToll-5-widen-5.md) | widen | — |
| [2026-12-21-build-TOOL-dLightToll-5-widen-11.md](../build/2026-12-21-build-TOOL-dLightToll-5-widen-11.md) | widen | — |
| [2026-12-20-prompt-TOOL-dLightToll-1-brief.md](../prompts/2026-12-20-prompt-TOOL-dLightToll-1-brief.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-6 |
| [2026-12-20-prompt-TOOL-dLightToll-1-fold.md](../prompts/2026-12-20-prompt-TOOL-dLightToll-1-fold.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-6 |
| [2026-12-20-review-TOOL-dLightToll-1-closing-diff-round1.md](../reviews/2026-12-20-review-TOOL-dLightToll-1-closing-diff-round1.md) | diff-review | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-6 |

<!-- /gen:spec-records -->

## 1. Goal

A dispatch renders the packet of every live chain build, then renders them all again to key its
cache, though it refuses only on hits under its own build's folder. This unit lets the driver name
the one packet that can change its verdict, runs the bar's whole set side by side, and stops the
second render. No dispatch is refused or admitted differently because of another build's packet, and
the plain run prints the bytes it prints today.

## 2. Scope (IN)

- **S1** — The spec-token checker reads `SPEC_TOKENS_PACKETS_OF=<slug>`. Set and not empty, the packet
  join checks that build's packet alone, and its report line names the slug and the variable. Unset
  or empty, every live packet is checked. Observed by AC1 and AC2.
- **S2** — The packets a run checks run side by side, at most four at once. Hits keep the order they
  have today, so the plain run's stdout and exit status do not move. Observed by AC1 and AC7.
- **S3** — Under S1 a waiver row naming a live packet the run did not check is not reported stale.
  Observed by AC3.
- **S4** — A run that checked a packet writes one `packet` line to its input record, and
  `--input-key` refuses such a record before it replays any line. Observed by AC4.
- **S5** — The driver sets the variable to the dispatched slug on both calls that start the checker,
  the one in `init_spec_token_check` and the one in `run_spec_token_check`. Observed by AC5, and the
  unmoved verdict by AC6.
- **S6** — The checker's docstring, the driver's comments over the two functions, and both copies of
  the verbs guide say what S1 to S4 do. Observed by AC9 for the guide; NOT OBSERVED for the docstring
  and the comments, because nothing reads them.

## 3. Non-goals (OUT)

- No scoping of any other join. The carries, hands-off, waiver and size joins stay whole, because the
  owner declined scoping the check in TOOL-aLightenedLoop-3 F1.
- No change to `check_spec_token_hits`, to a refusal text of `--dispatch`, or to the bar's leg.
- No cached packet. A dispatch of a build with a live packet renders it once, each time.
- No new flag and no `.unattended.conf` key.
- No edit to the packet instrument or to `tools/chain-packet.py`, which is TOOL-dLightToll-4's.
- No change to the per-spec cache, its lock or its generations.

### Edges

- **consumes-from** external — the verdict scope of TOOL-aSmoothedDispatch-4 and the input record of
  TOOL-aLightenedLoop-3, both CLOSED. Without the first, skipping a foreign packet would move a verdict.
- **hands-off** external — the main loop's timing of a whole dispatch, taken once the build's last
  unit is in. This unit alone does not reach the build's bound.

## 4. Design

### What the code does today, read at `5de5f342`

| Fact | Where |
|---|---|
| The packet join runs one child per live chain build, one after another, whoever asks | `tools/check-spec-tokens.py#scan_live_packets` |
| Its hit names the packet file, so it lies under that build's folder, and its token is the slug | `tools/check-spec-tokens.py@286a3213:1985` |
| A red is admitted when every counted hit lies under another build's folder and no row is stale | `tools/unattended/unattended.sh#check_spec_token_hits` |
| A waiver row no hit produced is a stale row, and a stale row refuses the dispatch | `tools/check-spec-tokens.py@286a3213:2602` |
| Every child is recorded as a `run` line, and `--input-key` runs each one again | `tools/check-spec-tokens.py#derive_input_digest` |
| The kinds of every line are checked before the first replay | `tools/check-spec-tokens.py@286a3213:468` |
| The checker is started at two sites | `tools/unattended/unattended.sh@c66e403d:19489`, `tools/unattended/unattended.sh@c66e403d:19526` |

### S1 and S2 — the packet join

`scan_live_packets` keeps its walk and its `live` count. For a live build whose slug is not the
variable's, when the variable is set, it adds the slug to a set of unchecked slugs and goes on. The
rest are collected as `(slug, packet, argv)` and run through a
`concurrent.futures.ThreadPoolExecutor` of four workers. `Executor.map` yields in submission order,
so the hits are built in the order of the packets today. The call inside stays `subprocess.run`,
read from the module at call time, so the trace's wrapper still sees it. The function returns
`(hits, live, checked, unchecked)`.

The variable is read once in `main` and passed in as an argument. The report line is today's, plus a
tail only when the variable is set:

```
spec-tokens: packet join · 2 live chain run(s) · 0 packet(s) checked · only dLightToll's, by SPEC_TOKENS_PACKETS_OF
```

A slug with no live packet checks nothing, and the line says so. Under `--spec` the join is skipped
as today and the variable is not read.

### S3 — the waiver rows

`main` adds the unchecked slugs to `seen_waived` before it looks for stale rows. Today a waived red
in another build's packet costs a dispatch nothing. Without this step the same row would read as
stale under S1, and the dispatch would be refused. A row naming a build that has no live packet stays
stale, as it is today.

### S4 — the record

For each packet it runs, the join calls `add_input_line("packet", slug=<slug>)`. `packet` is not
among the kinds `derive_input_digest` admits, so `--input-key` prints nothing and exits 1 with no
child started. The driver then prints its existing line,
`spec-token cache not recorded: the input record cannot be replayed, so the next dispatch runs the checker`.

The line also makes the side-by-side run safe to trace. `run_traced` keeps a count of open calls in
`INPUT_TRACE["depth"]` with an unlocked `+=`, which threads can leave wrong, and a wrong count could
hide a later child from the record. A record holding a `packet` line is never keyed, so that cannot
become a wrong hit. `add_input_line` adds to a set and is called before the pool starts.

A run that checked no packet records what it records today, the packet list and each live run's
`RUN.md`. So when the dispatched build gains a packet, or its phase moves, the key misses. The slug is
already folded into the key by `derive_spec_token_key`, so the scope needs no line of its own.

### S5 — the driver

Each of the two calls gains one assignment ahead of `SPEC_TOKENS_INPUTS`:
`SPEC_TOKENS_PACKETS_OF=$1` in `init_spec_token_check`, and `SPEC_TOKENS_PACKETS_OF=$slug` in
`run_spec_token_check`. It is a variable and not a flag, so a declared checker that does not know it
ignores it. The `--input-key` call gets nothing, because it reads no packet.

### What moves at a dispatch

| Another live build's packet | Today | After |
|---|---|---|
| green | admitted | admitted |
| red | admitted, with the note naming the hit | admitted, with no note |
| red and waived | admitted | admitted, by S3 |
| green beside a waiver row for it | refused on the stale row | admitted; the bar still reds the row |

The last row is the one refusal that goes, and it is another build's packet changing this build's
verdict. The dispatched build's own packet is checked and refuses exactly as today. A refusal that
quotes the checker's report lines, the stale-row case, may quote the packet line with its new tail.

### S6 — the guide

In `--dispatch`'s entry of the verbs guide, after the sentence that names the bar join, one sentence
on a line of its own opens "Its packet join checks this build's packet alone". The sentence on the
recorded key adds that a run that checked a packet records none. The sentence "so its output is the
whole-tree run's" gains "but for that packet scope". Both copies move together, byte for byte.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `SPEC_TOKENS_PACKETS_OF` | environment variable | none |
| `packet` | input record line kind | `derive_input_digest`, which refuses it |
| `PACKET_WORKERS` | constant in the checker, 4, the pool's width | none, no cell is declared |
| `run_packet_checker` | function in `tools/check-spec-tokens.test.sh`, the one body the fixture's runs share | the lexicon's `sh.function` cell (`--suggest`: OK) |

The checker and the driver gain no function. `PACKET_WORKERS` is the one named place the New arm's
one-worker staged break changes.

### What it does not check

A bar run from a shell that exports the variable checks one packet. The report line says so, and no
leg refuses it. A dispatch no longer mentions another build's red packet; the bar's leg reds it.

### Files touched (estimate)

- `tools/check-spec-tokens.py`
- `tools/check-spec-tokens.test.sh`
- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/VERBS.template.md`
- `memory/guides/UNATTENDED-VERBS.md`
- `memory/map/generated/symbols.json`, with the row of the suite's new `run_packet_checker`, since
  the codebase-map leg compares the rendered map at the commit
- this unit's acceptance ledger under `memory/builds/dLightToll/build/`, which AC8 asks for

The two suites' rows in `memory/project/shell-role.txt` and their budgets in
`tools/run-gates/selftest-budgets.txt` are left to the close. They are shared rows another pass of
the build may write, so widening them is the main loop's.

### Alternatives rejected

- **The checker's `--spec` mode over the build's specs.** It skips the carries join and the stale
  rows, so verdicts move. TOOL-aLightenedLoop-3 F1 settled it.
- **Leave the replay in and cache the render.** A cached packet needs a key over the packet's inputs,
  which is a new store, and the build forbids one.
- **Record a `popen` line.** It has the same effect, but its documented meaning is a child the
  wrapper did not see, which is not what happened.
- **A lock around the depth count.** S4's line already covers the case, with nothing to hold.

## 5. Production-readiness checklist

- security — the variable is compared with slugs read from tracked paths and is never run or opened.
- perf / scale — a dispatch costs one packet at most, and the whole run costs about its slowest
  packet up to four. A build with a live packet keys no cache, so each of its dispatches runs the check.
- error / empty / loading states — empty means unset; a slug with no packet checks none and says so;
  a child that cannot start raises as it does today.
- observability — the packet line's tail, and the driver's existing not-recorded line.
- risks — four packets at once use more memory than one. Two run on today's tree (PINNED 2026-12-20).
- testing — the New arms in §7, each seen red first.
- migration — none. An old cache key misses once, because the checker's bytes are in it.
- user docs — the verbs guide (S6). No page under `help/` describes this check.

## 6. Acceptance criteria

The commands run from the worktree root in bash, with these names set:

```bash
. tools/lib/resolve-python.sh && PY=$(resolve_python)
W=$(pwd -W 2>/dev/null || pwd)
SCRATCH=<the run's scratch directory, outside the repository>
F=<%TEMP%>/dlt5          # the fixture repository, a short path
CHECK="$W/tools/check-spec-tokens.py"
```

Fixture F is a git repository on `main`, committed with `--no-verify`. It holds a `gate-legs.json`
naming one leg `real leg` and a `gate.sh` in its tool root, an empty waiver file, and one clean
Tier-1 spec of a build `tOne`, as `scratch` in the checker's suite builds them. Builds `tA` and `tB`
each hold a tracked packet under `prompts/` and a `RUN.md` whose phase is BUILDING. The instrument in
the dClosedLoop build's `build/` folder, under the date and id the suite's stub uses, is:

```python
import pathlib, sys, time
slug, g = sys.argv[2], pathlib.Path(".git/pk")
g.mkdir(exist_ok=True)
with open(g / "runs", "a") as fh:
    fh.write(slug + "\n")
met = slug != "tA"
for _ in range(100):
    if met or (g / "done.tB").exists():
        met = True
        break
    time.sleep(0.1)
(g / f"done.{slug}").touch()
print(f"packet: {slug} {'met' if met else 'alone'}")
sys.exit(0 if (pathlib.Path(".git") / f"green.{slug}").exists() else 1)
```

So tA's check ends only after tB's, or prints `alone` after ten seconds. The `pk` folder is removed
before each checker run. "Scoped to X" means the checker run in F with `SPEC_TOKENS_PACKETS_OF=X`.

- **AC1** — When `"$PY" "$CHECK"` runs in F, it exits 1, its packet line ends
  `2 live chain run(s) · 2 packet(s) checked`, and its two `[packet]` hits are tA's, quoting
  `packet: tA met`, and then tB's.
  Red when: the packets run one after another, which prints `packet: tA alone`, seen on the base code
  on 2026-12-20; or the hits follow the order the children end in.
- **AC2** — When the run is scoped to `tA`, it exits 1, its packet line ends
  `1 packet(s) checked · only tA's, by SPEC_TOKENS_PACKETS_OF`, its one hit is tA's, and the `runs`
  file holds `tA` alone. Scoped to `tOne`, it exits 0 and no `runs` file exists.
  Red when: another build's packet is run or graded, as on the base code, which runs both.
- **AC3** — When a ledger row waiving the token `tB` is committed and the run is scoped to `tOne`, it
  exits 0 and prints no `STALE` line. With `green.tB` planted and no scope, it prints
  ``STALE WAIVER `tB` ``.
  Red when: the unchecked slug is not counted as seen, which prints that line under the scope, seen on
  a scratch copy on 2026-12-20; or every slug row is excused, which silences the second run.
- **AC4** — When the run is scoped to `tB` with `SPEC_TOKENS_INPUTS=$SCRATCH/rec`, then
  `"$PY" "$CHECK" --input-key $SCRATCH/rec` prints nothing, exits 1, and the `runs` file still holds
  one line. After a run scoped to `tOne`, the same call prints a 40-hex key and exits 0.
  Red when: the replay runs the packet again, as on the base code, where the key prints and the
  `runs` file doubles.
- **AC5** — When F holds a `stub.py` in its tool root that appends
  `os.environ.get("SPEC_TOKENS_PACKETS_OF", "unset")` as a line to `.git/scope`, its `.unattended.conf`
  declares that stub as `SPEC_TOKENS_CLI`, and a subshell in F sources the driver and runs
  `load_driver_conf; init_spec_token_check tA; h=$ST_HANDLE; ST_HANDLE=""; run_spec_token_check tA; read_bounded "$h"`,
  then `.git/scope` holds two lines, each `tA`.
  Red when: either call leaves the variable out, which writes `unset`; the base code writes it twice.
- **AC6** — When a subshell that sourced the driver calls `check_spec_token_hits` with a slug and the
  exit and output of a run, the status is 1 for `tA` and 0 for `tOne`, and it is the same over the
  unscoped run's output as over the output of the run scoped to that slug.
  Red when: a scope changes the verdict in either direction.
- **AC7** — When the checker as it stood before this unit is unpacked by
  `git archive <the unit's parent> tools | tar -x -C <%TEMP%>/dlt5k`, with `git init -q` run there,
  and it and `"$PY" "$CHECK"` both run from the worktree root, `cmp` finds their stdout identical and
  neither is empty.
  Red when: any byte of the plain run moves.
  cost: two whole-tree runs, up to three minutes each on a loaded node d.
  fixture: the `git init` is needed, since a copy outside a repository prints nothing and two empty
  files compare equal.
- **AC8** — When `SPEC_TOKENS_PACKETS_OF=dLightToll "$PY" "$CHECK"` runs from the worktree root, its
  stdout differs from AC7's in the packet line alone, which ends
  `0 packet(s) checked · only dLightToll's, by SPEC_TOKENS_PACKETS_OF`. The builder records both wall
  times in the acceptance ledger.
  Red when: another line moves, or a packet is checked.
  figure: the times and the live count are DERIVED at observation time.
- **AC9** — When `grep -c "Its packet join checks this build's packet alone"` runs over
  `tools/unattended/VERBS.template.md` and `memory/guides/UNATTENDED-VERBS.md`, each prints 1, and
  `cmp` finds the two files identical.
  Red when: a copy still says the dispatch reads every packet, or the copies differ.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `unattended kit gate` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `spec-tokens self-test` · `chain-packet self-test` · `build-index selftest` · `memory-hygiene self-test` · `policy fixtures` · `adopt program selftest` · `adopt instructions selftest` · `scratch-guard self-test` · `tier2-review self-test` · `recall floor` · `recall floor arms`

New arm: tools/check-spec-tokens.test.sh · covers AC1 AC2 AC3 AC4 · after the packet-join arms, over the fixture above: the side-by-side order, the two scopes, the waiver row both ways and the unreplayed record; staged RED by a pool of one worker, by dropping the scope test, by dropping the unchecked slugs, and by dropping the `packet` line · `FLOOR_ASSERTIONS`, raised by the count of new assertions
New arm: tools/unattended/unattended.test.sh · covers AC5 AC6 · beside the in-process spec-token cache steps: a stub that records the variable, read after both calls, and the verdict pair; staged RED by removing the assignment from each call in turn · the driver suite's assertion floor, raised by the count of new assertions

Both suites are held. No pass runs one: the main loop sees each arm red and then green by a direct
check, and a suite run waits for the owner's typed `slow suites:` line.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft, from `2026-12-20-prompt-TOOL-dLightToll-1-brief` item 5 and the
  prototype in `2026-12-20-build-TOOL-dLightToll-1-baseline`, grounded at `5de5f342`. Two steps the
  prototype lacks are S3 and S4.
- rev-2 · 2026-12-20 · §4 · folds `2026-12-20-build-TOOL-dLightToll-5-deviation-3`, Files touched
  gains the symbol map and the acceptance ledger and leaves the two shared suite rows to the close,
  and `2026-12-20-build-TOOL-dLightToll-5-deviation-4`, the Inventory gains `PACKET_WORKERS` and the
  suite's `run_packet_checker`.

## 10. Reuse audit

No existing seam fits the scope itself. The checker's only narrowed modes are `--spec` and
`--pass-spec`, and both skip the packet join. Everything around the scope extends code that is there:

- `tools/check-spec-tokens.py#scan_live_packets`, whose walk and hit shape stay.
- The input record's line kinds, where `tools/check-spec-tokens.py#derive_input_digest` already
  refuses a kind it does not know. `SPEC_TOKENS_INPUTS` is the precedent for a variable over a flag.
- `tools/unattended/unattended.sh#check_spec_token_hits`, whose own-folder rule is the reason a
  foreign packet need not be rendered.
- The ordered pool of `tools/codebase-map/house_index.py`, the idiom S2 follows.

The recall probe found TOOL-dLinkedLibrary-125, which this closes by the first half of its accept
read for the packet alone, and TOOL-aLightenedLoop-3, whose F1 is why the other joins stay whole.
A scratch copy of the checker with S1 to S4 applied gave every result AC1 to AC4 and AC6 to AC8 name.

Recall terms used: dispatch spec-token packet chain-packet input record replay cache key scope build foreign hits waiver stale
