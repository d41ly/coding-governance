# TOOL-dSteadyBar-10 — the census bounds its ps read with the shell alone, on every host

**Status:** SPECCED · rev-1 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 10 · closes TOOL-dLinkedLibrary-131

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md) | log | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-11 |
| [2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-11 |

<!-- /gen:spec-records -->

## 1. Goal

The bar's foreign-load census reads `ps -ef` before the first leg dispatches. TOOL-aNamedWedge-2 bounded
that read only where `timeout -k` runs, so on any other host a `ps` that hangs still holds the bar. This
unit bounds the read with the shell's own `read -t`, the same way on every host.

## 2. Scope (IN)

- **S1** — `measure_foreign` in `tools/run-gates/run-gates.sh` runs `ps -ef` in a process substitution
  that reports its pid and then its exit code, and waits for each with `read -t 10`. One path serves
  every host, whatever `CEILINGS_LIVE` reads. Observed by AC1, AC2 and AC5.
- **S2** — A read that breaches kills the `ps` and the shell that waits on it, records `unknown`, and
  never waits for either. Observed by AC1 and AC3.
- **S3** — A `ps` that answers is read as today, and one that fails records `unknown`. Observed by AC2
  and AC4.
- **S4** — The AC3 loop of `tools/run-gates/run-gates.evidence.test.sh` gains one case: the `ps` that
  never answers, on a host whose `timeout` does not run. Observed by AC5.
- **S5** — The comment above `measure_foreign` and the census paragraph of `tools/run-gates/README.md`
  state the bound without the `timeout -k` condition. Observed by AC6.

## 3. Non-goals (OUT)

- The runner's other `ps` reads: `remove_descendants`, `check_residue_gone` and `scan_group`. Each runs
  only on a breach or a retry, and the roster names the census.
- The awk program, the census line's shape, its period and its `NOTE` text. A hung `ps` is a failed `ps`,
  which the note already names.
- Bounding any other command where `timeout -k` does not run. Every declared ceiling stays INERT there.
- Naming the process `ps` hung on, which `tools/process-monitor/owner.py` does.
- A run of the whole suite without the owner's typed opt-in.

### Edges

- **hands-off** external — the unbounded `ps` reads on the runner's breach and retry paths, for an ask of
  their own. A wall breach on a host whose `ps` hangs still waits there.

## 4. Design

### What is left of the ask

| Fact | Where |
|---|---|
| With `CEILINGS_LIVE=1` the read is `timeout -k 1s 10 ps -ef`, into a file | `tools/run-gates/run-gates.sh@f41a8522:4981` |
| With `CEILINGS_LIVE=0` it is a bare `ps -ef`, into the same file | `tools/run-gates/run-gates.sh@f41a8522:4982` |
| `CEILINGS_LIVE` is 0 where a probe of `timeout -k` does not exit 0 | `tools/run-gates/run-gates.sh@f41a8522:1123` |
| The runner takes the first sample itself, before any leg dispatches | `tools/run-gates/run-gates.sh@f41a8522:5023` |
| The evidence suite stages a hung `ps` only on a host whose `timeout` runs | `tools/run-gates/run-gates.evidence.test.sh@2b821615:1287` |

A host with no working `timeout -k` is a supported state: arm 4m of the canary grades it.

### The change

```bash
measure_foreign() {
  local snap="$WORK/census.ps" ts=$EPOCHSECONDS bound=10 pid="" rc=""
  [ -n "${CENSUS_TOKENS:-}" ] || { printf '%s\tunknown\t\n' "$ts"; return 0; }
  { read -rt "$bound" pid && read -rt "$bound" rc; } \
    < <(ps -ef > "$snap" 2>/dev/null & printf '%s\n' "$!"; wait "$!"; printf '%s\n' "$?")
  if [ "$rc" != 0 ]; then
    [ -n "$rc" ] || kill -9 "$!" ${pid:+"$pid"} 2>/dev/null
    printf '%s\tunknown\t\n' "$ts"; : > "$snap" 2>/dev/null; return 0
  fi
  awk ... "$CENSUS_TOKENS" "$snap"     # the program and the truncation after it, unchanged
```

- **Why it cannot hold.** The snapshot goes to the file, so the pipe carries two short lines. `read -t`
  returns at its bound whoever still holds the pipe, and nothing after it waits on the `ps`.
- **The bound** is today's 10 s (PINNED), from TOOL-aNamedWedge-2. The first `read` answers as soon as the
  shell has forked, so a breach costs about one bound, and two only on a host that cannot fork.
- **An empty `rc`** means a breach, and only then is anything killed. `$!` is the substitution's own shell
  and `pid` the `ps` it started. A non-empty, non-zero `rc` is a `ps` that failed by itself.
- **The dispatcher.** A process substitution is no job, so `live()` does not count it. Bash 5.3 can
  return its status from the reader's `wait -n`, whose result the loop discards before it counts again.
- **The credential rule stands.** `census.ps` is truncated on both paths, and the pipe carries no row.

### Readings behind the choice

All on node d, bash 5.3.9, with a stub `ps` that starts a `sleep` child and waits (PINNED 2026-12-23).
"No timeout" is a `timeout` stub that exits 127.

| Function | `ps` | Host | Reading |
|---|---|---|---|
| BASE | hangs | no timeout | killed by the probe's outer 25 s bound (PINNED), no line printed |
| this unit | hangs | either | `unknown` in 10 s (PINNED), and the `ps` is gone |
| this unit | real | either | a number, at once |
| this unit | exits 1 | no timeout | `unknown`, at once |
| `timeout -k` in every mode | real | no timeout | `unknown`, though the `ps` is healthy |

A whole fixture bar of two legs, with the hung `ps` and no timeout, took 13 s (PINNED) with this change.
With the BASE runner it took 63 s (PINNED): the stub's whole life, set to 60 s, and the bar's own time.

### The function probe

Run from the repository root in Git Bash. `PS` is `hang`, `real` or `fail`, and `TO` is `none` or `host`:

```bash
d=$(cygpath -u "$TEMP")/sb10; rm -rf "$d"; mkdir -p "$d/bin"; printf 'fx/none.sh\n' > "$d/tokens"
[ "$PS" = hang ] && printf '#!/bin/sh\necho "UID PID PPID CMD"; echo $$ > "%s/self"; sleep 40 & echo $! > "%s/kid"; wait\n' "$d" "$d" > "$d/bin/ps"
[ "$PS" = fail ] && printf '#!/bin/sh\nexit 1\n' > "$d/bin/ps"
[ "$TO" = none ] && printf '#!/bin/sh\nexit 127\n' > "$d/bin/timeout"
chmod +x "$d"/bin/* 2>/dev/null; outer=$(command -v timeout)
sed -n '/^measure_foreign() {/,/^}/p' tools/run-gates/run-gates.sh > "$d/fn.sh"; s=$SECONDS
WORK=$d CENSUS_TOKENS=$d/tokens CEILINGS_LIVE=$([ "$TO" = none ] && echo 0 || echo 1) PATH="$d/bin:$PATH" \
  "$outer" -k 1s 25 bash -c '. "$1"; measure_foreign' _ "$d/fn.sh" > "$d/out"; echo "rc=$? took=$((SECONDS - s))s"
cat -A "$d/out"; echo "left in census.ps: $(wc -c < "$d/census.ps")"; sleep 1
[ ! -f "$d/self" ] || { kill -0 "$(cat "$d/self")" 2>/dev/null && echo "ps alive" || echo "ps gone"; kill "$(cat "$d/kid")" 2>/dev/null; }
```

### The arm

The loop at AC3 runs the whole runner over a two-leg fixture once per stub directory. The new case,
`sleep-notimeout`, is a directory holding the `ps-sleep` stub and a `timeout` that exits 127. It takes the
loop's existing assertion, every leg `unknown` and the stub-free verdict, and the wall assertion the
`sleep` case has. The wall assertion's condition widens to both cases, and so does the kill of the pids
the stub logged. The V3 arm slices the function and keeps its two cases; it stops setting `CEILINGS_LIVE`,
which the function no longer reads.

`FLOOR_ASSERTIONS` rises by the two assertions the case adds. It reads 410 at the base (PINNED at
`e0f261ed`), and the builder re-derives it, because earlier units of this build edit the same suite.

### Inventory

This unit mints no function, file or knob. `sleep-notimeout` is a value of the loop's own list, and
`bound`, `pid` and `rc` are locals, which no naming cell grades.

### Files touched (estimate)

- `tools/run-gates/run-gates.sh`
- `tools/run-gates/run-gates.evidence.test.sh`
- `tools/run-gates/README.md`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp: the manifest watches the runner

### Rollout

One commit and no knob. A host whose `timeout -k` runs keeps its readings and its bound.

### Alternatives rejected

- **`timeout -k 1s 10 ps -ef` in every mode.** It is the shorter edit. The last row of the readings
  rejects it: a host with no `timeout` would read `unknown` from a healthy `ps`, and the ask wants
  `unknown` on a breach.
- **Keeping the `timeout` branch and adding this one beside it.** Two mechanisms for one bound, and the
  one adopters without `timeout` run would be the one gov's hosts never do.
- **A background `ps` polled with `kill -0` and `sleep`.** Each poll is a spawn, on the platform where
  spawns are dear.
- **A snapshot helper for all three `ps -ef` sites.** The two others are outside the roster's unit. The
  next unit to bound one extracts it.

## 5. Production-readiness checklist

- security — no new write path. A `ps -ef` row can carry a credential, so the snapshot stays in the run's
  private `$WORK` file, truncated on both paths, and the new pipe carries a pid and an exit code.
- perf / scale — one spawn fewer per sample where `timeout` ran, and one more fork. The period is unchanged.
- error / empty / loading states — a failed `ps`, a breach and a substitution that never starts all read
  `unknown`, never `0`.
- observability — the first sample's `NOTE` and the legs' `foreign` field, both unchanged.
- risks — an edit to `run-gates.sh` reads every red OWN at the bar, so the landing is the owner's. A `ps`
  that not even `kill -9` ends stays behind, one per sample, and holds nothing.
- testing — §6 by probe, and the arm of §7 at the close.
- migration — N/A — the census file and the leg rows keep their shape.
- user docs — `tools/run-gates/README.md`, by S5. No page under `help/` names the census's bound.

## 6. Acceptance criteria

- **AC1** — When the §4 function probe runs with `PS=hang TO=none`, it prints one
  `<epoch>^Iunknown^I$` line, `rc=0`, `took=` under 15 s (PINNED) and `left in census.ps: 0`.
  Red when: `measure_foreign` is the BASE text; the outer bound fires and it prints `rc=124`.
  - figure: 15 s is the 10 s bound and a margin, PINNED.
- **AC2** — When the probe runs with `PS=real`, once with `TO=none` and once with `TO=host`, the line's
  second field is a number both times.
  Red when: the read depends on a working `timeout`; the `TO=none` run prints `unknown`.
- **AC3** — When the probe runs with `PS=hang`, with either `TO`, its last line reads `ps gone`.
  Red when: the breach path kills the waiting shell alone, and the line reads `ps alive`.
- **AC4** — When the probe runs with `PS=fail TO=none`, it prints `unknown` with `took=` under 5 s (PINNED).
  Red when: the exit code is not read, and an empty snapshot goes to awk as a census.
- **AC5** — When an excerpt of the evidence suite, its `rec_*` helpers and the AC3 block, runs with the
  `sleep-notimeout` case, both of that case's assertions print `ok`.
  Red when: the fixture holds the BASE runner; the run lasts the stub's 300 s (PINNED) and the wall assertion fails.
  - cost: about 15 s (PINNED) for the case, and the stub's whole life for its red half.
  - fixture: a short folder under `%TEMP%`; the excerpt leaves out the suite's opt-in call.
- **AC6** — When `grep -n -A2 'census.ps' tools/run-gates/README.md` runs, the paragraph names the
  census's bound with no `timeout -k` condition, and `grep -c 'three where ceilings are live' tools/run-gates/run-gates.sh`
  prints 0.
  Red when: either text is left as BASE has it.

## 7. Gates

`run-gates evidence` · `run-gates canary` · `govkit selftest` · `memory hygiene` · `lexicon naming predicates` · `recall floor` · `recall floor arms`

New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC1 AC5 · the AC3 loop's `sleep-notimeout` case, red over the BASE runner · FLOOR_ASSERTIONS up by 2

What the arm does not check: a sampler tick after the first sample, the runner's other `ps` reads, and a
`ps` that `kill -9` cannot end. Both suites are slow, so their runs are owed until the owner's typed
opt-in.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, the hold reproduced and the change prototyped on node d.

## 10. Reuse audit

The seam extended is `measure_foreign` itself, with the `census.ps` file and the `unknown` path
TOOL-aNamedWedge-2 built, and that unit's hung-`ps` stub in the evidence suite. The stub that takes
`timeout` away is arm 4m's of the canary. No existing seam fits the bound: a search of the runner for
`read -t` and for `timeout -k` found only bounds that are off where `timeout` does not run. No reuse scout
record exists for this build at the time of writing.

The recall query's first hits are the ask and TOOL-aNamedWedge-2, whose spec put the unbounded branch out
of its scope in so many words. `gotchas.py --for-paths` selects `bounded-through-a-pipe-is-unbounded`: the
rows go to a file, and the pipe that remains is read under `read -t`, never by a command substitution.

Recall terms used: measure_foreign CEILINGS_LIVE census ps wedged timeout unknown policy presets budgets fixture kit-copy reader-refused
