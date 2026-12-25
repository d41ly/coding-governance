# TOOL-dTimedGlance-1 — every ps read of the bar runner goes through one bounded read, and an unanswered one is reported as unknown

**Status:** CLOSED · rev-4 · 2026-12-25 · node d · Tier-2 · base 3ee13693 · streams tooling · order 1 · closes TOOL-dLinkedLibrary-133

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dTimedGlance-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dTimedGlance-1-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-dTimedGlance-1-agent-ledger.md](../build/2026-12-24-build-TOOL-dTimedGlance-1-agent-ledger.md) | log | TOOL-dTimedGlance-3 |
| [2026-12-24-build-TOOL-dTimedGlance-1-deviation-1.md](../build/2026-12-24-build-TOOL-dTimedGlance-1-deviation-1.md) | deviation | — |
| [2026-12-24-build-TOOL-dTimedGlance-1-deviation-2.md](../build/2026-12-24-build-TOOL-dTimedGlance-1-deviation-2.md) | deviation | — |
| [2026-12-24-build-TOOL-dTimedGlance-1-deviation-3.md](../build/2026-12-24-build-TOOL-dTimedGlance-1-deviation-3.md) | deviation | — |
| [2026-12-24-build-TOOL-dTimedGlance-1-widen-1.md](../build/2026-12-24-build-TOOL-dTimedGlance-1-widen-1.md) | widen | — |
| [2026-12-25-build-TOOL-dTimedGlance-1-deviation-4.md](../build/2026-12-25-build-TOOL-dTimedGlance-1-deviation-4.md) | deviation | — |
| [2026-12-25-build-TOOL-dTimedGlance-1-deviation-5.md](../build/2026-12-25-build-TOOL-dTimedGlance-1-deviation-5.md) | deviation | — |
| [2026-12-25-build-TOOL-dTimedGlance-1-widen-3.md](../build/2026-12-25-build-TOOL-dTimedGlance-1-widen-3.md) | widen | — |
| [2026-12-24-prompt-TOOL-dTimedGlance-1-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dTimedGlance-1-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dTimedGlance-1-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dTimedGlance-1-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dTimedGlance-1-brief.md](../prompts/2026-12-24-prompt-TOOL-dTimedGlance-1-brief.md) | research | — |
| [2026-12-24-prompt-TOOL-dTimedGlance-1-fold.md](../prompts/2026-12-24-prompt-TOOL-dTimedGlance-1-fold.md) | research | — |
| [2026-12-25-prompt-TOOL-dTimedGlance-1-1-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-1-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dTimedGlance-1-2-spec-writer.md](../prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-2-spec-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dTimedGlance-1-3-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-3-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dTimedGlance-1-4-spec-writer.md](../prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-4-spec-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dTimedGlance-1-5-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-5-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dTimedGlance-1-6-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-6-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dTimedGlance-1-7-builder.md](../prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-7-builder.md) | log | — |
| [2026-12-25-prompt-TOOL-dTimedGlance-1-fold.md](../prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-fold.md) | research | — |
| [2026-12-25-prompt-TOOL-dTimedGlance-1-restore.md](../prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-restore.md) | research | — |
| [2026-12-24-review-TOOL-dTimedGlance-1-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dTimedGlance-1-diff-review-round1.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

A `ps` that never answers must not hold the reap, the retry verdict or the start of a bar. Every `ps` in
`tools/run-gates/run-gates.sh` goes through one bounded read, and each caller reports a table it could not read
as unknown, never as an empty one, because an empty table says nothing is running.

## 2. Scope (IN)

- **S1** — `read_ps_table`, one function that holds the bound the way `measure_foreign` held it before. It
  answers 0 for a table that was read, 1 for a `ps` that failed and 3 for one that never answered. Observed by
  AC1, AC3 and AC8.
- **S2** — `measure_foreign` reads through it. Its census line, its `unknown`,
  its 10 s bound (PINNED, the shipped value) and the truncation of its file stay as they are. Observed by AC5 and AC6.
- **S3** — `remove_descendants` reads its table through `read_process_rows`. Where `/proc` names process groups that
  function lists it by builtins and starts no `ps`. Everywhere else it asks `read_ps_table` once, for four
  columns, and passes its answer on. On a table it could not read, an uncreatable snapshot file included,
  `remove_descendants` sends KILL to the pid it was given and says on stderr that the descendants are unknown.
  Observed by AC1 and AC3.
- **S4** — `scan_group` reads through `read_process_rows` too, once, and tries no second form of `ps`. It answers rc 3
  for a table it could not read, apart from rc 2 for a table with no group column. `remove_group_residue` stops on
  rc 3 and says so on stderr. Observed by AC1 and AC3.
- **S5** — `check_residue_gone` reads through `read_process_rows` too. An unread table leaves `RESIDUE` non-empty, with
  words that say the process table did not answer. The five callers' lines that say an attempt "left processes
  running" say it "is not verified clear of processes", which is true of both cases. Observed by AC1, AC3 and AC9.
- **S6** — The function `resolve_procmon_scope` holds main's start-up lookup whole: the builtin read of the runner's
  winpid from `/proc/$$/winpid`, by TOOL-aLeashedReaper-1, then the scope question to `scope.py`. It sets `PROCMON_OK`
  and `PROCMON_WHY`, with main's three texts. It starts no `ps`, so it bounds nothing and has no unanswered read to
  report, and the two cases this unit once built for it stay gone. Observed by AC8, which finds no second `ps`, and
  AC10.
- **S7** — One pass that reads for many legs pays for one breach. The wall's kill pass, the teardown reap and
  one `check_residue_gone` call each remember a breach until they end. Observed by AC4.
- **S8** — The evidence suite gains one block of arms, whose text §4 holds, and its `ps-sleep` stub also hangs
  on `-e` and `-W`. The block has 21 cases (PINNED at `c4df6069`): the 19 this unit built, four more by
  TOOL-dTimedGlance-3, less the two start-up cases. `FLOOR_ASSERTIONS` there is 447 (PINNED at `c4df6069`), main's
  426 plus the block's 21. Observed by AC1, AC2, AC3 and AC9.
- **S9** — Every slice of these functions also takes `read_ps_table`, and one that walks or scans takes
  `print_process_rows` and `read_process_rows` with it: V3's and the one of TOOL-aLeashedReaper-1's AC1 in the evidence
  suite, four in `tools/run-gates/run-gates.test.sh`, and `test_foreign_parity` in
  `tools/run-gates/measure_legs.py`. Observed by AC5, AC6 and AC7.
- **S10** — The comments beside the moved code and two paragraphs of `tools/run-gates/README.md` move with it.
  Observed by AC9.

## 3. Non-goals (OUT)

- A `ps` read outside `tools/run-gates/run-gates.sh`, those of `tools/process-monitor/` and `profile_bar.py`
  included.
- What the reap kills when `ps` answers, and the census's meaning, period, line and `NOTE`.
- A second try of a `ps` that failed. The MSYS `ps -ef` crashes now and then under load; §5 has the figure.
  Before this unit that read as an empty table in silence. Now it is reported, and nothing more.
- The turnstile, any conf key or `GATE_` knob, and the bound of the monitor's own reap call.
- The kit's version line. The lander mints it at the landing, and a branch does not.
- Landing on main, and a run of a slow suite without the owner's typed opt-in.

### Edges

- **consumes-from** external — the bounded census read TOOL-dSteadyBar-10 and TOOL-dSteadyBar-12 built, which
  `read_ps_table` moves. It is on main, and main at `1416e63c` is merged into this branch.
- **consumes-from** external — `print_process_rows` and the builtin read of the winpid, both by TOOL-aLeashedReaper-1 on
  main. Without the first, every walk and scan would ask `ps` on every host.

## 4. Design

### What the code did before this unit

Each row is `tools/run-gates/run-gates.sh` at blob `20bc7330e6`, by line.

| Read | Where | What a `ps` that failed or hung meant there |
|---|---|---|
| `remove_descendants`, `ps -ef` | `tools/run-gates/run-gates.sh@20bc7330e6:1297` | a failure empties the table, so the pid alone is killed and nothing is said; a hang holds the wall's kill pass or the EXIT trap |
| `scan_group`, two forms | `tools/run-gates/run-gates.sh@20bc7330e6:1347` | a failure of both reads as rc 2, "no group column"; a hang holds the worker or the retry pass |
| the worker's reap | `tools/run-gates/run-gates.sh@20bc7330e6:4609` | the word `unscannable` goes to `/dev/null` |
| `check_residue_gone`, `ps -ef` | `tools/run-gates/run-gates.sh@20bc7330e6:5223` | a failure names the worker's pid alone |
| the start-up `ps -W` | `tools/run-gates/run-gates.sh@20bc7330e6:3363` | a failure reads "no resolvable winpid"; a hang holds the bar before its first leg |
| `measure_foreign` | `tools/run-gates/run-gates.sh@20bc7330e6:5001` | bounded, and reads `unknown` |

TOOL-aLeashedReaper-1 reached main before this unit. It took `ps` out of the walk, the group scan, the residue check
and the start-up lookup, and listed `/proc` in its place. A host whose `/proc` names no process group kept an
unbounded `ps`. The rest of this section is the runner after main's merge, at `c4df6069`, but for the
start-up lookup, which rev-4 puts back under its function's name.

### The one read

It sits above `scan_descendants`, and the `unset` follows it at column 0, so an exported variable of that name
cannot switch the runner's reads off.

```bash
read_ps_table() {
  local snap=$1 bound=10 pid="" rc=""
  shift
  if [ -z "${PS_BREACHED:-}" ]; then
    read -rt $((bound + 5)) rc < <(
      trap '' HUP INT TERM
      { read -rt "$bound" pid && read -rt "$bound" rc; } \
        < <(ps "$@" > "$snap" 2>/dev/null & printf '%s\n' "$!"; wait "$!"; printf '%s\n' "$?")
      [ -n "$rc" ] || kill -9 "$!" ${pid:+"$pid"} 2>/dev/null
      printf '%s\n' "$rc")
  fi
  [ "$rc" = 0 ] && return 0
  { : > "$snap"; } 2>/dev/null
  [ -z "$rc" ] || return 1
  [ -z "${PS_BREACHED+x}" ] || PS_BREACHED=1
  return 3
}
unset PS_BREACHED
```

- **The bound is moved, not changed.** The inner block is `measure_foreign`'s, with `ps "$@"` for `ps -ef`. Its
  comment moves here with it, and `measure_foreign` keeps a pointer. A breach is heard at
  10 s (PINNED, the shipped value), and the caller's own read ends at 15 s (PINNED, the shipped value) whatever
  the inner shell does.
- **Three answers.** Every caller treats 1 and 3 alike, as a table it could not read. The function itself keeps them
  apart: only a `ps` that never answered is remembered by a pass, so one that failed is asked again.
- **An unread table is an empty file**, emptied by the function itself. No caller can read half a table as a
  whole one, and no command line, which can carry a credential, stays behind.
- **`PS_BREACHED` is a pass's memory.** A pass that reads for many legs declares it empty. The function then
  answers 3 at once after the first breach. Where no pass declared it the function never sets it, so the census
  and the worker's reap each ask for themselves.

### The table of every walk and scan

```bash
read_process_rows() {
  if [ -r "/proc/$$/pgid" ]; then print_process_rows > "$1" 2>/dev/null
  else read_ps_table "$1" -e -o uid,pid,ppid,pgid; fi
}
```

- **`print_process_rows` is main's.** It prints a header, `UID PID PPID PGID`, and one row per process, read from
  `/proc` by builtins. It starts no process, so it needs no bound.
- **The test is the runner's own `pgid` file.** MSYS has one. Linux has a `/proc` without it, and another host may
  have no `/proc`; both ask `ps`, once, for the same four columns.
- **An unread table keeps its rc.** The function returns what `read_ps_table` answered, and the file is then empty.

### The callers

```bash
remove_descendants() {
  local snap="" p left=""
  if ! { snap=$(mktemp 2>/dev/null) && read_process_rows "$snap"; }; then
    case "$1" in
      ''|*[!0-9]*) left="nothing was killed, since '$1' is not a pid" ;;
      *) if kill -9 "$1" 2>/dev/null; then left="only $1 was sent KILL"
         elif kill -0 "$1" 2>/dev/null; then left="$1 could not be killed"
         else left="$1 was already gone or cannot be signalled"; fi ;;
    esac
    [ -z "$snap" ] || rm -f "$snap" 2>/dev/null || true
    printf 'run-gates: the process table did not answer: %s, and its descendants are unknown\n' "$left" >&2
    return 0
  fi
  for p in $(scan_descendants "$1" "$snap"); do
    case "$p" in ''|*[!0-9]*) continue ;; esac
    kill -9 "$p" 2>/dev/null || true
  done
  for p in $(scan_descendants "$1" "$snap" 2>/dev/null); do
    case "$p" in ''|*[!0-9]*) continue ;; esac
    kill -0 "$p" 2>/dev/null && left="$left $p"
  done
  rm -f "$snap" 2>/dev/null || true
  [ -n "$left" ] && printf 'run-gates: the wall could not reach these descendants of %s, so they are still running:%s\n' "$1" "$left" >&2
  return 0
}
```

The comment between the two loops stays where it is. The four forms of the unread line are TOOL-dTimedGlance-3's.

```bash
scan_group() {
  local snap rc=3
  snap=$(mktemp 2>/dev/null) || return 3
  if read_process_rows "$snap"; then
    awk -v g="$1" '
      NR == 1 { for (k = 1; k <= NF; k++) { if ($k == "PID") p = k; if ($k == "PGID") q = k }; next }
      p && q { o = ($1 ~ /^[0-9]+$/) ? 0 : 1
               if ($(p + o) ~ /^[0-9]+$/ && $(q + o) ~ /^[0-9]+$/ && $(q + o) == g) printf "%s ", $(p + o) }
      END     { if (!p || !q) exit 2 }' "$snap"; rc=$?
  fi
  rm -f "$snap" 2>/dev/null
  return "$rc"
}
```

Rc 3 covers a `ps` that failed, one that never answered and a snapshot file that could not be made, since none of
them gave a table. Rc 2 is left for a table that names no group.

```bash
remove_group_residue() {
  local g=$1 p round=0 left members rc seen=" "
  RESIDUE_ENDED=0; RESIDUE_LEFT=""
  case "$g" in ''|*[!0-9]*) return 0 ;; esac
  while :; do
    left=""
    members=$(scan_group "$g"); rc=$?
    if [ "$rc" != 0 ]; then
      RESIDUE_LEFT=unscannable
      [ "$rc" = 3 ] && printf 'run-gates: the process table did not answer, so what is left in process group %s is unknown\n' "$g" >&2
      return 0
    fi
    for p in $members; do
      [ "$p" = "$$" ] && continue
      [ "$p" = "${BASHPID:-}" ] && continue
      left="$left $p"
    done
    [ -n "$left" ] || return 0
    [ "$round" -lt 3 ] || { RESIDUE_LEFT=${left# }; return 0; }
    for p in $left; do
      case "$seen" in *" $p "*) ;; *) seen="$seen$p "; RESIDUE_ENDED=$((RESIDUE_ENDED + 1)) ;; esac
      kill -9 "$p" 2>/dev/null || true
    done
    round=$((round + 1))
  done
}
```

This unit's part is the line on rc 3. `RESIDUE_LEFT` and `RESIDUE_ENDED` are main's: the worker reads them for its
health event and for `run_own_residue`, and `unscannable` is what an unread group leaves there.

```bash
check_residue_gone() {
  local i=$1 sfx=${2:-} p g q snap="" members rc PS_BREACHED=""
  RESIDUE=""
  p=$(cat "$WORK/$i$sfx.pid" 2>/dev/null) || p=""
  if [ -n "$p" ] && kill -0 "$p" 2>/dev/null; then
    if snap=$(mktemp 2>/dev/null) && read_process_rows "$snap"; then
      RESIDUE=$(scan_descendants "$p" "$snap")
    else
      RESIDUE="$p (the process table did not answer, so its descendants are unknown)"
    fi
    [ -z "$snap" ] || rm -f "$snap" 2>/dev/null
  fi
  g=$(cat "$WORK/$i$sfx.tpid" 2>/dev/null) || g=""
  if [ -n "$g" ]; then
    members=$(scan_group "$g"); rc=$?
    case "$rc" in
      0) for q in $members; do
           kill -0 "$q" 2>/dev/null && RESIDUE="$RESIDUE${RESIDUE:+ }$q"
         done ;;
      2) RESIDUE="$RESIDUE${RESIDUE:+ }(ps shows no process group here, so group $g could not be read)" ;;
      *) RESIDUE="$RESIDUE${RESIDUE:+ }(the process table did not answer, so whether group $g is empty is unknown)" ;;
    esac
  fi
  [ -z "$RESIDUE" ]
}
```

**The start-up lookup is main's, under a name.** At `0747fceb97` it stands inline in the block that tests
`PROCMON_REAP` and `PROCMON_SCOPE`. The merge `09e0c227` had dropped the definition `resolve_procmon_scope`, which its
first parent carried, and the lander refuses a branch that loses one. The function stands after `run_outstanding_reap`,
above the run log's heading:

```bash
# resolve_procmon_scope — PROCMON_OK and PROCMON_WHY for an installed monitor: does its declared scope admit
# this runner, by the runner's winpid, read from `/proc` by a builtin. A host without that file has no winpid.
resolve_procmon_scope() {
  local win=""
  { read -r win < "/proc/$$/winpid"; } 2>/dev/null
  if [ -z "$win" ]; then
    PROCMON_WHY="installed, but this runner has no resolvable winpid; tree kills fall back"
  elif PROCMON_ROOT="$ROOT" "$PYBIN" -B "$PROCMON_SCOPE" --explain "$win" 2>/dev/null \
       | grep -q "IN SCOPE"; then
    PROCMON_OK=1
    PROCMON_WHY="delegating tree kills to process-monitor"
  else
    PROCMON_WHY="installed, but its declared roots do not admit this runner; tree kills fall back"
  fi
}
```

The block keeps its test and its place after `run_own_residue`, and its body is the call:

```bash
if [ -f "$PROCMON_REAP" ] && [ -f "$PROCMON_SCOPE" ]; then
  resolve_procmon_scope
fi
```

The read starts no process, so there is nothing to bound and no unanswered read to report. `win` is a `local`, set
empty before the read, since `set -u` is on and an absent file leaves it as it was. The `echo` of `PROCMON_WHY` after
the block does not move, so what the runner does and prints is unchanged.

**The lookup probe** runs that block, with its function where the runner has one, over three inputs. It is saved to
scratch and run as `bash <probe> <old runner> <new runner>`, the old one from
`git show 0747fceb97:tools/run-gates/run-gates.sh`:

```bash
d=$(mktemp -d); : > "$d/reap.py"
for r in "$1" "$2"; do
  awk '/^resolve_procmon_scope\(\) \{/,/^}/; /^if \[ -f "\$PROCMON_REAP" \]/,/^fi/' "$r" > "$d/fns"
  for c in in out absent; do
    say="IN SCOPE"; [ "$c" = out ] && say=no
    printf 'print("%s")\n' "$say" > "$d/scope.py"
    cp "$d/fns" "$d/run"; [ "$c" = absent ] && sed -i 's#/proc/$$/winpid#/proc/none/winpid#' "$d/run"
    ROOT=$d PYBIN=${PYBIN:-python} PROCMON_REAP=$d/reap.py PROCMON_SCOPE=$d/scope.py PROCMON_OK=0 PROCMON_WHY=unset \
      bash -c '. "$1"; echo "$2 $PROCMON_OK $PROCMON_WHY"' _ "$d/run" "$c"
  done > "$d/got.$((n += 1))"
done
cat "$d/got.1"; cmp "$d/got.1" "$d/got.2" && echo same; rm -rf "$d"
```

It needs a host whose `/proc` has a `winpid` file, which is MSYS. On any other host all three inputs read as absent.

`measure_foreign` loses its `bound`, `pid` and `rc` and the block that used them. In their place, before the
unchanged awk:

```bash
  read_ps_table "$snap" -ef || { printf '%s\tunknown\t\n' "$ts"; return 0; }
```

**The passes that remember.** `run_outstanding_reap` opens with `local PS_BREACHED=""`. In `arm_wall`, the
watcher's subshell sets `PS_BREACHED=""` on the line before its kill loop. `check_residue_gone` declares it
among its locals.

### The five callers' lines

| Site | Text at this unit |
|---|---|
| `derive_host_note`, stderr | `the serial retry of %s is not verified clear of processes: %s` |
| `derive_host_note`, an earlier attempt | `an earlier attempt is not verified clear of processes, so a spawn cost says nothing about the host` |
| `derive_host_note`, its retry | `its serial retry is not verified clear of processes, so a spawn cost says nothing about the host` |
| `run_leg_retry`, the tail attempt | `the tail attempt of %s is not verified clear of processes before its serial retry: %s` |
| `run_leg_retry`, the first attempt | `the timed-out attempt of %s is not verified clear of processes before its serial retry: %s` |

A grep of `tools/`, `help/`, `skills/` and `.githooks/` finds the present wording in the runner alone, so no
reader parses it.

### What a breach can cost

On a host whose `/proc` names process groups only the last row applies, since only the census asks `ps` there.
Every figure is DERIVED from the 15 s cap of one read (PINNED), `GATE_REAP_BOUND` at its
120 s default (PINNED at `20bc7330e6`) and the 65 s bound of one monitor call (PINNED at `20bc7330e6`).

| Where | Reads that can breach | Longest added time |
|---|---|---|
| a leg whose ceiling fired, in its worker | 1, since the reap stops on it | 15 s (DERIVED), over a least declared ceiling of 60 s (PINNED at `3ee13693`) |
| a deferred leg in the retry pass | 4: the tail check, the first check, the retry's reap, the retry's check | 60 s (DERIVED), inside the run's wall, which is armed until the pass ends |
| the wall's kill pass | 1 for the whole pass | 15 s (DERIVED), beside the monitor's own time per leg |
| the EXIT trap | 1 for the whole pass | 15 s (DERIVED) inside the 120 s bound (PINNED); a last leg begun at the bound can pass it by 80 s (DERIVED) |
| the start of a bar | 1, the census's first sample | 15 s (DERIVED), which the census cost before this unit |

- The wall's pass and the teardown are the two loops over legs that no wall bounds. They pay once. Without the
  memory the shipped width of 8 (PINNED at `4501769035`) would cost the wall's pass eight breaches.
- The retry pass asks again for each leg, on purpose. Each of its legs has spent its whole ceiling, and a `ps`
  that was slow then may answer now. Its limit is the wall,
  21600 s in every shipped profile row (PINNED at `4501769035`).
- After a breach the teardown still kills every remaining root, and each gets its own line that says unknown.
- A signal runs `cleanup` twice. The second run finds no work directory, so it reads nothing.

### The arms, and the table probe

This block stands in the evidence suite after the three caller-stopped arms and before the arm of
TOOL-aLeashedReaper-1's AC1. Each case drives one caller, on functions cut out of `$RUNNER`. Eight run under a
stub that never answers and again under the real `ps`, and five under one that fails after its rows, all 21 at
once. The text is the suite's at `c4df6069`, with TOOL-dTimedGlance-3's arms in it.

```bash
# TOOL-dTimedGlance-1: every other `ps` read of the runner, by its caller, under a `ps` that never answers,
# one that fails after its rows, and the real one. The `/proc` table is hidden from the slice, because a host
# that has one never asks `ps`; the block after this one holds that path. All cases run at once, each over process groups of its own.
# The `unset` is taken only from the line under its function's closing brace, so a deleted one and a moved
# one are both missing here, and the steady cases, which start with PS_BREACHED exported, then red.
awk '/^(read_ps_table|scan_descendants|remove_descendants|scan_group|remove_group_residue|run_leg_reap|run_outstanding_reap|arm_wall|check_residue_gone|print_process_rows|read_process_rows)\(\) \{/,/^}/; /^GATE_REAP_BOUND=/
  /^read_ps_table\(\) \{/ {b=1} b && /^}/ {e=NR; b=0} e && NR==e+1 && /^unset PS_BREACHED$/' "$RUNNER" | sed 's#"/proc/$$/pgid"#"/proc/none/pgid"#' > "$tmp/tg-fns.sh"
# Runs one caller over three live process groups and writes what it answered to <dir>/got, in a bash of its own.
run_tg_case() { # <functions> <case> <dir>
d=$3 WORK=$3/work CEILINGS_LIVE=0 PROCMON_OK=0 WALL=1 WALL_ARMED=0 GATE_REAP_BOUND=120 ROOT=$3
export TMPDIR="$d"; mkdir -p "$WORK"; . "$1"; set -m
for n in 1 2 3; do bash -c 'sleep 90 & echo $! > "$1"; wait' _ "$d/kid.$n" & echo $! > "$d/root.$n"; done
set +m; disown -a
# Each kid is waited for until it RUNS its `sleep`: MSYS neither lists nor kills a pid between its fork and
# its exec, so a kid caught there outlived a kill on a loaded host. A host with no /proc waits for the pid.
for n in 1 2 3; do
  until a0=""; [ -s "$d/kid.$n" ] && { [ ! -r "/proc/$$/cmdline" ] || { read -rd '' a0 < "/proc/$(<"$d/kid.$n")/cmdline"; [ "${a0##*/}" = sleep ]; }; } 2>/dev/null; do sleep 0.1; done
done
r=$(<"$d/root.1")
# Prints the numbers of the named processes still alive, or none.
check_alive() { local f a=""; for f in "$d/$1".*; do kill -0 "$(<"$f")" 2>/dev/null && a="$a${f##*.}"; done; printf '%s' "${a:-none}"; }
case "$2" in
  walk)     remove_descendants "$r" 2> "$d/said" ;;
  dead)     kill -9 "$r"; while kill -0 "$r" 2>/dev/null; do sleep 0.1; done; remove_descendants "$r" 2> "$d/said" ;;
  group)    scan_group "$r" > "$d/said"; rc=$? ;;
  residue)  remove_group_residue "$r" 2> "$d/said" >/dev/null ;;
  live)     echo "$r" > "$WORK/1.pid"; echo "$r" > "$WORK/1.tpid"; check_residue_gone 1 ""; rc=$?; echo "$RESIDUE" > "$d/said" ;;
  worker)   echo "$r" > "$WORK/1.pid"; check_residue_gone 1 ""; rc=$?; echo "$RESIDUE" > "$d/said" ;;
  clean)    echo "$r" > "$WORK/1.tpid"; kill -9 "$r" "$(<"$d/kid.1")"; sleep 0.3
            check_residue_gone 1 ""; rc=$?; echo "$RESIDUE" > "$d/said" ;;
  teardown) for n in 1 2 3; do cp "$d/root.$n" "$WORK/$n.pid"; done; run_outstanding_reap 2> "$d/said" ;;
  wall)     for n in 1 2 3; do cp "$d/root.$n" "$WORK/$n.pid"; done; arm_wall 2> "$d/said"
            while kill -0 "$WALL_PID" 2>/dev/null; do sleep 0.1; done ;;
esac
sleep 0.3
said=other; read -r line < "$d/said"
case " $line " in
  "  ") said=silent ;;
  *"did not answer"*" already gone "*"its descendants are unknown"*) said=gone ;;
  *"did not answer"*) said=unknown$(grep -c 'did not answer' "$d/said") ;;
  *" $(<"$d/kid.1") "*) said=listed ;;
esac
asked=0; [ -s "$CN_PS_SELF" ] && asked=$(grep -c . "$CN_PS_SELF")
echo "rc=${rc:-0} roots=$(check_alive root) kids=$(check_alive kid) asked=$asked said=$said" > "$d/got"
}; export -f run_tg_case
# `ps-steady` is the real `ps`, asked again when a signal ended it. The MSYS `ps` has no `-o`, so there the same
# four columns come from its `-e`, whose row may open with a state letter. `ps-lastfail` prints that and fails.
mkdir -p "$tmp/ps-steady" "$tmp/ps-lastfail"
{ printf '#!/bin/sh\np="%s"\n' "$(command -v ps)"; cat <<'PS'
"$p" "$@" > "$CN_PS_SELF.out" 2>/dev/null || {
  for t in 1 2 3; do "$p" -e > "$CN_PS_SELF.out" 2>/dev/null; rc=$?; [ "$rc" -gt 127 ] || break; done
  [ "$rc" = 0 ] || exit "$rc"
  exec awk 'NR == 1 { print "UID PID PPID PGID"; next } { o = ($1 ~ /^[0-9]+$/) ? 0 : 1; print 0, $(1 + o), $(2 + o), $(3 + o) }' "$CN_PS_SELF.out"
}
cat "$CN_PS_SELF.out"
PS
} > "$tmp/ps-steady/ps"
printf '#!/bin/sh\n"%s" "$@"\nexit 1\n' "$cn_pd/ps-steady/ps" > "$tmp/ps-lastfail/ps"
chmod +x "$tmp/ps-steady/ps" "$tmp/ps-lastfail/ps"
tg_all="lastfail:walk lastfail:dead lastfail:group lastfail:worker lastfail:clean"
for tg_c in walk group residue live worker clean teardown wall; do tg_all="sleep:$tg_c steady:$tg_c $tg_all"; done
for tg_k in $tg_all; do
  tg_d="$cn_pd/tg-${tg_k/:/-}"; mkdir -p "$tg_d"
  tg_b=""; [ "${tg_k%:*}" = steady ] && tg_b=PS_BREACHED=1   # which the runner's own `unset` must undo
  env $tg_b CN_PS_SELF="$tg_d/self" PATH="$cn_pd/ps-${tg_k%:*}:$PATH" bash -c 'run_tg_case "$@"' _ "$tmp/tg-fns.sh" "${tg_k#*:}" "$tg_d" >/dev/null 2>&1 & echo "$!" > "$tg_d/pid"
done; export -nf run_tg_case
read_tg_want() { # <stub>:<case> -> TG_WANT, what that caller answers
  case "$1" in
    sleep:walk)                  TG_WANT="rc=0 roots=23 kids=123 asked=1 said=unknown1" ;;
    lastfail:walk)               TG_WANT="rc=0 roots=23 kids=123 asked=0 said=unknown1" ;;
    lastfail:dead)               TG_WANT="rc=0 roots=23 kids=123 asked=0 said=gone" ;;
    lastfail:worker)             TG_WANT="rc=1 roots=123 kids=123 asked=0 said=unknown1" ;;
    sleep:group)                 TG_WANT="rc=3 roots=123 kids=123 asked=1 said=silent" ;;
    lastfail:group)              TG_WANT="rc=3 roots=123 kids=123 asked=0 said=silent" ;;
    sleep:residue)               TG_WANT="rc=0 roots=123 kids=123 asked=1 said=unknown1" ;;
    sleep:live|sleep:worker)     TG_WANT="rc=1 roots=123 kids=123 asked=1 said=unknown1" ;;
    sleep:clean)                 TG_WANT="rc=1 roots=23 kids=23 asked=1 said=unknown1" ;;
    lastfail:clean)              TG_WANT="rc=1 roots=23 kids=23 asked=0 said=unknown1" ;;
    sleep:teardown|sleep:wall)   TG_WANT="rc=0 roots=none kids=123 asked=1 said=unknown3" ;;
    steady:group)                TG_WANT="rc=0 roots=123 kids=123 asked=0 said=listed" ;;
    steady:live|steady:worker)   TG_WANT="rc=1 roots=123 kids=123 asked=0 said=listed" ;;
    steady:teardown|steady:wall) TG_WANT="rc=0 roots=none kids=none asked=0 said=silent" ;;
    *)                           TG_WANT="rc=0 roots=23 kids=23 asked=0 said=silent" ;;
  esac
}
i=0
for tg_k in $tg_all; do
  tg_d="$tmp/tg-${tg_k/:/-}"; read_tg_want "$tg_k"; CN_LEFT=""
  while [ ! -s "$tg_d/got" ] && [ "$i" -lt 600 ]; do sleep 0.1; i=$((i + 1)); done
  tg_got="nothing inside the wait"; [ -s "$tg_d/got" ] && tg_got=$(<"$tg_d/got")
  case "$tg_k" in sleep:*) check_ps_gone "$tg_d/self" ;; esac
  [ "$tg_got" = "$TG_WANT" ] && [ -z "$CN_LEFT" ] \
    && ok "a process table read, stub and caller $tg_k, answers $TG_WANT" \
    || nope "a process table read, stub and caller $tg_k, answers '$tg_got', want '$TG_WANT'${CN_LEFT:+; its ps: $CN_LEFT}"
  for tg_f in "$tg_d"/pid "$tg_d"/root.* "$tg_d"/kid.* "$tg_d"/self; do [ -s "$tg_f" ] && kill -9 $(<"$tg_f") 2>/dev/null; done
done
[ -s "$tmp/ps-sleep.pids" ] && kill -9 $(<"$tmp/ps-sleep.pids") 2>/dev/null
```

- Each case has three process groups of its own, each a root with one child. `roots=` and `kids=` name those
  still alive. `asked=` counts the times the `ps-sleep` stub was started.
- **The slice hides `/proc`'s groups.** Its `sed` points the test in `read_process_rows` at a file that does not
  exist, so every case takes the `ps` path on any host. The listing from `/proc` is held by the arm after the block.
- **A case starts once each child runs its `sleep`**, read as the first word of the child's `/proc` cmdline. MSYS
  neither lists nor kills a pid between its fork and its exec, so a pid file alone let a child outlive the kill
  on a loaded host and red a case over a correct runner. A host with no `/proc` waits for the pid files alone.
- **`ps-steady` is the real `ps`**, asked with the arguments it was given. The MSYS `ps` has no `-o`, so there the
  same four columns come from its `-e`, run up to three times in all while a signal ends it. Without that, a crash
  of the MSYS `ps` reds a control.
- **`ps-lastfail`** prints what `ps-steady` prints and exits 1.
- A case that hangs is waited for once, 60 s for the whole block (PINNED, a declared wait), and then killed with
  what it started.
- The `ps-sleep` stub's edit is its pattern, `-ef)` to `-ef|-e|-W)`. The walks ask with `-e`, and nothing in the
  runner asks with `-W` since the merge. `check_ps_gone` is used as it is.

**The probe** is that same block, cut out to a scratch file from its first comment line to the line before
`# --- TOOL-aLeashedReaper-1 AC1`, and run by this driver as `bash <driver> <runner> <block>`:

```bash
RUNNER=$1; tmp=$(cygpath -u "$TEMP")/tg2; rm -rf "$tmp"; mkdir -p "$tmp/ps-sleep"; cn_pd=$tmp
ok(){ echo "ok   $*"; }; nope(){ echo "FAIL $*"; }
check_ps_gone() { local p i=0; CN_LEFT="none was logged"; [ -s "$1" ] || return 1
  while :; do CN_LEFT=""; while read -r p; do kill -0 "$p" 2>/dev/null && CN_LEFT="$CN_LEFT $p"; done < "$1"
    [ -n "$CN_LEFT" ] || return 0; [ "$i" -lt 50 ] || return 1; sleep 0.1; i=$((i + 1)); done; }
printf '#!/bin/sh\ncase "$1" in -ef|-e|-W) [ -z "${CN_PS_DEAF:-}" ] || trap "" TERM\n  echo $$ >> "${CN_PS_SELF:-%s/ps-sleep.self}"\n  echo "  UID   PID  PPID  TTY  STIME COMMAND"; echo "  u       7     1  ?    10:00 bash fx/a.sh"\n  sleep 300 & echo $! >> "%s/ps-sleep.pids"; wait ;; *) exit 1 ;; esac\n' "$cn_pd" "$cn_pd" > "$tmp/ps-sleep/ps"; chmod +x "$tmp/ps-sleep/ps"
t=$SECONDS; . "$2"; echo "took $((SECONDS-t))s"; rm -rf "$tmp"
```

### What was observed

All on node d on 2026-12-25 (PINNED), the block above over scratch copies of the runner at `c4df6069`. The base's is
the runner at `3ee13693`.

| Runner | Cases that print `FAIL` |
|---|---|
| this tree's | none, in 10 runs of 12 s each (PINNED, 2026-12-25) |
| the base's | all eight `sleep` cases and all five `lastfail` cases; no `steady` case |
| the kill line taken out | all eight `sleep` cases, each naming a live pid |
| the line that sets `PS_BREACHED` taken out | `sleep:live`, `sleep:teardown`, `sleep:wall` |
| one pass's declaration taken out | that pass's own `sleep` case alone, for each of the three |
| every read answered as a breach | all eight `sleep` cases and all eight `steady` cases |
| `read_process_rows` made to drop the answer of `read_ps_table` | all eight `sleep` cases and all five `lastfail` cases |
| a breach returned as 0 | all eight `sleep` cases |
| a failure returned as 0 with its rows kept | all five `lastfail` cases |

The stop probe of AC5 printed `ps gone` for each of its three signals, with a caller rc of 143, 137 and 143, and both
lines of `test_foreign_parity` printed `ok`, over the same tree. The runs of the earlier block, its `start` cases
included, are in `memory/builds/dTimedGlance/build/2026-12-24-build-TOOL-dTimedGlance-1-acceptance-ledger.md`.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `read_ps_table` | function, the runner | `sh.function` (`--suggest`: OK) |
| `read_process_rows` | function, the runner, minted at the merge of main | `sh.function` (`--suggest`: OK) |
| `resolve_procmon_scope` | function, the runner, back at rev-4 | `sh.function` (`--suggest`: OK) |
| `PS_BREACHED` | shell variable, the runner, never an environment knob | none grades it |
| `run_tg_case` | function, the evidence suite | `sh.function` (`--suggest`: OK) |
| `check_alive` | function, the evidence suite, inside `run_tg_case` | `sh.function` |
| `read_tg_want` | function, the evidence suite | `sh.function` |

### Files touched (estimate)

- `tools/run-gates/run-gates.sh`
- `tools/run-gates/run-gates.evidence.test.sh`, the block, the stub's pattern, V3's slice and the floor
- `tools/run-gates/run-gates.test.sh`, its four slices
- `tools/run-gates/measure_legs.py`, `test_foreign_parity`, which joins the two extracted functions
- `tools/run-gates/README.md`, the paragraph on HOST and the one on the census's `ps`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp: the manifest watches the runner
- `memory/project/shell-role.txt`, the rows of the runner and the evidence suite, by the ledger's widen verb, and
  that verb's record under `memory/builds/dTimedGlance/build/`. The canary's row stays: its slices change
  within their lines, so its measured count does not rise and the verb refuses a widen that raises nothing
- `memory/project/code-purpose-pending.txt` and `memory/map/generated/symbols.json`, both generated
- `memory/LIVE.md`, `memory/backlog/TOOL.md` and `memory/builds/dTimedGlance/README.md`, the index generator's
  renders

### Rollout

One commit and no switch, and one more for the start-up function of rev-4. The generated code-purpose list reads
HEAD, so its render follows in a commit of its own.

### Alternatives rejected

- **A copy of the bound in each function.** Four copies of a block that took two units to get right.
- **`timeout` around each `ps`.** TOOL-dSteadyBar-10 left it because a host without `timeout` then reads unknown
  from a healthy `ps`.
- **One memory for the whole run.** One slow answer at the start would leave every later reap blind for hours.
- **A memory for the whole retry pass.** One slow answer would keep every later leg of the pass from reading
  HOST.
- **A kill of the whole group by its id when the table is unread.** It needs no `ps`, but it is a new kill path,
  and the brief has the reap stop.

## 5. Production-readiness checklist

- security — no new write path. A snapshot can carry a credential. It stays in a file `mktemp` makes or in the
  run's private directory, and an unread one is emptied. The kill names only the `ps` this shell started and the
  shell waiting on it.
- perf / scale — one more fork per `ps` read for the shell that holds the bound, and none for a listing from
  `/proc`. A group scan costs a `mktemp` and an `rm`, and runs only after a ceiling fired. A leg that ends on its
  own costs nothing new.
- error / empty / loading states — a breach, a failure and an uncreatable file each read as unknown, in words.
  An empty answer now means only that the table was read and named nobody.
- observability — two new stderr lines and two new notes inside `RESIDUE`, each with "did not answer". The
  process-monitor line of rev-2 that said `ps` did not answer is gone with the start-up `ps`. The line still prints
  one of main's three texts where the monitor is found.
- risks — a `ps` slower than 10 s (PINNED, the bound) now reads as unknown where it was waited for, so on a host
  whose `/proc` names no group a reap can leave descendants it would have found. It says so. On node d the real
  `ps -ef` ended with exit 139 in 2 of the 176 reads of 22 probe runs (PINNED, 2026-12-24). An edit to the runner
  reads every red OWN at the bar, so the landing is the owner's.
- testing — §6 by probe, and the block of §4 at the close.
- migration — N/A — no file, key or record changes shape.
- user docs — the kit README, by S10. No page under `help/` describes the reap or the serial retry.

## 6. Acceptance criteria

"The changed runner" is this tree's and "the base's" is the file at `3ee13693`. "The table probe" is §4's driver
over §4's block, both saved to scratch. No criterion runs a suite. The merge of main took the `start` cases out of
the block, so AC1 and AC2 observe nothing of the start-up lookup, which runs no `ps`. AC10 observes it, by §4's
lookup probe.

- **AC1** — When the table probe runs over the changed runner, each of the eight lines whose stub is `sleep`
  prints `ok`: the read was given up, the caller's answer or words say unknown, and no stub `ps` is left alive.
  Red when: the runner is the base's; all eight print `FAIL` with `nothing inside the wait`.
  - cost: about 12 s, and about 115 s over the base's (PINNED, 2026-12-25).
- **AC2** — When the same run ends, each of the eight lines whose stub is `steady` prints `ok`: the tree is dead,
  the members are listed and a cleared attempt reads clean.
  Red when: `read_ps_table` returns 3 before it asks; all eight print `FAIL`.
  - removed: the merge of main took out the observation that the monitor is delegated to, with its `start` case.
- **AC3** — When the same run ends, the five lines whose stub is `lastfail` print `ok`, so rows from a `ps`
  that failed are not read as a table.
  Red when: the function returns 0 for a non-zero exit and keeps the rows; all five print `FAIL`.
- **AC4** — When the same run ends, `sleep:wall`, `sleep:teardown` and `sleep:live` read `asked=1`, over three
  legs for the first two and two reads for the third.
  Red when: the line that sets `PS_BREACHED` is taken out; the three print `FAIL`.
- **AC5** — When the stop probe in §4 of `memory/builds/dSteadyBar/spec/2026-12-24-spec-TOOL-dSteadyBar-12.md`
  runs with its `sed` widened to take `read_ps_table` too, it prints a caller rc over 128 and `ps gone` for
  `HOW=TERM`, `HOW=KILL` and `HOW=group`. `measure_foreign`, sliced the same way, leaves `census.ps` present and
  empty under the real `ps` and the stub.
  Red when: the `kill -9` line of `read_ps_table` is taken out; it prints `ps alive`.
  - cost: about 13 s a run (PINNED, 2026-12-24).
- **AC6** — When a driver imports `measure_legs` and calls `test_foreign_parity` with a scratch folder, both of
  its lines print `ok`.
  Red when: the slice takes `measure_foreign` alone; both print `FAIL`, the count reading `unknown`.
- **AC7** — When `grep -c 'read_ps_table' tools/run-gates/run-gates.test.sh` runs, it prints 4, one per slice.
  Red when: a slice is left as it is; its reap finds no such function and leaves the child alive.
  - figure: PINNED, four slices at `c4df6069`; the fourth came with main.
- **AC8** — When `grep -nE '[ (]ps (-[eW][^>|]*[>|]|"[$]@")' tools/run-gates/run-gates.sh | grep -v NOTE` runs,
  it prints one line, inside `read_ps_table`.
  Red when: the runner is the base's, where it prints six, or a caller keeps a `ps` of its own.
- **AC9** — When `grep -c 'left processes running' tools/run-gates/run-gates.sh` runs, it prints 0.
  `grep -c 'did not answer' tools/run-gates/README.md` prints at least 1, and
  `grep '^FLOOR_ASSERTIONS=' tools/run-gates/run-gates.evidence.test.sh` prints 447.
  Red when: a text or the floor is left as the base has it: 5, 0 and 418.
  - figure: PINNED at `c4df6069` for the floor and at `3ee13693` for the base's three.
- **AC10** — When `python tools/lexicon/lexicon.py --merge-losses 0561beeb0b..HEAD` runs with the runner's edit
  committed, it exits 0 and its summary line reads `losses=0`. When the lookup probe runs over the runner of
  `0747fceb97` and the changed one, it prints a line for each of `in`, `out` and `absent`, reading `1`, `0` and `0`
  with main's three texts, and then `same`.
  Red when: the range ends at `0747fceb97`, where the command exits 1 and names `resolve_procmon_scope`; or the
  function's `PROCMON_OK=1` or the block's call is taken out, where the probe prints `differ` and no `same`.
  - cost: about 45 s for the merge-loss check (PINNED, 2026-12-25).

## 7. Gates

`run-gates canary` · `run-gates evidence` · `measure-legs selftest` · `govkit selftest` · `process-monitor census selftest` · `lexicon naming predicates` · `memory hygiene` · `recall floor` · `recall floor arms`

New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC1 AC2 AC3 AC4 · the 21 cases of §4's block; staged by the base's runner for `sleep` and `lastfail`, by a helper that always returns 3 for `steady`, and by each pass's declaration taken out in turn · FLOOR_ASSERTIONS up by 21 over main's 426

What the block does not check: a `ps` that `kill -9` cannot end; a snapshot file that cannot be made, which
takes the same branch as a failed read; the listing from `/proc`, which its slice hides and the arm of
TOOL-aLeashedReaper-1's AC1 holds; and the five callers' lines, which AC9 reads by text. AC5 to AC10 are observed by
hand, and the moved slices run in their own suites. Those suites are slow, so their runs are owed until the owner's
typed opt-in. The block adds about 12 s (PINNED, 2026-12-25) to the evidence suite, inside its budget row's
margin.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft, each function and each arm's red prototyped on node d.
- rev-2 · 2026-12-24 · §4 The arms, and the table probe · §4 Files touched (estimate) · folds
  `2026-12-24-build-TOOL-dTimedGlance-1-deviation-1`: a case waits until each child runs its `sleep`;
  `2026-12-24-build-TOOL-dTimedGlance-1-deviation-2`: the steady stub reads `ps -e` when `ps -ef` dies of a signal
  three times; and `2026-12-24-build-TOOL-dTimedGlance-1-deviation-3`: the canary's shell-role row does not move.
  The block reads as the evidence suite holds it at `a8e0631e`. Asked for by
  `2026-12-24-prompt-TOOL-dTimedGlance-1-fold`.
- rev-3 · 2026-12-25 · §2 S3 to S6, S8 and S9 · §3 Edges · §4 from The one read to Files touched · §5 · §6 AC1, AC2,
  AC3, AC7 and AC9 · §7 · §10 · folds `2026-12-25-build-TOOL-dTimedGlance-1-deviation-4`: the walk, the group scan and
  the residue check read through `read_process_rows`, and the start-up helper is gone with its two cases. The code
  and the block read as the runner and the evidence suite hold them at `c4df6069`, TOOL-dTimedGlance-3's wording and
  arms included. Asked for by `2026-12-25-prompt-TOOL-dTimedGlance-1-fold`.
- rev-4 · 2026-12-25 · reopened, INPROGRESS · §2 S6 · §4 What the code did before this unit, The callers, Inventory
  and Rollout · §5 observability · §6 opening and AC10 · §7 · §10 · `resolve_procmon_scope` is back, and holds main's
  start-up lookup with no change in what it does or prints, because the merge-loss check refuses its loss at the
  landing. Its code and AC10's probe were prototyped on node d. Asked for by
  `2026-12-25-prompt-TOOL-dTimedGlance-1-restore`.

## 10. Reuse audit

The seam is `measure_foreign` in `tools/run-gates/run-gates.sh`, whose bounded read moves out into
`read_ps_table` and which becomes its first caller. For the shared read itself no existing seam fits: `git grep`
for `read -t` and `read -rt` over `tools/`, `skills/` and `.githooks/` finds that block and the scratch guard's
test inputs, and no other shell function bounds a `ps`. At main's merge `read_process_rows` joins that read to
`print_process_rows`, the listing TOOL-aLeashedReaper-1 built. At rev-4 `resolve_procmon_scope` adds no logic: it is
main's inline block, at the place and under the name the function had at `74f1df2dda`.
The arms extend the evidence suite's `ps-sleep` stub
and its `check_ps_gone`, and add `ps-steady` and `ps-lastfail`. No reuse scout record names this unit.

`gotchas.py --for-paths` over the four code files selects `fixture-passes-by-finding-nothing`, which the
`steady` controls answer, `bounded-through-a-pipe-is-unbounded`, which is why the table goes to a file, and
`floor-left-below-the-arms-it-guards`, which is S8's floor. The recall query returned the ask itself first, then
TOOL-aNamedWedge-2 and TOOL-dSteadyBar-10, which both set these reads aside as outside their scope, and
TOOL-dDerivedDocket-26, whose F5 chose the reap by process group.

Recall terms used: ps snapshot reap scan_group remove_descendants residue unknown bound breach census winpid teardown HOST retry
