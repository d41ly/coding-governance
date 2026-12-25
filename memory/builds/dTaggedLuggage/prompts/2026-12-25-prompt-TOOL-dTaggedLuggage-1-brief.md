# Brief — dTaggedLuggage: the role metrics file carries its own Serves line

**Serves:** research TOOL-dTaggedLuggage-1
**Caused-by:** TOOL-dTaggedLuggage-1

## The prompt

> In this repository, `python tools/roles/handoff.py agents --handoff <path> --write` (and `--run <id> --write`) creates `memory/builds/<slug>/build/<date>-build-<id>-role-metrics.tsv` through `write_role_metrics` in `tools/roles/handoff.py` (TOOL-dFurnishedOrders-10). Once that file is staged, `bash tools/memory-tree/check-memory-hygiene.sh` fails check 21: "no Serves line in the first 12 unfenced lines". A tab-separated file with a fixed header holds no Serves line, and the RECORD_UNDATED_ARTIFACTS exemption covers only undated names. […] make the writer and the check agree through one mechanism, chosen after reading `extract_graded_rows` and the bindings parse in `gen_build_index.py --print-bindings`, without weakening check 21 for ordinary records. […] Done means: a build holding a written role-metrics file passes memory hygiene, a dated markdown record with no Serves line still fails it, the new test was seen failing on the old code, and the merge bar is green apart from reds main already has. Do not run the slow held suites without the owner's typed `slow suites:`. Do not merge or push without the owner's explicit ask.

## The brief

### Goal
The role metrics file `handoff.py agents --write` creates opens with a Serves line the memory hygiene gate reads, so a build commits the command's output unedited and check 21 keeps every record it grades today.

### Items
1. `write_role_metrics` in `tools/roles/handoff.py` opens the file with `# **Serves:** log <ids>` and `# **Caused-by:** <first id>`, then the tab-separated header and rows. The ids are the ones `resolve_build_ledger` returns, and the Serves line is re-derived on every write, as `write_agent_ledger` does for the ledger. A file an earlier version wrote with no such lines gains them on its next `--write`, even where no row is added. A `#` line is never read as a row. The two writers share one function for the binding lines. The kit README and `help/roles.md` say what the file opens with (TOOL-dTaggedLuggage-1).

### Acceptance
1. In a scratch build, the file the writer creates is staged and `check-memory-hygiene.sh --only 21` exits 0 over it; the same steps with the writer of 0561beeb exit 1 naming the file. A dated markdown record with no Serves line, staged beside it, still exits 1 and is the one path named. A second write with the same rows changes no byte, and a write over a headerless file adds the two lines and keeps every row. A committed arm holds the writer's half, seen red on the writer of 0561beeb and green at the unit.

### Gates
roles catalogue · roles render wiring · roles render selftest · spec tokens · writing practice · memory hygiene · lexicon naming predicates · the full bar at the push boundary; the roles adopter self-test only on the owner's typed `slow suites:`, else named owed.

### Non-goals
Any edit to check 21, `extract_graded_rows`, `RECORD_UNDATED_ARTIFACTS`, the grandfather registry or the bindings parse. An undated name for the file. A markdown metrics file. The metrics' columns, classes and counts. The value ledger of dCalibratedLens. The files and branch of build dRedeemedHarness.

### Limitations
No held self-test suite runs without the owner's typed `slow suites:`; an arm is observed as a slice, the suite's prologue plus that one arm. A shipped kit edit is Tier-2. No merge and no push without the owner's explicit ask. No kit version is minted here: the lander mints it. Another live branch holds a metrics file whose first two lines were typed by hand in the form item 1 names, so the writer accepts that file as its own.

### Reuse
The seam is `write_agent_ledger` in `tools/roles/handoff.py`, which writes and re-derives the same two lines unprefixed, over the ids of `resolve_build_ledger`, which both writers call. The reader needs no change: `BIND_RE` in `tools/memory-tree/tree_lib.py` already admits a comment marker before `**Serves:**`, and `memory/HYGIENE.md` says the marker is there so a non-markdown record can carry the line. TOOL-dTotalRecall-51 fixed the cause line's form for such a record: it wears its Serves line's prefix. The arm extends arm 67 of `tools/roles/adopt-roles.test.sh`, which compares the file's exact bytes. Prior records: TOOL-dFurnishedOrders-10 (the file), TOOL-aRepatriatedFork-10 S3 (the undated exemption, structural and by the owner's ruling independent of a date), TOOL-dTotalRecall-36 S3 (the ledger's cause line). Recall terms: role-metrics write_role_metrics agent ledger Serves line BIND_RE comment prefix check 21 bindings undated artifact tsv.

## Drawn from the session

> At 0561beeb a file `write_role_metrics` wrote into build dUncutBrief, once staged, made `check-memory-hygiene.sh --only 21` exit 1 on `no Serves line in the first 12 unfenced lines`. The same bytes under `# **Serves:** log TOOL-dUncutBrief-1` and `# **Caused-by:** TOOL-dUncutBrief-1`, with the index re-rendered, exited 0 for checks 5, 9, 14, 21, 23 and 31, and the unchanged writer then added a row below them.
— agent, 2026-12-25, run in this worktree and reset after

> The metrics file on `branch/unattended-held-reds-cce4fe` opens with those two lines. `git diff 1416e63c45 branch/unattended-held-reds-cce4fe -- tools/roles` is empty, so the writer there is unchanged and the lines were typed in; that build's leg tail 4 holds the same red.
— agent, 2026-12-25

## Owner confirmation

Asked: Ready — say go and I'll start, or adjust any field.
Answer: Follow the charter in `AGENTS.md`: `/session-kickoff`, file the ask, a spec by `gov-spec-writer`, the build by `gov-builder`. […] Do not merge or push without the owner's explicit ask. (the task the starting session handed this session, 2026-12-25; the owner was not asked a second time, and was not asked about a spec audit)
