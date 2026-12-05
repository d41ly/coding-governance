**Serves:** journal TOOL-dWellOiledMachine-20
**Caused-by:** TOOL-dWellOiledMachine-20

# Brief: dWellOiledMachine's build run revises unit 20's spec past the three claims its builder found false at HEAD

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 20's builder, dispatched at base 341f2725d, wrote nothing and handed back a divergence: three claims the spec makes
about the code at HEAD are false, and each is a design choice the spec must make before a builder can build it. Revise
the spec so each is decided, as a fork written and resolved in §8, and fold the smaller corrections the builder listed,
so the unit builds from the spec alone.

### Items

The spec is `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-20.md`. Verify each claim
below by reading the code it names before writing; where the code says otherwise, the code wins and the fork says so.

1. **The `declares` words are no citations.** §2 S5, §4 "Why one registry for points", §8 F1(a) and AC5 say each
   `layers.toml` `declares` word is a citation PLAY-dOrderedCharter-19's `resolves` check joins against a row. It is
   not: `check_resolves` and `check_namespace_joins` grade only `span` rows from `read_population`, whose one producer
   is `extract_citations` in `tools/playbook/tag_index.py`, which reads `.md` files alone; `check_layers.py` never
   reads `namespaces.toml`. Write a fork naming the reader that turns a `declares` word into a citation, for instance
   a span arm for the layers registry in `extract_citations`, or `extract_point` yielding `span` rows there, and
   whether `uses` words are read too. §4 "Alternatives rejected" rules out the extractor reading both files: the
   resolution states how it squares with that, or amends it.
2. **The hook row's purpose source.** S1's `purpose-source = "tools/settings-merge.py#purpose"`: the namespace purpose
   check grades a `<path>#<field>` source only against members at that path, and every hook member sits at a
   `*.fragment.json` path, so the `tags (the resolver's checks)` leg reds at once, and stays red after
   TOOL-dWellOiledMachine-22 fills the fields, since that arm reads no `.json` field. Write a fork: a plain path, which
   is never red, or a `.json` arm in the purpose check named in Scope, or another option the code admits.
3. **The hook row's layer.** S1 puts `hook` on `layer.runtime`, a core layer, with every tracked `*.fragment.json` as
   its source; `tools/memory-recall/recall-opened.fragment.json` belongs to a kit on the optional layer
   `layer.memory.recall`, so the ownership check reds permanently. Write a fork: `minted = "anywhere"` on the row
   (TOOL-dTotalRecall-114 S26's provision), that fragment excluded, or another layer.
4. Fold these without forks: S3's `points.toml#purpose` grades only when `ROW_TAG_KEYS` gains `"point": "name"`; S2's
   fragment count is no longer twelve (state it DERIVED or drop the figure); S4's fallback for an absent
   `tools/run-gates/leg_factory.py` is stale, since it exists; `### Files touched` gains
   `tools/playbook/adopt-playbook.sh`, which §7's first `New arm:` line names; S5's seed rows leaving purpose to unit 22
   red the purpose arm until 22 lands, so state how the pass stays green (a seed purpose, or the ordering).
5. Resolve each fork as this build's forks are resolved: options with their cost, then `RESOLVED (agent, 2026-12-05,
   delegated)` by BUILD-METHOD M3's rung, `widens:` and `relaxes:`, the options line and `admitted-by: principle.p18`,
   in F2's existing form. Update every section the resolution touches, acceptance criteria included, so each AC stays
   observable without a gate.
6. Bump `rev-5` to `rev-6` once, leave the status word INPROGRESS, and add one revision-log line in the log's form
   naming the sections moved and this brief by its file stem.

### Acceptance

The spec decides all three items as resolved forks, carries the item-4 corrections, and
`python tools/check-spec-tokens.py --spec <path>` and `bash tools/check-memory-hygiene.sh --only 12 --spec <path>`
both print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and `bash tools/check-memory-hygiene.sh --only 12 --spec <path>`. No
merge bar or suite: the bar runs once, at the close.

### Non-goals

No code. No other spec, except naming in this one a dependency on a sibling. No status word moved, no unit added,
retired or superseded.

### Limitations

Write only unit 20's spec. Commit nothing: the main loop commits, then re-dispatches unit 20.

### Reuse

The spec's own §8 F1 and F2, whose form the new forks follow; PLAY-dOrderedCharter-19's namespace rows already in
`tools/playbook/namespaces.toml` for how a row declares `minted`, `purpose-source` and its layer.
