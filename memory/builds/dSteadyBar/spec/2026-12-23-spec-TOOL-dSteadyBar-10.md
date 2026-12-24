# TOOL-dSteadyBar-10 — the census bounds its ps read with the shell alone, on every host

**Status:** CLOSED · rev-4 · 2026-12-24 · node d · Tier-2 · base e0f261ed · streams tooling · order 10 · closes TOOL-dLinkedLibrary-131 · ratified 2026-12-23

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md) | log | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md](../build/2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-24-build-TOOL-dSteadyBar-10-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dSteadyBar-10-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-dSteadyBar-10-deviation-16.md](../build/2026-12-24-build-TOOL-dSteadyBar-10-deviation-16.md) | deviation | — |
| [2026-12-24-build-TOOL-dSteadyBar-10-widen-5.md](../build/2026-12-24-build-TOOL-dSteadyBar-10-widen-5.md) | widen | — |
| [2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-11 |
| [2026-12-23-prompt-TOOL-dSteadyBar-10-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-10-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyBar-10-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-10-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyBar-10-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-10-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyBar-10-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-10-4-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyBar-10-revision-2.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-10-revision-2.md) | research | — |
| [2026-12-23-prompt-TOOL-dSteadyBar-10-revision.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-10-revision.md) | research | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-10-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-10-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-10-3-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-10-3-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-10-fold.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-10-fold.md) | research | — |
| [2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md](../reviews/2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md) | diff-review | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-11 |

<!-- /gen:spec-records -->

## 1. Goal

The bar's foreign-load census reads `ps -ef` before the first leg dispatches. TOOL-aNamedWedge-2 bounded
that read only where `timeout -k` runs, so on any other host a `ps` that hangs still holds the bar. This
unit bounds the read with the shell's own `read -t`, the same way on every host.

It also closes a gap TOOL-dSteadyBar-1 left. Under `GATE_SELFTESTS=changed` the runner starts
`govkit.py` as a child that may write bytecode, so in a tree that does not ignore `__pycache__/` the
runner moves the tree it grades and exits 3.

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
- **S6** — The selection program of `GATE_SELFTESTS=changed`, in `tools/run-gates/run-gates.sh`, starts its
  `govkit.py shipped` child with `PYTHONDONTWRITEBYTECODE` set to 1 in that child's environment, in place
  of the `-B` rev-2 named. Whatever the child starts inherits it, so neither writes bytecode into the tree
  the bar grades. No leg inherits it. Observed by AC7.
- **S7** — The exit 3 paragraph of `tools/run-gates/README.md` says the runner writes no bytecode into the
  tree from its start fingerprint on. With S6 that sentence holds as it stands in every mode. It is left
  unedited, and it names no exception. Observed by AC7.

## 3. Non-goals (OUT)

- The runner's other `ps` reads: `remove_descendants`, `check_residue_gone` and `scan_group`. Each runs
  only on a breach or a retry, and the roster names the census.
- The awk program, the census line's shape, its period and its `NOTE` text. A hung `ps` is a failed `ps`,
  which the note already names.
- Bounding any other command where `timeout -k` does not run. Every declared ceiling stays INERT there.
- Naming the process `ps` hung on, which `tools/process-monitor/owner.py` does.
- A run of the whole suite without the owner's typed opt-in.
- An edit to `tools/govkit/` or `tools/runtime/`, whose programs write the bytecode F1 describes.
- An exported `PYTHONDONTWRITEBYTECODE`. Each leg would inherit it, and a leg's own write is a move the
  fingerprint must still see.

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
| The evidence suite stages a hung `ps` only on a host whose `timeout` runs | `tools/run-gates/run-gates.evidence.test.sh@49894488:1289` |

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

Run from the repository root in Git Bash. `PS` is `hang`, `real` or `fail`, and `TO` is `none` or `host`.
The `fail` stub prints the real rows before its exit 1, so that only the exit code tells it from a census:

```bash
d=$(cygpath -u "$TEMP")/sb10; rm -rf "$d"; mkdir -p "$d/bin"; printf 'fx/none.sh\n' > "$d/tokens"
[ "$PS" = hang ] && printf '#!/bin/sh\necho "UID PID PPID CMD"; echo $$ > "%s/self"; sleep 40 & echo $! > "%s/kid"; wait\n' "$d" "$d" > "$d/bin/ps"
[ "$PS" = fail ] && printf '#!/bin/sh\n"%s" "$@"\nexit 1\n' "$(command -v ps)" > "$d/bin/ps"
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

`FLOOR_ASSERTIONS` rises by the two assertions the case adds. It reads 410 at the tip (PINNED at
`5f93fab650`), as it did at the base: the passes of TOOL-dSteadyBar-1 and TOOL-dSteadyBar-3 over this
suite are committed, and neither moved it. The AC3 loop and the V3 arm read there as this section says.

### Why one spec holds both changes

The bytecode gap is TOOL-dSteadyBar-1's, and that unit is CLOSED, so its spec takes no new work. Both
changes concern the runner and its README, and this unit already edits both. The second is one
subprocess call, so a unit of its own would cost a second landing of the runner for one variable.

### The bytecode child

| Fact | Where |
|---|---|
| The selection program starts the child with no `-B` and no `env` | `tools/run-gates/run-gates.sh@ceb769591f:3519` |
| It starts it twice, once with `--epoch`, from one argv | `tools/run-gates/run-gates.sh@ceb769591f:3518` |
| It imports `subprocess` and `sys`, and not `os` | `tools/run-gates/run-gates.sh@ceb769591f:3491` |
| The README sentence S7 names | `tools/run-gates/README.md`, under its exit code table |

```python
import os, subprocess, sys
...
        p = subprocess.run([sys.executable, gk, "shipped", *extra], capture_output=True, text=True,
                           encoding="utf-8", errors="replace",
                           env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
```

- **Why the variable and not `-B`.** `-B` binds the interpreter it is given to, and no program that
  interpreter starts. The real `govkit.py shipped` starts one: `resolve_skill_home` in
  `tools/govkit/upgrade_steps.py` runs `tools/runtime/harness.py`, which imports its siblings. The
  variable is in the environment that program inherits. F1 holds the owner's pick.
- **Why no leg sees it.** `env` is a copy handed to this one call. The runner's shell does not export
  the variable, so a leg that writes bytecode still moves the tree, as the README says.
- **The quoting.** The program is a single-quoted shell string, so the edit adds no apostrophe.

The probe below ran on node d, Python 3.15.2 (PINNED 2026-12-23). The last column is the real
`govkit.py shipped` of this repository, its cache sent to a scratch folder by `PYTHONPYCACHEPREFIX`, and
counts the bytecode files of repository modules.

| Child started with | stub, `GRAND` empty | stub, `GRAND=1` | real govkit |
|---|---|---|---|
| nothing, the runner at `5f93fab650` | exit 3, `sib` untracked | exit 3, `sib` and `far` untracked | 8 files (PINNED) |
| `-B` | exit 0, tree clean | exit 3, `far` untracked | 7 files (PINNED), all under `tools/runtime/` |
| the variable in its `env`, this unit | exit 0, tree clean | exit 0, tree clean | none |

### The bytecode probe

Saved to a scratch file and run from the repository root in Git Bash, with `RUNNER` the path of the runner to
grade. `GRAND=1` makes the stub start a second program that imports a module of its own. The one leg
passes only where `PYTHONDONTWRITEBYTECODE` did not reach it.

```bash
R=$(cygpath -u "$TEMP")/sb10c; rm -rf "$R"; K=$R/tools; mkdir -p "$K/run-gates" "$K/govkit" "$R/fx"
cp tools/run-gates/gate-profiles.txt tools/run-gates/gate-fingerprint.sh "$K/run-gates/"; cp "$RUNNER" "$K/run-gates/run-gates.sh"
printf 'import sib\n' > "$K/govkit/govkit.py"; printf 'X = 1\n' > "$K/govkit/sib.py"
printf '[ -z "${PYTHONDONTWRITEBYTECODE:-}" ]\n' > "$R/fx/ok.sh"
[ -z "${GRAND:-}" ] || { printf 'import subprocess, sys\nsubprocess.run([sys.executable, __file__.replace("govkit.py", "kid.py")])\n' >> "$K/govkit/govkit.py"
  printf 'import far\n' > "$K/govkit/kid.py"; printf 'X = 1\n' > "$K/govkit/far.py"; }
printf '[{"name": "ok", "argv": ["bash", "fx/ok.sh"]}]\n' > "$K/gate-legs.json"
export GIT_CONFIG_GLOBAL=/dev/null; unset PYTHONDONTWRITEBYTECODE PYTHONPYCACHEPREFIX; cd "$R" || exit 2
{ git init -q -b main . && git add -A && git -c user.name=f -c user.email=f@f commit -qm base; } 2>/dev/null
env GATE_FULL=1 GATE_BASE= GATE_REUSE= GATE_RUN_ID= GATE_LEGS= GATE_PROFILES= GATE_PROFILE=minimal GATE_TURNSTILE=0 \
  GATE_SELFTESTS=changed bash tools/run-gates/run-gates.sh > .git/out 2>&1; echo "rc=$?"
grep '^gates \|slot point' .git/out; git status --porcelain --untracked-files=all
```

### Inventory

This unit mints no function, file or knob. `sleep-notimeout` is a value of the loop's own list, and
`bound`, `pid` and `rc` are locals, which no naming cell grades.

### Files touched (estimate)

- `tools/run-gates/run-gates.sh`, the census function and its comment, and `PYTHONDONTWRITEBYTECODE` in the
  environment of the selection's govkit child, in place of the `-B` rev-2 named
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
  With S6 the `govkit.py` child and what it starts read a warm cache and never warm one, in the `changed`
  mode alone.
- error / empty / loading states — a failed `ps`, a breach and a substitution that never starts all read
  `unknown`, never `0`.
- observability — the first sample's `NOTE` and the legs' `foreign` field, both unchanged.
- risks — an edit to `run-gates.sh` reads every red OWN at the bar, so the landing is the owner's. A `ps`
  that not even `kill -9` ends stays behind, one per sample, and holds nothing.
- testing — §6 by probe, and the arm of §7 at the close.
- migration — N/A — the census file and the leg rows keep their shape.
- user docs — `tools/run-gates/README.md`, by S5 and S7. No page under `help/` names the census's
  bound or the runner's bytecode.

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
- **AC4** — When the probe runs with `PS=fail TO=none`, whose `ps` prints the real rows and then exits 1, it
  prints `unknown` with `took=` under 5 s (PINNED).
  Red when: the exit code is not read, and the rows go to awk as a census; the second field is a number.
  - fixture: the rows are what makes the red visible. Over an empty snapshot awk finds no `PID` column and
    prints `unknown` whether the exit code is read or not.
- **AC5** — When an excerpt of the evidence suite, its `rec_*` helpers and the AC3 block, runs with the
  `sleep-notimeout` case, both of that case's assertions print `ok`.
  Red when: the fixture holds the BASE runner; the run lasts the stub's 300 s (PINNED) and the wall assertion fails.
  - cost: about 15 s (PINNED) for the case, and the stub's whole life for its red half.
  - fixture: a short folder under `%TEMP%`; the excerpt leaves out the suite's opt-in call.
- **AC6** — When `grep -n -A2 'census.ps' tools/run-gates/README.md` runs, the paragraph names the
  census's bound with no `timeout -k` condition, and `grep -c 'three where ceilings are live' tools/run-gates/run-gates.sh`
  prints 0.
  Red when: either text is left as BASE has it.
- **AC7** — When the §4 bytecode probe runs with this unit's runner as `RUNNER`, once with `GRAND` empty and
  once with `GRAND=1`, it prints `rc=0`, the `slot point.flow.version · filled` line, `gates GREEN`, and no
  `.pyc` row both times.
  Red when: `RUNNER` is the runner at `5f93fab650`; it prints `rc=3`, `gates TREE MOVED` and one
  untracked `.pyc` row naming `sib`, and with `GRAND=1` a second naming `far`. A child given `-B` alone
  reds the `GRAND=1` run, and a variable exported to the legs prints `rc=1` and `gates RED`.
  - fixture: `govkit` is a stub importing one sibling, and no ignore file exists. The probe unsets
    `PYTHONDONTWRITEBYTECODE`, since a session that exports it reads green over any runner.

## 7. Gates

`run-gates evidence` · `run-gates canary` · `govkit selftest` · `memory hygiene` · `lexicon naming predicates` · `recall floor` · `recall floor arms`

New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC1 AC5 · the AC3 loop's `sleep-notimeout` case, red over the BASE runner · FLOOR_ASSERTIONS up by 2

What the arm does not check: a sampler tick after the first sample, the runner's other `ps` reads, and a
`ps` that `kill -9` cannot end. No arm covers AC7: the `govkit` stub of the canary's section 13 imports
no sibling, so that suite reads the same with S6 and without it. Both suites are slow, so their runs
are owed until the owner's typed opt-in.

## 8. Open questions

- **F1 — Does the selection's child also stop the bytecode of the program it starts in its turn?**
  With `-B` alone, the real `govkit.py shipped` still leaves bytecode under `tools/runtime/`, as §4 reads,
  so in a tree that holds govkit and that kit and ignores no `__pycache__/`, the mode still exits 3. S6 and
  AC7 as rev-2 wrote them held under either option, and the build brief names `-B`, so the pick was the
  owner's.
  - (a) Give the child `env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}` in place of `-B`. The program
    then imports `os` too. Whatever the child starts inherits it, no leg does, and the README sentence
    holds as it stands. AC7 is then also run with `GRAND=1` and reads the same.
  - (b) Keep `-B` alone, and tighten the README sentence to name what `govkit.py` starts. This repository
    ignores `__pycache__/`, so its own bar is not hit.
  - (c) Add `-B` to the spawn in `tools/govkit/upgrade_steps.py`. It edits a second kit, and the next
    program govkit starts reopens the gap.
  - Recommendation: (a). It closes the gap the deviation records, at the size of (b).

  RESOLVED (owner, 2026-12-23): (a), the environment variable. S6, S7 and AC7 say what it builds.

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, the hold reproduced and the change prototyped on node d.
- rev-2 · 2026-12-23 · §1 · S6 · S7 · §3 · §4 · §5 · AC7 · §7 · §8 F1 · §10 · under the revision record
  `2026-12-23-prompt-TOOL-dSteadyBar-10-revision`, takes the gap of
  `2026-12-23-build-TOOL-dSteadyBar-1-deviation-2`: the `govkit.py` child of the changed selection starts with
  `-B`. The evidence suite's figures are re-read at `5f93fab650`. F1 is new: the child starts a program
  `-B` does not reach. No earlier label or criterion moves.
- rev-3 · 2026-12-23 · S6 · S7 · §4 · §5 · AC7 · §8 F1 · §10 · under the revision record
  `2026-12-23-prompt-TOOL-dSteadyBar-10-revision-2`, F1 is resolved by the owner to option (a): the
  `govkit.py` child takes `PYTHONDONTWRITEBYTECODE` in its environment in place of `-B`, the README sentence
  stands, and AC7 is observed with `GRAND` empty and with `GRAND=1`. The probe's leg now fails where the
  variable reaches it. No label or number moves.
- rev-4 · 2026-12-24 · §4 · §6 AC4 · under the fold record `2026-12-24-prompt-TOOL-dSteadyBar-10-fold`, folds
  `2026-12-24-build-TOOL-dSteadyBar-10-deviation-16` (stricter): AC4 is observed with a `ps` that prints the
  real rows and then exits 1, and the function probe's `fail` stub in §4 does so. The function is as
  designed, and no label or number moves.

## 10. Reuse audit

The seam extended is `measure_foreign` itself, with the `census.ps` file and the `unknown` path
TOOL-aNamedWedge-2 built, and that unit's hung-`ps` stub in the evidence suite. The stub that takes
`timeout` away is arm 4m's of the canary. No existing seam fits the bound: a search of the runner for
`read -t` and for `timeout -k` found only bounds that are off where `timeout` does not run. No reuse scout
record exists for this build at the time of writing.

The recall query's first hits are the ask and TOOL-aNamedWedge-2, whose spec put the unbounded branch out
of its scope in so many words. `gotchas.py --for-paths` selects `bounded-through-a-pipe-is-unbounded`: the
rows go to a file, and the pipe that remains is read under `read -t`, never by a command substitution.

For S6 the seam extended is the selection program's own subprocess call, with the child environment
`tools/run-gates/py_reads.py@e32ab18666:926` already spells for its spawns, and the fixture shape of the
canary's section 13. A grep of `tools/` and `skills/` finds no second caller that spells this argv. The class
`inherited-env-retargets-a-check` applies: AC7's probe unsets the variable.

Recall terms used: measure_foreign CEILINGS_LIVE census ps wedged timeout unknown policy presets budgets fixture kit-copy reader-refused
