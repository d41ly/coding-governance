# Brief — dLightToll: the fixed cost of a commit, a dispatch and a read

**Serves:** research TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6
**Caused-by:** TOOL-dLightToll-1

## The prompt

> Background (from the session that started this one):
> Measured while running the unattended build dGradedGrowth on 2026-12-20. In its 211 active minutes, 57 were main-loop commands with no agent working, mostly index renders, dispatches and commits. Its 13 dispatches took 25 minutes. dGradedGrowth itself is still building on branch `branch/adoring-poincare-531d9e` and writes `tools/roles/`, `tools/gate-lint/` and `tools/playbook/`, so leave those files alone. The machine is Windows with Git Bash, where starting a process is costly. Held self-test suites need the owner's typed `slow suites:` line.
>
> Task:
> Cut the fixed cost every gov build pays on each commit and dispatch, with the same verdicts and byte-identical output.
>
> Targets:
> 1. `tools/memory-tree/gen_build_index.py --write` and `--check`. One run took 51 s under cProfile on 2026-12-20 at aa78e65014. `plan` was 45.7 s of it, and `read_carries_coverage` (which calls `derive_carries_coverage` in `check-spec-tokens.py`) was 23 s of that. That coverage feeds only chain builds' README regions. Other large parts: `read_spec_revisions` 8.6 s, `rosters` 6.4 s, `render_library_views` 3.8 s, and 128,268 path resolutions at 3.4 s. Key the expensive parts on the blobs they read, or skip them when none of their inputs moved.
> 2. `unattended.sh --dispatch` in `tools/unattended/unattended.sh`. `verb_dispatch` calls `run_spec_token_check`, which grades every spec through `check-spec-tokens.py`. Measured from `.git/runlog/driver.log` since 2026-12-06: 121 dispatches, median 155 s, 331 minutes in total. Grade only the specs whose bytes or cited files moved since the last green, or find why the whole corpus is needed. (PINNED, node d, 2026-12-20)
> 3. Small: `tools/hooks/annotations-read.js` takes about 470 ms per call, against about 50 ms for each other hook, on every Bash, Read and Grep call.
>
> Profile again first, since the tree will have moved. Check for an existing ask or build before opening one. Read `AGENTS.md` and start with `/session-kickoff`.
>
> Done when: an index write after a one-record change and a dispatch each finish in under 15 s on this machine, a cold run and an incremental run give byte-identical output over the whole tree, a test arm proves a stale cache is refused (seen red first), and before and after timings are recorded. (PINNED, node d, 2026-12-20)

## The brief

### Goal
Cut the fixed cost every gov build pays on each commit and dispatch, with the same verdicts and byte-identical output: an index write, a dispatch's spec-token check and the annotations hook stop recomputing what none of their inputs moved.

### Items
The working prototype of every item, as a diff against the base, and its timings are in `memory/builds/dLightToll/build/2026-12-20-build-TOOL-dLightToll-1-baseline.md`. It proves the approach; the contract is each item below, which asks for more than the prototype does.

1. [TOOL-dLightToll-1] The carries join of `tools/check-spec-tokens.py` (`read_carries_specs`, `scan_carries`) reads only two things from each chain spec's history: how many revisions were read, and in how many of them each clause id was carried. `design_lib.py` gets `read_carried_tallies(root, paths, memory_root)`, which stores that tally through `history_store.resolve_store` at a tip commit and extends it with one `git log --left-right --raw` of the symmetric difference from the stored tip to HEAD: a revision on the HEAD side adds, one on the stored side subtracts. Each revision's blob is read through one `git cat-file --batch` and parsed once. A new item is stored on a cold run or once the difference passes a declared step, so a shared tip serves every worktree. The key covers the pathspec, the memory root, the grading code and the repository's shallow and graft state. A missing tip object, a negative count, a torn or a foreign item is a cold read. Every `DesignRefusal` that `read_spec_revisions` raises is raised with the same words, and `read_spec_revisions` stays for `deviation_join.py`. The policy switch `tests.history-verdicts` at `regraded` reads whole. Closes TOOL-aPiecewiseGrade-9.
2. [TOOL-dLightToll-2] `gen_build_index.py`'s `rosters` scans every tracked record for ids on every run. `tree_lib.py`'s `LEG_READERS` gets a `roster-ids` row, its reader holding the id scan that now sits in `gen_build_index.py`, and `rosters` reads it through `read_rows_at`, so an unmoved blob is never parsed again. `build_roster_id_re` and `extract_roster_ids` stay importable from `gen_build_index.py`, because `tools/policy/check_policy.py` reads them there, and an empty FAMILIES stays the same refusal. A caller passing families other than the conf's still gets its own answer.
3. [TOOL-dLightToll-3] The index writer asks the same question many times in one run: `id_grammar.py` resolves the repository root, the sibling module and the slug grammar per call and reads three policy keys one after another; `import_walk.py` walks every expression of each module for static imports; `gen_build_index.py` re-scans a whole README per region; `drift_report.py`'s `signal_spec_status` runs one `git grep` per live spec in turn. Each answer is computed once per process, the import walk visits statements alone, a region whose markers are each on one line of their own is spliced directly with `set_region` as the fallback for anything else, and the greps and policy reads run side by side with their results consumed in the old order. The `region_py` block is a gated copy and is not edited.
4. [TOOL-dLightToll-4] `tools/chain-packet.py` runs the packet instrument's own `main` and already batches some reads. It also answers the instrument's `git show <sha>:<path>` and `git rev-parse --verify --quiet <sha>^{commit}` calls from one `history_store.BatchReader`, only for the exact argument shape and keywords whose answer it can give byte for byte, and passes every other call through; it starts the instrument's `--asks` child at the outset and hands over its output when asked. `--parity <slug>` still renders the slow way and compares, and it is the proof. Inherited git location variables switch the batching off.
5. [TOOL-dLightToll-5] `check_spec_token_hits` in `tools/unattended/unattended.sh` refuses a dispatch only on hits under the dispatched build's own folder and admits the rest with an announcement, so another build's packet cannot change the verdict. The checker gets `SPEC_TOKENS_PACKETS_OF=<slug>`, a variable and not a flag for the reason its docstring gives for `SPEC_TOKENS_INPUTS`: with it set, the packet join checks that build's packet alone and its report line says so; without it, as the bar's leg runs it, every live packet is checked, side by side, and every byte printed is the one printed today. The driver sets it on both calls that start the checker. A run that checked a packet is not replayed to key the dispatch cache, because the replay would render the packet again. Closes TOOL-dLinkedLibrary-125.
6. [TOOL-dLightToll-6] `annotations-read.js` reads `annotations.grammar` through bash on every call and then usually does nothing. It keeps the last answer in a file under the git common dir's `annotations/` folder, keyed on the bytes of everything that answer is read from: the git config files, HEAD, packed and loose refs the landed revision can be, the variables the remote ladder reads, and the policy reader's own files. A key that differs, or a torn file, reads again; a refused or absent read is never kept. The write gates keep their full policy read. The `resolve_bash_js` block is a gated copy and is not edited.

### Acceptance
- An index write after a one-record change, and a dispatch, each finish in under 15 seconds on node d, measured before and after and recorded in this build's folder. (PINNED, node d, 2026-12-20)
- Over the whole tree, the index writer's artifacts and the spec-token checker's output are byte-identical between the base's code, a cold run and a warm run; `chain-packet.py --parity` is green on a live chain build.
- For each store, an arm plants a stale item and a torn item and shows the answer unmoved, seen RED with the key check removed.
- A history that moved backwards, a tip that left the object store and a rewritten branch each give the cold answer.
- The annotations hook returns in about the time of a bare node start on a kept answer, and a landed change of the key is seen on the next call.

### Gates
The legs each unit's files trip, as `python tools/check-spec-tokens.py --list` prints them, and the merge bar `bash tools/run-gates/run-gates.sh` at the push boundary. No held self-test suite runs without the owner's typed `slow suites:` line: each run is named owed.

### Non-goals
- No change to what any gate accepts, to any report line of the bar's own run, or to the packet instrument under `memory/builds/dClosedLoop/build/`.
- No edit under `tools/roles/`, `tools/gate-lint/` or `tools/playbook/`.
- No new store, no daemon and no background refresh.
- The dispatch's other costs, such as its reads of first commit dates, stay as they are.
- No merge to main and no push: the owner decides the landing.

### Limitations
- Python stays at the interpreter floor and standard library only; the hook stays Node with no dependency.
- A store failure of any kind is a miss, never a red and never a wrong answer.
- The build dWellOiledMachine, on another node's unlanded branch, also edits `design_lib.py`, `gen_build_index.py`, `check-spec-tokens.py` and `unattended.sh`, so each edit here stays small and local.
- A leg row misses after any edit to the modules its reader loads, until the tag index is rebuilt; that run is a cold one and may exceed the 15 seconds. (PINNED, node d, 2026-12-20)

### Reuse
- `tools/memory-tree/history_store.py`: `resolve_store`, `HistoryStore.read` and `write`, `read_tip` and `write_tip`, `BatchReader`. `tools/memory-tree/tree_lib.py`: `LEG_READERS`, `read_rows_at`, `build_leg_rows`. `tools/chain-packet.py`: `set_reads` and `INSTRUMENT_BLOBS`. `tools/check-spec-tokens.py`: the input record of `SPEC_TOKENS_INPUTS`.
- Records: TOOL-aPiecewiseGrade-9 and TOOL-dLinkedLibrary-125, the two asks this closes; TOOL-aLightenedLoop-3, where the owner declined scoping the whole check to one build, which is why item 5 scopes the packet join alone; TOOL-aBatchedPacket-1, the packet door; TOOL-aPiecewiseGrade-1, the per-spec cache.
- Recall terms used: `gen_build_index plan check-spec-tokens dispatch memo blob cache carries coverage incremental corpus sweep cost annotations-read hook`.

## Drawn from the session

none

## Owner confirmation

Asked: none, because the prompt is the go: it names the work, its acceptance and its limits, and the session that sent it is the one this session reports to.
Answer: "Cut the fixed cost every gov build pays on each commit and dispatch, with the same verdicts and byte-identical output."
