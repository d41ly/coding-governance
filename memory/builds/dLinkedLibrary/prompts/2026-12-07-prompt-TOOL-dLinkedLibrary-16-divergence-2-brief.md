**Serves:** journal TOOL-dLinkedLibrary-16
**Caused-by:** TOOL-dLinkedLibrary-16

# Divergence brief — TOOL-dLinkedLibrary-16, its S4 runs priced past the main loop's reach

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> speed this build up by: Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe. Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-16.md` (rev-8) to rev-9, so unit 16
can close at the run branch's head with what it has built. S1 to S3, S5, S6 and S8 are merged at `669b9c8fb`, with
the fix at `10a3e85fc`. The main loop prepared S4's twelve clones at rev-8 and cut each one's facts. It launched the
first run, `k1o1`, as workflow run `wf_4d6a2bda-6b1`, and then stopped it before the builder wrote anything. `k1o1`'s
status still reads empty at its parent `b7d685c0d` (DERIVED, the main loop's read after the stop).

- A `Workflow` script reads no file, so `tools/workflows/unattended-unit.js` takes `facts` only as the call's
  inline `args` (DERIVED, a grep of `tools/workflows/*.js` for a file read finds none).
- The spawn guard admits an `Agent` call only as a rendered role handoff (`tools/roles/spawn-guard.js`, its RULE 6),
  so no launcher agent can carry a call for the main loop.
- The twelve args files run 51048 to 93221 characters each, 860k in all (DERIVED, `C:/Temp/k<u><a><n>b/args.json`,
  each written by the main loop with `json.dump`). Every launch is that much main-loop output, and it stays in
  the main loop's context, so S4 costs several compactions. One file is past what a single read can hold.
- AGENTS.md's `[cost]` practice reads a check nobody can afford to run as never run.

### Items

- **R1 — F7, where S4's runs go, settled here under the delegated mandate.** Options: (a) S4, S7 and AC6 leave
  this build. The main loop files a follow-up ask at the close: run the replay once `unattended-unit.js` can take
  `facts` by a path the main loop names, or from a session given that budget; (b) one attempt per arm, six runs,
  which still pastes 430k characters (DERIVED, half the 860k above) and drops the attempt pairing S4 and TOOL-dFairHearing-30 S2 rely on; (c)
  the twelve runs as written. Write F7 in section 8 with its mark, `RESOLVED (agent, 2026-12-07, delegated):` (a),
  then `options: (a) the replay handed to a follow-up > (b) one attempt per arm · pick: (a) the replay handed to a
  follow-up · admitted-by: principle.p18`. Restate S4 and S7 as out of scope in section 3, naming the follow-up and
  why, and drop AC6. S6's `derive_code_verdict` stays as built; its plants under S8 observe it.
- **R2 — what stays true of the prepared clones.** The spec's out-of-scope section records that the twelve clones stay on disk at rev-8's
  shape for the follow-up. `k1o1` is spent and never reused (TOOL-dFairHearing-30 S3), so that arm's two runs are
  `k1o2` and a new `k1o3`, and every other clone is unused.
- Every bare `path:line` cite is re-spelled with a symbol or a section. Write no numeric fact without an id, a
  path#symbol, PINNED or DERIVED on its line. Leave every `KIT_*_VERSION` constant and `gov:kit` marker to the
  lander. List these items and this brief in the section 9 rev-9 line.

### Acceptance

- Unit 16 is at rev-9, `INPROGRESS`, and its section 9 rev-9 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-16` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. Everything built stays as merged.
- Any spec but unit 16.
- The harness change itself, which is the follow-up's and not this build's.
