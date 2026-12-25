# TOOL-dTimedGlance-1 — every ps read of the bar runner goes through one bounded read, and an unanswered one is reported as unknown

**Status:** CLOSED · rev-2 · 2026-12-24 · node d · Tier-2 · base 3ee13693 · streams tooling · order 1 · closes TOOL-dLinkedLibrary-133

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
| [2026-12-24-prompt-TOOL-dTimedGlance-1-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dTimedGlance-1-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dTimedGlance-1-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dTimedGlance-1-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dTimedGlance-1-brief.md](../prompts/2026-12-24-prompt-TOOL-dTimedGlance-1-brief.md) | research | — |
| [2026-12-24-prompt-TOOL-dTimedGlance-1-fold.md](../prompts/2026-12-24-prompt-TOOL-dTimedGlance-1-fold.md) | research | — |
| [2026-12-24-review-TOOL-dTimedGlance-1-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dTimedGlance-1-diff-review-round1.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

A `ps` that never answers must not hold the reap, the retry verdict or the start of a bar. Every `ps` in
`tools/run-gates/run-gates.sh` goes through one bounded read, and each caller reports a table it could not read
as unknown, never as an empty one, because an empty table says nothing is running.

## 2. Scope (IN)

- **S1** — `read_ps_table`, one function that holds the bound the way `measure_foreign` holds it today. It
  answers 0 for a table that was read, 1 for a `ps` that failed and 3 for one that never answered. Observed by
  AC1, AC3 and AC8.
- **S2** — `measure_foreign` reads through it. Its census line, its `unknown`,
  its 10 s bound (PINNED, the shipped value) and the truncation of its file stay as they are. Observed by AC5 and AC6.
- **S3** — `remove_descendants`: on a table it could not read, an uncreatable snapshot file included, it kills
  the pid it was given and says on stderr that the descendants are unknown. Observed by AC1 and AC3.
- **S4** — `scan_group`: rc 3 for a table it could not read, apart from rc 2 for a table with no group column.
  After a breach it does not try the second `ps` form. `remove_group_residue` stops on it and says so on stderr.
  Observed by AC1 and AC3.
- **S5** — `check_residue_gone`: an unread table leaves `RESIDUE` non-empty, with words that say the process
  table did not answer. The five callers' lines that say an attempt "left processes running" say it "is not
  verified clear of processes", which is true of both cases. Observed by AC1, AC3 and AC9.
- **S6** — The start-up `ps -W` lookup and its verdict become the function `resolve_procmon_scope`. When `ps`
  does not answer, the process-monitor line says that. Observed by AC1 and AC2.
- **S7** — One pass that reads for many legs pays for one breach. The wall's kill pass, the teardown reap and
  one `check_residue_gone` call each remember a breach until they end. Observed by AC4.
- **S8** — The evidence suite gains one block of arms, whose text §4 holds, and its `ps-sleep` stub also hangs
  on `-e` and `-W`. `FLOOR_ASSERTIONS` there goes from
  418 to 437 (PINNED at `ba6c705f7d`, plus the 19 assertions of the block). Observed by AC1, AC2, AC3 and AC9.
- **S9** — Every existing slice of these functions also takes `read_ps_table`: V3's in the evidence suite, three
  in `tools/run-gates/run-gates.test.sh`, and `test_foreign_parity` in `tools/run-gates/measure_legs.py`.
  Observed by AC5, AC6 and AC7.
- **S10** — The comments beside the moved code and two paragraphs of `tools/run-gates/README.md` move with it.
  Observed by AC9.

## 3. Non-goals (OUT)

- A `ps` read outside `tools/run-gates/run-gates.sh`, those of `tools/process-monitor/` and `profile_bar.py`
  included.
- What the reap kills when `ps` answers, and the census's meaning, period, line and `NOTE`.
- A second try of a `ps` that failed. The MSYS `ps -ef` crashes now and then under load; §5 has the figure.
  Today that reads as an empty table in silence. After this unit it is reported, and nothing more.
- The turnstile, any conf key or `GATE_` knob, and the bound of the monitor's own reap call.
- The kit's version line. The lander mints it at the landing, and a branch does not.
- Landing on main, and a run of a slow suite without the owner's typed opt-in.

### Edges

- **consumes-from** external — the bounded census read TOOL-dSteadyBar-10 and TOOL-dSteadyBar-12 built. It is on
  this branch and not on main, so this unit cannot land before that build does.

## 4. Design

### What the code does today

Each row is `tools/run-gates/run-gates.sh` at blob `20bc7330e6`, by line.

| Read | Where | What a `ps` that fails or hangs means today |
|---|---|---|
| `remove_descendants`, `ps -ef` | `tools/run-gates/run-gates.sh@20bc7330e6:1297` | a failure empties the table, so the pid alone is killed and nothing is said; a hang holds the wall's kill pass or the EXIT trap |
| `scan_group`, two forms | `tools/run-gates/run-gates.sh@20bc7330e6:1347` | a failure of both reads as rc 2, "no group column"; a hang holds the worker or the retry pass |
| the worker's reap | `tools/run-gates/run-gates.sh@20bc7330e6:4609` | the word `unscannable` goes to `/dev/null` |
| `check_residue_gone`, `ps -ef` | `tools/run-gates/run-gates.sh@20bc7330e6:5223` | a failure names the worker's pid alone |
| the start-up `ps -W` | `tools/run-gates/run-gates.sh@20bc7330e6:3363` | a failure reads "no resolvable winpid"; a hang holds the bar before its first leg |
| `measure_foreign` | `tools/run-gates/run-gates.sh@20bc7330e6:5001` | bounded, and reads `unknown` |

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
- **Three answers.** `scan_group` needs a failure apart from a breach: MSYS `ps` refuses `-o pid,pgid` with exit
  1, and the second form must then be tried.
- **An unread table is an empty file**, emptied by the function itself. No caller can read half a table as a
  whole one, and no command line, which can carry a credential, stays behind.
- **`PS_BREACHED` is a pass's memory.** A pass that reads for many legs declares it empty. The function then
  answers 3 at once after the first breach. Where no pass declared it the function never sets it, so the census,
  the worker's reap and the start-up read each ask for themselves.

### The callers

```bash
remove_descendants() {
  local snap="" p left=""
  if ! { snap=$(mktemp 2>/dev/null) && read_ps_table "$snap" -ef; }; then
    case "$1" in ''|*[!0-9]*) ;; *) kill -9 "$1" 2>/dev/null || true ;; esac
    [ -z "$snap" ] || rm -f "$snap" 2>/dev/null || true
    printf 'run-gates: the process table did not answer, so only %s was killed and its descendants are unknown\n' "$1" >&2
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

The comment between the two loops stays where it is.

```bash
scan_group() {
  local snap hdr="" rc
  snap=$(mktemp 2>/dev/null) || return 3
  read_ps_table "$snap" -e -o pid,pgid; rc=$?
  { IFS= read -r hdr < "$snap"; } 2>/dev/null
  case "$rc:$hdr" in 3:*|0:*PGID*) ;; *) read_ps_table "$snap" -e; rc=$? ;; esac
  if [ "$rc" = 0 ]; then
    awk -v g="$1" '
      NR == 1 { for (k = 1; k <= NF; k++) { if ($k == "PID") p = k; if ($k == "PGID") q = k }; next }
      p && q { o = ($1 ~ /^[0-9]+$/) ? 0 : 1
               if ($(p + o) ~ /^[0-9]+$/ && $(q + o) ~ /^[0-9]+$/ && $(q + o) == g) printf "%s ", $(p + o) }
      END     { if (!p || !q) exit 2 }' "$snap"; rc=$?
  else rc=3; fi
  rm -f "$snap" 2>/dev/null
  return "$rc"
}
```

Rc 3 covers both a breach and two failed forms, since neither gave a table. Rc 2 is left for a table that names
no group.

```bash
remove_group_residue() {
  local g=$1 p round=0 left members rc
  case "$g" in ''|*[!0-9]*) return 0 ;; esac
  while :; do
    left=""
    members=$(scan_group "$g"); rc=$?
    if [ "$rc" != 0 ]; then
      [ "$rc" = 3 ] && printf 'run-gates: the process table did not answer, so what is left in process group %s is unknown\n' "$g" >&2
      printf 'unscannable'; return 0
    fi
    for p in $members; do
      [ "$p" = "$$" ] && continue
      [ "$p" = "${BASHPID:-}" ] && continue
      left="$left $p"
    done
    [ -n "$left" ] || return 0
    [ "$round" -lt 3 ] || { printf '%s' "${left# }"; return 0; }
    for p in $left; do kill -9 "$p" 2>/dev/null || true; done
    round=$((round + 1))
  done
}
```

```bash
check_residue_gone() {
  local i=$1 sfx=${2:-} p g q snap="" members rc PS_BREACHED=""
  RESIDUE=""
  p=$(cat "$WORK/$i$sfx.pid" 2>/dev/null) || p=""
  if [ -n "$p" ] && kill -0 "$p" 2>/dev/null; then
    if snap=$(mktemp 2>/dev/null) && read_ps_table "$snap" -ef; then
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

```bash
resolve_procmon_scope() {
  local win rc
  read_ps_table "$WORK/winpid.ps" -W; rc=$?
  win=$(awk -v p="$$" '$1==p {print $4}' "$WORK/winpid.ps" 2>/dev/null)
  { : > "$WORK/winpid.ps"; } 2>/dev/null
  if [ "$rc" = 3 ]; then
    PROCMON_WHY="installed, but ps did not answer, so this runner's winpid is unknown; tree kills fall back"
  elif [ -z "$win" ]; then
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

It stands beside the other tree-kill functions. The block that starts `if [ -f "$PROCMON_REAP" ]` keeps its `if`
line and its `fi` at column 0, with the call as its one body line. A `ps` that fails keeps today's line, because
a Linux `ps` has no `-W` and its runner has no winpid to find.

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

Every figure is DERIVED from the 15 s cap of one read (PINNED), `GATE_REAP_BOUND` at its
120 s default (PINNED at `20bc7330e6`) and the 65 s bound of one monitor call (PINNED at `20bc7330e6`).

| Where | Reads that can breach | Longest added time |
|---|---|---|
| a leg whose ceiling fired, in its worker | 1, since the reap stops on it | 15 s (DERIVED), over a least declared ceiling of 60 s (PINNED at `3ee13693`) |
| a deferred leg in the retry pass | 4: the tail check, the first check, the retry's reap, the retry's check | 60 s (DERIVED), inside the run's wall, which is armed until the pass ends |
| the wall's kill pass | 1 for the whole pass | 15 s (DERIVED), beside the monitor's own time per leg |
| the EXIT trap | 1 for the whole pass | 15 s (DERIVED) inside the 120 s bound (PINNED); a last leg begun at the bound can pass it by 80 s (DERIVED) |
| the start of a bar | 1, and the census's first sample 1 more | 30 s (DERIVED), of which the census's half is today's |

- The wall's pass and the teardown are the two loops over legs that no wall bounds. They pay once. Without the
  memory the shipped width of 8 (PINNED at `4501769035`) would cost the wall's pass eight breaches.
- The retry pass asks again for each leg, on purpose. Each of its legs has spent its whole ceiling, and a `ps`
  that was slow then may answer now. Its limit is the wall,
  21600 s in every shipped profile row (PINNED at `4501769035`).
- After a breach the teardown still kills every remaining root, and each gets its own line that says unknown.
- A signal runs `cleanup` twice. The second run finds no work directory, so it reads nothing.

### The arms, and the table probe

This block goes into the evidence suite after the three caller-stopped arms and before AC14. It drives eight
callers, each on functions cut out of `$RUNNER`, under a stub that never answers and under the real `ps`, and
three under one that fails after its rows. All the cases run at once.

```bash
# TOOL-dTimedGlance-1: every other `ps` read of the runner, by its caller, under a `ps` that never answers,
# one that fails after its rows, and the real one. All cases run at once, each over process groups of its own.
awk '/^(read_ps_table|scan_descendants|remove_descendants|scan_group|remove_group_residue|run_leg_reap|run_outstanding_reap|arm_wall|check_residue_gone|resolve_procmon_scope)\(\) \{/,/^}/; /^GATE_REAP_BOUND=/' "$RUNNER" > "$tmp/tg-fns.sh"
awk '/^if \[ -f "\$PROCMON_REAP" \]/,/^fi$/' "$RUNNER" > "$tmp/tg-start.sh"
cat > "$tmp/tg-case.sh" <<'TG'
d=$3 WORK=$3/work CEILINGS_LIVE=0 PROCMON_OK=0 PROCMON_WHY="" WALL=1 WALL_ARMED=0 GATE_REAP_BOUND=120 ROOT=$3
export TMPDIR="$d"; mkdir -p "$WORK"; . "$1"; set -m
for n in 1 2 3; do bash -c 'sleep 90 & echo $! > "$1"; wait' _ "$d/kid.$n" & echo $! > "$d/root.$n"; done
set +m; disown -a
# Each kid is waited for until it RUNS its `sleep`: MSYS neither lists nor kills a pid between its fork and
# its exec, so a kid caught there outlived a kill on a loaded host. A host with no /proc waits for the pid.
for n in 1 2 3; do
  until a0=""; [ -s "$d/kid.$n" ] && { [ ! -r "/proc/$$/cmdline" ] || { read -rd '' a0 < "/proc/$(<"$d/kid.$n")/cmdline"; [ "${a0##*/}" = sleep ]; }; } 2>/dev/null; do sleep 0.1; done
done
r=$(<"$d/root.1")
check_alive() { local f a=""; for f in "$d/$1".*; do kill -0 "$(<"$f")" 2>/dev/null && a="$a${f##*.}"; done; printf '%s' "${a:-none}"; }
case "$2" in
  walk)     remove_descendants "$r" 2> "$d/said" ;;
  group)    scan_group "$r" > "$d/said"; rc=$? ;;
  residue)  remove_group_residue "$r" 2> "$d/said" >/dev/null ;;
  live)     echo "$r" > "$WORK/1.pid"; echo "$r" > "$WORK/1.tpid"; check_residue_gone 1 ""; rc=$?; echo "$RESIDUE" > "$d/said" ;;
  clean)    echo "$r" > "$WORK/1.tpid"; kill -9 "$r" "$(<"$d/kid.1")"; sleep 0.3
            check_residue_gone 1 ""; rc=$?; echo "$RESIDUE" > "$d/said" ;;
  teardown) for n in 1 2 3; do cp "$d/root.$n" "$WORK/$n.pid"; done; run_outstanding_reap 2> "$d/said" ;;
  wall)     for n in 1 2 3; do cp "$d/root.$n" "$WORK/$n.pid"; done; arm_wall 2> "$d/said"
            while [ "$(check_alive root)" != none ]; do sleep 0.1; done ;;
  start)    PROCMON_REAP=$d/reap.py PROCMON_SCOPE=$d/scope.py PYBIN=$d/py; : > "$PROCMON_REAP"; : > "$PROCMON_SCOPE"
            printf '#!/bin/sh\necho "IN SCOPE"\n' > "$PYBIN"; chmod +x "$PYBIN"; . "$4"; echo "$PROCMON_WHY" > "$d/said" ;;
esac
sleep 0.3
said=other; read -r line < "$d/said"
case " $line " in
  "  ") said=silent ;;
  *"did not answer"*) said=unknown$(grep -c 'did not answer' "$d/said") ;;
  *" delegating "*) said=delegating ;;
  *" $(<"$d/kid.1") "*) said=listed ;;
esac
asked=0; [ -s "$CN_PS_SELF" ] && asked=$(grep -c . "$CN_PS_SELF")
echo "rc=${rc:-0} roots=$(check_alive root) kids=$(check_alive kid) asked=$asked said=$said" > "$d/got"
TG
# `ps-steady` is the real `ps`, asked again when a signal ended it. The MSYS `ps -ef` can abort on every try
# for seconds at a time while its `ps -e` answers, so after three tries the same live table is read from that.
mkdir -p "$tmp/ps-steady"
{ printf '#!/bin/sh\np="%s"\n' "$(command -v ps)"; cat <<'PS'
for t in 1 2 3; do "$p" "$@" > "$CN_PS_SELF.out" 2>/dev/null; rc=$?; [ "$rc" -gt 127 ] || break; done
if [ "$rc" -gt 127 ] && [ "$1" = -ef ] && "$p" -e > "$CN_PS_SELF.out" 2>/dev/null; then
  rc=0; awk 'NR == 1 { print "UID PID PPID"; next } { o = ($1 ~ /^[0-9]+$/) ? 0 : 1; print "u", $(1 + o), $(2 + o) }' "$CN_PS_SELF.out"
else cat "$CN_PS_SELF.out"; fi
exit "$rc"
PS
} > "$tmp/ps-steady/ps"
chmod +x "$tmp/ps-steady/ps"
tg_all="failrows:walk failrows:group failrows:clean"
for tg_c in walk group residue live clean teardown wall start; do tg_all="sleep:$tg_c steady:$tg_c $tg_all"; done
for tg_k in $tg_all; do
  tg_d="$cn_pd/tg-${tg_k/:/-}"; mkdir -p "$tg_d"
  CN_PS_SELF="$tg_d/self" PATH="$cn_pd/ps-${tg_k%:*}:$PATH" bash "$tmp/tg-case.sh" "$tmp/tg-fns.sh" "${tg_k#*:}" "$tg_d" "$tmp/tg-start.sh" >/dev/null 2>&1 & echo "$!" > "$tg_d/pid"
done
tg_start=delegating; ps -W >/dev/null 2>&1 || tg_start=other   # only an MSYS ps has -W
read_tg_want() { # <stub>:<case> -> TG_WANT, what that caller answers
  case "$1" in
    sleep:walk)                  TG_WANT="rc=0 roots=23 kids=123 asked=1 said=unknown1" ;;
    failrows:walk)               TG_WANT="rc=0 roots=23 kids=123 asked=0 said=unknown1" ;;
    sleep:group)                 TG_WANT="rc=3 roots=123 kids=123 asked=1 said=silent" ;;
    failrows:group)              TG_WANT="rc=3 roots=123 kids=123 asked=0 said=silent" ;;
    sleep:residue|sleep:start)   TG_WANT="rc=0 roots=123 kids=123 asked=1 said=unknown1" ;;
    sleep:live)                  TG_WANT="rc=1 roots=123 kids=123 asked=1 said=unknown1" ;;
    sleep:clean)                 TG_WANT="rc=1 roots=23 kids=23 asked=1 said=unknown1" ;;
    failrows:clean)              TG_WANT="rc=1 roots=23 kids=23 asked=0 said=unknown1" ;;
    sleep:teardown|sleep:wall)   TG_WANT="rc=0 roots=none kids=123 asked=1 said=unknown3" ;;
    steady:group)                TG_WANT="rc=0 roots=123 kids=123 asked=0 said=listed" ;;
    steady:live)                 TG_WANT="rc=1 roots=123 kids=123 asked=0 said=listed" ;;
    steady:teardown|steady:wall) TG_WANT="rc=0 roots=none kids=none asked=0 said=silent" ;;
    steady:start)                TG_WANT="rc=0 roots=123 kids=123 asked=0 said=$tg_start" ;;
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
  still alive. `asked=` counts the times the stub was started.
- **A case starts once each child runs its `sleep`**, read as the first word of the child's `/proc` cmdline. MSYS
  neither lists nor kills a pid between its fork and its exec, so a pid file alone let a child outlive the kill
  on a loaded host and red a case over a correct runner. A host with no `/proc` waits for the pid files alone.
- **`ps-steady` is the real `ps`**, run again, up to three tries in all, when a signal ended it. When `ps -ef`
  died of a signal on all three, the stub prints the PID and PPID columns of `ps -e` and exits 0, because the
  MSYS `ps -ef` can abort on every try for seconds at a time while `ps -e` answers. Any other call exits with its
  last code.
  Without the stub a crash of the MSYS `ps` reds a control.
- The runs under "What was observed" used the block as rev-1 held it, without the wait for `sleep` and
  the `ps -e` read.
- A case that hangs is waited for once, 60 s for the whole block (PINNED, a declared wait), and then killed with
  what it started.
- The stub's edit is its pattern, `-ef)` to `-ef|-e|-W)`. `ps-failrows` and `check_ps_gone` are used as they
  are.

**The probe** is that same block, saved to a scratch file, and run by this driver as
`bash <driver> <runner> <block>`:

```bash
RUNNER=$1; tmp=$(cygpath -u "$TEMP")/tg2; rm -rf "$tmp"; mkdir -p "$tmp/ps-sleep"; cn_pd=$tmp
ok(){ echo "ok   $*"; }; nope(){ echo "FAIL $*"; }
check_ps_gone() { local p i=0; CN_LEFT="none was logged"; [ -s "$1" ] || return 1
  while :; do CN_LEFT=""; while read -r p; do kill -0 "$p" 2>/dev/null && CN_LEFT="$CN_LEFT $p"; done < "$1"
    [ -n "$CN_LEFT" ] || return 0; [ "$i" -lt 50 ] || return 1; sleep 0.1; i=$((i + 1)); done; }
printf '#!/bin/sh\ncase "$1" in -ef|-e|-W) [ -z "${CN_PS_DEAF:-}" ] || trap "" TERM\n  echo $$ >> "${CN_PS_SELF:-%s/ps-sleep.self}"\n  echo "  UID   PID  PPID  TTY  STIME COMMAND"; echo "  u       7     1  ?    10:00 bash fx/a.sh"\n  sleep 300 & echo $! >> "%s/ps-sleep.pids"; wait ;; *) exit 1 ;; esac\n' "$cn_pd" "$cn_pd" > "$tmp/ps-sleep/ps"; chmod +x "$tmp/ps-sleep/ps"
mkdir -p "$tmp/ps-failrows"; printf '#!/bin/sh\n"%s" "$@"\nexit 1\n' "$(command -v ps)" > "$tmp/ps-failrows/ps"; chmod +x "$tmp/ps-failrows/ps"
t=$SECONDS; . "$2"; echo "took $((SECONDS-t))s"; rm -rf "$tmp"
```

### What was observed

All on node d on 2026-12-24 (PINNED), over scratch copies of the runner that carry the functions above.

| Runner | Cases that print `FAIL` |
|---|---|
| this unit's | none, in 20 runs of 12 s to 13 s each (PINNED, 2026-12-24) |
| the base's | all eight `sleep` cases and all three `failrows` cases; no `steady` case |
| the kill line taken out | all eight `sleep` cases, each naming a live pid |
| the line that sets `PS_BREACHED` taken out | `sleep:live`, `sleep:teardown`, `sleep:wall` |
| one pass's declaration taken out | that pass's own `sleep` case alone, for each of the three |
| every read answered as a breach | all eight `sleep` cases and all eight `steady` cases |
| a breach returned as 0 | all eight `sleep` cases |
| a failure returned as 0 with its rows kept | all three `failrows` cases |
| the second `ps` form tried after a breach | `sleep:group`, `sleep:residue` |

The stop probe of AC5 printed `ps gone` for each of its three signals. An EXIT trap that reaped two roots
through a hung `ps`, after a TERM, started one `ps` and ended with rc 143. `test_foreign_parity` passed with the
helper in its slice and failed without it.

### Inventory

| Name | Kind | Cell |
|---|---|---|
| `read_ps_table` | function, the runner | `sh.function` (`--suggest`: OK) |
| `resolve_procmon_scope` | function, the runner | `sh.function` (`--suggest`: OK) |
| `PS_BREACHED` | shell variable, the runner, never an environment knob | none grades it |
| `check_alive` | function, the evidence suite's case script | `sh.function` |
| `read_tg_want` | function, the evidence suite | `sh.function` |

### Files touched (estimate)

- `tools/run-gates/run-gates.sh`
- `tools/run-gates/run-gates.evidence.test.sh`, the block, the stub's pattern, V3's slice and the floor
- `tools/run-gates/run-gates.test.sh`, its three slices
- `tools/run-gates/measure_legs.py`, `test_foreign_parity`, which joins the two extracted functions
- `tools/run-gates/README.md`, the paragraph on HOST and the one on the census's `ps`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp: the manifest watches the runner
- `memory/project/shell-role.txt`, the rows of the runner and the evidence suite, by the ledger's widen verb, and
  that verb's record under `memory/builds/dTimedGlance/build/`. The canary's row stays: its three slices change
  within their lines, so its measured count does not rise and the verb refuses a widen that raises nothing
- `memory/project/code-purpose-pending.txt` and `memory/map/generated/symbols.json`, both generated
- `memory/LIVE.md`, `memory/backlog/TOOL.md` and `memory/builds/dTimedGlance/README.md`, the index generator's
  renders

### Rollout

One commit and no switch. The generated code-purpose list reads HEAD, so its render follows in a commit of its
own.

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
- perf / scale — one more fork per read for the shell that holds the bound, and a `mktemp` and an `rm` per group
  scan, which runs only after a ceiling fired. A leg that ends on its own costs nothing new.
- error / empty / loading states — a breach, a failure and an uncreatable file each read as unknown, in words.
  An empty answer now means only that the table was read and named nobody.
- observability — two new stderr lines, two new notes inside `RESIDUE` and one new process-monitor line, each
  with "did not answer".
- risks — a `ps` slower than 10 s (PINNED, the bound) on a loaded host now reads as unknown where today it is
  waited for, so a reap can leave descendants it would have found. It says so. On node d the real `ps -ef` ended
  with exit 139 in 2 of the 176 reads of 22 probe runs (PINNED, 2026-12-24). An edit to the runner reads every
  red OWN at the bar, so the landing is the owner's.
- testing — §6 by probe, and the block of §4 at the close.
- migration — N/A — no file, key or record changes shape.
- user docs — the kit README, by S10. No page under `help/` describes the reap or the serial retry.

## 6. Acceptance criteria

"The changed runner" is this tree's and "the base's" is the file at `3ee13693`. "The table probe" is §4's driver
over §4's block, both saved to scratch. No criterion runs a suite.

- **AC1** — When the table probe runs over the changed runner, each of the eight lines whose stub is `sleep`
  prints `ok`: the read was given up, the caller's answer or words say unknown, and no stub `ps` is left alive.
  Red when: the runner is the base's; all eight print `FAIL`, seven of them with `nothing inside the wait`.
  - cost: about 13 s, and about 125 s over the base's (PINNED, 2026-12-24).
- **AC2** — When the same run ends, each of the eight lines whose stub is `steady` prints `ok`: the tree is
  dead, the members are listed, a cleared attempt reads clean, and the monitor is delegated to.
  Red when: `read_ps_table` returns 3 before it asks; all eight print `FAIL`.
  - fixture: `steady:start` reads `delegating` only where `ps` has `-W`, which node d has. Elsewhere the block
    expects `other`.
- **AC3** — When the same run ends, the three lines whose stub is `failrows` print `ok`, so rows from a `ps`
  that failed are not read as a table.
  Red when: the function returns 0 for a non-zero exit and keeps the rows; all three print `FAIL`.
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
- **AC7** — When `grep -c 'read_ps_table' tools/run-gates/run-gates.test.sh` runs, it prints 3, one per slice.
  Red when: a slice is left as it is; its reap finds no such function and leaves the child alive.
  - figure: PINNED, three slices at `4136b5b07b`.
- **AC8** — When `grep -nE '[ (]ps (-[eW][^>|]*[>|]|"[$]@")' tools/run-gates/run-gates.sh | grep -v NOTE` runs,
  it prints one line, inside `read_ps_table`.
  Red when: the runner is the base's, where it prints six, or a caller keeps a `ps` of its own.
- **AC9** — When `grep -c 'left processes running' tools/run-gates/run-gates.sh` runs, it prints 0.
  `grep -c 'did not answer' tools/run-gates/README.md` prints at least 1, and
  `grep '^FLOOR_ASSERTIONS=' tools/run-gates/run-gates.evidence.test.sh` prints 437.
  Red when: a text or the floor is left as the base has it: 5, 0 and 418.

## 7. Gates

`run-gates canary` · `run-gates evidence` · `measure-legs selftest` · `govkit selftest` · `process-monitor census selftest` · `lexicon naming predicates` · `memory hygiene` · `recall floor` · `recall floor arms`

New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC1 AC2 AC3 AC4 · the 19 cases of §4's block; staged by the base's runner for `sleep` and `failrows`, by a helper that always returns 3 for `steady`, and by each pass's declaration taken out in turn · FLOOR_ASSERTIONS up by 19

What the block does not check: a `ps` that `kill -9` cannot end; a snapshot file that cannot be made, which
takes the same branch as a failed read; and the five callers' lines, which AC9 reads by text. AC5 to AC9 are
observed by hand, and the moved slices run in their own suites. Those suites are slow, so their runs are owed
until the owner's typed opt-in. The block adds about 13 s (PINNED, 2026-12-24) to the evidence suite, inside its
budget row's margin.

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

## 10. Reuse audit

The seam is `measure_foreign` in `tools/run-gates/run-gates.sh`, whose bounded read moves out into
`read_ps_table` and which becomes its first caller. For the shared read itself no existing seam fits: `git grep`
for `read -t` and `read -rt` over `tools/`, `skills/` and `.githooks/` finds that block and the scratch guard's
test inputs, and no other shell function bounds a `ps`. The arms extend the evidence suite's `ps-sleep` and
`ps-failrows` stubs and its `check_ps_gone`. No reuse scout record names this unit.

`gotchas.py --for-paths` over the four code files selects `fixture-passes-by-finding-nothing`, which the
`steady` controls answer, `bounded-through-a-pipe-is-unbounded`, which is why the table goes to a file, and
`floor-left-below-the-arms-it-guards`, which is S8's floor. The recall query returned the ask itself first, then
TOOL-aNamedWedge-2 and TOOL-dSteadyBar-10, which both set these reads aside as outside their scope, and
TOOL-dDerivedDocket-26, whose F5 chose the reap by process group.

Recall terms used: ps snapshot reap scan_group remove_descendants residue unknown bound breach census winpid teardown HOST retry
