# Brief — dClosedLoop: the departures instrument made fast

**Serves:** research PLAY-dClosedLoop-40
**Caused-by:** PLAY-dClosedLoop-40

## The prompt

> Make `python memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-deviations.py --report <slug> [--write|--check]` fast. On a Windows machine it takes about 80 minutes per run for one build, and a landing needs at least two runs (`--write`, then `--check`).

## The brief

### Goal
`deviations.py --report <slug>` reads one build's population, not all 22 chain builds', and reads its git
history in batches, so a landing's `--write` and `--check` each take minutes, not 80, with the same bytes.

### Items
1. `read_population(root, pin, slug)` runs its spec-revision, ledger, rescope and hand-back arms over `slug`'s
   build alone when a slug is given, and asks for an audit pin's adding commit only for a review pinning a unit
   those arms read. `spec_of` still maps every chain build's units, because a rescope or hand-back row may name
   another build's unit.
2. Every `<rev>:<path>` read the population and the report make in a loop goes through ONE
   `tree_lib.read_blobs_at` call per loop, folding a lone CR to LF as the old `text=True` read did.
3. `check_ancestor` is answered from the parent map of the one `git log` `read_commit_log` already runs.
4. The per-spec `git log` of `read_spec_revisions` keeps its argv and runs in a bounded thread pool, as
   `deviation_join.read_row_commits` runs its pickaxes.
5. A text's gen-region strip runs once per distinct text.

### Acceptance
- `--report dWellOiledMachine` at `5de5f342f`, the instrument before and after, prints the same bytes.
- `--fixture` and `--report dTrueNorth --fixture`, every plant composed, print the same bytes before and after.
- The wall time of `--report dWellOiledMachine --write` and `--check`, measured after, beside the 80 minutes before.

### Gates
The bar, `bash tools/run-gates/run-gates.sh`, through `bash tools/push-main.sh`.

### Non-goals
- No change to a rendered byte, a member's order, an entry or the report's grammar: citing a §8 mark by its fork
  id instead of its line number changes the bytes and is a unit of its own.
- No change to `tools/memory-tree/`; the product successor `deviation_join.py` is not touched.
- No population or fixture semantics change.

### Limitations
- The instrument's blob is pinned in every departures report's Head: a report written before this unit
  re-renders red on that Head line alone, which is the pin doing its job.
- Run it with Python 3.15 on node `a`.

### Reuse
- `tools/memory-tree/tree_lib.py#read_blobs_at`, the kit's one `git cat-file --batch` reader, which
  `deviation_join.read_blobs` wraps.
- `tools/memory-tree/deviation_join.py#read_row_commits`, the bounded pool over one git command per request.
- `tools/memory-tree/deviation_join.py#read_ancestors`, the reachability walk over a parent map.

## Drawn from the session

> The product successor `tools/memory-tree/deviation_join.py` already has a batched blob reader, `read_blobs`. Reuse it, or the same `git cat-file --batch` pattern, rather than writing a second one.
— agent (the handing session's task), 2026-12-21

> The rendered report must stay byte-identical for an unchanged tree. Prove it by rendering `--report dWellOiledMachine` before and after the change at one commit and diffing the outputs.
— agent (the handing session's task), 2026-12-21

## Owner confirmation

Asked: the handing session's task, which closes "Done means: the same bytes, a measured wall time for both runs, and the change landed through `bash tools/push-main.sh`."
Answer: the task is the mandate; this session was started to do it, with no owner turn between.
