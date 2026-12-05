# dLinkedLibrary - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1
phase: RUNNING
may: PLAY-dClosedLoop-3
mode: slug
run-branch: refs/heads/branch/nifty-jennings-f8bf80
anchor-kind: default-branch
cli-version: 2.1.335
lease-utc: 2026-12-04T17:32:51Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 12752
session: 1f60312d-68a7-4435-8d63-cdaff146e165
keepalive: 91d2066d
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: 1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1
anchor-ref: refs/heads/main
base: 1f80ac2362caa5bed29faca6e7ca32bf7d22f9c1

## Parked

2026-12-04T18:03:15Z dispatch · item 65dc9738 TOOL-dLinkedLibrary-25 · reason memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-25.md
2026-12-04T18:22:46Z budget · frozen · 91 unit(s) · 186
2026-12-04T18:22:46Z draw · re-dispatch · TOOL-dLinkedLibrary-25 · 1/186 · 20261204T182246Z-63b940

2026-12-04T18:22:46Z dispatch · item 65dc9738 TOOL-dLinkedLibrary-25 · reason tools/codebase-map/gen_map.py memory/map/README.md tools/codebase-map/selftest.py tools/codebase-map/map_lib.py tools/memory-tree/backlog.py memory/project/row-duplicates.txt tools/memory-tree/SPEC-TEMPLATE.template.md memory/TEMPLATE-SPEC.md memory/builds/dLinkedLibrary/README.md tools/memory-tree/ANNOTATION-STYLE.template.md memory/guides/ANNOTATION-STYLE.md tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/memory-tree/gotchas.py tools/memory-tree/check-memory-hygiene.sh memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-25.md memory/builds/dLinkedLibrary/build/2026-12-04-build-TOOL-dLinkedLibrary-25-acceptance-ledger.md

2026-12-04T18:25:56Z brief · item TOOL-dLinkedLibrary-25 · reason fda2704a330b memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-25-build-brief.md
2026-12-04T18:58:20Z draw · re-dispatch · TOOL-dLinkedLibrary-25 · 2/186 · 20261204T185820Z-6405c1

2026-12-04T18:58:20Z dispatch · item c9b0fb8b TOOL-dLinkedLibrary-25 · reason .memory-tree.conf tools/memory-tree/check-memory-hygiene.test.sh
2026-12-04T19:19:39Z draw · re-dispatch · TOOL-dLinkedLibrary-25 · 3/186 · 20261204T191939Z-722749

2026-12-04T19:19:39Z dispatch · item ed387fcd TOOL-dLinkedLibrary-25 · reason memory/guides/SESSION-KICKOFF.md
2026-12-04T19:32:13Z draw · re-dispatch · TOOL-dLinkedLibrary-25 · 4/186 · 20261204T193213Z-7ce454

2026-12-04T19:32:13Z dispatch · item ed387fcd TOOL-dLinkedLibrary-25 · reason memory/guides/SESSION-KICKOFF.md .memory-tree.conf memory/HYGIENE.md memory/TEMPLATE-SPEC.md memory/builds/dLinkedLibrary/build/2026-12-04-build-TOOL-dLinkedLibrary-25-acceptance-ledger.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-25.md memory/guides/ANNOTATION-STYLE.md memory/map/README.md tools/codebase-map/gen_map.py tools/codebase-map/selftest.py tools/memory-tree/ANNOTATION-STYLE.template.md tools/memory-tree/HYGIENE.template.md tools/memory-tree/SPEC-TEMPLATE.template.md tools/memory-tree/backlog.py tools/memory-tree/check-memory-hygiene.test.sh tools/memory-tree/gotchas.py

2026-12-04T20:31:32Z dispatch · item c9267c6c TOOL-dLinkedLibrary-18 · reason tools/lib/region.py tools/lib/region.sh tools/lib/region.js tools/lib/resolve-python.test.sh tools/memory-tree/marker-contract.test.sh tools/memory-tree/tree_lib.py tools/memory-tree/gen_build_index.py tools/playbook/render_playbook.py tools/roles/check_roles.py tools/roles/roles_lib.py tools/runlog/prose.py tools/govkit/selftest.py tools/codebase-map/map_lib.py tools/drift-audit/drift_report.py tools/unattended/check-unattended.sh tools/unattended/unattended.sh tools/unattended/lib-unattended.sh skills/session-kickoff/manifest-check.sh tools/hooks/format-guard.js memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-18.md memory/builds/dLinkedLibrary/build/2026-12-04-build-TOOL-dLinkedLibrary-18-acceptance-ledger.md

2026-12-04T20:31:39Z brief · item TOOL-dLinkedLibrary-18 · reason a0afb040bde0 memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-build-brief.md
2026-12-04T21:39:33Z draw · re-dispatch · TOOL-dLinkedLibrary-18 · 5/186 · 20261204T213933Z-934eb8

2026-12-04T21:39:33Z dispatch · item 0868b102 TOOL-dLinkedLibrary-18 · reason .lexicon.conf
2026-12-04T22:37:32Z draw · re-dispatch · TOOL-dLinkedLibrary-18 · 6/186 · 20261204T223732Z-dbda99

2026-12-04T22:37:32Z dispatch · item 0868b102 TOOL-dLinkedLibrary-18 · reason memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/guides/SESSION-KICKOFF.md memory/map/generated/symbols.json
2026-12-04T22:53:54Z draw · re-dispatch · TOOL-dLinkedLibrary-18 · 7/186 · 20261204T225354Z-36a5cc

2026-12-04T22:53:54Z dispatch · item 0868b102 TOOL-dLinkedLibrary-18 · reason memory/builds/dLinkedLibrary/build/2026-12-04-build-TOOL-dLinkedLibrary-18-acceptance-ledger.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-18.md skills/session-kickoff/manifest-check.sh tools/drift-audit/drift_report.py tools/govkit/selftest.py tools/hooks/format-guard.js tools/lib/region.js tools/lib/region.py tools/lib/region.sh tools/lib/resolve-python.test.sh tools/memory-tree/gen_build_index.py tools/memory-tree/marker-contract.test.sh tools/memory-tree/tree_lib.py tools/playbook/render_playbook.py tools/roles/check_roles.py tools/roles/roles_lib.py tools/runlog/prose.py tools/unattended/check-unattended.sh tools/unattended/lib-unattended.sh tools/unattended/unattended.sh

2026-12-04T23:44:16Z brief · item TOOL-dLinkedLibrary-12 · reason ee6457a06898 memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-build-brief.md

2026-12-04T23:56:06Z dispatch · item f4058032 TOOL-dLinkedLibrary-12 · reason tools/memory-tree/annotations.py tools/memory-tree/marker-words.toml .githooks/pre-commit tools/memory-tree/kit.toml tools/memory-tree/README.md help/tags.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-12.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-12-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/guides/SESSION-KICKOFF.md memory/map/generated/symbols.json

2026-12-05T00:36:29Z brief · item TOOL-dLinkedLibrary-12 · reason 8bfd6d18a08b memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-12-build-brief.md
2026-12-05T00:45:03Z draw · re-dispatch · TOOL-dLinkedLibrary-12 · 8/186 · 20261205T004503Z-eccf67

2026-12-05T00:45:04Z dispatch · item 040db143 TOOL-dLinkedLibrary-12 · reason tools/memory-tree/annotations.py tools/memory-tree/marker-words.toml .githooks/pre-commit tools/memory-tree/kit.toml tools/memory-tree/README.md help/tags.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-12.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-12-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/guides/SESSION-KICKOFF.md memory/map/generated/symbols.json

2026-12-05T01:27:26Z brief · item TOOL-dLinkedLibrary-43 · reason e536de00859e memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-43-build-brief.md

2026-12-05T01:38:20Z dispatch · item 2470ac2a TOOL-dLinkedLibrary-43 · reason tools/lib/region.py tools/lib/resolve-python.test.sh tools/check-microformats.sh .lexicon.conf tools/govkit/shims.py tools/memory-tree/record_kinds.py tools/playbook/instruction_units.py tools/playbook/render_playbook.py memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-43.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-43-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/guides/SESSION-KICKOFF.md memory/map/generated/symbols.json
2026-12-05T01:57:36Z draw · re-dispatch · TOOL-dLinkedLibrary-43 · 9/186 · 20261205T015736Z-de97b9

2026-12-05T01:57:36Z dispatch · item 2470ac2a TOOL-dLinkedLibrary-43 · reason memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-43-deviation-432.md

2026-12-05T02:48:15Z brief · item TOOL-dLinkedLibrary-45 · reason 6bf1a08d5871 memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-45-build-brief.md

2026-12-05T03:10:18Z dispatch · item 0d791446 TOOL-dLinkedLibrary-45 · reason tools/govkit/govkit.py tools/govkit/selftest.py tools/lib/region.py tools/lib/resolve-python.test.sh .lexicon.conf memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-45.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-45-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/guides/SESSION-KICKOFF.md memory/map/generated/symbols.json
2026-12-05T03:24:14Z draw · re-dispatch · TOOL-dLinkedLibrary-45 · 10/186 · 20261205T032414Z-b145f5

2026-12-05T03:24:14Z dispatch · item 0d791446 TOOL-dLinkedLibrary-45 · reason memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-45-deviation-452.md

2026-12-05T04:05:25Z brief · item TOOL-dLinkedLibrary-22 · reason 3f5166e0ec36 memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-22-build-brief.md

2026-12-05T04:24:50Z dispatch · item 75d27e45 TOOL-dLinkedLibrary-22 · reason tools/memory-tree/gotchas.py memory/gotchas/a-cmd-percent-var-in-a-bash-criterion-stays-literal.md memory/gotchas/a-folded-field-leaves-its-row-shape-docs-behind.md memory/gotchas/a-gate-that-walks-the-repo-root-reads-other-worktrees.md memory/gotchas/a-grep-for-a-word-is-a-presence-probe.md memory/gotchas/a-helper-extraction-blinds-a-per-function-rule.md memory/gotchas/a-merge-of-the-default-branch-read-as-additions.md memory/gotchas/a-merged-in-check-can-refuse-a-pinned-record.md memory/gotchas/a-new-leg-trips-a-growing-set-of-meta-gates.md memory/gotchas/a-new-local-collides-in-a-long-function.md memory/gotchas/a-pair-exists-and-it-is-the-wrong-one.md memory/gotchas/a-runner-knob-owes-a-push-class.md memory/gotchas/a-spec-run-close-owes-the-closing-review-override.md memory/gotchas/a-spelling-change-strands-its-readers.md memory/gotchas/a-terminal-spec-named-by-a-pass-splits-the-waiver-joins.md memory/gotchas/a-view-fix-trades-one-blindness-for-another.md memory/gotchas/ab-arm-never-did-the-work.md memory/gotchas/absence-assertion-over-whole-file-text.md memory/gotchas/absence-read-from-one-of-several-homes.md memory/gotchas/adopter-migration-sweep.md memory/gotchas/agent-output-interpolated-into-an-instruction.md memory/gotchas/allocation-knob-without-a-ceiling.md memory/gotchas/allowlist-narrower-than-the-root-it-guards.md memory/gotchas/amendment-leaves-its-other-half-standing.md memory/gotchas/an-allow-that-bypasses-a-judge-names-none.md memory/gotchas/an-attested-count-must-count-what-the-grader-counts.md memory/gotchas/anchor-literal-resolves-above-its-target.md memory/gotchas/append-without-an-idempotence-key.md memory/gotchas/arm-literal-strands-on-message-edit.md memory/gotchas/armed-but-unreachable-rule.md memory/gotchas/assertion-between-two-derived-values.md memory/gotchas/async-job-starts-with-sigint-ignored.md memory/gotchas/bash-c-multiline-flattens-under-msys.md memory/gotchas/beacon-published-before-it-is-complete.md memory/gotchas/borrowed-seed-inherits-its-head-state.md memory/gotchas/boundary-arm-sits-past-its-margin.md memory/gotchas/bounded-through-a-pipe-is-unbounded.md memory/gotchas/budget-row-not-remeasured-after-added-arms.md memory/gotchas/canary-waits-on-a-rendezvous-not-a-clock.md memory/gotchas/carried-forward-row-read-as-current.md memory/gotchas/changed-mode-selection-ignores-doc-reads.md memory/gotchas/check-format-grades-two-populations.md memory/gotchas/check-grades-one-layer-of-a-layered-config.md memory/gotchas/comment-claims-a-check-the-case-does-not-run.md memory/gotchas/concurrency-is-not-a-budget.md memory/gotchas/concurrent-runs-are-announced-not-refused.md memory/gotchas/conf-value-interpolated-into-a-regex.md memory/gotchas/containment-tested-one-way.md memory/gotchas/content-key-omits-a-supplied-input.md memory/gotchas/core-depends-on-an-optional-part.md memory/gotchas/criterion-asserts-what-its-own-command-cannot-show.md memory/gotchas/decision-re-derived-by-a-second-process.md memory/gotchas/degradation-known-but-unreported.md memory/gotchas/destructive-step-before-its-precondition.md memory/gotchas/doc-names-an-argument-the-code-never-reads.md memory/gotchas/docstring-misnames-a-returned-value.md memory/gotchas/empty-field-collapses-unless-it-is-last.md memory/gotchas/fail-count-reads-a-pattern-the-row-never-prints.md memory/gotchas/failed-stage-reads-as-nothing-staged.md memory/gotchas/fallback-drain-strands-its-witnesses.md memory/gotchas/fallback-fabricates-the-passing-value.md memory/gotchas/filter-term-no-fixture-reaches.md memory/gotchas/fixed-base-assumes-one-commit-per-pass.md memory/gotchas/fixed-sleep-does-not-place-a-signal.md memory/gotchas/fixture-inherits-ambient-machine-state.md memory/gotchas/fixture-lacks-a-gate-the-consumer-has.md memory/gotchas/fixture-passes-by-finding-nothing.md memory/gotchas/fixture-plants-a-state-no-writer-makes.md memory/gotchas/fixture-removes-the-path-under-test.md memory/gotchas/floor-left-below-the-arms-it-guards.md memory/gotchas/fold-text-is-unreviewed-surface.md memory/gotchas/foreign-code-runs-on-the-ambient-credential.md memory/gotchas/format-derived-from-arity.md memory/gotchas/forwarded-arg-opens-an-unhandled-return-shape.md memory/gotchas/gate-green-by-accident-on-generated-bytes.md memory/gotchas/git-rm-cached-refuses-a-diverged-index-blob.md memory/gotchas/global-set-and-never-read.md memory/gotchas/grammar-bound-to-the-wrong-root.md memory/gotchas/guard-above-a-fold-makes-its-fallback-dead.md memory/gotchas/guard-fed-the-value-it-supersedes.md memory/gotchas/hand-named-gate-list-green-while-the-bar-reds.md memory/gotchas/hand-typed-count-of-an-enumerated-population.md memory/gotchas/header-rationale-contradicts-the-registration.md memory/gotchas/held-suite-guard-misses-a-sibling-kit.md memory/gotchas/helper-whose-only-caller-is-its-selftest.md memory/gotchas/heredoc-escape-reaches-the-regex.md memory/gotchas/history-leg-graded-before-the-reconcile-commit.md memory/gotchas/hookspath-resolves-into-another-checkout.md memory/gotchas/hot-path-reads-its-input-twice.md memory/gotchas/id-matched-as-a-substring.md memory/gotchas/index-derivation-reads-a-half-staged-move-as-a-deletion.md memory/gotchas/inherited-env-retargets-a-check.md memory/gotchas/inherited-git-dir-pins-the-work-tree-to-the-cwd.md memory/gotchas/inline-fence-swallows-the-rest-of-the-file.md memory/gotchas/inline-marker-breaks-a-line-continuation.md memory/gotchas/inputs-inside-the-subjects-reach.md memory/gotchas/insert-after-a-key-that-occurs-twice.md memory/gotchas/instrument-recorded-into-the-corpus-it-scans.md memory/gotchas/invariant-held-on-one-admission-path.md memory/gotchas/join-key-widened-by-a-shared-location.md memory/gotchas/kit-argument-dropped-at-an-inner-call.md memory/gotchas/ledger-token-wrapped-across-a-line-joins-nothing.md memory/gotchas/line-claim-matched-over-the-whole-output.md memory/gotchas/line-count-reads-empty-capture-as-one.md memory/gotchas/line-keyed-registry-reds-on-a-file-that-grew.md memory/gotchas/liveness-negative-from-another-population.md memory/gotchas/merge-keeps-both-sides-of-one-derivation.md memory/gotchas/move-inventory-misses-readers-by-path.md memory/gotchas/msys-grep-counts-cr-on-every-line.md memory/gotchas/name-search-resolves-a-namesake.md memory/gotchas/naming-leg-grades-what-python-named.md memory/gotchas/node-check-is-not-a-syntax-gate.md memory/gotchas/nt-against-a-missing-file-is-true.md memory/gotchas/observation-before-the-last-fold-of-the-same-commit.md memory/gotchas/observed-by-claim-no-arm-discharges.md memory/gotchas/off-switch-leaves-new-output-standing.md memory/gotchas/one-run-claim-recorded-as-agreed.md memory/gotchas/one-value-field-records-a-mixed-outcome.md memory/gotchas/orchestrator-hand-off-owed-a-disposition.md memory/gotchas/overlap-judged-from-the-invocation-interval.md memory/gotchas/owner-item-without-its-reject-outcome.md memory/gotchas/parser-drops-rows-it-cannot-place.md memory/gotchas/path-keyed-row-strands-on-a-rename.md memory/gotchas/path-list-input-read-as-options.md memory/gotchas/pin-copied-from-another-corpus.md memory/gotchas/pin-gated-checks-arm-nothing-without-a-pin.md memory/gotchas/pipe-in-a-code-span-splits-a-table-cell.md memory/gotchas/policy-value-with-no-route.md memory/gotchas/porcelain-diff-names-a-rename-by-its-destination.md memory/gotchas/portability-sweep.md memory/gotchas/predicate-bounded-by-its-own-count.md memory/gotchas/predicate-designed-without-a-run-over-the-tree.md memory/gotchas/process-creation-is-the-suite-cost.md memory/gotchas/ratchet-migration-ignores-how-each-source-grows.md memory/gotchas/rate-quoted-without-its-denominator.md memory/gotchas/read-allowlist-admits-a-writing-option.md memory/gotchas/record-citing-a-foreign-id-defines-or-orphans-it.md memory/gotchas/record-file-read-by-line-position.md memory/gotchas/record-omits-a-figure-its-spec-names.md memory/gotchas/record-without-serves-or-with-a-round-counter.md memory/gotchas/refinement-replaces-the-rule-it-refines.md memory/gotchas/reflowed-prompt-string-reads-as-a-deleted-stop.md memory/gotchas/refusal-branch-with-no-arm.md memory/gotchas/refusal-message-prints-a-figure-its-check-does-not-compare.md memory/gotchas/remote-write-without-an-unreachable-outcome.md memory/gotchas/reseed-at-a-later-sha-launders-the-base.md memory/gotchas/retirement-inventory-misses-readers-by-value.md memory/gotchas/route-names-an-output-its-actor-never-emits.md memory/gotchas/row-driver-emits-a-plausible-file-with-rows-missing.md memory/gotchas/rule-stated-with-no-check-that-fails.md memory/gotchas/second-implementation-is-not-a-second-opinion.md memory/gotchas/settings-edit-takes-effect-mid-session.md memory/gotchas/shipped-checker-edit-is-an-adopter-contract-change.md memory/gotchas/signal-killed-hook-reads-as-success.md memory/gotchas/signal-trap-runs-the-exit-handler-twice.md memory/gotchas/sourced-conf-blank-overrides-the-default.md memory/gotchas/spec-names-code-its-base-lacks.md memory/gotchas/staged-break-runs-stale-bytecode.md memory/gotchas/staged-break-substitutes-a-synthetic-value.md memory/gotchas/status-set-in-a-subshell.md memory/gotchas/step-depends-on-a-later-build.md memory/gotchas/structured-record-split-on-whitespace.md memory/gotchas/subagent-scratch-overwrites-the-parents-files.md memory/gotchas/subprocess-resolves-a-different-shell.md memory/gotchas/suite-edited-while-bash-executes-it.md memory/gotchas/suite-invalidated-by-a-commit-under-it.md memory/gotchas/summary-rewrites-the-text-it-carries.md memory/gotchas/swallowed-delegate-reads-as-clean.md memory/gotchas/sweep-issues-no-cost-verdict.md memory/gotchas/task-handed-as-the-spec-is-reviewed-not-done.md memory/gotchas/test-oracle-read-from-a-historical-sha.md memory/gotchas/text-mode-read-eats-a-bare-cr.md memory/gotchas/topology-sweep.md memory/gotchas/trace-profile-measures-itself.md memory/gotchas/trailer-parse-reads-only-the-final-block.md memory/gotchas/trailing-comma-counted-as-an-element.md memory/gotchas/trapped-signal-waits-for-the-foreground-child.md memory/gotchas/two-answers-to-one-question.md memory/gotchas/two-guards-one-question-two-answers.md memory/gotchas/two-readers-of-one-config-one-re-derived.md memory/gotchas/unvalidated-arg-reaches-an-agent-shell-line.md memory/gotchas/usage-exit-list-lags-its-function.md memory/gotchas/vacuous-any-over-an-empty-input.md memory/gotchas/vacuous-selector-empty-population.md memory/gotchas/verdict-printed-before-the-step-that-reverts-it.md memory/gotchas/waiver-row-that-hides-nothing-reds.md memory/gotchas/withheld-value-recovered-from-a-derived-one.md memory/gotchas/witness-graded-against-a-fact-written-after-it.md memory/gotchas/worktree-crlf-outside-the-gated-population.md memory/gotchas/zero-witness-over-an-unnamed-population.md .memory-tree.conf tools/memory-tree/.memory-tree.conf.example tools/memory-tree/record-kinds.toml tools/memory-tree/row_grammar.py tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-22.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-22-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/map/generated/symbols.json
2026-12-05T04:50:14Z draw · re-dispatch · TOOL-dLinkedLibrary-22 · 11/186 · 20261205T045014Z-fe4c2a

2026-12-05T04:50:14Z dispatch · item 75d27e45 TOOL-dLinkedLibrary-22 · reason memory/guides/SESSION-KICKOFF.md

2026-12-05T05:35:02Z brief · item TOOL-dLinkedLibrary-48 · reason d5708f32fa94 memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-48-build-brief.md

2026-12-05T05:46:24Z dispatch · item 47f4f453 TOOL-dLinkedLibrary-48 · reason tools/memory-tree/annotations.py tools/memory-tree/README.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-48.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-48-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/map/generated/symbols.json

2026-12-05T06:11:12Z rescope · item retire TOOL-dLinkedLibrary-54 · reason superseded by TOOL-dLinkedLibrary-43 as built (3c727a05f): tools/check-microformats.sh already carries the region_sh block inline between its markers, reads its block with region and exits 2 naming the malformed pair, sources nothing under lib/, and its header states the gate ships alone; S1 to S4 hold at HEAD, so a pass would write nothing. Units 65 and 74 take 43's inline block as their input.

2026-12-05T06:16:05Z rescope · item retire TOOL-dLinkedLibrary-56 · reason no subject at HEAD: TOOL-dLinkedLibrary-18 and -43 as built left no region_nth, no file under tools or skills sources lib/region.sh, and tools/run-gates/run-gates.test.sh reads no mempause_sh slice (the block is graded by the mempause_sh PARITY_ROWS row of tools/lib/resolve-python.test.sh), so the canary's lib-less exposure the spec repairs does not exist and a pass would write nothing.

2026-12-05T06:18:07Z brief · item TOOL-dLinkedLibrary-55 · reason 24f44d314f6b memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-build-brief.md

2026-12-05T06:30:39Z dispatch · item 6fadfdf4 TOOL-dLinkedLibrary-55 · reason tools/check-microformats.test.sh

2026-12-05T06:52:24Z rescope · item supersede TOOL-dLinkedLibrary-66 -> TOOL-dLinkedLibrary-55 · reason folded into TOOL-dLinkedLibrary-55 rev-3 (0a8401eab) under `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it`: 55's build pass diverged on the inserted-line copy exiting 0, and 55's S2 and AC1 now carry 66's S1 to S3 (the stripped region_sh block, exit 2, no wording of the gate's read), so 66 has nothing left to build.

2026-12-05T06:52:46Z brief · item TOOL-dLinkedLibrary-55 · reason 7bc0a46cf74e memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-55-build-brief.md
2026-12-05T07:16:50Z draw · re-dispatch · TOOL-dLinkedLibrary-55 · 12/186 · 20261205T071650Z-001616

2026-12-05T07:16:50Z dispatch · item 16be11c2 TOOL-dLinkedLibrary-55 · reason tools/check-microformats.test.sh
2026-12-05T07:33:01Z draw · re-dispatch · TOOL-dLinkedLibrary-55 · 13/186 · 20261205T073301Z-d5449c

2026-12-05T07:33:01Z dispatch · item 16be11c2 TOOL-dLinkedLibrary-55 · reason tools/check-microformats.test.sh memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-55-acceptance-ledger.md memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-55.md

2026-12-05T08:21:58Z rescope · item add TOOL-dLinkedLibrary-105 · reason TOOL-dLinkedLibrary-24 rev-4 split its nine scope items under doc.build-method#m2-the-spec-set-decompose-detect-classify-act (24 §8 F8): unit 105 carries cl-dClosedLoop-0261 part 2/3

2026-12-05T08:22:01Z rescope · item add TOOL-dLinkedLibrary-106 · reason TOOL-dLinkedLibrary-24 rev-4 split its nine scope items under doc.build-method#m2-the-spec-set-decompose-detect-classify-act (24 §8 F8): unit 106 carries cl-dClosedLoop-0261 part 3/3

2026-12-05T08:34:53Z brief · item TOOL-dLinkedLibrary-24 · reason fa681c3512dc memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-build-brief.md

2026-12-05T08:47:55Z dispatch · item 4544ea92 TOOL-dLinkedLibrary-24 · reason tools/memory-tree/gotchas.py tools/memory-tree/tree_lib.py tools/memory-tree/README.md tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/memory-tree/check-memory-hygiene.sh tools/govkit/usage.toml

2026-12-05T08:49:18Z brief · item TOOL-dLinkedLibrary-24 · reason 772cb72f48a4 memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-build-brief.md

2026-12-05T09:12:43Z brief · item TOOL-dLinkedLibrary-24 · reason 134d74610460 memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-24-build-brief.md
2026-12-05T09:43:31Z draw · re-dispatch · TOOL-dLinkedLibrary-24 · 14/186 · 20261205T094331Z-0e0dcd

2026-12-05T09:43:31Z dispatch · item 0b81511d TOOL-dLinkedLibrary-24 · reason memory/map/generated/symbols.json memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-24-acceptance-ledger.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-24.md
2026-12-05T09:52:06Z draw · re-dispatch · TOOL-dLinkedLibrary-24 · 15/186 · 20261205T095206Z-c068ba

2026-12-05T09:52:06Z dispatch · item 0b81511d TOOL-dLinkedLibrary-24 · reason tools/memory-tree/gotchas.py tools/memory-tree/tree_lib.py tools/memory-tree/README.md tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/memory-tree/check-memory-hygiene.sh tools/govkit/usage.toml memory/map/generated/symbols.json memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-24-acceptance-ledger.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-24.md

2026-12-05T10:37:53Z brief · item TOOL-dLinkedLibrary-62 · reason 005990d71488 memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-62-build-brief.md

2026-12-05T10:51:23Z dispatch · item 336ea505 TOOL-dLinkedLibrary-62 · reason tools/memory-tree/annotations.py tools/memory-tree/README.md
2026-12-05T11:07:59Z draw · re-dispatch · TOOL-dLinkedLibrary-62 · 16/186 · 20261205T110759Z-8c06bc

2026-12-05T11:07:59Z dispatch · item 336ea505 TOOL-dLinkedLibrary-62 · reason tools/memory-tree/annotations.py tools/memory-tree/README.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-62-acceptance-ledger.md memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-62.md

2026-12-05T12:19:34Z brief · item TOOL-dLinkedLibrary-65 · reason 967236c76d77 memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-65-build-brief.md

2026-12-05T12:37:48Z dispatch · item d312ea64 TOOL-dLinkedLibrary-65 · reason tools/check-microformats.sh tools/check-microformats.test.sh
2026-12-05T12:56:05Z draw · re-dispatch · TOOL-dLinkedLibrary-65 · 17/186 · 20261205T125605Z-7524af

2026-12-05T12:56:05Z dispatch · item d312ea64 TOOL-dLinkedLibrary-65 · reason memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-65.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-65-acceptance-ledger.md

2026-12-05T14:36:33Z brief · item TOOL-dLinkedLibrary-13 · reason 3348694183d7 memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-13-build-brief.md
