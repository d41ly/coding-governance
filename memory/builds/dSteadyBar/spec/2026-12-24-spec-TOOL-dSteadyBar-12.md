# TOOL-dSteadyBar-12 — the census's ps dies on its bound whoever is stopped, the profiler reads a leg's job beside its scan, and the arms both lacked

**Status:** CLOSED · rev-2 · 2026-12-24 · node d · Tier-2 · base e0f261ed · streams tooling · order 12

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md) | log | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |
| [2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md](../build/2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |
| [2026-12-24-build-TOOL-dSteadyBar-12-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dSteadyBar-12-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-dSteadyBar-12-deviation-17.md](../build/2026-12-24-build-TOOL-dSteadyBar-12-deviation-17.md) | deviation | — |
| [2026-12-24-build-TOOL-dSteadyBar-12-deviation-18.md](../build/2026-12-24-build-TOOL-dSteadyBar-12-deviation-18.md) | deviation | — |
| [2026-12-24-build-TOOL-dSteadyBar-12-red-fix-3.md](../build/2026-12-24-build-TOOL-dSteadyBar-12-red-fix-3.md) | red-fix | — |
| [2026-12-24-build-TOOL-dSteadyBar-12-widen-6.md](../build/2026-12-24-build-TOOL-dSteadyBar-12-widen-6.md) | widen | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-12-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-12-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-12-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-12-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-12-3-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-12-3-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-12-5-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-12-5-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-12-brief.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-12-brief.md) | research | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-12-fold.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-12-fold.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

The closing review of this build confirmed five mediums and two lows, and this unit closes all seven. Two
are defects in shipped code: the profiler reads a leg's job list after the scan it is joined with, and a
hung census `ps` outlives the shell that was bounding it. The rest are behaviours of TOOL-dSteadyBar-4 and
TOOL-dSteadyBar-10 that no arm could turn red, and one false sentence in the build README.

## 2. Scope (IN)

Each item names the finding it closes, by its label in
`memory/builds/dSteadyBar/reviews/2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md`.

- **S1** — M1. `scan_census_tick` in `tools/run-gates/measure_legs.py` reads each admitted leg's job list on
  the worker, once just before and once just after the process scan, and the tick carries the union.
  `derive_tick_readings` joins that union and reads no job list itself. Observed by AC1 and AC11.
- **S2** — M1, the review's second source. A process an earlier tick put in a leg's tree stays in it while
  its row keeps the start time recorded for it. Observed by AC9.
- **S3** — M1 and L1. A job list that cannot be read is caught per leg on the worker, and the run names that
  leg once. Observed by AC7.
- **S4** — M2. In `measure_foreign` of `tools/run-gates/run-gates.sh`, the process that starts `ps -ef` holds
  the bound and does the kill. The caller keeps a timed read of its own. Observed by AC2.
- **S5** — M2. The AC14 neighbourhood of `tools/run-gates/run-gates.evidence.test.sh` gains three arms that
  stop the caller inside the bound: TERM and KILL to it alone, and TERM to its whole group. Observed by AC2.
- **S6** — M3. The AC3 loop of that suite gains the case `failrows`. Observed by AC3.
- **S7** — M4. The loop's two sleep cases assert that a breached `ps` was logged and that none is left.
  Observed by AC4.
- **S8** — M5. Section 13 of `tools/run-gates/run-gates.test.sh` asserts that the `govkit.py shipped` child
  and the program it starts write no bytecode. Observed by AC5.
- **S9** — M5. A new last section of that suite asserts the same of the three process-monitor spawns.
  Observed by AC6.
- **S10** — L1. The profiler's selftest gains the arm `test_tick_members`, which also carries S1 and S2.
  Observed by AC1, AC7 and AC9.
- **S11** — L2. The build README's sentence on the merge-loss arms. DONE in the commit that opened this unit,
  `7be5dda0c0`. It owes no code. Observed by AC8.
- **S12** — The texts that describe S1 to S4, and the two `FLOOR_ASSERTIONS`, move with the code.
  Observed by AC10.

## 3. Non-goals (OUT)

- The runner's other unbounded `ps` reads: `remove_descendants`, `check_residue_gone` and `scan_group`.
- Any ask of another build, and landing on main.
- A run of a whole suite without the owner's typed opt-in.
- Another review round. This one converged.
- The awk program, the census line's shape, its period, its `NOTE` and the length of its bound.
- A change to what the runner spawns with `-B` or with `PYTHONDONTWRITEBYTECODE`. That code is right today.
- A new checklist entry under `memory/gotchas/` for the review's two new classes. The review's dispositions
  own those.

### Edges

- **consumes-from** external — the code TOOL-dSteadyBar-4 and TOOL-dSteadyBar-10 built on this branch. Both
  are CLOSED, and this unit edits none of their records.
- **hands-off** external — the unbounded `ps` reads on the runner's breach and retry paths, for an ask of
  their own.

## 4. Design

### What the code does today

| Fact | Where |
|---|---|
| The tick takes the scan, then a spawn sample, then the turnstile read | `tools/run-gates/measure_legs.py@b38b32e920:1211` |
| The job list is read later, on the main thread, when the tick is folded in | `tools/run-gates/measure_legs.py@b38b32e920:1458` |
| The run end closes only the process handle, so an ended leg's open job answers an empty list | `tools/run-gates/measure_legs.py@b38b32e920:2204` |
| Any raise on the worker turns the whole tick into a refused one | `tools/run-gates/measure_legs.py@b38b32e920:1231` |
| The only kill of a breached `ps` is in the calling shell | `tools/run-gates/run-gates.sh@88661b9799:4996` |
| The sampler is stopped with a plain TERM and sets no trap | `tools/run-gates/run-gates.sh@88661b9799:5061` |
| `ps-fail` prints nothing, so awk answers `unknown` whatever the exit code | `tools/run-gates/run-gates.evidence.test.sh@0a2bdccd3a:1282` |
| The process-monitor spawns that carry `-B` | `tools/run-gates/run-gates.sh@88661b9799:2572`, `2575` and `3366` |
| The `govkit` stub of section 13 imports no sibling and starts no program | `tools/run-gates/run-gates.test.sh@f1821e14ff:5007` |

### The census: the bound moves to the process that starts ps

```bash
measure_foreign() {
  local snap="$WORK/census.ps" ts=$EPOCHSECONDS bound=10 pid="" rc=""
  [ -n "${CENSUS_TOKENS:-}" ] || { printf '%s\tunknown\t\n' "$ts"; return 0; }
  read -rt $((bound + 5)) rc < <(
    trap '' HUP INT TERM
    { read -rt "$bound" pid && read -rt "$bound" rc; } \
      < <(ps -ef > "$snap" 2>/dev/null & printf '%s\n' "$!"; wait "$!"; printf '%s\n' "$?")
    [ -n "$rc" ] || kill -9 "$!" ${pid:+"$pid"} 2>/dev/null
    printf '%s\n' "$rc")
  if [ "$rc" != 0 ]; then
    printf '%s\tunknown\t\n' "$ts"; : > "$snap" 2>/dev/null; return 0
  fi
  awk ...     # the program and the truncation after it, unchanged
```

- **Who holds the bound.** The outer process substitution is a shell of its own. It starts the `ps`, waits
  for it with a builtin read, and kills it on a breach. A signal to the caller does not reach it.
- **Why it ignores three signals.** `timeout` and a closing terminal stop a whole process group, and that
  group holds this shell too. The base's `timeout -k` led a group of its own and was spared. The `ps`
  inherits the ignored signals, so only the `kill -9` or its own end stops it, at the bound at the latest.
- **The caller's read** is 5 s longer than the bound (PINNED, 2026-12-24, a declared margin), so on a breach
  the caller hears after the kill and truncates a file nothing writes to. It returns at that time whatever the inner shell does.
- **An empty code** is a breach and a non-zero one is a `ps` that failed. Both read `unknown`, as today.
- **The function stays one block** from `measure_foreign() {` to its closing brace in column 0, because the
  suite's V3 arm and the profiler's parity arm both cut it out by that shape.

### The profiler: the job list is read beside the scan

`scan_census_tick` takes two more parameters, `api` and `legs`, and both of its callers pass them. The tick
gains two maps by leg index: `members`, a set of process ids, and `unread`, an error's text.

```python
def read_tick_members(tick, api, legs):
    """Joins each admitted leg's job list, read now, into `tick["members"]`; a refused read is named in
    `tick["unread"]` by leg index and never raised, so one leg's job cannot refuse the tick."""
    for lg in legs:
        if lg.get("job") is None or (lg.get("end_m") is not None and lg["end_m"] < tick["m0"]):
            continue
        try:
            tick["members"].setdefault(lg["i"], set()).update(read_job_pids(api, lg["job"]))
        except OSError as exc:
            tick["unread"][lg["i"]] = str(exc)
```

- It is called just before `scan_processes` and again just after it. The first read holds a process that ends
  during the scan. The second holds one that starts during it, and a leg admitted during it.
- `legs` is the run's live list, not a copy taken when the worker starts. A copy would miss that late leg. The list
  itself never changes length, and the main thread sets `job` before `admit_m`.
- A leg that ended before the tick began is left out, by the test the overlap filter applies.
- `derive_tick_readings` hands `scan_leg_trees` the union and the known ids below. It prints
  `JOB LIST UNREAD` once per leg, on the main thread, when either read was refused. A list the other read
  returned is still used.

**The second source.** An id already in `lg["procs"]` joins when this scan holds a row for it and that row's
start, `t0 - age_s`, matches the recorded `start`. The two are stamped at the start of a tick and read later
in it, so they differ by up to one scan. They match within the longest `scan_s` of the run's ticks
plus 1 s (PINNED, 2026-12-24, a declared bound for the rounding). A recycled id starts later than that and stays out.
This keeps a leg's process known when the list is unread, and one that an alias launcher put outside the job.

### The evidence suite

- **`failrows`**, beside `ps-fail`: `printf '#!/bin/sh\n"%s" "$@"\nexit 1\n' "$(command -v ps)"`. It lists this
  runner and then fails, so a function that ignores the code prints a number.
- **The `ps-sleep` stub** logs its own `$$` on the `-ef` branch, before its first line of output, to
  `${CN_PS_SELF:-<scratch>/ps-sleep.self}`. With `CN_PS_DEAF` set it first runs `trap "" TERM`.
- **The two sleep cases** remove that log before the run and call `check_ps_gone` on it after the wall
  assertion, ahead of the cleanup kill.
- **Every cleanup kill** of `ps-sleep.pids`, in the loop and in V3, becomes `kill -9`. The stub's `sleep` now
  inherits an ignored TERM.

```bash
# check_ps_gone <pid log> — rc 0 when the log names a stub ps and none is alive, polled for up to 5 s.
# CN_LEFT says what was found otherwise: the live pids, or that none was logged.
check_ps_gone() {
  local p i=0
  CN_LEFT="none was logged"; [ -s "$1" ] || return 1
  while :; do
    CN_LEFT=""; while read -r p; do kill -0 "$p" 2>/dev/null && CN_LEFT="$CN_LEFT $p"; done < "$1"
    [ -n "$CN_LEFT" ] || return 0
    [ "$i" -lt 50 ] || return 1
    sleep 0.1; i=$((i + 1))
  done
}
```

The three caller-stopped arms sit after V3, whose slice and token file they use, and before AC14:

```bash
# TOOL-dSteadyBar-12: the bound on `ps` outlives the shell that waits on it. Three callers at once, each
# stopped inside the bound: TERM and KILL to its pid alone, as `remove_census_watcher` and an operator
# stop one, and TERM to its whole group, as `timeout` stops a bar.
for cn_s in TERM KILL group; do
  mkdir -p "$tmp/cn-stop-$cn_s"
  cn_deaf=""; [ "$cn_s" = group ] && { cn_deaf=1; set -m; }
  env WORK="$tmp/cn-stop-$cn_s" CENSUS_TOKENS="$tmp/cn-work/tokens" CN_PS_SELF="$cn_pd/cn-stop-$cn_s/self" CN_PS_DEAF="$cn_deaf" PATH="$cn_pd/ps-sleep:$PATH" \
    bash -c '. "$1"; measure_foreign' _ "$tmp/cn-measure.sh" >/dev/null 2>&1 &
  printf '%s\n' "$!" > "$tmp/cn-stop-$cn_s/caller"
  set +m
done
for cn_s in TERM KILL group; do
  i=0; while [ ! -s "$tmp/cn-stop-$cn_s/self" ] && [ "$i" -lt 80 ]; do sleep 0.1; i=$((i + 1)); done
  cn_p=$(<"$tmp/cn-stop-$cn_s/caller")
  kill -0 "$(<"$tmp/cn-stop-$cn_s/self")" 2>/dev/null && : > "$tmp/cn-stop-$cn_s/was-alive"
  case "$cn_s" in group) kill -TERM -- "-$cn_p" ;; *) kill "-$cn_s" "$cn_p" ;; esac 2>/dev/null
  wait "$cn_p" 2>/dev/null; printf '%s\n' "$?" > "$tmp/cn-stop-$cn_s/rc"
done
sleep 11
for cn_s in TERM KILL group; do
  cn_rc=$(<"$tmp/cn-stop-$cn_s/rc")
  [ "$cn_rc" -gt 128 ] && [ -f "$tmp/cn-stop-$cn_s/was-alive" ] && check_ps_gone "$tmp/cn-stop-$cn_s/self" \
    && ok "the census's ps is gone after its bound though its caller was stopped ($cn_s)" \
    || nope "the census's ps outlived a caller stopped inside the bound ($cn_s, rc=$cn_rc): $CN_LEFT"
done
[ -s "$tmp/ps-sleep.pids" ] && kill -9 $(<"$tmp/ps-sleep.pids") 2>/dev/null
```

The group case's stub ignores TERM. Without that the group signal ends the stub itself, and the arm would
pass over a function that lost its `trap` line.

### The canary

**Section 13.** The `govkit` stub also runs `import sib` and starts `kid.py`, which imports `far` and writes
`.git/kid-ran`. Both lines sit after the `GOVKIT_STUB_OFF` exit. `run_sc_bar` starts its runner with
`env -u PYTHONDONTWRITEBYTECODE -u PYTHONPYCACHEPREFIX` and sets `SC_RC`. The fixture has no ignore file already. One
assertion follows the first changed run, in 13b: the exit is 0, `kid.py` ran, and
`git status --porcelain --untracked-files=all` is empty.

**Section 17**, the suite's last, before the floor test:

```bash
# ---- 17. THE PROCESS-MONITOR SPAWNS WRITE NO BYTECODE. TOOL-dSteadyBar-12 M5 --------------------------
#    A scratch repository with no ignore file, carrying a `.process-monitor.conf` and a stub kit whose
#    `scope.py` and `reap.py` each import a sibling. The bar's own scope probe is read off a whole run; the
#    two reap calls, bounded and not, off `run_leg_reap` sliced out of the runner and driven at a live
#    process. Each half starts with no `.pyc` in the tree, so a lost `-B` reds its own line. The two
#    variables that would hide one are taken out of this shell: this is the suite's last section. On a
#    host with no `timeout`, the bounded call finds a stand-in on PATH that only runs its command.
PM=$(mktemp -d) || { echo "canary: cannot create a scratch dir for the process-monitor arm"; exit 2; }
unset PYTHONDONTWRITEBYTECODE PYTHONPYCACHEPREFIX
build_hv_repo "$PM/r"; PMK="$PM/r/${PFX}process-monitor"; mkdir -p "$PMK" "$PM/bin"
printf '# fixture\n' > "$PM/r/.process-monitor.conf"
for f in scope reap; do printf 'import %s_sib\nprint("IN SCOPE, the %s stub ran")\n' "$f" "$f" > "$PMK/$f.py"; printf 'X = 1\n' > "$PMK/${f}_sib.py"; done
printf '[{"name": "ok", "argv": ["bash", "fx/ok.sh"]}]\n' > "$PM/legs.json"
( cd "$PM/r" && git add -A && git commit -qm kit ) >/dev/null 2>&1
scan_pm_bytecode() { local f; for f in "$PMK"/__pycache__/*.pyc; do [ -e "$f" ] && printf '%s ' "${f##*/}"; done; rm -rf "$PMK/__pycache__"; }
if ps -W >/dev/null 2>&1; then
  run_hv_bar "$PM/r" "$PM/legs.json" GATE_FULL=1
  check_hv_line "M5 the bar's scope probe ran the fixture's stub" '^run-gates: process-monitor: delegating tree kills to process-monitor$'
  check_hv_value "M5 ...and left the tree unmoved, with no bytecode" "$HV_RC $(scan_pm_bytecode)" "0 "
else
  echo "canary: SKIP the process-monitor scope probe — this host's ps has no -W, so the runner never spawns it"; n=$((n+2))
fi
awk '/^scan_descendants\(\) \{/,/^}/; /^remove_descendants\(\) \{/,/^}/; /^run_leg_reap\(\) \{/,/^}/' "$KITDIR/run-gates.sh" > "$PM/reap.sh"; _pmb=$(cygpath -u "$PM" 2>/dev/null) || _pmb=$PM
for _pml in 1 0; do
  sleep 60 & _pmp=$!
  _pmo=$( PROCMON_OK=1; CEILINGS_LIVE=$_pml; ROOT="$PM/r"; PROCMON_REAP="$PMK/reap.py"
          [ "$_pml" = 0 ] || command -v timeout >/dev/null 2>&1 || { printf '#!/bin/sh\nshift 3\nexec "$@"\n' > "$PM/bin/timeout"; chmod +x "$PM/bin/timeout"; PATH="$PATH:$_pmb/bin"; }
          . "$PM/reap.sh"; run_leg_reap "$_pmp" 2>&1 )
  wait "$_pmp" 2>/dev/null; _pmr=silent; [[ $_pmo == *"the reap stub ran"* ]] && _pmr=ran
  check_hv_value "M5 run_leg_reap at CEILINGS_LIVE=$_pml ran the reap stub and left no bytecode" \
    "$_pmr $(scan_pm_bytecode)" "ran "
done
rm -rf "$PM" 2>/dev/null || true
```

A reap is driven through the sliced function and not through a breached wall, because one bar can take only
one of the two `CEILINGS_LIVE` branches and a wall costs its whole length.

On a host with no `timeout`, the bounded reap call finds a stub program of that name, last on `PATH`, which drops
the three bound arguments and runs the rest. It is a program and not a shell function, because the lexicon counts
a function named `timeout` as a verb offender. `_pmb` spells the scratch folder without a drive letter, whose
colon would split `PATH`.

### What was observed

All on node d, on 2026-12-24, with scratch copies of the two files and of excerpts of the two suites. Another
session's bars were running, so each time is an upper reading.

| Subject | Break | Reading |
|---|---|---|
| the reviewed runner | none | the three caller-stopped arms red, all else green |
| this unit's runner | none | every excerpted arm green |
| this unit's runner | the kill line taken out, or `$pid` taken off it | both sleep cases and the three caller-stopped arms red |
| this unit's runner | the `trap` line taken out | the group arm alone red |
| this unit's runner | the test weakened to `[ -z "$rc" ]` | `failrows` alone red, its `foreign` field a number |
| the reviewed runner, under the reviewed suite | the kill line taken out, or the test weakened | all green, which is the review's finding |
| this unit's runner | the `env=` taken out | 13b red, exit 3, `sib` and `far` untracked |
| this unit's runner | `-B` in place of the `env=` | 13b red, exit 3, `far` untracked |
| this unit's runner | `-B` off each of the three monitor spawns, one at a time | that spawn's own assertion red, the others green |
| this unit's profiler | the first read, the second read, the known ids, the start test, the latch, the print or the catch taken out | the case named for it red |

A live `--serial` run of the changed profiler over two short legs wrote a number in every `foreign` cell.

### What it costs

| Suite | Added, node d, 2026-12-24 | Budget row | Manifest ceiling |
|---|---|---|---|
| run-gates evidence | 12 s for the three stopped callers, at most 8 s for `failrows` (PINNED) | 2250, from a worst reading of 1500 (PINNED) | 7040 (PINNED) |
| run-gates canary | 32 s for section 17 (PINNED), and under 10 s for section 13's `kid.py` starts (PINNED, an ESTIMATE) | 4173 (PINNED) | 13200 (PINNED) |
| measure-legs selftest | under 1 s (PINNED, 2026-12-24) | 380 (PINNED) | 500 (PINNED) |

Each addition fits inside its row's own margin, so no budget row and no ceiling moves. The budgets are in
`tools/run-gates/selftest-budgets.txt` and the ceilings in `tools/gate-legs.json`.

### The stop probe

Run from the repository root in Git Bash. `RUNNER` is the runner to grade and `HOW` is `TERM`, `KILL` or `group`:

```bash
d=$(cygpath -u "$TEMP")/sb12; rm -rf "$d"; mkdir -p "$d/bin"; printf 'fx/none.sh\n' > "$d/tokens"
printf '#!/bin/sh\n[ -z "$DEAF" ] || trap "" TERM\necho $$ > "%s/self"; sleep 60 & echo $! > "%s/kid"; wait\n' "$d" "$d" > "$d/bin/ps"
chmod +x "$d/bin/ps"; sed -n '/^measure_foreign() {/,/^}/p' "$RUNNER" > "$d/fn.sh"
DEAF=""; [ "$HOW" = group ] && { DEAF=1; set -m; }
env DEAF="$DEAF" WORK="$d" CENSUS_TOKENS="$d/tokens" PATH="$d/bin:$PATH" bash -c '. "$1"; measure_foreign' _ "$d/fn.sh" >/dev/null 2>&1 & c=$!
set +m; while [ ! -s "$d/kid" ]; do sleep 0.1; done
[ "$HOW" = group ] && kill -TERM -- "-$c"; [ "$HOW" = group ] || kill "-$HOW" "$c"
wait "$c" 2>/dev/null; echo "caller rc=$?"; sleep 12
kill -0 "$(<"$d/self")" 2>/dev/null && echo "ps alive" || echo "ps gone"; kill -9 "$(<"$d/self")" "$(<"$d/kid")" 2>/dev/null
```

### The tick probe

Saved to a scratch file and run as `python <file> <kit dir>`, over this tree's `tools/run-gates` or a copy of the
reviewed one. It drives the kit's own `run_census_worker` and `derive_tick_readings`, passing as many arguments as
that version takes. Each line prints the `foreign` reading per tick, the ids in the leg's tree, and the output.

```python
# usage: m1.py <kit dir>; drives the kit's own tick and derive functions over planted rows and a planted job list
import contextlib, ctypes, inspect, io, os, sys, tempfile
from types import SimpleNamespace as NS
sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1])
import measure_legs as m
real = m.load_process_monitor()
ORPHAN, ROOT = 9000102, 9000100

def run(before, after, fail=(), ticks=1, admit_mid=False, prior=None):
    now = m.time.monotonic
    lg = {"i": 0, "name": "legA", "pid": ROOT, "job": 1, "admit_m": now(), "end_m": None,
          "procs": dict(prior or {}), "mem": [], "census": [], "stall_windows": [], "stalls": [], "episode": None,
          "ts_holder_pids": set(), "ts_sightings": {}, "ts_stamps": {}, "capture": "none"}
    if admit_mid:
        lg.update(job=None, admit_m=None)
    st = {"scanned": False}
    def scan():
        st["scanned"] = True
        if admit_mid:
            lg.update(job=1, admit_m=now())
        else:
            lg["end_m"] = now()
        base = dict(msys_pid=None, msys_ppid=None, kind="native", cpu_s=0.0, backend="fx")
        return [dict(base, winpid=os.getpid(), win_ppid=1, age_s=99.0, command="me"),
                dict(base, winpid=ORPHAN, win_ppid=8999999, age_s=1.0,
                     command="bash tools/run-gates/run-gates.sh")], {"backend": "fx"}
    def query(job, kind, ref, size, back):
        f, half = ref._obj, "after" if st["scanned"] else "before"
        if half in fail or not hasattr(f, "ProcessIdList"):
            ctypes.set_last_error(87)
            return 0
        ids = after if st["scanned"] else before
        f.NumberOfAssignedProcesses = f.NumberOfProcessIdsInList = len(ids)
        f.ProcessIdList[:len(ids)] = ids
        return 1
    api = NS(QueryInformationJobObject=query)
    pm = NS(census=NS(scan_processes=scan, CensusRefused=real.census.CensusRefused), reap=real.reap, scope=real.scope)
    m.measure_spawn_us = lambda *a: None
    m.read_turnstile = lambda d: None
    out, fs = io.StringIO(), []
    with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(out):
        ctx = {"api": api, "pm": pm, "opts": NS(stall_window=8, stall_cpu=.5), "run_dir": d, "ticks": [],
               "tokens": ["tools/run-gates/run-gates.sh"], "census_every": 5}
        for _ in range(ticks):
            st["scanned"], box = False, {}
            lg["end_m"] = None
            args = [box, pm, "bash", {}, "", "", api, [lg]]
            m.run_census_worker(*args[:len(inspect.signature(m.scan_census_tick).parameters) + 1])
            if box["tick"]["refused"]:
                print("REFUSED", box["tick"]["refused"])
            m.derive_tick_readings(box["tick"], [lg], ctx)
            fs.append(box["tick"]["foreign"])
    return fs, sorted(lg["procs"]), out.getvalue().splitlines()

both, t = ("before", "after"), m.time.time()
def known(ago):
    return {ORPHAN: {"winpid": ORPHAN, "start": round(t - ago, 3), "first_seen": t, "last_seen": t, "peak_mem_b": None}}
print("ended mid-scan   ", run([ORPHAN], []))
print("started mid-scan ", run([], [ORPHAN]))
print("admitted mid-scan", run([], [ORPHAN], admit_mid=True))
print("in neither       ", run([], []))
print("known, unread    ", run([], [], fail=both, prior=known(1.0)))
print("recycled, unread ", run([], [], fail=both, prior={ORPHAN: dict(known(500.0)[ORPHAN], last_seen=t - 300)}))
print("two unread ticks ", run([], [], fail=both, ticks=2))
print("one half unread  ", run([], [ORPHAN], fail=("before",)))
```

### The arm `test_tick_members`

It holds the tick probe's cases as assertions over the same planted rows, and restores each module name it
rebinds. Its leg's root has a row and one child, so the unread case can assert that the tree is the walk
alone. The unread case runs two ticks and asserts exactly one `JOB LIST UNREAD  <leg>` line. A second leg,
whose list reads, keeps its members beside the leg whose list does not.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `read_tick_members` | function, `measure_legs.py` | `py.function` (`--suggest`: OK) |
| `test_tick_members` | selftest arm, `measure_legs.py` | `py.function` (`--suggest`: OK) |
| `check_ps_gone` | function, the evidence suite | `sh.function` (`--suggest`: OK) |
| `scan_pm_bytecode` | function, the canary | `sh.function` (`--suggest`: OK) |

### Files touched (estimate)

- `tools/run-gates/run-gates.sh`, `measure_foreign` and the comment above it
- `tools/run-gates/measure_legs.py`, with its module docstring's paragraph on per-process rows
- `tools/run-gates/run-gates.evidence.test.sh`
- `tools/run-gates/run-gates.test.sh`
- `tools/run-gates/README.md`, the census paragraph and the profiler section
- `help/measure-legs.md`, the paragraph on how a leg's processes are found
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp: the manifest watches the runner
- `memory/project/shell-role.txt`, the rows of the three shell files, by the ledger's widen verb
- `memory/project/code-purpose-pending.txt` and `memory/map/generated/symbols.json`, both generated

### Rollout

The fold order is the review's: S4 before S7, and S1 before S10. One commit and no knob. The generated
code-purpose list reads HEAD, so its render follows in a commit of its own.

### Alternatives rejected

- **A TERM trap in the sampler.** The skeptic judged it instance-only. It misses the first sample, which the
  runner takes in its own shell, and any caller stopped by KILL.
- **`timeout -k` again.** TOOL-dSteadyBar-10 moved off it because a host without it reads `unknown` from a
  healthy `ps`.
- **One read of the job list, before the scan.** It loses a process that starts during the scan and a leg
  admitted during it.
- **Leave out the second source.** The review names it, and it costs three lines.

## 5. Production-readiness checklist

- security — no new write path. `census.ps` can carry a credential. It stays in the run's private folder and
  is truncated on both paths, and the pipes carry a pid and an exit code. The kill names only the `ps` this shell
  started and the shell waiting on it.
- perf / scale — one more fork per census sample, and one more kernel call per running leg per profiler tick.
- error / empty / loading states — a failed `ps`, a breach and an inner shell that never starts all read
  `unknown`. An unread job list is named once and refuses no tick.
- observability — the `JOB LIST UNREAD` line keeps its bytes. It now also prints when only one of the two reads
  failed.
- risks — an edit to `run-gates.sh` reads every red OWN at the bar, so the landing is the owner's. A bar that
  ends while its `ps` hangs leaves that `ps` for up to 10 s (PINNED, the function's bound), and on Windows it can hold the
  scratch folder's file for that time. The next bar's sweep takes a folder left behind.
- testing — §6 by probe and excerpt, and the arms of §7 at the close.
- migration — N/A — the census file, the leg rows and the profiler's record keep their shape.
- user docs — `help/measure-legs.md` and the kit README, by S12.

## 6. Acceptance criteria

"The reviewed tip" is `1f557695`. An excerpt of a suite is a scratch file holding its helpers and the named
block, with the runner's path as a parameter and the opt-in call left out. No criterion runs a suite.

- **AC1** — M1. When the §4 tick probe runs over the changed kit, the lines `ended mid-scan`, `started mid-scan`
  and `admitted mid-scan` read `foreign` 0, and `in neither` reads 1.
  Red when: the kit is the reviewed tip's; `ended mid-scan` reads 1. With the second read taken out, the
  other two read 1.
- **AC2** — M2. When the §4 stop probe runs with `HOW=TERM`, `HOW=KILL` and `HOW=group`, it prints a caller rc
  over 128 and `ps gone` each time.
  Red when: `RUNNER` is the reviewed tip's; it prints `ps alive` each time.
  - cost: about 13 s a run (PINNED, 2026-12-24).
- **AC3** — M3. When an excerpt of the evidence suite's AC3 block runs with the runner's test weakened to
  `[ -z "$rc" ]`, the `failrows` case prints `FAIL` with a number in the `foreign` fields, and over the
  changed runner it prints `ok`.
  Red when: the excerpt is the reviewed tip's suite; the weakened runner prints no `FAIL`.
- **AC4** — M4. When that excerpt runs with the `kill -9` line taken out of `measure_foreign`, both sleep cases
  print `FAIL` naming a live pid, and over the changed runner both print `ok`.
  Red when: the excerpt is the reviewed tip's suite; a runner without the kill prints no `FAIL`.
- **AC5** — M5. When an excerpt of the canary's section 13, up to 13b, runs over the changed runner, the
  bytecode assertion holds with `SC_RC` 0. With the `env=` taken off the child it names `sib` and `far`, and with
  `-B` in its place it names `far`.
  Red when: the excerpt is the reviewed tip's suite; neither break prints a `canary:` line.
- **AC6** — M5. When an excerpt of the canary's section 17 runs with `-B` taken off one of the three
  `PROCMON` spawns, that spawn's own assertion fails naming a `.pyc` file and the others hold, for each spawn in
  turn. Over the changed runner all four hold.
  Red when: the suite is the reviewed tip's; it has no such section, so no break prints a line.
  - fixture: the scope half needs a `ps` with `-W`, which node d has. Elsewhere it prints a named `SKIP`.
- **AC7** — L1. When a driver imports `measure_legs` and calls `test_tick_members` with a scratch folder, every
  check prints `ok`. With the `JOB LIST UNREAD` print, its latch or the per-leg catch taken out, a check fails.
  Red when: the file is the reviewed tip's; `grep -c test_tick_members tools/run-gates/measure_legs.py`
  prints 0, and no other arm reads the line.
- **AC8** — L2. When `grep -c 'arms none' memory/builds/dSteadyBar/README.md` runs, it prints 0.
  Red when: the README is the reviewed tip's, where it prints 1.
- **AC9** — M1's second source. When the §4 tick probe runs over the changed kit, `known, unread` reads
  `foreign` 0 and `recycled, unread` reads 1.
  Red when: the known ids are not joined and the first reads 1, or the start test is gone and the second reads 0.
- **AC10** — When `grep -c 'just before and just after' tools/run-gates/README.md help/measure-legs.md tools/run-gates/measure_legs.py`
  runs, each count is at least 1. `grep -c 'however its caller is stopped' tools/run-gates/README.md tools/run-gates/run-gates.sh`
  gives at least 1 each. `grep '^FLOOR_ASSERTIONS=' tools/run-gates/run-gates.evidence.test.sh tools/run-gates/run-gates.test.sh`
  prints 418 and 635.
  Red when: a text or a floor is left as the reviewed tip has it.
  - figure: the floors are PINNED, 412 and 630 at `1f557695` plus the assertions §7 counts.
- **AC11** — When `measure_legs.py --serial --census-every 2` runs in a scratch repository over a manifest of two
  short legs, it exits 0 and every `foreign` cell of the run's `census.tsv` is a number.
  Red when: a caller of `scan_census_tick` still passes the old arguments, or the worker raises; the cells read
  `unknown`.
  - cost: about 25 s (PINNED, 2026-12-24).

## 7. Gates

`run-gates evidence` · `run-gates canary` · `measure-legs selftest` · `govkit selftest` · `process-monitor census selftest` · `lexicon naming predicates` · `memory hygiene` · `recall floor` · `recall floor arms`

New arm: tools/run-gates/measure_legs.py --selftest · covers AC1 AC7 AC9 · `test_tick_members`; staged by taking out the first job read, then the second, the known ids, the start test, the print, the latch and the catch, one at a time · none, the selftest pins no floor
New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC2 · the three caller-stopped arms; staged by the kill put back in the caller, and the group arm by taking out the `trap` line · FLOOR_ASSERTIONS up by 3
New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC3 · the AC3 loop's `failrows` case; staged by the runner's test weakened to `[ -z "$rc" ]` · FLOOR_ASSERTIONS up by 1
New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC4 · `check_ps_gone` in the two sleep cases; staged by taking the kill line out of the inner shell, where S4 puts it · FLOOR_ASSERTIONS up by 2
New arm: tools/run-gates/run-gates.test.sh · covers AC5 · 13b's bytecode assertion; staged once with the `env=` taken out and once with `-B` in its place · FLOOR_ASSERTIONS up by 1
New arm: tools/run-gates/run-gates.test.sh · covers AC6 · section 17; staged by taking `-B` off each of the three spawns in turn · FLOOR_ASSERTIONS up by 4

What the arms do not check: a `ps` that `kill -9` cannot end; an inner shell that is itself killed; the detached
sampler as the stopped caller, which runs this same function; a real process that ends during a real scan,
since the profiler's arm plants its rows; and a `-B` lost from a spawn that is not the process monitor's. AC8, AC10 and AC11 are
observed by hand, and no arm covers them. The three suites are slow, so their runs are owed until the owner's typed opt-in.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft, from the closing review's seven findings, each fix and each arm's red
  prototyped on node d.
- rev-2 · 2026-12-24 · §4 · under the fold record `2026-12-24-prompt-TOOL-dSteadyBar-12-fold`, folds
  `2026-12-24-build-TOOL-dSteadyBar-12-deviation-17` (editorial): the table cites the `govkit` stub at the line it
  starts on; and `2026-12-24-build-TOOL-dSteadyBar-12-deviation-18` (stricter): section 17's stand-in for an
  absent `timeout` is a stub program on `PATH`, not a function. Two lines of §4 carry their pin beside the
  figure, and no figure, scope item or criterion moves.

## 10. Reuse audit

Every change extends a seam this build already holds: `measure_foreign`, `scan_census_tick` with
`read_job_pids` and `scan_leg_trees`, the evidence suite's AC3 loop with its `ps-sleep` stub and V3's slice, and the
canary's section 13 with section 9's `build_hv_repo`, `run_hv_bar` and sliced `run_leg_reap`. For the bound
itself no existing seam fits: a grep of `tools/`, `skills/` and `.githooks/` for `read -t` finds only
`measure_foreign` and the scratch guard's own test inputs, and `timeout -k` does not run on every host. No reuse
scout record names this unit.

`gotchas.py --for-paths` over the four code files selects `fixture-passes-by-finding-nothing`, which the staged
breaks answer, and `staged-break-substitutes-a-synthetic-value`, which is why `failrows` runs the real `ps`. The
recall query was run and timed out on node d after 150 s (PINNED, 2026-12-24), so it adds no hit.

Recall terms used: measure_foreign census ps orphan kill waiter sampler read_job_pids derive_tick_readings snapshot bytecode PYTHONDONTWRITEBYTECODE process-monitor canary
