# Acceptance ledger — TOOL-aBatchedPacket-4

**Serves:** journal TOOL-aBatchedPacket-4
**Caused-by:** TOOL-aBatchedPacket-4

Built against spec rev-1 by the unit's builder as `90183c65a`. The main loop observed every line below on node a, 2026-12-21, in scratch trees cut from this repository. Each tree had every `memory/builds/*/RUN.md` removed in its working tree, so no chain run read as live and an agent could run `--repin`. Spec §4 says to append `phase: LANDED` instead; removing the file reaches the same `scan_live_run` result, and the instrument trees and the door tree carry the same edit. Every run is `--repin deviations.py`.

**Evidences:** TOOL-aBatchedPacket-4
- AC1 — `cmp` — 22 of 22 packets equal, 0 differ. Every tree sat at `7ed4584d26`, so both routes rendered under one `rendered at` HEAD. The door's tree held the built door `tools/chain-packet.py` blob `604a5eefd010` (equal to `90183c65a:tools/chain-packet.py`) in its working tree, and no packet reads the door. The instrument's own unmodified `--repin` ran once per chain build, in a worktree holding only that build's packet: `cmd_repin` re-renders only builds that hold one, so those 22 runs could go 8 at a time. Each wrote and printed exactly its one packet. A serial instrument run on the full tree had written dTrueNorth and dGroundRules, both equal by `cmp`, when it was stopped. (PINNED, 2026-12-21)
- AC2 — `grep -c "chain-packet:"` — 0 on the door's stderr, which is empty. The door started 0 `carries.py --report` children and printed 22 `pinned` lines. Each instrument run started exactly 1. (PINNED, 2026-12-21)
- AC3 — `chain-packet: parity <slug> · identical` — dTrueNorth (36,325 bytes, 3676 s), dLinkedLibrary (56,603 bytes, 4531 s) and dWitnessedBar (60,449 bytes, 3917 s), each exit 0, in this worktree at `fcd609a73`. (PINNED, 2026-12-21)
- AC4 — `--fixture --plant pin --control repin` — `byte compare green · completeness 0 findings … · pin arm 7 instruments, 0 findings`, exit 0, 137 s. (PINNED, 2026-12-21)
- AC5 — `git diff --quiet 7ed4584d26 HEAD -- memory/builds/dClosedLoop/build/` — exit 0 at `90183c65a`.
- AC6 — wall and processes — every process any Python in the run started was counted through a `subprocess.Popen` audit hook loaded by `sitecustomize`, grandchildren included. The spec's probe counts only the run's own children; this one counts more, which favours the instrument's count, never the door's. (PINNED, 2026-12-21)
  - the door, all 22 builds in one process: 1665.4 s, 21,186 processes, 0 report children. It ran beside the serial instrument run and another session's instrument `--repin`. (PINNED, 2026-12-21)
  - the instrument, per build: 23,692 processes for every build and 1 report child. Wall was 3373 s to 4484 s per build, under 6 to 8 such runs at once. For all 22 builds that is 521,224 processes and 90,848 s of summed wall, which is not a serial figure. The serial run took 40 min to its first packet and 33 min to its second. At that pace the serial re-pin is about 12 hours. (PINNED, 2026-12-21)
  - so the re-pin's process count falls about 25-fold at `7ed4584d26`. Nearly all of the door's remaining processes there were the chain derivation's run reads, made once per build. (PINNED, 2026-12-21)
- AC1, AC2 and AC6 again at the merge `c3e9552b4d` (tree `63e5e7448f18`, the tree the measured merge `f0624f82aa` held before its subject was rewritten). That merge brought in TOOL-dLightToll-4, which answers the run reads from one `git cat-file --batch` and starts the asks child first. In one clone at that commit, with the same `RUN.md` edit:
  - the door, all 22 builds: 253.2 s, 2,144 processes, 0 report children, 22 `pinned` lines, stderr empty. (PINNED, 2026-12-21)
  - the instrument's own `--repin`, once per build, 8 at once, for dTrueNorth, dLinkedLibrary, dWitnessedBar, dDeclaredLoop, dOrderedCharter, dWellOiledMachine, dTotalRecall and dRankedPlan: 8 of 8 equal by `cmp` to the door's packets. Each took 23,692 to 23,695 processes, 1 report child and 3974 s to 3988 s of wall. (PINNED, 2026-12-21)
  - so against about 12 hours serial and 521,224 processes, the landed door re-pins every chain packet in about 4 minutes with 2,144 processes. (PINNED, 2026-12-21)
- AC7 — the owner check — builder, in a scratch clone at `a7dca2da05` with the chain run live: as an agent, `packet: refused … an agent's call`, exit 1; with neither agent marker and an empty pipe on stdin, `… no terminal on stdin`, exit 1. No `chain-packet:` line, and `git status --porcelain` unchanged. The spec's `</dev/null` gives a console on win32, as `…-deviation-1` records.
- AC8 — `grep -n -- "--repin\|cmd_repin"` — builder: `"--repin"` in `FAST_MODES`, `--repin <instrument>` on the usage line, `cmd_repin` in the `packet` reliance comment, and the suite header naming the `--repin` route. No line sends `--repin` to the child.

The door's suite, `chain-packet self-test`, was not run: it is an owner-opt-in slow suite and no arm moved. Self-review (Tier-1): the diff is one `FAST_MODES` entry and text. `set_reads` already answers the report call `derive_sources` makes, and every other `subprocess.run` that `cmd_repin` reaches falls through unchanged. `derive_caller` reads `os.environ` and `sys.stdin` in the door's own process, which is the console it was started from.

## The instruments

`repin-run.sh <tree> <label> <cmd…>` ran a command in a tree and logged its wall time, exit and spawns:

```bash
set -u; D=$1; L=$2; shift 2; SP=<scratch>
cd "$D"; rm -f $SP/$L.spawn
s=$(date +%s.%N); SPAWN_LOG=$SP/$L.spawn PYTHONPATH=$SP/hook "$@" > $SP/$L.out 2> $SP/$L.err; rc=$?; e=$(date +%s.%N)
echo "$L rc=$rc wall=$(python -c "print(round($e-$s,1))")s spawns: $(sort $SP/$L.spawn | uniq -c | tr '\n' ' ')" | tee $SP/$L.sum
```

`hook/sitecustomize.py`, loaded by every Python the run started:

```python
import os, sys
_log = os.environ.get("SPAWN_LOG")
if _log:
    with open(_log, "a") as f: f.write("start python\n")
    def _h(ev, args):
        if ev == "subprocess.Popen":
            with open(_log, "a") as f: f.write("popen %s\n" % (os.path.basename(str(args[1][0] if isinstance(args[1], (list, tuple)) else args[1])),))
    sys.addaudithook(_h)
```

`worker.sh <n> <build>…`: one worktree of the instrument's tree at `7ed4584d26`, and for each build the tree restored, every other packet removed, and the instrument's own `--repin deviations.py` run:

```bash
[ -d $W ] || git -C $SP/cloneA worktree add -q --detach $W 7ed4584d26
cd $W; rm -f memory/builds/*/RUN.md
for B in "$@"; do
  git checkout -q -- memory/builds; rm -f memory/builds/*/RUN.md
  P=$(grep "^$B " $SP/builds.txt | cut -d' ' -f2)
  for q in memory/builds/*/prompts/*-prompt-PLAY-dClosedLoop-1-packet.md; do [ "$q" = "$P" ] || rm -f "$q"; done
  bash $SP/repin-run.sh $W inst-$B $PY memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py --repin deviations.py >/dev/null
  cp "$W/$P" $SP/inst/$B.md
done
```

`builds.txt` is the door's 22 `packet: <slug> · … · <path>` lines, cut to slug and path. The compare is `cmp -s $SP/inst/<slug>.md <door tree>/<path>` for each slug.
