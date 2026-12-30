# govkit — the deployer, and the registry that is its population

```toml
feature = "govkit"
title = "govkit — a declared kit population, and the selfcheck that keeps it honest"
status = "building"
streams = ["deployer", "tooling"]
decisions = []

stage = ["step.test"]

[claims]
gate-legs = ["kit version (one check)", "govkit selfcheck", "govkit selftest", "govkit refusal join", "govkit acceptance matrix", "govkit runbook parity",
  "step-rows-frozen", "step-gate", "docs",
  "help page commands", "upgrade-walk", "install-from census", "offer selftest", "kit walk selftest", "mint descriptors"]
kits = ["govkit"]
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = ["deploy-governance"]
rendered-skills = []
gotcha-classes = ["fixture-lacks-a-gate-the-consumer-has.md", "a-new-local-collides-in-a-long-function.md",
  "guard-above-a-fold-makes-its-fallback-dead.md", "verdict-printed-before-the-step-that-reverts-it.md",
  "a-suite-types-a-count-the-tree-grows.md",
  "supplied-input-dropped-without-a-word.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/govkit/*",
  "tools/govkit/entries/*",
  "tools/*/kit.toml",
  "skills/deploy-governance/*",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-govkit.md

## Reuse affordance

seam: `registry.toml` — reuse for any question of the form "what is the deployable population and who
owns this path"; extend via a new `[[entry]]` with its descriptor, or an `[[exempt]]` row carrying a
non-empty reason. Never by editing a listing.

seam: `govkit.py selfcheck` — reuse for asserting a declared population against a tracked surface in
both directions; extend via a new arm inside `selfcheck`, which is the single home for every
registry-shaped assertion this unit adds.

seam: `derive_marker_coupling` — reuse for "which kits must move together because one ships the
other's version marker", read from each descriptor's `marker_carriers` and owned through
`entry_members`; `update --kits` closes its scope over it. Extend via a descriptor's
`marker_carriers`, never by naming a kit pair in code.

seam: `refusal_join.py` — reuse for "is every branch of this shape reached by something that
asserts it", over any Python population; extend via the matcher in `_is_refusal`, which is the one
place the branch SHAPES are named. Its anchor is module-function-ordinal rather than a line, so it
survives edits above the branch.

seam: `upgrade_steps.OWNER_ROW_KINDS` — reuse for "which rows of an install receipt's `orders` wait for the owner"; extend by adding a
kind to that tuple, which `apply`, the closing word and `attend` read, and which the kit walk's case `apply-keeps` loops over.

seam: `run_fragment_merges`' list `unwired` — reuse for "which hook did a run land and not wire, for which harness, and why"; a caller
hands a list in and says what became of each row.
