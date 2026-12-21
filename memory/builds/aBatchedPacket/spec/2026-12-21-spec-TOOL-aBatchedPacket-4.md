# TOOL-aBatchedPacket-4 — the owner's `--repin` routed through the door's two in-process reads, the owner check unchanged

**Status:** CLOSED · rev-1 · 2026-12-21 · node a · Tier-1 · base 7ed4584d26 · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-21-build-TOOL-aBatchedPacket-4-1-acceptance-ledger.md](../build/2026-12-21-build-TOOL-aBatchedPacket-4-1-acceptance-ledger.md) | journal | — |
| [2026-12-21-build-TOOL-aBatchedPacket-4-deviation-1.md](../build/2026-12-21-build-TOOL-aBatchedPacket-4-deviation-1.md) | deviation | — |
| [2026-12-21-build-TOOL-aBatchedPacket-4-override-2.md](../build/2026-12-21-build-TOOL-aBatchedPacket-4-override-2.md) | override | — |
| [2026-12-21-prompt-TOOL-aBatchedPacket-4-2-prompt-writer.md](../prompts/2026-12-21-prompt-TOOL-aBatchedPacket-4-2-prompt-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-aBatchedPacket-4-3-spec-writer.md](../prompts/2026-12-21-prompt-TOOL-aBatchedPacket-4-3-spec-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-aBatchedPacket-4-4-prompt-writer.md](../prompts/2026-12-21-prompt-TOOL-aBatchedPacket-4-4-prompt-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-aBatchedPacket-4-5-builder.md](../prompts/2026-12-21-prompt-TOOL-aBatchedPacket-4-5-builder.md) | log | — |
| [2026-12-21-prompt-TOOL-aBatchedPacket-4-brief.md](../prompts/2026-12-21-prompt-TOOL-aBatchedPacket-4-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

`python tools/chain-packet.py --repin <instrument>` runs the packet instrument's own `main`
in-process with the door's two reads installed, as `--write` and `--check` already do. The owner's
re-pin then stops paying one `carries.py --report` child, and its history walk, per chain build.
Every packet it writes is the instrument's own bytes, and no instrument byte moves.

## 2. Scope (IN)

Below, `packet.py` names `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py`,
whose blob at `7ed4584d26` is `cab3bff165a1`, the blob `tools/chain-packet.py#INSTRUMENT_BLOBS`
pins for the `packet` role.

- **S1** — `tools/chain-packet.py#FAST_MODES` gains `"--repin"`. So `tools/chain-packet.py#main`
  installs both reads through `tools/chain-packet.py#set_reads` and calls `packet.main(argv)`
  in-process, under the same blob binding, `tools/chain-packet.py#scan_moved`, and the same
  fallback. Observed by AC1, AC2 and AC6.
- **S2** — The `packet` role's reliance comment beside `tools/chain-packet.py#INSTRUMENT_BLOBS`
  adds `cmd_repin`'s per-build `derive_sources` call to the points read against `cab3bff165a1`.
  The blob value stays as it is, and no memo is built: `read_tree` and `read_asks` already carry
  `functools.lru_cache` at that blob, and the comment already names them. Observed by AC3 and AC8.
- **S3** — The owner check is untouched. The instrument's `cmd_repin` still calls
  `derive_caller(os.environ, sys.stdin.isatty(), …)` and `read_confirmation` itself, and they read
  the door's own environment and console because the door calls the instrument's `main` in its own
  process. Nothing in the door stubs either, and only the instrument's `--fixture` supplies stand-in
  callers. Observed by AC5 and AC7.
- **S4** — The door's docstring lists `--repin <instrument>` among the in-process modes and no
  longer sends it down the child route. The suite header's "does not check" text names the
  `--repin` route beside the `--fixture` route, since no arm runs either. Observed by AC8.

## 3. Non-goals (OUT)

- Any byte under `memory/builds/dClosedLoop/build/`. The instrument's blob is pinned in every chain
  packet, and moving it owes another owner re-pin.
- Any change to `derive_caller`, `read_confirmation`, `scan_live_run`, or how the door treats stdin,
  the environment or the console.
- A new memo, cache or stored state in the door.
- A new suite arm. The only input of `--repin` the shortcuts touch is `derive_sources`, which
  `--parity` and the suite's arms CP3 to CP9 already grade.
- The `--repin=<instrument>` spelling. It matches no `FAST_MODES` entry and falls back to the child,
  slow and correct, exactly as `--write=<slug>` does today.
- A page under `help/`: none names the door, and its docstring is its user documentation.

## 4. Design

### Evidence

Read at `7ed4584d26`.

- `tools/chain-packet.py#main` takes the shortcuts only when an argument is in `FAST_MODES`. Else it
  appends "no shortcut mode in the arguments" to its reasons, prints the `chain-packet: shortcuts
  off` line and runs `tools/chain-packet.py#run_instrument`. `FAST_MODES` holds `--write`,
  `--check` and `--fixture`, so `--repin` takes that child route today, as the docstring says at
  `tools/chain-packet.py@5bfff35ca382:16`.
- `packet.py#cmd_repin` reads `read_tree()["rows"]` for the chain, runs `scan_live_run`, and only
  inside a live run calls `derive_caller(os.environ, sys.stdin.isatty(), lambda:
  read_confirmation(name, live))`. It then calls `render_text(derive_sources(s), pins, head,
  repins)` and `write_packet` once per chain build holding a packet.
- `packet.py#derive_sources` runs `[sys.executable, INSTRUMENTS[0], "--report", slug]` through the
  module's `subprocess.run`. That is the exact call `tools/chain-packet.py#set_reads` answers
  in-process, so `cmd_repin` meets the same report read that `render_packet` meets.
- `packet.py#read_tree` and `packet.py#read_asks` each carry `functools.lru_cache(maxsize=None)`
  (`packet.py@cab3bff165a1:242` and `:264`). `cmd_repin` passes one `tuple(chain)` to `read_asks`
  for every build, so both are read once per process on either route.
- Every other `subprocess.run` call `cmd_repin` reaches, among them `run_git`, `read_head_blob` and
  `read_asks`'s index call, falls through the door's `run` to the real `subprocess.run` unchanged.
- At `7ed4584d26` the tree holds 22 chain packets, one per chain build that has one, at
  `memory/builds/*/prompts/*-prompt-PLAY-dClosedLoop-1-packet.md`.

### The change

`FAST_MODES = ("--write", "--check", "--fixture", "--repin")`. That one entry routes the mode.
The rest of the unit is text. The reliance comment for `packet` names `cmd_repin`'s per-build
`derive_sources` call. The docstring's usage line lists `--repin <instrument>`, its opening sentence
names `--repin` beside `--check` and `--write`, and the child route's line keeps only "anything
else". The suite header's "does not check" sentence names the `--repin` route beside `--fixture`.

The fallback needs no new case. A moved `packet` role, or `tree_lib.py` missing, still prints the
shortcuts-off line and runs the instrument as a child. The git location notice of
`tools/chain-packet.py#set_reads` still declines the parent read under a `GIT_ENV_LEAKS` name.

### The probe

AC1, AC2 and AC6 run each route under this probe, written to the scratch directory, never to the
tree. It counts the processes the run itself starts through `subprocess.Popen`. A grandchild, such
as the git walk inside one `carries.py --report` child, is outside that count, so the count
understates the instrument's cost and never the door's.

```python
# probe.py <script> <args...>: run <script> as __main__, then print wall time and every process it started
import runpy, sys, time
spawned = []
sys.addaudithook(lambda event, args: spawned.append(
    args[1] if isinstance(args[1], str) else " ".join(map(str, args[1]))) if event == "subprocess.Popen" else None)
sys.argv, code, start = sys.argv[1:], 0, time.monotonic()
try:
    runpy.run_path(sys.argv[0], run_name="__main__")
except SystemExit as e:
    code = e.code
print(f"probe: wall {time.monotonic() - start:.1f} · started {len(spawned)} · "
      f"report children {sum('--report' in s for s in spawned)}", file=sys.stderr)
for s in spawned:
    print(f"probe: spawned {s}", file=sys.stderr)
sys.exit(code)
```

### The fixture

Two scratch clones, `a` and `b`, of this repository at the built commit, under one scratch
directory. In each, every `memory/builds/*/RUN.md` gets a last line `phase: LANDED` in the working
tree, so `packet.py#scan_live_run` finds no live chain run and `cmd_repin` asks for no owner. The
edit is needed: at `7ed4584d26` the chain builds `dLinkedLibrary` and `dTotalRecall` read `HELD`,
so the run is live. Both clones carry the same edit, so the packets they render are compared like
with like.

```bash
S=<scratch dir>; P=memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py
(cd "$S/a" && python "$S/probe.py" "$P" --repin deviations.py) >"$S/a.out" 2>"$S/a.err"
(cd "$S/b" && python "$S/probe.py" tools/chain-packet.py --repin deviations.py) >"$S/b.out" 2>"$S/b.err"
for p in "$S"/a/memory/builds/*/prompts/*-prompt-PLAY-dClosedLoop-1-packet.md; do
  cmp "$p" "$S/b/${p#"$S"/a/}" || echo "DIFFERS $p"; done
```

### Files touched (estimate)

- `tools/chain-packet.py`
- `tools/chain-packet.test.sh`

### Alternatives rejected

- **A memo for the build-independent reads.** `read_tree` and `read_asks` are already cached in the
  instrument, so a door-side memo would store a second copy of a value the instrument owns.
- **One `carries.py --report` pass shared across every chain build.** The in-process report already
  skips the history walk, which is the cost. Sharing `design()` across builds would add state to
  the door for a saving nobody has measured.
- **A new suite arm for `--repin`.** It would re-grade `derive_sources`, which `--parity` and arms
  CP3 to CP9 already grade, at the cost of a slow suite's extra minutes.

## 5. Acceptance criteria

- **AC1** — When the fixture's two runs of `--repin deviations.py` finish, the instrument in clone
  `a` and the door in clone `b` have each written the same 22 packets (count as at `7ed4584d26`),
  and `cmp` over each pair exits 0.
  Red when: the door's report read renders a coverage field the instrument's child does not, so
  one `cmp` prints a differing byte.
  cost: the instrument's run pays one report child and its history walk per chain build, the
  owner's reported slowness, unmeasured before this unit.
  fixture: the two clones of §4's fixture; the tree holds none today, and its chain run is live at
  `7ed4584d26`, which the `phase: LANDED` edit answers.
  figure: the packet count is DERIVED at observation by the glob over clone `a`, and must equal the
  number of `packet: <slug> · ... pinned` lines each run prints.
- **AC2** — When the door's run in AC1 finishes, `grep -c "chain-packet:" "$S/b.err"` prints 0, so
  no `chain-packet: shortcuts off` line and no in-process report fallback notice was printed. The
  probe's `report children` field reads 0, and no `probe: spawned` line names `--report` or
  `packet.py`'s path.
  Red when: `FAST_MODES` lacks `--repin`, so the door prints the shortcuts-off line and spawns the
  instrument as a child, which the spawned lines name.
- **AC3** — When `python tools/chain-packet.py --parity <slug>` runs for `dTrueNorth`,
  `dLinkedLibrary` and `dWitnessedBar`, each prints `chain-packet: parity <slug> · identical` and
  exits 0.
  Red when: the door's report read or parent read answers a build differently from the instrument,
  so a line reads `DIFFERENT`.
  cost: each run pays the instrument's walk once.
- **AC4** — When `python tools/chain-packet.py --fixture --plant pin --control repin` runs, it exits 0.
  Red when: the door's reads give the re-pinning control a finding, so the fixture prints one and
  exits 1.
  cost: just under five minutes on node `a` at `7ed4584d26`, beside a second process (PINNED
  2026-12-21), where it already exits 0.
- **AC5** — When `git diff --quiet 7ed4584d26 HEAD -- memory/builds/dClosedLoop/build/` runs at the
  built commit, it exits 0.
  Red when: the build edits an instrument, which moves a pinned blob and owes another owner re-pin.
- **AC6** — When AC1's two runs finish, each `probe:` summary line gives its wall time, its count
  of started processes and its count of report children. The unit's acceptance ledger pins all
  six, instrument against door, beside the node, the commit and the date.
  Red when: the door's wall time is not below the instrument's, or its report children are not 0.
  figure: PINNED in the acceptance ledger at measurement; this spec states no measured value.
- **AC7** — When, in a third scratch clone at the built commit with no `RUN.md` edited, so the
  chain run is live, `python tools/chain-packet.py --repin deviations.py` runs from the agent shell,
  it prints a `packet: refused: --repin is the owner's` line naming `an agent's call` and exits 1.
  Run again with neither agent marker set and stdin closed,
  `env -u CLAUDECODE -u AI_AGENT python tools/chain-packet.py --repin deviations.py </dev/null`,
  it prints the same refusal naming `no terminal on stdin` and exits 1. Neither run
  prints a `chain-packet:` line on stderr, and `git status --porcelain` in the clone stays empty.
  Red when: the door stubs or reroutes the environment or stdin, so either caller is admitted or
  refused for another reason.
  fixture: the live run at `7ed4584d26`, `dLinkedLibrary` and `dTotalRecall` at `HELD`, which the
  built commit holds unless a later landing moves them.
- **AC8** — When `grep -n -- "--repin\|cmd_repin" tools/chain-packet.py tools/chain-packet.test.sh`
  runs, it shows `"--repin"` in `FAST_MODES`, `--repin <instrument>` on the docstring's usage line,
  `cmd_repin` in the `packet` reliance comment, and the suite header's "does not check" sentence
  naming the `--repin` route. No line says `--repin` goes to the child.
  Red when: the docstring still routes `--repin` to the child, which is the text at
  `tools/chain-packet.py@5bfff35ca382:16`.

## 6. Gates

`chain-packet self-test` · `python reads (a name never bound, an import outside its guard)` · `encoding posture (text IO names its encoding)` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

Every path in §4's estimate trips only broad guards, by the checker's `--legs-for` at `7ed4584d26`.
The main loop runs the door's `--parity` of AC3 and the `cmp` of AC1. The door's suite is an
owner-opt-in slow suite, so its run is owed, and runs only on the owner's typed grant. The bar runs
at the push boundary, through the lander `tools/push-main.sh`. No arm is added or moved.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-21 · initial draft.
