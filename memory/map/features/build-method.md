# build method — the rendered procedure a multi-pass build runs on

```toml
feature = "build-method"
title = "The build method: how to spec, review and build, rendered from the memory-tree kit"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-aWrittenMethod-1"]

stage = ["step.test"]

[claims]
gate-legs = ["method carriers (every pointer declared)", "method-carriers self-test", "build-method size"]
kits = []
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["fold-text-is-unreviewed-surface.md", "comment-claims-a-complete-list.md", "exemption-declared-by-the-graded-change.md", "one-merge-base-read-as-the-only-one.md", "one-unreadable-item-voids-the-batch-verdict.md", "retired-escape-leaves-a-state-with-no-remedy.md", "procedure-omits-a-step-its-gate-demands.md", "restated-rule-drops-its-other-arms.md", "amendment-leaves-its-other-half-standing.md",
  "a-cmd-percent-var-in-a-bash-criterion-stays-literal.md",
  "a-folded-field-leaves-its-row-shape-docs-behind.md",
  "one-value-field-records-a-mixed-outcome.md", "criterion-asserts-what-its-own-command-cannot-show.md",
  "observation-before-the-last-fold-of-the-same-commit.md",
  "hand-named-gate-list-green-while-the-bar-reds.md",
  "route-names-an-output-its-actor-never-emits.md", "owner-item-without-its-reject-outcome.md",
  "policy-value-with-no-route.md", "rate-quoted-without-its-denominator.md",
  "core-depends-on-an-optional-part.md", "foreign-code-runs-on-the-ambient-credential.md",
  "zero-witness-over-an-unnamed-population.md", "one-run-claim-recorded-as-agreed.md",
  "rule-stated-with-no-check-that-fails.md", "ratchet-migration-ignores-how-each-source-grows.md",
  "reseed-at-a-later-sha-launders-the-base.md", "predicate-designed-without-a-run-over-the-tree.md",
  "path-keyed-row-strands-on-a-rename.md", "an-allow-that-bypasses-a-judge-names-none.md",
  "absence-read-from-one-of-several-homes.md", "summary-rewrites-the-text-it-carries.md",
  "instrument-recorded-into-the-corpus-it-scans.md", "task-handed-as-the-spec-is-reviewed-not-done.md",
  "subagent-scratch-overwrites-the-parents-files.md", "step-depends-on-a-later-build.md",
  "move-inventory-misses-readers-by-path.md", "remote-write-without-an-unreachable-outcome.md",
  "fallback-drain-strands-its-witnesses.md", "cited-successor-does-not-hold-the-work.md"]
guides = ["BUILD-METHOD.md"]
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/memory-tree/BUILD-METHOD.template.md",
  "memory/guides/BUILD-METHOD.md",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-build-method.md

## Reuse affordance

seam: kit-dogfood-parity.PAIRS — reuse for shipping any kit-authored document into an adopter's tree
under drift and placeholder gating; extend via one `<live>:<shipped>` row in `PAIRS` at
`tools/memory-tree/kit-dogfood-parity.test.sh:53`, which the derived pair count and both arms pick up
with no further edit.

seam: adopt-memory-tree.render_doc — reuse for delivering a rendered document to every adopter of the
memory-tree kit; extend via one `render_doc` call plus its target directory in the scaffold
`mkdir -p` at `tools/memory-tree/adopt-memory-tree.sh:59`.

seam: BUILD-METHOD.md delivery pointers — reuse for putting a document in front of a run without
adding a carrier; extend via a PATH-only pointer at one of the four sites, never a summary of what
the document says.
