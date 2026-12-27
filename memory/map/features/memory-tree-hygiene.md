# memory-tree hygiene engine — the gate over the memory tree

```toml
feature = "memory-tree-hygiene"
title = "check-memory-hygiene.sh: the memory tree's structural gate, its per-class size caps, and the epoch that dates its verdicts"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-aRelaxedShard-1", "TOOL-aWidenedGuide-1", "TOOL-dDerivedDocket-31"]

stage = ["step.build", "step.test"]

[claims]
gate-legs = ["memory hygiene", "memory hygiene (the pass checks)", "memory-hygiene self-test", "verdict epoch (kit version dates the engine)", "verdict-epoch self-test", "kit version markers", "kit/dogfood doc parity", "transition-audit arms", "backlog migration selftest", "straggler-guard arms", "routed commits name a specced unit", "routed-commits selftest", "ratchet (never gains)", "ratchet (both ways)", "ratchet (unarmed)", "ratchet (populated)", "ratchet (seed laundering)", "ratchet (rename)", "ratchet (keys, not a scalar)", "ratchet (key shape)", "ratchet selftest", "record-kinds", "shape-run records (each record equals its review line)", "record causes (causes and orphans over the legacy population)", "record door fixtures", "retrofit progress selftest", "record origin (stored origin against history)", "record origin selftest", "adopt program selftest"]
kits = ["memory-tree"]
git-hooks = ["commit-msg", "pre-rebase"]
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["a-grep-for-a-word-is-a-presence-probe.md",
  "suite-edited-while-bash-executes-it.md", "ledger-token-wrapped-across-a-line-joins-nothing.md", "inline-fence-swallows-the-rest-of-the-file.md",
  "record-citing-a-foreign-id-defines-or-orphans-it.md", "swallowed-delegate-reads-as-clean.md",
  "waiver-row-that-hides-nothing-reds.md", "pin-gated-checks-arm-nothing-without-a-pin.md",
  "record-without-serves-or-with-a-round-counter.md", "sourced-conf-blank-overrides-the-default.md",
  "name-search-resolves-a-namesake.md", "index-derivation-reads-a-half-staged-move-as-a-deletion.md",
  "history-leg-graded-before-the-reconcile-commit.md",
  "line-claim-matched-over-the-whole-output.md", "parser-drops-rows-it-cannot-place.md",
  "insert-after-a-key-that-occurs-twice.md", "pipe-in-a-code-span-splits-a-table-cell.md",
  "unvalidated-arg-reaches-an-agent-shell-line.md", "helper-whose-only-caller-is-its-selftest.md",
  "doc-names-an-argument-the-code-never-reads.md", "comment-claims-a-check-the-case-does-not-run.md",
  "forwarded-arg-opens-an-unhandled-return-shape.md", "fixture-plants-a-state-no-writer-makes.md",
  "advisory-line-no-caller-relays.md",
  "filter-term-no-fixture-reaches.md", "record-address-trusted-over-its-file-name.md",
  "one-crlf-line-sets-the-whole-file-ending.md", "one-raising-case-ends-the-whole-run.md",
  "commit-time-diff-blind-to-amend.md", "stray-spacing-edit-rides-along.md",
  "one-row-of-a-partial-run-read-as-the-whole-run.md",
  "counts-compared-across-two-units.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/memory-tree/check-memory-hygiene.sh",
  "tools/memory-tree/check-memory-hygiene.test.sh",
  "tools/memory-tree/check-verdict-epoch.sh",
  "tools/memory-tree/transition_audit.py",
  "tools/memory-tree/transition-audit.test.sh",
  "tools/memory-tree/migrate_backlog.py",
  "tools/memory-tree/routed_commits.py",
  ".githooks/commit-msg",
  ".githooks/pre-rebase",
  ".githooks/straggler-guard.sh",
  ".githooks/straggler-guard.test.sh",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-memory-tree-hygiene.md

## Reuse affordance

seam: the CAPTURE-BEFORE-SOURCE idiom — reuse for any conf key that must NOT be disableable by
blanking its line. `check-memory-hygiene.sh` stashes the shipped value in `_SPEC10_SHIPPED` before the
conf is sourced, and restores it afterwards with `: "${SPEC10_CUTOFF:=$_SPEC10_SHIPPED}"`. Anchored on
those two NAMES rather than on line numbers, which move under any edit above them.
seam: the `cl = 0` sentinel plus the guarded comparison — reuse for adding a size class that bounds
bytes only; extend by adding a branch to the awk after the class it must override, and nothing else:
the message split reads the same variable, so a new class gets the right output for free.
seam: `--print-index-set` — reuse for any sibling that needs this engine's population instead of
guessing it; extend by adding a print mode beside it rather than exporting the variable.
seam: the DELEGATE-STATUS idiom — reuse for any check that hands its parse to a sibling module: the
capture keeps `$?`, and a row the delegate prints on every run is the liveness test, so a delegate
that exited 0 having done nothing is refused too. Check 21's `_b21rc` and `n21` are the worked case.
