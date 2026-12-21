# Brief — dClosedLoop: the coverage instrument made fast

**Serves:** research PLAY-dClosedLoop-41 TOOL-dClosedLoop-1
**Caused-by:** PLAY-dClosedLoop-41

## The prompt

> Make the dClosedLoop coverage instrument `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-carries.py` fast, with its output unchanged byte for byte.

## The brief

### Goal
`carries.py` reads spec revisions only in the modes that use them, and reads them in batches where it does,
so a `--report` takes seconds and the join minutes instead of about an hour each, with the same bytes.

### Items
1. `--report <slug>` reads no revision: `real_specs` returns every spec with an empty revision list there,
   the shape the chain-packet door's `run_report` already builds in-process.
2. Where revisions are read (the join, with or without `--build` and `--exit`), every `<sha>:<path>` read goes
   through ONE `tree_lib.read_blobs_at` call, a lone CR folded to LF and a deleted revision read as the empty
   text, as the old `git show` read returned them.
3. The per-spec `git log --format=%H -- <path>` keeps its argv, so each revision list keeps `git log`'s commits
   in its order, newest first, merge commits included; the logs run in `deviation_join`'s bounded pool.
4. The chain-packet door's `INSTRUMENT_BLOBS["carries"]` takes the new blob, its reliance points read again
   against the new bytes, and every chain packet's carries pin moves to it by the owner's console re-pin,
   `python tools/chain-packet.py --repin memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-carries.py`.

### Acceptance
- At one commit, `--report` for dTrueNorth, dLinkedLibrary and dWitnessedBar, `--build dTrueNorth` and
  `--fixture` print the same bytes before and after: `cmp` exits 0 on each pair.
- Wall time and process count of each run, before and after.
- After the re-pin, 22 of 22 packets carry the new carries blob and none the old, and the door runs
  `--check` with no `chain-packet: shortcuts off` line.

### Gates
The bar, `bash tools/run-gates/run-gates.sh`, through `bash tools/push-main.sh`.

### Non-goals
- No change to a printed byte, a finding, its order or the report's grammar.
- No change to `tools/memory-tree/`, and no second revision reader.
- No change to what the drop arm reads: `design_lib.read_spec_revisions` (full history, no merges) is not
  swapped in, because its commit set differs from `git log -- <path>`'s on 100 of 2142 chain spec paths.
- No change to the packet instrument or the deviations instrument.

### Limitations
- The re-pin is the owner's, typed at a console; no agent runs it or routes around its owner check.
- Run with Python 3.15 on node `a`.
- A revision that is not UTF-8 raised under the old `git show` read; `read_blobs_at` answers it None, read here
  as the empty text.

### Reuse
- `tools/memory-tree/tree_lib.py#read_blobs_at`, the kit's one `git cat-file --batch` reader.
- `tools/memory-tree/deviation_join.py#PICKAXE_JOBS_MAX`, the pool bound PLAY-dClosedLoop-40 ran its per-spec
  logs under.
- TOOL-dGroundRules-112, the ask this answers; TOOL-dTrackedAtlas-18, the precedent for a re-pin and its
  `INSTRUMENT_BLOBS` entry landing together.

## Drawn from the session

> Read revisions only in the modes that use them. Where they are read, batch them through the kit's existing reader `tools/memory-tree/design_lib.py#read_spec_revisions`, which takes two git spawns whatever the count, or through `tree_lib.read_blobs_at`. Do not write a second reader. Keep `real_specs`'s shape exactly (`(path, text, revs)`, revs in `git log` order, newest first).
— agent (the handing session's task), 2026-12-21

> paths 2142 differing 100 merge shas in old lists 104
— agent, the comparison of `git log --format=%H -- <path>` with `read_spec_revisions` at 2dd07553, 2026-12-21

## Owner confirmation

Asked: the handing session's task, which closes "Route it through the loop: `/session-kickoff`, then a unit and a spec in build dClosedLoop. Land with `bash tools/push-main.sh`."
Answer: the task is the mandate; this session was started to do it, with no owner turn between.
