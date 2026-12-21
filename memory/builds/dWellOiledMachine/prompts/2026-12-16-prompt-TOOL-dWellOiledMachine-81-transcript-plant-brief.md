**Serves:** journal TOOL-dWellOiledMachine-81
**Caused-by:** TOOL-dWellOiledMachine-81

# Brief: spec 81 plants a limit through a transcript, so the fixtures that plant one keep firing the hold

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 81's builder handed the unit back unbuilt on 2026-12-16, at `7e5060d3b`, with one blocking defect in spec 81
rev-4.

S1 moves `extractResetUtc` in `tools/unattended/stall-recorder.js` from the payload's `quotaLimits` to the session
transcript's API-error record. Two fixture paths plant a limit through the payload today:
`tools/runtime/supervise.py#run_stall_recorder` builds a `StopFailure` payload carrying `quotaLimits.resetsAt` and no
`transcript_path`, and both `tools/runtime/supervise.py#run_plant_limit` (a reset an hour ahead) and the stub
`claude` in `tools/runtime/limits_fixture.py` (a weekly reset a week ahead) call it. Once S1 lands, both read
`reset=none`, the limit hold never fires, and the `runtime selftest` gate §7 names goes red, with unit 47's limits
fixture. Neither file is in §4's Files touched. AC4 is also red at HEAD already: `git grep -n resetsAt -- tools/runtime
tools/unattended` names `supervise.py` and `limits_fixture.py` beside the recorder.

The main loop resolved the fork by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority. The two
plants set different resets, relative to the clock, so one fixed fixture transcript cannot serve them. The lowest rung
is the one that keeps the callers as they are: `run_stall_recorder` keeps its signature, writes a one-line transcript
holding the API-error record in the shape S3's fixture carries, with its `resetsAt` at `resets_at`, and hands the
recorder that file's path as `transcript_path` in place of `quotaLimits`. The recorder then has exactly one reader of
the reset, and the fixture helper is its one writer.

The builder also found four stale citations: runlog's limit reading is now `tools/runlog/extract.py:761-766`;
format-guard reads `transcript_path` at `tools/hooks/format-guard.js:649`; the recorder's UNVERIFIED-field note sits at
its lines 31-34, and its main-module guard and exports at lines 135-136.

### Items

1. §2 gains an item for `tools/runtime/supervise.py#run_stall_recorder`: it writes the transcript line under the repo
   it is handed (a path that is not tracked, so no fixture commit carries it), names it in the payload as
   `transcript_path`, and drops `quotaLimits` from the payload. Its signature and both callers stay as they are.
2. §4 Files touched gains `tools/runtime/supervise.py`, and `tools/runtime/limits_fixture.py` for its module
   docstring alone, which today spells the payload field and should name the transcript instead.
3. AC4 is restated so that it holds after the build: `git grep -n "resetsAt" -- tools/runtime tools/unattended` names
   `stall-recorder.js` as the one reader, `supervise.py`'s `run_stall_recorder` as the one writer, and the fixture
   transcript; red when a second reader appears. Add an acceptance criterion observing that
   `run_plant_limit`'s plant still journals a `stall` line whose `reset=` is the planted instant, by the runtime
   fixture's own `--plant limit` command.
4. Every stale citation above is corrected, and every citation of a code file by line that a `path#symbol` form can
   name moves to that form.
5. Bump the rev to rev-5 and the date to 2026-12-16, keep the status INPROGRESS, and record the revision in §9 with a
   citation of this brief.

### Acceptance

The following checks pass over spec 81:
- `python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-81.md` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <that path>` exits 0.
- `grep -n "supervise.py" <that path>` prints the new §2 item, the Files touched row and AC4.
- `grep -n "extract.py:648\|format-guard.js:496" <that path>` prints nothing.

### Gates

The spec-token checker and hygiene check 12, over spec 81. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to any other spec: spec 65 and spec 47 are CLOSED and frozen, and spec 24 is a sibling's.
- No Python reader of the transcript: S4's ruling stands, and a fixture writer is not a reader.
- §8 stays with no open questions; the fork above is resolved, and the resolution is recorded in §9.

### Limitations

Write only spec 81, at `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-81.md`.

### Reuse

Spec 51's rev-7 is the shape to follow: a hand-back resolved by the main loop's M3 decision, the affected items
rewritten in place, and the revision recorded in §9 citing its brief.
