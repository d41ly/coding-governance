# TOOL-dTimedGlance-3 — the tree kill words its line from its own kill, and each half of the bounded read has an arm of its own

**Status:** CLOSED · rev-1 · 2026-12-24 · node d · Tier-2 · base a8e0631e · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dTimedGlance-1-agent-ledger.md](../build/2026-12-24-build-TOOL-dTimedGlance-1-agent-ledger.md) | log | TOOL-dTimedGlance-1 |
| [2026-12-24-build-TOOL-dTimedGlance-3-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dTimedGlance-3-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-dTimedGlance-3-widen-2.md](../build/2026-12-24-build-TOOL-dTimedGlance-3-widen-2.md) | widen | — |
| [2026-12-25-build-TOOL-dTimedGlance-3-red-fix-1.md](../build/2026-12-25-build-TOOL-dTimedGlance-3-red-fix-1.md) | red-fix | — |
| [2026-12-24-prompt-TOOL-dTimedGlance-3-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dTimedGlance-3-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dTimedGlance-3-2-builder.md](../prompts/2026-12-24-prompt-TOOL-dTimedGlance-3-2-builder.md) | log | — |
| [2026-12-24-prompt-TOOL-dTimedGlance-3-3-builder.md](../prompts/2026-12-24-prompt-TOOL-dTimedGlance-3-3-builder.md) | log | — |
| [2026-12-24-prompt-TOOL-dTimedGlance-3-brief.md](../prompts/2026-12-24-prompt-TOOL-dTimedGlance-3-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

When the process table does not answer, the tree kill says what its own `kill -9` did, never that it killed a
process it did not. Each behaviour TOOL-dTimedGlance-1 added gets an arm that reds when that behaviour alone
breaks. This is the batch of the medium and the lows of
`memory/builds/dTimedGlance/reviews/2026-12-24-review-TOOL-dTimedGlance-1-diff-review-round1.md`, called "the
review" below.

## 2. Scope (IN)

The order is the build order: S1 first, so no later observation reds by timing.

- **S1** — The review's L2. The evidence block's `wall` case waits until the wall watcher's own pid is gone, and
  only then counts the watcher's lines. Observed by AC2.
- **S2** — The review's M1. A new caller case, `worker`, gives `check_residue_gone` a worker pid file and no
  group file, under the `sleep`, `steady` and `failrows` stubs. The `live` cases stay, for the breach that the
  two reads share. Observed by AC3.
- **S3** — The review's L1. On an unread table `remove_descendants` words its line from the status of its own
  `kill -9`, and asks `kill -0` only after a kill that failed. The line has four forms, and each keeps `the process
  table did not answer` and `its descendants are unknown`. The comment above the function and one sentence of
  `tools/run-gates/README.md` say the same. Observed by AC4, AC5 and AC7.
- **S4** — A new case, `failrows:dead`, runs that function over a root that is already dead and asserts the
  already-gone words. Observed by AC4.
- **S5** — The review's L3. The `steady` cases start with `PS_BREACHED=1` exported, and the block's slice takes
  `unset PS_BREACHED` only from the line directly after the closing brace of `read_ps_table`. Observed by AC6.
- **S6** — `FLOOR_ASSERTIONS` in the evidence suite moves once, from 437 to 441 (PINNED at `a8e0631e`, plus the
  four new cases), with its dated comment line. Observed by AC1 and AC7.
- **S7** — The review's L4 and its two checklist entries are done already, in commit `d540d494b1`: the README's
  roster has no Status column, and `memory/gotchas/fixed-sleep-does-not-place-a-signal.md` and
  `memory/gotchas/observed-by-claim-no-arm-discharges.md` carry the instances. NOT OBSERVED here, because this
  unit owes no edit for them.

## 3. Non-goals (OUT)

- What the reap kills, the bound of a read, and every other caller's words or answers.
- A `ps` that exits 0 with rows missing, and a fallback for an MSYS `ps -ef` that crashes. The ask
  TOOL-dTimedGlance-2 holds both.
- The two reviewer findings that were refuted.
- An edit of TOOL-dTimedGlance-1's spec, which is CLOSED, or of any record of dSteadyBar.
- The kit's version line, the landing, a slow suite without the owner's typed opt-in, and another review round.

### Edges

- **consumes-from** external — `read_ps_table`, its callers and the evidence block, all built on this branch by
  TOOL-dTimedGlance-1. That unit is CLOSED, and this one edits none of its records.

## 4. Design

### The message

In `tools/run-gates/run-gates.sh#remove_descendants`, the unread-table branch becomes:

```bash
  if ! { snap=$(mktemp 2>/dev/null) && read_ps_table "$snap" -ef; }; then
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
```

- `kill -0` never follows a kill that succeeded. It still answers for a killed process whose parent has not
  reaped it, so it would call a dead root alive.
- `left` is the function's own local, and this branch returns before the survivor loop that also uses it.
- The comment above the function reads: "A TABLE IT COULD NOT READ still sends KILL to the pid it was given. The
  line says what that kill did, from its own status, and that the descendants are unknown, because silence here
  means the tree is gone. A snapshot file that cannot be made is the same case."
- In `tools/run-gates/README.md@3a91de7cea:1068`, "The tree kill then still kills each leg's own root process and
  names its descendants as unknown" becomes "The tree kill then still sends KILL to each leg's own root process,
  says whether that reached it, and names its descendants as unknown".
- A grep of `tools/`, `help/`, `skills/` and `.githooks/` finds the present wording in the runner alone, so no
  reader parses it.

### The arms

This is the whole change to the block that begins `# TOOL-dTimedGlance-1: every other` in
`tools/run-gates/run-gates.evidence.test.sh`, against blob `42cbd8b94a`. A `-` line goes and the `+` line under it
takes its place. An added case line goes beside the case it resembles: `dead` after `walk`, `worker` after
`live`, the `said=gone` pattern directly before the `did not answer` pattern, and the two `failrows` wants after
`failrows:walk`.

```diff
-awk '/^(read_ps_table|scan_descendants|remove_descendants|scan_group|remove_group_residue|run_leg_reap|run_outstanding_reap|arm_wall|check_residue_gone|resolve_procmon_scope)\(\) \{/,/^}/; /^GATE_REAP_BOUND=/' "$RUNNER" > "$tmp/tg-fns.sh"
+# The `unset` is taken only from the line under its function's closing brace, so a deleted one and a moved
+# one are both missing here, and the steady cases, which start with PS_BREACHED exported, then red.
+awk '/^(read_ps_table|scan_descendants|remove_descendants|scan_group|remove_group_residue|run_leg_reap|run_outstanding_reap|arm_wall|check_residue_gone|resolve_procmon_scope)\(\) \{/,/^}/; /^GATE_REAP_BOUND=/
+  /^read_ps_table\(\) \{/ {b=1} b && /^}/ {e=NR; b=0} e && NR==e+1 && /^unset PS_BREACHED$/' "$RUNNER" > "$tmp/tg-fns.sh"
+  dead)     kill -9 "$r"; while kill -0 "$r" 2>/dev/null; do sleep 0.1; done; remove_descendants "$r" 2> "$d/said" ;;
+  worker)   echo "$r" > "$WORK/1.pid"; check_residue_gone 1 ""; rc=$?; echo "$RESIDUE" > "$d/said" ;;
-            while [ "$(check_alive root)" != none ]; do sleep 0.1; done ;;
+            while kill -0 "$WALL_PID" 2>/dev/null; do sleep 0.1; done ;;
+  *"did not answer"*" already gone "*"its descendants are unknown"*) said=gone ;;
-tg_all="failrows:walk failrows:group failrows:clean"
-for tg_c in walk group residue live clean teardown wall start; do tg_all="sleep:$tg_c steady:$tg_c $tg_all"; done
+tg_all="failrows:walk failrows:dead failrows:group failrows:worker failrows:clean"
+for tg_c in walk group residue live worker clean teardown wall start; do tg_all="sleep:$tg_c steady:$tg_c $tg_all"; done
-  CN_PS_SELF="$tg_d/self" PATH="$cn_pd/ps-${tg_k%:*}:$PATH" bash "$tmp/tg-case.sh" "$tmp/tg-fns.sh" "${tg_k#*:}" "$tg_d" "$tmp/tg-start.sh" >/dev/null 2>&1 & echo "$!" > "$tg_d/pid"
+  tg_b=""; [ "${tg_k%:*}" = steady ] && tg_b=PS_BREACHED=1   # which the runner's own `unset` must undo
+  env $tg_b CN_PS_SELF="$tg_d/self" PATH="$cn_pd/ps-${tg_k%:*}:$PATH" bash "$tmp/tg-case.sh" "$tmp/tg-fns.sh" "${tg_k#*:}" "$tg_d" "$tmp/tg-start.sh" >/dev/null 2>&1 & echo "$!" > "$tg_d/pid"
+    failrows:dead)               TG_WANT="rc=0 roots=23 kids=123 asked=0 said=gone" ;;
+    failrows:worker)             TG_WANT="rc=1 roots=123 kids=123 asked=0 said=unknown1" ;;
-    sleep:live)                  TG_WANT="rc=1 roots=123 kids=123 asked=1 said=unknown1" ;;
+    sleep:live|sleep:worker)     TG_WANT="rc=1 roots=123 kids=123 asked=1 said=unknown1" ;;
-    steady:live)                 TG_WANT="rc=1 roots=123 kids=123 asked=0 said=listed" ;;
+    steady:live|steady:worker)   TG_WANT="rc=1 roots=123 kids=123 asked=0 said=listed" ;;
```

- **`wall`** (S1). `arm_wall` runs in the case's own shell, so `WALL_PID` is set there. The block's outer wait
  of 60 s (PINNED at `42cbd8b94a`) bounds a watcher that hangs.
- **`worker`** (S2). With no group file, only the first half of `check_residue_gone` can give the answer.
- **`dead`** (S4). The root is killed and waited for, and its child lives. The `said=gone` pattern asks for all
  three phrases. It sits above the `did not answer` one, so a `walk` case whose line wrongly says already gone
  reds too.
- **`PS_BREACHED=1`** (S5). It goes to the `steady` cases through `env`, so it never reaches the suite's shell.
  The callers that keep a memory of their own overwrite it, so four `steady` cases carry this guard: `walk`,
  `group`, `residue` and `start`.
- The floor's comment line: `# RAISED 437 -> 441 by TOOL-dTimedGlance-3 on 2026-12-24: the block's four new
  cases, one assertion each.` It goes directly above the line that TOOL-dTimedGlance-1 wrote there.

**The table probe** is the changed block, cut out to a scratch file from its first comment line to the line
before `# --- AC14:`, and run as `bash <driver> <runner> <block>`. The driver is the one in §4 of
`memory/builds/dTimedGlance/spec/2026-12-24-spec-TOOL-dTimedGlance-1.md`. Two probes never run at once with the
same scratch folder, since each removes it.

### What was observed

All on node d on 2026-12-24 (PINNED), over scratch copies of the runner at `865e2c66e8` with the message above.
"The present block" is the one at `42cbd8b94a`.

| Runner | Block | Cases that print `FAIL` |
|---|---|---|
| with the message above | changed | none in 11 of 12 runs, 12 s to 16 s each (PINNED, 2026-12-24); in the other, `steady:walk` |
| the unread-table `RESIDUE` of `check_residue_gone` replaced by `:` | changed | `sleep:worker`, `failrows:worker` |
| its `scan_descendants` `RESIDUE` replaced by `:` | changed | `steady:worker` |
| the one at `865e2c66e8` | changed | `failrows:dead` |
| an `rm` that sleeps 1 s (PINNED, the stub's own value) | present | `sleep:wall`, with `said=unknown2` |
| the same `rm` | changed | none |
| the `unset` line deleted | changed | `steady:walk`, `steady:group`, `steady:residue`, `steady:start` |
| the `unset` line moved below the start-up lookup | changed | the same four |
| the same moved line, with a bare `/^unset PS_BREACHED$/` in the slice | changed | none, so a bare pattern misses the move |
| each of the two `RESIDUE` breaks and the two `unset` breaks | present | none, which is the gap the review named |

The one red over the correct runner read `said=silent` with the child still alive. That is the shape
TOOL-dTimedGlance-1's ledger recorded for an MSYS `ps` that answers with rows missing, which the ask
TOOL-dTimedGlance-2 holds. Its cause was not established here either.

The AC5 probe printed the form that AC5 names for each of its five arguments.

### Inventory

No function, key or file is minted. The case names `worker` and `dead`, the word `gone` and the variable `tg_b`
live inside the block, and no naming cell grades them.

### Files touched (estimate)

- `tools/run-gates/run-gates.sh`
- `tools/run-gates/run-gates.evidence.test.sh`, the block and the floor
- `tools/run-gates/README.md`, one sentence
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp: the manifest watches the runner
- `memory/project/shell-role.txt`, the rows of the two shell files, by one `ratchet.py widen` call, and that
  verb's record under `memory/builds/dTimedGlance/build/`
- `memory/builds/dTimedGlance/build/2026-12-24-build-TOOL-dTimedGlance-3-acceptance-ledger.md`
- `memory/LIVE.md`, `memory/backlog/TOOL.md` and `memory/builds/dTimedGlance/README.md`, the index generator's
  renders

### Rollout

One commit and no switch: a changed diagnostic line and test arms.

### Alternatives rejected

- **`kill -0` after every kill**, the finder's first form for L1. The review judged it unsound, for the reason
  given under the message.
- **A bare `/^unset PS_BREACHED$/` in the slice**, the finder's form for L3. It also collects a line that was
  moved below the first use.
- **`live` split into two cases.** It would lose the one check that two reads share one breach.

## 5. Production-readiness checklist

- security — no new write path and no new kill. The line prints the argument the function was given, which its
  callers read from the run's own pid files.
- perf / scale — one builtin `kill -0`, and only after a kill that failed.
- error / empty / loading states — the four forms cover a kill that was sent, a process already gone, a process
  that survives, and an argument that is no pid. The empty string is the last of these.
- observability — one stderr line changes its words. Nothing reads it by machine.
- risks — a `steady` case can still red over a correct runner when the MSYS `ps` answers with rows missing, which
  TOOL-dTimedGlance-2 holds. One of 12 probe runs read that way (PINNED, 2026-12-24). An edit to the runner reads
  every red OWN at the bar, so the landing is the owner's.
- testing — §6 by probe, and the changed block at the close.
- migration — N/A — no file, key or record changes shape.
- user docs — the kit README's sentence, by S3. No page under `help/` describes the reap.

## 6. Acceptance criteria

"The changed runner" and "the changed block" are this tree's. A staged break is a scratch copy, never an edit of
the tree. No criterion runs a suite.

- **AC1** — When the table probe runs the changed block over the changed runner, it prints 23 `ok` lines and no
  `FAIL`.
  Red when: a case is lost from the `tg_all` list, or a caller's answer moves.
  - cost: 12 s to 16 s a run (PINNED, 2026-12-24); the one red run took 26 s (PINNED, 2026-12-24).
  - figure: DERIVED, one line per member of `tg_all`; the 19 cases at `a8e0631e` and four new ones.
- **AC2** — When the probe runs with an `rm` that sleeps 1 s (PINNED, the stub's own value) first on the `sleep`
  cases' `PATH`, `sleep:wall` prints `ok` with `said=unknown3`.
  Red when: the case waits for the roots and not for `WALL_PID`; it reads `said=unknown2`.
  - fixture: the stub is `ps-sleep/rm` in the driver's scratch folder, written before the block is sourced.
- **AC3** — When the probe runs over a runner whose unread-table assignment of `RESIDUE` in `check_residue_gone`
  is replaced by `:`, `sleep:worker` and `failrows:worker` print `FAIL`. Over one whose `scan_descendants`
  assignment there is replaced by `:`, `steady:worker` prints `FAIL`. Over the changed runner all three print `ok`.
  Red when: the `worker` case also writes `1.tpid`; the group half then answers and both breaks read `ok`.
- **AC4** — When the probe runs over the changed runner, `failrows:dead` prints `ok` with `said=gone`.
  Red when: the runner is the one at `865e2c66e8`, whose line claims the kill; the case reads `said=unknown1`.
- **AC5** — When `remove_descendants`, cut out of the changed runner, is called with `read_ps_table` stubbed to
  return 1, it prints `was sent KILL` for a live pid, `already gone or cannot be signalled` for a dead one,
  `could not be killed` when a `kill` function fails for `-9` and answers for `-0`, and `nothing was killed` for
  `abc` and for the empty string. Each line also carries `the process table did not answer` and `its descendants
  are unknown`.
  Red when: `kill -0` is asked after a kill that succeeded, or a form drops either phrase.
- **AC6** — When the probe runs over a runner with the line `unset PS_BREACHED` deleted, and again with it moved
  below the start-up lookup, `steady:walk`, `steady:group`, `steady:residue` and `steady:start` print `FAIL` each
  time.
  Red when: the slice takes the line from wherever it stands, which leaves the moved one green, or the variable
  is not exported, which leaves both green.
- **AC7** — When `grep '^FLOOR_ASSERTIONS=' tools/run-gates/run-gates.evidence.test.sh` runs, it prints 441.
  `grep -c 'was killed and its descendants' tools/run-gates/run-gates.sh` prints 0, and
  `grep -c 'still kills each leg' tools/run-gates/README.md` prints 0.
  Red when: the floor or a text is left as the base has it: 437, 1 and 1.
  - figure: PINNED at `a8e0631e`.

## 7. Gates

`run-gates canary` · `run-gates evidence` · `measure-legs selftest` · `govkit selftest` · `process-monitor census selftest` · `lexicon naming predicates` · `memory hygiene` · `recall floor` · `recall floor arms`

New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC3 · `sleep:worker`, `failrows:worker` and `steady:worker`; staged by the two assignments of the first half of `check_residue_gone` taken out in turn · FLOOR_ASSERTIONS up by 3
New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC4 · `failrows:dead`; staged by the kill line of the runner at `865e2c66e8`, which claims a kill · FLOOR_ASSERTIONS up by 1
New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC2 · `sleep:wall`, changed; staged by an `rm` that takes 1 s (PINNED, the stub's own value) under the old wait · none
New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC6 · the `steady` cases, changed; staged by the `unset` deleted and then moved below the start-up lookup · none

What the block does not check: the `could not be killed` and `nothing was killed` forms, which AC5 observes by
hand, and the README's sentence. The suites are slow, so their whole runs are owed until the owner's typed opt-in.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft, the message and each arm's red prototyped on node d.

## 10. Reuse audit

The seam is `remove_descendants` in `tools/run-gates/run-gates.sh` and the process-table block that
TOOL-dTimedGlance-1 added to `tools/run-gates/run-gates.evidence.test.sh`, with that unit's probe driver. Both are
edited in place, and no existing seam fits better, since nothing else in `tools/` drives these callers: `PS_BREACHED`
is spelled in the runner alone. No reuse scout record names this unit.

`gotchas.py --for-paths` over the two code files selects `fixed-sleep-does-not-place-a-signal`, which S1 answers,
and `observed-by-claim-no-arm-discharges`, which S2 answers. The recall query returned the ask TOOL-dTimedGlance-2,
TOOL-dTimedGlance-1's spec and the review first, and no earlier decision on the wording of a failed kill.

Recall terms used: remove_descendants kill -0 survivor unreaped zombie PS_BREACHED read_ps_table check_residue_gone arm_wall WALL_PID detached watcher FLOOR_ASSERTIONS
