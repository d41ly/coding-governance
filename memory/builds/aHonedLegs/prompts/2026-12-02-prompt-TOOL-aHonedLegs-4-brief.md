# Brief — aHonedLegs: the render self-test's fixture children run concurrently

**Serves:** research TOOL-aHonedLegs-4
**Caused-by:** TOOL-aHonedLegs-1

## The prompt

> you are to build you fixes here, do not wait for the measurement session.

## The brief

### Goal
The leg `govkit acceptance matrix` spends nearly all of its wall in one place: its fifth shape
runs the installed `tools/playbook/render_playbook.py --selftest` inside a scratch install, and
that self-test starts its fixture children one after another. This unit starts those children
concurrently and reads each result where it is read today, so every arm line the self-test prints,
their order and its exit stay byte-identical.

### Items
1. `run_selftest` in `tools/playbook/render_playbook.py` starts four groups of independent child
   processes in sequence: `overlay.py --fixture`, `pins.py --fixture`, each `fixtures/row_kind.py
   --plant` row and each `fixtures/composition.py --plant` row. The same commands, argv, encoding,
   stdin and per-child timeout unchanged, are started under a bounded worker count, the two
   `--fixture` children first. Each arm then reads its own child's result, in today's order.

### Acceptance
- The main loop runs the old and the new `render_playbook.py --selftest` in one copy of a scratch
  install and the two outputs are byte-identical, exit code included.
- A probe of the changed code shows a result is handed to the arm of its own argv: with the
  results reversed, at least one arm reds.
- The count of child processes the self-test starts is unchanged, read from the profile wrapper.
- The self-test's wall falls, read from the same wrapper.

### Gates
`govkit acceptance matrix`, `playbook render selftest`, `playbook render wiring`, `lexicon naming
predicates`, `portability`, `gate-leg conformance`.

### Non-goals
- No change to any plant, to any expected exit or needle, to `fixtures/row_kind.py`,
  `fixtures/composition.py`, `overlay.py` or `pins.py`.
- No cache, no hold, guard, waiver, exemption, skipped plant, narrowed population or moved
  timeout or ceiling.
- No edit of `tools/govkit/matrix.py` or `tools/gate-legs.json`.
- No in-process call in place of a child process.

### Limitations
- The rows skipped where no roles kit is installed keep their `not run` line, printed at the place
  it is printed today, and start no child, as today.
- A child that times out or cannot start reds its own arm with the detail it carries today.
- The worker count is bounded and derived from the host, never above eight. (DERIVED)
- Each child already works in its own throwaway repository; the unit adds no shared state.
- The file ships to adopters: it imports no sibling kit and nothing outside the standard library.
- A slow self-test suite starts under an agent only on the owner's typed opt-in. The builder
  verifies with a probe of its own code and returns the need for a suite verdict.

### Reuse
- `tools/playbook/render_playbook.py`: `run_selftest`, its `check_arm`, and the two plant tables
  it iterates.
- `concurrent.futures.ThreadPoolExecutor` from the standard library, as TOOL-aHonedLegs-3 used it
  in `tools/memory-tree/deviation_join.py`.

## Drawn from the session

> spawn t=   49.2 dur=   28.3 python govkit.py apply --target scratch-install
> last mark [84.676, "ok scratch install: leg 'playbook render wiring' answers with a message, not a traceback"]
— agent, the profile of `python tools/govkit/matrix.py` at `958edb8a0`, started 10:51Z: every shape before the fifth was done by then, and the run was still inside the render self-test at 12:01Z (DERIVED)

>      53   1216.5  python row_kind.py --plant
>      11    322.9  python composition.py --plant
>       1    307.3  python overlay.py --fixture
>       1    153.1  python pins.py --fixture
— agent, the profile of the installed `render_playbook.py --selftest` in a copy of that scratch install, started 11:26Z: count and seconds per child kind, of 2125 s elapsed, contended (DERIVED)

## Owner confirmation

Asked: The render self-test, the matrix's whole cost, runs a long list of fixture plants one process after another; run them concurrently and read the answers in list order.
Answer: you are to build you fixes here, do not wait for the measurement session.
