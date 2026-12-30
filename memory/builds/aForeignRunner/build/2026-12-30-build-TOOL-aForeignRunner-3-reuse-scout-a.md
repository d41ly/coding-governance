**Serves:** research TOOL-aForeignRunner-3
**Caused-by:** TOOL-aForeignRunner-3
**Answers:** memory/builds/aForeignRunner/prompts/2026-12-30-prompt-TOOL-aForeignRunner-3-6-reuse-scout.md task-sha=95064b89d2af

# Reuse scout: the batched readers and the not-judged answer, its return

The return of the gov-reuse-scout dispatched from `memory/builds/aForeignRunner/prompts/2026-12-30-prompt-TOOL-aForeignRunner-3-6-reuse-scout.md`, run direct/a5f15413693f7d82e. It ran after the three units were built, because the first close found no scout record; so it graded what was built,
and could shape nothing before it. The main loop kept every duplicate, and filed the ones worth a repair as an ask.

**outcome:** seam
**seam:** `tools/unattended/lib-unattended.sh`
**Index:** 67ddda51

## Needs
- the file lists of many commits from one git read, with the same answer `git show` gives for a merge
- many run-state records, each at its own commit, from one object read
- the commits that name a unit, without walking the range
- a fork count that shows no growth with the number of units
- a named and counted answer where a clone cannot judge a cause

## Sketch
- c1 — batched file-list reader (`read_commit_paths`, `_BC_FILES`)
- c2 — batched object reader and its awk framing (`read_unit_batches`, `UNIT_AWK`)
- c3 — parser of the `## Run facts` section (`CLAIM_FN`)
- c4 — unit-to-commits map and the loop that fills it (`_BC_CANDS`, beside `_SUBJ`)
- c5 — collection of the candidates of units the store missed
- c6 — fork measurement in a suite (`measure_leg_cost`)
- c7 — logging `git` stub in a suite
- c8 — not-judged answer and its count (`check_graded_cause`)
- c9 — reader of the nodes of this clone's session bindings (`read_binding_nodes`)

## Anchors
- `read_commit_paths` — tools/unattended/lib-unattended.sh :: read_commit_paths
- `build_commit` — tools/unattended/lib-unattended.sh :: build_commit
- `read_unit_batches` — tools/unattended/check-brief-recorded.sh :: read_unit_batches
- `check_graded_cause` — tools/memory-tree/record_causes.py :: check_graded_cause
- `measure_leg_cost` — tools/unattended/fixture-kits.sh :: measure_leg_cost

## Census
Five batched git readers already in the unattended kit: `check_handoff_product`, `check_pushed_work`, `read_tree_run`, `scan_round_writes`, `_load_rev_table`.
- names passed on stdin: yes (5 of 5)
- file lists read by `diff-tree --stdin`: yes (3 of 3 that read lists)
- renames in a file list: `--no-renames` (3 of 3)
- merges in a file list: `-c` (2 of 3)
- a failed batch: refused, returned as an error (3 of 5)

## Matches
- MUST tools/unattended/check-pass-order.sh :: _SUBJ — move its fill loop, size assertion and cache declarations (lines 482-512) into one library function that both legs call · duplicates c4
- MUST tools/runtime/session_node.py :: read_session_headers — it already returns every binding header on this node, `node` included; reach it by subprocess, as `check_act_binding` reaches its sibling · duplicates c9
- SHOULD tools/unattended/lib-unattended.sh :: build_commit — the opt-in cache seam, correctly extended
- SHOULD tools/unattended/unattended.sh :: check_handoff_product — already lists the files of many commits, merges included, from one `diff-tree --stdin --root -r -c`; inline, so not callable
- SHOULD tools/unattended/commit_trailers.py :: read_commits — `files=True` returns the lists of many commits in one log; as it stands it lists nothing for a merge
- SHOULD tools/unattended/unattended.sh :: read_tree_run — already reads `RUN.md` at many commits through one `cat-file --batch` into one awk
- SHOULD tools/unattended/lib-unattended.sh :: read_bh_blob — the held-open object reader; fits by meaning, not by cost
- SHOULD tools/gate-lint/fork-count.sh :: measure_forks — the fork counter, correctly reused by `measure_leg_cost`
- SHOULD tools/memory-tree/record_causes.py :: check_cause_target — the resolver, correctly wrapped by `check_graded_cause`

## Unmet
- a callable batched file-list reader that keeps merge lists — searched every `--name-only`, `--name-status` and `--raw` read under `tools/` and `.githooks/`
- a callable shell reader of many whole objects at batch cost — searched every `cat-file --batch` and `--batch-check` under the same roots
- a shared not-judged answer — searched `not judged`, `unjudged`, `unjudgeable`, `unmeasured`, `not-local` and shallow-clone answers; each checker carries its own

## Bug classes
none

## Establishes

- seam-1 · seam · tools/unattended/check-pass-order.sh :: _SUBJ
- seam-2 · seam · tools/runtime/session_node.py :: read_session_headers
- seam-3 · seam · tools/unattended/lib-unattended.sh :: build_commit
- seam-4 · seam · tools/unattended/unattended.sh :: check_handoff_product
- seam-5 · seam · tools/unattended/commit_trailers.py :: read_commits
- seam-6 · seam · tools/unattended/unattended.sh :: read_tree_run
- seam-7 · seam · tools/unattended/lib-unattended.sh :: read_bh_blob
- seam-8 · seam · tools/gate-lint/fork-count.sh :: measure_forks
- seam-9 · seam · tools/memory-tree/record_causes.py :: check_cause_target

## Evidence

Short answer: neither behaviour bypassed a function it could have called unchanged. The build extended the right seams: `build_commit`, `fork-count.sh` and `check_cause_target`. Seven duplicates were found. D1 and D2 are the ones to weigh as repairs before the landing; the rest read as asks.

DUPLICATES
- D1: tools/unattended/check-brief-recorded.sh 529-555 and tools/unattended/check-pass-order.sh 482-512. Shared: the `_SUBJ` and candidate-map fill from `read_attribution_tokens HEAD`, the size assertion, and the `_BC_MEMO` and `_BC_FILES` declarations. They differ in the leg name in the message, `_po_top`, and the spelling of the repeat test. The fill predates the build; this unit edited both copies. memory/builds/dQuietDisk/spec/2026-11-20-spec-TOOL-dQuietDisk-3.md line 358 rejected a shared library function only because neither unit of that build wrote lib-unattended.sh. This unit writes it.
- D2: check-brief-recorded.sh 782-791 and check-pass-order.sh 760-766. Shared: the walk over `B_IDS` that collects the candidates of missed units and calls `read_commit_paths`. Both are new here.
- D3: tools/memory-tree/record_causes.py 360 and 382 (`read_binding_paths`, `read_binding_nodes`) and tools/runtime/session_node.py 79 (`read_session_headers`). Shared: listing `gov/session-bindings/*.md` and reading each header's `node`. The first ends the header at a blank line; the second uses `extract_card` and `parse_binding`. The first is new here. The TOOL-aForeignRunner-1 spec rules the runtime reader out because the kit imports no sibling, but the kit already reaches it by subprocess, in `check_act_binding` in the same file and in gov_record.py's `read_writer_binding`. session_node.py has no verb that lists nodes, so a repair would touch the runtime kit too.
- D4: tools/unattended/lib-unattended.sh 1971 (`read_commit_paths`) and tools/unattended/unattended.sh 12311, inside `check_handoff_product`. Shared: one git read of the file lists of many commits, merges included, split on a header line per commit. The first is new here.
- D5: check-brief-recorded.sh 461 and 763 (`CLAIM_FN`, `UNIT_AWK`) and unattended.sh 21649 (`read_tree_run`). Shared: RUN.md at many commits through one batch into one awk, with the same first-value-wins reading of `## Run facts`. Framing differs: byte count against a sentinel name. `UNIT_AWK` is new here.
- D6: tools/unattended/fixture-kits.sh 146 (`measure_leg_cost`) and tools/check-wiring.test.sh 2871-2885. Shared: building throwaway fork-count.sh rows and parsing `measured <n>`. Both are from this build.
- D7: tools/gate-lint/fork-count.sh 78 (`measure_forks`) and tools/run-gates/run-gates.runlog.test.sh 840 (`measure_spawns`). Shared: the same PS4, fork rule and five-fork calibration. This predates the build.

TWO STATEMENTS IN THE BUILT WORK ARE WRONG
- Section 10 of the TOOL-aForeignRunner-3 spec says nothing in the kit reads more than one commit's list at a time. `check_handoff_product`, `check_pushed_work` and `scan_round_writes` all do, and all three exist at base 391f0ab1.
- The comment above `read_commit_paths` says it must be `show`, because `log` prints no diff for a merge. That holds only for the default: `log --cc` matched `show` exactly.

FILE-LIST COMPARISON, PINNED 2026-12-30, 786 commits, 200 of them merges, against the built `git show` read of 6367 rows. Rows that differ: `log --cc` 0; `diff-tree -c -M` 0; `diff-tree -c --no-renames`, as in `check_handoff_product`, 5; `log --no-renames`, as in `read_commits`, 1397. So D4 cannot be merged without deciding how renames are read.

CENSUS OUTLIERS: `scan_round_writes` drops a git failure silently. `_load_rev_table` falls back to single reads, which is the pattern the new readers follow.

LIMITS
- No gate or suite was run.
- The coprocess cost (615 ms against 93 ms for one record) is the spec's own figure, not re-measured.
- The logging `git` stubs (c7) are not listed as duplicates: many suites write their own, and no shared helper was found.
- The bug-class lookup ran for the five touched files; `two-answers-to-one-question` is the class D1, D3 and D5 fall under.

Every figure above is the scout's own, PINNED 2026-12-30.
