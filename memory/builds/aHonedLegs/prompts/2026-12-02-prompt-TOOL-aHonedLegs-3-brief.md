# Brief — aHonedLegs: the two costliest merge-bar legs made faster with the same verdicts

**Serves:** research TOOL-aHonedLegs-3
**Caused-by:** TOOL-aHonedLegs-1

## The prompt

> you are to build you fixes here, do not wait for the measurement session.

## The brief

### Goal
The leg `routed commits name a specced unit` spends nearly all of its wall inside the deviation
join it hosts, `tools/memory-tree/deviation_join.py`. This build makes that join fast while every
line the leg prints, and its exit, stay byte-identical for every input.

### Items
1. `extract_authored` in `tools/memory-tree/deviation_join.py` starts one awk process per
   distinct text. The whole population of texts a run strips goes through ONE awk process
   instead, running the kit's own `GEN_REGION_AWK` program unchanged, with a reset of its state
   at each document boundary.
2. `read_row_commit` in the same file starts one `git log --reverse -S<row>` per rescope row and
   per ledger line, one after another. The same commands, argv unchanged, run concurrently under
   a bounded worker count, and each caller receives the answer its own command printed.

### Acceptance
- A parity arm in `deviation_join.py --selftest` strips a set of texts both ways, one awk process
  per text and one process for the set, and compares the outputs byte for byte. The set holds a
  text with a generated region, one with a nested or unclosed region, one with CRLF line ends, one
  with no final newline, an empty text, and two texts in a row where the first leaves a region
  open, so a missing state reset reds it.
- A parity arm runs the pickaxe of several planted rows serially and concurrently over the
  fixture repository and compares the answers.
- Each new arm is seen RED once on a staged break: the reset removed for the first, an answer
  handed to the wrong row for the second.
- The main loop runs the old and the new `deviation_join.py` under `routed_commits.py` over this
  repository at one commit, with and without `GATE_PUSH_BASE`, and the two outputs are
  byte-identical, exit code included.
- The count of processes the leg starts falls from one awk per text to one awk per run, read from
  the same wrapper that produced the profile.

### Gates
`routed commits name a specced unit`, `routed-commits selftest`, `memory hygiene`, `gate-leg
conformance`, `lexicon`, `portability`, and the arms census of `tools/memory-tree/`.

### Non-goals
- No cache of any verdict or of any strip output: nothing is stored, so nothing can be stale.
- No change to which commits a pickaxe reads, to its argv, or to `GEN_REGION_AWK`.
- No hold, guard, waiver, exemption, ceiling move or narrowed population.
- No edit of `tools/memory-tree/routed_commits.py`'s grading, of `tools/gate-legs.json`, or of
  the acceptance matrix; the matrix is a later unit of this build.
- No reimplementation of the awk program or of git's pickaxe in Python.

### Limitations
- The awk program is read from the unattended kit and never copied, as today. The batch wraps it:
  a rule ahead of it recognises a sentinel line, resets the program's state and prints the
  sentinel. The sentinel is a fresh random token per run, and a text that contains it is stripped
  by its own process, as today.
- The identity strip, `IDENTITY_STRIP`, and `set_gen_strip` keep their behaviour, and a strip a
  fixture set never outlives its call.
- A non-zero awk exit stays `Unmeasured` with the same message shape.
- The worker count is bounded and derived from the host, never above eight. (DERIVED)
- `routed_commits.py --selftest` holds the leg's own git spawn count constant; the join's
  concurrent commands keep the same count, only their timing changes.
- A slow self-test suite starts under an agent only on the owner's typed opt-in. The builder
  verifies with a fixture or a probe of its own code and returns the need for a suite verdict.

### Reuse
- `tools/memory-tree/deviation_join.py`: `extract_authored`, `check_material`, `read_gen_strip`,
  `set_gen_strip`, `read_row_commit`, `read_population`, and the fixture builder its self-test
  already drives.
- `concurrent.futures` from the standard library for the bounded workers; no new dependency.
- The history verdict store, `tools/memory-tree/history_store.py`, was considered as a cache for
  both and set aside: a pickaxe answer depends on the commit graph's simplification, so no cheap
  key is sound, and the batch already removes the awk cost without one.

## Drawn from the session

> the two legs must be sped up "for the same end outcome" and "current times are unacceptable"
— owner, as quoted in the task brief of 2026-12-02

> direct ['awk  { if (g > 0) g--; next } !g', 16182, 963.9]
> direct ['git log -S', 1102, 529.7]
— agent, the profile of `python tools/memory-tree/routed_commits.py` at `d10208f4a`, run 09:35Z, wall 1635.0 s, contended (DERIVED)

> {"label": "routed-range", "rc": 1, "wall_s": 1447.7, "direct_spawns": 17323
— agent, the same profile with `GATE_PUSH_BASE` five commits back, run 10:09Z (DERIVED)

## Owner confirmation

Asked: Waiting on the node: the measurement session's full bar with self-tests had finished 2 of 233 legs at 09:24Z, so no timing has been taken yet. (PINNED, run record 20261202T090059Z-1854)
Answer: you are to build you fixes here, do not wait for the measurement session.
