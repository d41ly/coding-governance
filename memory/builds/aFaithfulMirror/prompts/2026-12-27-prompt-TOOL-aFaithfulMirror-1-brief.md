# Brief — aFaithfulMirror: a worktree reads another's extractor versions exactly

**Serves:** research TOOL-aFaithfulMirror-1
**Caused-by:** TOOL-aSharedRows-1

## The prompt

> Fix a defect in the shared tag index of coding-governance that makes worktrees delete each other's rows.
>
> What to build: find memory-tree from the registry's own directory, falling back to today's lookup where that finds none,
> and make the closure digest independent of where the checkout lies. A worktree's own answer may change once; if so,
> decide whether `INDEX_SCHEMA` must move, since old and new code would misread each other in one file.
>
> Done looks like: every worktree derives for each other one exactly what that one derives for itself, shown by a fixture
> with two worktrees whose memory-tree bytes differ, red on the old code; a build that adds a version leaves the rows of
> every live worktree in place; the repository's normal unit flow is followed (spec, build, review, bar). Do not open the
> live index for writing in tests. Do not push: local main holds finished builds the owner has not approved for publishing.

— the task message of the session that started this one, 2026-12-27

## The brief

### Goal

Make the version one worktree derives for another equal the version that one derives for itself, so the collection
TOOL-aSharedRows-1 added deletes dead versions alone.

### Items

1. `tools/playbook/tag_index.py#derive_extractor_versions` finds memory-tree from the `registry_dir` it is handed, through
   `policy_value.resolve_kit_dir`, and falls back to `load_memory_tree`'s directory where that finds none (a fixture's
   registry, or a kit copied beside no memory-tree).
2. `tools/memory-tree/import_walk.py#derive_closure_version` hashes the closure in an order that holds nothing of where
   the checkout lies. It has three callers: the one above, `tree_lib.load_leg_reader` and `query.py#derive_recall_digest`.
3. `INDEX_SCHEMA` moves to 5. This is the main loop's decision, and the reasons are below.
4. One plant in `tools/playbook/gov_tag.py`, with its row in `SELFTEST_ROWS` of `tools/playbook/tag_bundle.py`.
5. The docstrings, `tools/playbook/README.md` and `help/tags.md` where they state the version rule or the schema.

**What was found on 2026-12-27, read-only, at 7a43f14791**

- From this worktree, `derive_extractor_versions` over 23 live worktrees gave the right map for 5 of them, those whose
  bytes equal this one's or whose paths happen to sort alike, and a wrong version for all 30 extractors of the other 18.
  It took 39.3 s. The instrument starts one child process per worktree, from that worktree's own kit, for the right answer.
- The live `index-s4.db` held 3 versions of each extractor for those 23 worktrees, and is 2.4 GB. The drive has 33 GB free.
- The absolute order goes wrong only because the two directories come from two checkouts. Inside one checkout the paths
  share a prefix, so item 1 alone mends today's layout. Item 2 is what keeps it mended where the two kits do not share a tree.

**Why the schema moves**

- Every worktree on older code derives this build's versions wrongly, whatever this build does, and would collect them from
  a shared file. A file of its own name is the only thing that keeps a repaired worktree's rows from the 18 that are not.
- An own answer may then change once at no cost, so the order may be the simplest one that is right.
- The cost is one full parse by the first worktree on the new code, and a second file beside the old until the owner removes
  the old one by hand. TOOL-aSharedRows-1 did the same with schema 3.
- The rule that follows, and that the code must state beside `INDEX_SCHEMA`: a change to how a version is derived moves the
  schema too, since a worktree reads its neighbours by its own rule.

### Acceptance

- The plant builds a repository with two linked worktrees, each holding its own copy of the playbook kit's modules and of
  memory-tree's, one memory-tree module that an extractor's closure reaches differing in bytes. The right answer for a
  worktree comes from a CHILD PROCESS running that worktree's own copy, never from the function under test in this process.
  Each worktree's answer for the other equals the other's own answer. The two own answers differ, so equality is not vacuous.
- The worktrees' directory names are chosen so that an absolute order would interleave the two kits differently in each.
- In that repository, a third version added by one worktree leaves every ledger row of the other in place, and the other's
  next build parses 0 blobs.
- The plant is RED with item 1 alone taken out, and the order's own arm is RED with item 2 alone taken out.
- The main loop repeats the read-only measurement over the node's live worktrees that carry the new code's bytes.
- `read_live_versions` over the node's worktrees is not slower than the 39.3 s above by more than the noise of two runs.
  `import_walk.scan_static_names` is cached on the text AND the path, so N worktrees of equal bytes parse N times.

### Gates

The legs `python tools/check-spec-tokens.py --list` names for the files touched. The held self-tests run only on the
owner's typed opt-in, so the plant is observed RED and GREEN by `gov_tag.py --fixture --plant <case>`.

### Non-goals

- No narrower closure, no other change to what a version covers, and no change to when a build collects.
- No move of rows between files, no delete of `index-s4.db`, and no change to the hooks' budgets.
- No running of another worktree's code to ask it for its version, outside the plant and the measurement.

### Limitations

- The build-level rules of the README. The builder's own commit hooks open the node's index at the new schema's name,
  which no other session reads yet; that is ordinary use, and the builder says so where it happens.
- `memory-tree` and `playbook` are two kits. An adopter can hold one at the prior version, so a changed signature needs
  the old call to stand.

### Reuse

`policy_value.resolve_kit_dir(home, anchor, here)` already takes the directory to look from. The `two-versions`,
`gc-predates` and `dead-on-build` plants of `gov_tag.py` already build linked worktrees. Bug classes from `gotchas.py`:
`two-answers-to-one-question`, `fixture-passes-by-finding-nothing`, `staged-break-substitutes-a-synthetic-value`,
`consumer-armed-against-a-stub-of-its-producer`. Prior records: TOOL-aSharedRows-1, TOOL-aPrunedIndex-4,
TOOL-dTotalRecall-43 S21, PLAY-dOrderedCharter-55 S15, PLAY-dOrderedCharter-51 S5.

## Drawn from the session

> five of six cross-worktree reads gave a wrong version, and the live index `.git/gov/index-s4.db` held 2 versions for about
> 40 worktrees.
— agent, the task message, 2026-12-27

## Owner confirmation

Asked: none. The task arrived from another session with its scope closed, and no fork was left open.
Answer: the task message above, "What to build" and "Done looks like".
