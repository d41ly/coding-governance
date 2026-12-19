# TOOL-aNamedWedge-2 — a timed-out Git Bash read names the msys pid it hung on, and the census bounds its ps through a file

**Status:** CLOSED · rev-1 · 2026-12-16 · node a · Tier-2 · base cbfe5ed8 · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-16-build-TOOL-aNamedWedge-2-1-acceptance-ledger.md](../build/2026-12-16-build-TOOL-aNamedWedge-2-1-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-aNamedWedge-2-override-2.md](../build/2026-12-16-build-TOOL-aNamedWedge-2-override-2.md) | override | — |
| [2026-12-16-build-TOOL-aNamedWedge-2-widen-1.md](../build/2026-12-16-build-TOOL-aNamedWedge-2-widen-1.md) | widen | — |
| [2026-12-17-build-TOOL-aNamedWedge-2-deviation-21.md](../build/2026-12-17-build-TOOL-aNamedWedge-2-deviation-21.md) | deviation | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-1-brief.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-1-brief.md) | research | TOOL-aNamedWedge-1 |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-1-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-1-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-10-reviewer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-10-reviewer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-11-reviewer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-11-reviewer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-12-reviewer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-12-reviewer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-13-reviewer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-13-reviewer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-14-reviewer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-14-reviewer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-15-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-15-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-16-skeptic.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-16-skeptic.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-17-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-17-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-18-builder.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-18-builder.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-19-builder.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-19-builder.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-2-spec-writer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-2-spec-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-20-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-20-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-21-reviewer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-21-reviewer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-22-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-22-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-23-skeptic.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-23-skeptic.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-24-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-24-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-25-builder.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-25-builder.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-26-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-26-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-27-reviewer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-27-reviewer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-3-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-3-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-4-builder.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-4-builder.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-5-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-5-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-6-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-6-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-7-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-7-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-8-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-8-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-9-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-9-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-fix-brief.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-fix-brief.md) | research | — |
| [2026-12-16-prompt-TOOL-aNamedWedge-2-refix-brief.md](../prompts/2026-12-16-prompt-TOOL-aNamedWedge-2-refix-brief.md) | research | — |
| [2026-12-16-review-TOOL-aNamedWedge-1-closing-diff.md](../reviews/2026-12-16-review-TOOL-aNamedWedge-1-closing-diff.md) | diff-review | TOOL-aNamedWedge-1 |

<!-- /gen:spec-records -->

## 1. Goal

On node a on 2026-12-15, one wedged process blinded the process monitor's Git Bash read. The read
named no pid, and the bar's census `ps -ef` hung with it, blocking a landing for about 18 hours. A
timed-out read now names the msys pid of the row it hung on, and says whether that pid is wedged or
the host was only slow. The census reads `ps -ef` through a file, bounded where `timeout -k` runs, so
a `ps` that hangs records `unknown` instead of holding the bar. This is the ask
TOOL-dLinkedLibrary-131.

## 2. Scope (IN)

- **S1** — `MSYS_BODY` in `tools/process-monitor/owner.py` prints a row's first four fields, the
  record mark, msys pid, winpid, ppid and sid, BEFORE the `status` read, and the SigIgn mask after it.
  A whole row's bytes stay identical, so `parse_msys_identities` is unchanged. Observed by AC3.
- **S2** — `run_shell` keeps a timed-out read's partial stdout on its refusal, as `text`, and marks
  that refusal `timed_out`. Observed by AC1 and AC2.
- **S3** — `read_msys_identities`, on a timed-out start, takes the in-flight row's msys pid from the
  partial text's unterminated tail, runs the bounded probe `MSYS_PROBE` of that pid's `status` and
  `environ`, and raises a refusal naming the pid: wedged when the probe also times out, not wedged
  when it answers. With no row in flight the refusal is today's text. The read stays blind. Observed
  by AC1, AC2 and AC4.
- **S4** — `measure_foreign` in `tools/run-gates/run-gates.sh` writes `ps -ef` to `$WORK/census.ps`,
  through `timeout -k 1s 10` where `CEILINGS_LIVE=1`. It records `unknown` on any non-zero exit,
  reads the file with awk, and truncates it with a builtin. Observed by AC5 and AC6.
- **S5** — The process-monitor census selftest gains the arm
  `test_a_hung_shell_read_names_its_msys_pid`, and the run-gates evidence suite's AC3 loop gains a
  sleeping `ps` stub. Observed by AC1, AC2, AC3, AC4 and AC5.
- **S6** — `help/process-cleanup.md` names the wedged-pid reason, and `tools/run-gates/README.md`
  names the census's 10 s bound and its `census.ps` file. Observed by AC7. (PINNED)
- **S7** — The `process-monitor census selftest` row of `tools/run-gates/selftest-budgets.txt` is
  re-declared for the new arm's cost. Observed by AC8.

## 3. Non-goals (OUT)

- TOOL-dLinkedLibrary-129, a stopped bar that leaves its tree alive.
- TOOL-dLinkedLibrary-130, gates-green routing a wedged host's timeouts as OWN.
- Killing or reaping the wedged process. The probe's own shell is ended by its job; the pid it
  names is never signalled.
- Skipping the wedged pid and resuming the walk past it to un-blind the read. The read stays blind.
- Any new gate leg.
- Landing dLinkedLibrary.
- The other unbounded `ps` sites in `run-gates.sh`: `remove_descendants`, `check_residue_gone` and
  the `ps -W` winpid read. Each runs only on a breach, a retry or an adopted process monitor.
- Bounding `ps` where `CEILINGS_LIVE=0`. That branch still writes through the file, unbounded, as
  every other ceiling in the file is inert there.
- Changing the census's `run-gates: NOTE` text. A hung `ps` is a failed `ps`, which the note names.

### Edges

none

## 4. Design

### The read side (S1 to S3)

Today the row's single `printf` follows the `status` loop
(`tools/process-monitor/owner.py@a75a7b4f:464` and `:465`), so a read that hangs in `status` prints
nothing for that row. A read that hangs in `environ` prints the row's first six fields
(`tools/process-monitor/owner.py@a75a7b4f:466`). Either way `run_shell` discards the output on a
timeout (`tools/process-monitor/owner.py@a75a7b4f:518` to `:522`) and raises
`<bash>: did not answer within <bound>s`, which reaches stderr as `owner: BLIND — git-bash: …`
(`tools/process-monitor/owner.py@a75a7b4f:1068`).

**S1.** Split the row's `printf` in two:

```bash
printf 'r\037%s\037%s\037%s\037%s' "${d#/proc/}" "$w" "$p" "$s"
while read -r a b; do [[ $a == SigIgn: ]] && g=$b; done <"$d/status"
printf '\037%s' "$g"
mapfile -d '' -t t <"$d/environ"
```

The bytes of a whole row are unchanged. A start that a hangup ends inside `status` leaves a
five-field tail. `extract_msys_rows` completes only a six-field tail
(`tools/process-monitor/owner.py@a75a7b4f:594`), so that row is dropped and the next start walks it
again. That is today's outcome for a death there, so `extract_msys_rows` is unchanged. The comment
above `MSYS_BODY` is rewritten to say where each part prints.

**S2.** In `run_shell`'s `TimeoutExpired` arm, after the job handle closes, keep what
`proc.communicate()` returns. CPython keeps output read before a timeout for the retried call. The
refusal carries `text` (decoded as the exit arm decodes it) and `timed_out = True`, beside the
`exit` and `text` the exit arm already sets (`tools/process-monitor/owner.py@a75a7b4f:524` to
`:526`). The message is unchanged.

**S3.** In `read_msys_identities`, a refusal with `timed_out` set is handled before the hangup test:

1. The tail is the text after the last `\x1e`, split on `\x1f`. The in-flight pid is its second
   field when the first is `r`, the tail has five or six fields and the pid is digits; else none.
   A hang before a row's first `printf` leaves an empty tail, so no pid is named rather than the
   previous row's.
2. With no in-flight pid, re-raise the refusal unchanged.
3. Else run `run_shell([bash, "-c", MSYS_PROBE, "owner", pid], SHELL_BOUND_S)`. `MSYS_PROBE` is a
   new module constant:

   ```bash
   trap '' HUP
   while read -r _; do :; done <"/proc/$1/status"
   mapfile -d '' -t t <"/proc/$1/environ"
   ```

   It prints nothing, so no environment value can reach the refusal.
4. A probe refusal with `timed_out` set raises
   `<bash>: did not answer within <bound>s on msys pid <pid>, which is wedged: a probe of its status
   and environ did not answer within <bound>s either`.
5. Any other probe outcome, a clean exit or a non-zero exit for a pid that has gone, raises
   `<bash>: did not answer within <bound>s on msys pid <pid>, which is not wedged: a probe of its
   status and environ answered, so the host was slow`.

The probe reuses `SHELL_BOUND_S` (`tools/process-monitor/owner.py@a75a7b4f:73`): "wedged" then means
the pid failed the same bound the read failed. A timed-out read costs at most one more bound, and
only on that refusal path.

### The census side (S4)

Today `measure_foreign` takes `snap=$(ps -ef)` through a pipe
(`tools/run-gates/run-gates.sh@4b3a3a20:4931`). A `ps` that hangs holds the runner's first sample,
taken before the first leg dispatches, and a killed `ps` whose child keeps the pipe open still holds
it. The new body:

```bash
measure_foreign() {
  local snap="$WORK/census.ps" ts=$EPOCHSECONDS
  [ -n "${CENSUS_TOKENS:-}" ] || { printf '%s\tunknown\t\n' "$ts"; return 0; }
  if [ "${CEILINGS_LIVE:-0}" = 1 ]; then timeout -k 1s 10 ps -ef > "$snap" 2>/dev/null
  else ps -ef > "$snap" 2>/dev/null; fi \
    || { printf '%s\tunknown\t\n' "$ts"; : > "$snap" 2>/dev/null; return 0; }
  awk -v me="$$" -v ts="$ts" '<the program, unchanged>' "$CENSUS_TOKENS" "$snap"
  : > "$snap" 2>/dev/null
}
```

The awk program is unchanged. Its second operand moves from `-` with a here-string to the file. The
file sits beside `$CENSUS_TOKENS`, which already lives in `$WORK`
(`tools/run-gates/run-gates.sh@4b3a3a20:3364`), and `cleanup` removes `$WORK`
(`tools/run-gates/run-gates.sh@4b3a3a20:2797`). The runner's first sample and the sampler's ticks
run in sequence, never at once (`tools/run-gates/run-gates.sh@4b3a3a20:4972` and `:4988`), so one
file serves both. The gate on `CEILINGS_LIVE` copies the reap call's
(`tools/run-gates/run-gates.sh@4b3a3a20:2550` and `:2551`). The comment above the function moves
from "Two spawns" to three where ceilings are live.

**The bound is 10 s, DERIVED.** A `ps -ef` walk is recorded at 0.4 to 3.2 s
(`tools/run-gates/run-gates.sh@4b3a3a20:1377`), and the capability probe on the `timeout -k` binary
already runs at 10 s (`tools/run-gates/run-gates.sh@4b3a3a20:1115`). A false `unknown` costs one (PINNED)
sample that derive-ceilings sets aside and moves no verdict, while a long bound holds the bar's first
dispatch for its whole length.

### The arms (S5)

**`test_a_hung_shell_read_names_its_msys_pid`** sits beside `test_a_shell_read_survives_sighup` in
`tools/process-monitor/selftest.py`. It uses the same `BASH_ENV` rc seam, saves and restores
`owner._SHELL` and `BASH_ENV`, and sets `owner.SHELL_BOUND_S = 3` under `try`/`finally`. The rc
acts in the read's body alone, matched on `*'/proc/[0-9]'*` as today
(`tools/process-monitor/selftest.py@88271f63:1918`). In that body it shadows a builtin, logs row 2's
`${d#/proc/}` to a file, and runs `/usr/bin/sleep 60` there. For the probe it matches `*'/proc/$1/'*`
and either sleeps 60 s first or does nothing. Four cases, one `check`: (PINNED)

| Case | Row 2 hangs in | Probe | Want in the refusal |
|---|---|---|---|
| environ-wedged | `mapfile`, its environ read | sleeps | `msys pid <logged>, which is wedged` |
| environ-slow | `mapfile` | answers | `msys pid <logged>, which is not wedged` |
| status-wedged | `read` called as `read -r a b`, its status loop | sleeps | `msys pid <logged>, which is wedged` |
| before-row | `read` called as `read -r w`, its winpid read | not run | `did not answer within 3s`, and no `msys pid` |

The before-row case is the control for step 1 of S3: row 1 is whole, and the in-flight pid must not
fall back to it.

**The evidence arm.** The AC3 loop (`tools/run-gates/run-gates.evidence.test.sh@5e9e2915:1265` to
`:1285`) gains `sleep` beside `fail`, `nocol` and `noself`. Its stub answers `-ef` by starting
`sleep 300` in the background, appending that pid to a file and `wait`-ing, and exits 1 on any other
argument. The child holding the descriptor is the shape a killed `ps` leaves behind. The iteration
runs the existing assertion, legs `unknown` and the verdict the stub-free one. For `sleep` alone, a
second assertion requires the run's wall seconds, timed by `date +%s` around `rec_run`, to be under
120. The arm kills every pid its stub logged. `FLOOR_ASSERTIONS` moves from 399 to 401
(`tools/run-gates/run-gates.evidence.test.sh@5e9e2915:371`), a PINNED figure at BASE that the builder
re-derives if the floor has moved.

### The extracted-function probe (AC5 and AC6)

Run from the repo root in Git Bash. `STUB` is `sleep` for AC5 and `real` for AC6:

```bash
d=$(mktemp -d); d=$(cygpath -u "$d" 2>/dev/null || printf '%s' "$d"); mkdir "$d/bin"
printf 'fx/none.sh\n' > "$d/tokens"
[ "$STUB" = sleep ] && printf '#!/bin/sh\ncase "$1" in -ef) sleep 300 & echo $! >> "%s/sleep.pid"; wait ;; *) exit 1 ;; esac\n' "$d" > "$d/bin/ps" && chmod +x "$d/bin/ps"
sed -n '/^measure_foreign() {/,/^}/p' tools/run-gates/run-gates.sh > "$d/fn.sh"
s=$SECONDS; WORK=$d CENSUS_TOKENS=$d/tokens CEILINGS_LIVE=1 PATH="$d/bin:$PATH" \
  timeout 30 bash -c '. "$1"; measure_foreign' _ "$d/fn.sh" | cat -A; echo "rc=${PIPESTATUS[0]} took=$((SECONDS - s))s"
[ -f "$d/sleep.pid" ] && kill $(cat "$d/sleep.pid") 2>/dev/null; ls -l "$d/census.ps"
```

### Inventory

| Identifier | Where | Cell |
|---|---|---|
| `MSYS_PROBE` | `tools/process-monitor/owner.py`, module constant | ungraded: no `py.constant` cell is declared |
| `timed_out` | an attribute set on an `OwnerRefused` instance | ungraded |
| `test_a_hung_shell_read_names_its_msys_pid` | `tools/process-monitor/selftest.py` | `py.function`, which `lexicon.py --suggest` answers OK |
| `census.ps` | a file under the run's `$WORK` | ungraded |

### Alternatives rejected

- **A second constant for the probe's bound.** A shorter bound would label a slow host's probe
  wedged. One bound keeps "wedged" meaning the same thing for the read and its probe.
- **Naming the last whole row's pid.** `extract_msys_rows` returns that pid for the hangup resume.
  It is the wrong pid when the hang sits before the in-flight row's first `printf`, so the before-row
  case pins that no pid is named there.
- **Splitting this unit in two, owner.py and the census.** `doc.build-method#m2-the-spec-set-decompose-detect-classify-act` asks one mechanism per
  spec so a closing diff can tell which half a finding lands on. The brief's owner-confirmed roster
  names one unit for both. The halves write disjoint files, S1 to S3 under
  `tools/process-monitor/` and S4 under `tools/run-gates/`, so a finding still lands on one half.
- **Keeping the pipe and adding `timeout`.** A killed `ps` whose child holds the pipe keeps the
  command substitution waiting, which is the ask's own reason for the file.

### Files touched (estimate)

- `tools/process-monitor/owner.py`
- `tools/process-monitor/selftest.py`
- `tools/run-gates/run-gates.sh`
- `tools/run-gates/run-gates.evidence.test.sh`
- `tools/run-gates/selftest-budgets.txt`
- `tools/run-gates/README.md`
- `help/process-cleanup.md`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp, because its `watch:` line names
  `tools/run-gates/run-gates.sh` (`memory/guides/SESSION-KICKOFF.md@72422bab:7`)

## 5. Production-readiness checklist

- security — The census snapshot now lands on disk, and a `ps -ef` line can carry a credential in its
  command line. It is written under `$WORK`, the runner's private `mktemp -d`, truncated by a builtin
  after each read, and removed with `$WORK` at cleanup. The census line still writes pid and token
  only. `MSYS_PROBE` prints nothing, and the refusal names a pid alone.
- perf / scale — One `timeout` spawn per census sample, at a 60 s period by default. The owner read (PINNED)
  costs up to one more `SHELL_BOUND_S` (20 s) only on a read that already timed out. (PINNED)
- error / empty / loading states — A probe of a pid that has gone exits non-zero and reads as not
  wedged. A missing `$WORK` fails the redirect and records `unknown`. With no row in flight the
  refusal text is today's.
- observability — The new refusal reaches `owner: BLIND — git-bash: …` on stderr and the watcher's
  BLIND reasons. The census keeps its `unknown` fields and its one NOTE.
- risks — An edit to `run-gates.sh` makes every red read OWN under attribution (the brief's
  Limitations). The 10 s bound can read a slow `ps` as `unknown`; that sample is set aside. (PINNED)
- testing — AC1 to AC8, and the two arms on the `New arm:` lines of §7.
- migration — N/A — no stored data changes, and a whole row's bytes are unchanged.
- user docs — S6: one sentence in `help/process-cleanup.md` and one in the census paragraph of
  `tools/run-gates/README.md` (`tools/run-gates/README.md@3a75f58a:1039`).

## 6. Acceptance criteria

The single-arm command below is `ARM`, run from the repo root on a Windows node with a Git Bash:

```
python -c "import sys; sys.path.insert(0, 'tools/process-monitor'); import selftest as s; s.init_owned_tempdir(); s.test_a_hung_shell_read_names_its_msys_pid(); sys.exit(1 if s.FAIL else 0)"
```

- **AC1** — When `ARM` runs, its environ-wedged case reads a refusal holding
  `msys pid <N>, which is wedged`, where `<N>` is the pid the rc logged for row 2.
  Red when: `owner.py` is the BASE blob, checked out by `git checkout cbfe5ed8 -- tools/process-monitor/owner.py`;
  the refusal names no pid.
  cost: about 20 s for the whole arm. (PINNED)
  fixture: the BASH_ENV rc the arm writes; it needs Windows and a Git Bash, and SKIPs elsewhere.
- **AC2** — When `ARM` runs, its environ-slow case reads `msys pid <N>, which is not wedged`.
  Red when: the probe's outcome is not read, so every in-flight pid reads wedged.
- **AC3** — When `ARM` runs, its status-wedged case names row 2's pid as wedged.
  Red when: `MSYS_BODY`'s first `printf` still follows the `status` loop; the tail is empty and no
  pid is named.
- **AC4** — When `ARM` runs, its before-row case reads `did not answer within 3s` and no `msys pid`.
  Red when: the in-flight pid falls back to the last whole row, naming row 1's pid.
- **AC5** — When the §4 extracted-function probe runs with `STUB=sleep`, it prints one
  `<epoch>^Iunknown^I$` line, `rc=0` and `took=` under 15 s, and `census.ps` is empty. (PINNED)
  Red when: `measure_foreign` is BASE's, reading `ps -ef` through a pipe; the outer `timeout 30`
  fires and it prints `rc=124`.
  figure: 15 s is the 10 s bound plus margin, PINNED.
- **AC6** — When the §4 extracted-function probe runs with `STUB=real`, its line's second field is a
  number, not `unknown`.
  Red when: the awk operand stays `-`, so it reads an empty stdin and prints `unknown`.
- **AC7** — When `grep -n "wedged" help/process-cleanup.md` and
  `grep -n "census.ps" tools/run-gates/README.md` run, each prints the sentence S6 adds.
  Red when: either page is left as BASE has it, where each grep counts 0.
- **AC8** — When `grep "^process-monitor census selftest" tools/run-gates/selftest-budgets.txt` runs,
  the row's budget reads 65 and its note names this unit.
  Red when: the row still reads 40 (`tools/run-gates/selftest-budgets.txt@1127ec3c:115`).
  figure: 65 is PINNED, (the worst reading 23 s + the arm's estimated 20 s) x1.5, rounded up; the
  builder re-prices it from the arm's first reading.

## 7. Gates

`process-monitor census selftest` · `run-gates evidence` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `memory hygiene`

New arm: tools/process-monitor/selftest.py · covers AC1 AC2 AC3 AC4 · the BASE owner.py, which names no pid · none
New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC5 · the BASE measure_foreign, whose run outlives 120 s · FLOOR_ASSERTIONS 399 to 401 (PINNED)

What the new checks do not check:

- `test_a_hung_shell_read_names_its_msys_pid` simulates the wedge with `BASH_ENV` hangs. It never
  meets a Cygwin process that ignores the environment request. It SKIPs off Windows and with no Git
  Bash, and a SKIP is not coverage. It does not check a hang in the glob or the `find`, which name no
  row, nor that a "not wedged" pid is healthy beyond answering one probe.
- The evidence arm runs only where `timeout -k` runs. With `CEILINGS_LIVE=0` the stub holds the run
  for its 300 s. It checks the runner's first sample alone, not a sampler tick, and none of the (PINNED)
  other `ps` sites. It asserts a wall bound, not that `timeout` killed the stub.
- The extracted-function probe grades a copy of the function, not its call sites in `arm_census`.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-16 · initial draft.

## 10. Reuse audit

`tools/codebase-map/reuse_lookup.py` ran over the query below. Its shortlist held lexical neighbours
only: `read_text`, `probe` in `check-playbook.test.sh`, `census` in `merge-rows.py`, `run_probe`. None
of them sits on this path. The seams this unit extends were named by reading the code the card's
Reuse field points at. They are `tools/process-monitor/owner.py#run_shell`, its job bound kept,
`tools/process-monitor/owner.py#read_msys_identities` with `MSYS_BODY`, and the `BASH_ENV` rc seam of
`tools/process-monitor/selftest.py#test_a_shell_read_survives_sighup`. On the census side they are
`measure_foreign` in `tools/run-gates/run-gates.sh` and the `CEILINGS_LIVE` gate on `timeout -k` at
the reap call. `tools/memory-recall/query.py` crashed at import, in `tools/playbook/instruction_units.py`'s
dataclass, where `sys.modules` returned None, so recall returned no records.

Recall terms used: reuse_lookup.py "bounded shell read timeout partial stdout msys pid probe wedged census ps"; query.py --terms "read_msys_identities MSYS_BODY run_shell SHELL_BOUND_S blind git-bash measure_foreign CEILINGS_LIVE census unknown timeout wedged"
