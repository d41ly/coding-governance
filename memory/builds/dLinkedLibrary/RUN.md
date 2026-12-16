# dLinkedLibrary - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
refreshed-at: 50ff2d12bbdd4729760eeef95ca3963a5e5ca598 · park · ? touching
parked-surfaced: yes
keepalive-reaped: yes
gates-run: unattended-179742620889785610592-125172 0d678483
hold-run: 
hold-streak: 1 · at a253d13d
resume-owed: unattended-resume-dlinkedlibrary · fire 2026-12-16T01:02:03Z
held-at: 2026-12-16T00:32:03Z
hold-reason: node a's process table is wedged: every ps -ef hangs (18 unanswered since about 2026-12-15T11:12Z, while ls /proc answers at once), and the bar's census reads ps -ef unbounded, so every bar and the spawn budget leg's run-gates fixture stall at the first census. Dead-path carriers was this build's own and is fixed at 03db9e95. A person must clear the wedge (the stuck ps.exe processes, or a reboot) before the bar can run (ask TOOL-dLinkedLibrary-131)
hold-until: probe host
hold-code: host-degraded
held-from: VERIFYING
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 7a658f6fa845b78792b2cf6750c11e1b04d883ad
phase: VERIFYING
may: PLAY-dClosedLoop-3
mode: slug
run-branch: refs/heads/branch/nifty-jennings-f8bf80
anchor-kind: default-branch
cli-version: 2.1.335
lease-utc: 2026-12-16T01:38:59Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 14048
session: 1f60312d-68a7-4435-8d63-cdaff146e165
keepalive: 1a6db065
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

2026-12-05T14:49:58Z dispatch · item 47598c5c TOOL-dLinkedLibrary-13 · reason tools/memory-tree/tree_lib.py tools/memory-tree/research_returns.py tools/memory-tree/gen_build_index.py tools/memory-tree/record-kinds.toml .memory-tree.conf tools/memory-tree/.memory-tree.conf.example tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/memory-tree/README.md memory/guides/SESSION-KICKOFF.md memory/builds/aDeferredBar/build/2026-09-13-build-TOOL-aDeferredBar-1-1-research-bar-in-a-pass.md memory/builds/aGradedDialect/build/2026-09-10-build-TOOL-aGradedDialect-1-typescript-extraction-research.md memory/builds/aMeteredSweep/build/2026-10-08-build-TOOL-aMeteredSweep-1-research-govkit-unattended.md memory/builds/aMeteredSweep/build/2026-10-08-build-TOOL-aMeteredSweep-1-research-memorytree-suites.md memory/builds/aMeteredSweep/build/2026-10-08-build-TOOL-aMeteredSweep-1-research-other-legs.md memory/builds/aMeteredSweep/build/2026-10-08-build-TOOL-aMeteredSweep-1-research-rungates-suites.md memory/builds/aMeteredSweep/build/2026-10-08-build-TOOL-aMeteredSweep-1-research-runner.md memory/builds/aMeteredSweep/build/2026-10-08-build-TOOL-aMeteredSweep-1-speed-research.md memory/builds/aMeteredSweep/build/2026-10-09-build-TOOL-aMeteredSweep-1-research2-inprocess.md memory/builds/aMeteredSweep/build/2026-10-09-build-TOOL-aMeteredSweep-1-research2-menu.md memory/builds/aMeteredSweep/build/2026-10-09-build-TOOL-aMeteredSweep-1-research2-retirement.md memory/builds/aMeteredSweep/build/2026-10-09-build-TOOL-aMeteredSweep-1-research2-reuse.md memory/builds/aMeteredSweep/build/2026-10-09-build-TOOL-aMeteredSweep-1-research2-spawns.md memory/builds/aMeteredSweep/build/2026-10-09-build-TOOL-aMeteredSweep-1-research2-wsl.md memory/builds/aSurfacedLexicon/build/2026-09-04-build-TOOL-aSurfacedLexicon-1-rebuild-research.md memory/builds/aTetheredBrood/build/2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md memory/builds/aTetheredBrood/build/2026-11-27-build-TOOL-aTetheredBrood-21-1-research.md memory/builds/aTetheredBrood/build/2026-11-28-build-TOOL-aTetheredBrood-40-1-research.md memory/builds/aWokenSentinel/build/2026-09-16-build-TOOL-aWokenSentinel-1-0-keepalive-research.md memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-research-build.md memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-research-deploy.md memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-research-design.md memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-research-maintain.md memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-research-orientation-cost.md memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-research-orientation-determinism.md memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-research-orientation-preserve.md memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-research-orientation-routing.md memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-research-orientation-trust.md memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-research-plan.md memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-research-roles-anatomy.md memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-research-roles-coverage.md memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-research-roles-interactions.md memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-research-roles-priorart.md memory/builds/dClosedLoop/build/2026-10-14-build-PLAY-dClosedLoop-1-research-test.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-flow-items-a.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-flow-items-b.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-lexicon-kit.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-lexicon-population.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-lexicon-prior-art.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-memory-annotations.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-memory-asks-decisions.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-memory-builds.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-memory-map-reuse.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-memory-tooling.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-review-adjudication.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-review-lenses.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-runtime-executor.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-runtime-floor-probes.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-runtime-floor.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-runtime-hooks.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-runtime-sessions.md memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-research-runtime-spawn.md memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-research-annotations-a.md memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-research-annotations-b.md memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-research-distribution-a.md memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-research-distribution-b.md memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-research-instruction-writing-a.md memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-research-instruction-writing-b.md memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-research-integrations-a.md memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-research-integrations-b.md memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-research-library-paths.md memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-research-memory-structure-a.md memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-research-memory-structure-b.md memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-research-observability-a.md memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-research-observability-b.md memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-research-role-shapes-a.md memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-research-role-shapes-b.md memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-research-tags-a.md memory/builds/dClosedLoop/build/2026-10-16-build-PLAY-dClosedLoop-1-research-tags-b.md memory/builds/dClosedLoop/build/2026-10-17-build-PLAY-dClosedLoop-1-research-project-map-a.md memory/builds/dClosedLoop/build/2026-10-17-build-PLAY-dClosedLoop-1-research-project-map-b.md memory/builds/dClosedLoop/build/2026-10-17-build-PLAY-dClosedLoop-1-research-retrofit-a.md memory/builds/dClosedLoop/build/2026-10-17-build-PLAY-dClosedLoop-1-research-retrofit-b.md memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-code-orientation.md memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-compatibility.md memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-git-pockets.md memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-harness-cli.md memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-memory-pockets.md memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-observability-trace.md memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-python-floor.md memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-relational-syntax.md memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-supersession.md memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-testing-anywhere.md memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-tool-fates.md memory/builds/dClosedLoop/build/2026-10-18-build-PLAY-dClosedLoop-1-research-unattended-core.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-adopter-design.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-adopter-history.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-adopter-prior-art.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-adopter-today.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-agent-cap.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-caps.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-cloud-agent-head.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-cloud-census.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-cloud-headless.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-cloud-mechanical-head.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-cloud-platform.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-final-atlas.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-final-audit.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-final-coverage.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-final-deviation.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-final-help.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-flow-design.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-flow-prior-art.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-flow-today.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-gotchas.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-handoffs-design.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-handoffs-prior-art.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-scenarios-design.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-scenarios-prior-art.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-scoutedseam-apply.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-stall-census.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-stall-history.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-stall-prior-art.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-stall-refusals.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-stall-scenarios.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-storage-measured.md memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-storage-prior-art.md memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-research-exec-coordination.md memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-research-exec-deviation.md memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-research-exec-driver.md memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-research-exec-handoffs.md memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-research-exec-schedule.md memory/builds/dGatedProse/build/2026-09-21-build-TOOL-dGatedProse-1-dry-run-research.md memory/builds/dGroundRules/build/2026-10-25-build-TOOL-dGroundRules-84-research-bar-triage.md memory/builds/dLoggedFlight/build/2026-09-13-build-TOOL-dLoggedFlight-1-design-research.md memory/builds/dRedressedBar/build/2026-10-14-build-TOOL-dRedressedBar-1-research-bar-profile.md memory/builds/dRedressedBar/prompts/2026-10-15-prompt-TOOL-dRedressedBar-1-3-research-check23.md memory/builds/dScaffoldedMirror/build/2026-08-24-build-TOOL-dScaffoldedMirror-2-lexicon-usefulness-research.md memory/builds/dScriptedRepeat/build/2026-08-20-build-TOOL-dScriptedRepeat-1-research-contradictions.md memory/builds/dTracedLedger/build/2026-10-14-build-TOOL-dTracedLedger-1-research-check-23-reds.md
2026-12-05T15:18:28Z draw · re-dispatch · TOOL-dLinkedLibrary-13 · 18/186 · 20261205T151828Z-1fddea

2026-12-05T15:18:28Z dispatch · item 47598c5c TOOL-dLinkedLibrary-13 · reason memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-13.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-13-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/map/generated/symbols.json

2026-12-05T16:28:09Z brief · item TOOL-dLinkedLibrary-49 · reason 3490a31566cf memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-49-build-brief.md

2026-12-05T16:42:46Z dispatch · item 6299b223 TOOL-dLinkedLibrary-49 · reason tools/memory-tree/gotchas.py tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-49.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-49-acceptance-ledger.md memory/map/symbols.json

2026-12-05T17:46:01Z brief · item TOOL-dLinkedLibrary-6 · reason 7e600944ef4f memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-6-build-brief.md

2026-12-05T18:00:59Z dispatch · item 065190cc TOOL-dLinkedLibrary-6 · reason tools/memory-tree/library_views.py tools/memory-tree/gen_build_index.py tools/memory-tree/check-memory-hygiene.sh tools/memory-tree/check-verdict-epoch.sh tools/memory-tree/kit.toml tools/memory-tree/record-kinds.toml tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/memory-tree/README.md .memory-tree.conf tools/memory-tree/.memory-tree.conf.example .gitattributes memory/views/research.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-6.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-6-acceptance-ledger.md memory/map/generated/symbols.json
2026-12-05T18:26:44Z draw · re-dispatch · TOOL-dLinkedLibrary-6 · 19/186 · 20261205T182644Z-ec1a8d

2026-12-05T18:26:44Z dispatch · item 065190cc TOOL-dLinkedLibrary-6 · reason memory/guides/SESSION-KICKOFF.md

2026-12-05T19:30:03Z brief · item TOOL-dLinkedLibrary-61 · reason af8c85688948 memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-build-brief.md

2026-12-05T19:43:36Z dispatch · item 308ec10b TOOL-dLinkedLibrary-61 · reason tools/memory-tree/gotchas.py memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-61.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-61-acceptance-ledger.md memory/map/generated/symbols.json

2026-12-05T20:55:06Z brief · item TOOL-dLinkedLibrary-1 · reason 78b92a710908 memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-build-brief.md

2026-12-05T21:16:35Z dispatch · item 74a659c3 TOOL-dLinkedLibrary-1 · reason tools/memory-tree/reuse_entries.py tools/memory-tree/decision_rubric.py tools/memory-tree/gen_build_index.py tools/memory-tree/check-verdict-epoch.sh tools/memory-tree/record-kinds.toml tools/memory-tree/check-memory-hygiene.sh tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/memory-tree/README.md tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt help/reference/policy.md tools/playbook/practices.toml AGENTS.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-1.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-1-acceptance-ledger.md memory/map/generated/symbols.json
2026-12-05T22:14:45Z draw · re-dispatch · TOOL-dLinkedLibrary-1 · 20/186 · 20261205T221445Z-316b49

2026-12-05T22:14:45Z dispatch · item 5d564038 TOOL-dLinkedLibrary-1 · reason tools/memory-tree/reuse_entries.py tools/memory-tree/decision_rubric.py tools/memory-tree/gen_build_index.py tools/memory-tree/check-verdict-epoch.sh tools/memory-tree/record-kinds.toml tools/memory-tree/check-memory-hygiene.sh tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/memory-tree/README.md tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt help/reference/policy.md tools/playbook/practices.toml AGENTS.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-1.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-1-acceptance-ledger.md memory/map/generated/symbols.json memory/guides/SESSION-KICKOFF.md
2026-12-05T23:01:05Z draw · fix-pass · TOOL-dLinkedLibrary-1 · 21/186 · 20261205T230105Z-0d541f

2026-12-05T23:01:06Z dispatch · item 97e6a26f TOOL-dLinkedLibrary-1 · reason tools/memory-tree/reuse_entries.py tools/memory-tree/decision_rubric.py tools/memory-tree/gen_build_index.py tools/memory-tree/check-verdict-epoch.sh tools/memory-tree/record-kinds.toml tools/memory-tree/check-memory-hygiene.sh tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/memory-tree/README.md tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt help/reference/policy.md tools/playbook/practices.toml AGENTS.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-1.md memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-1-acceptance-ledger.md memory/map/generated/symbols.json memory/guides/SESSION-KICKOFF.md .governance/instructions.lock
2026-12-05T23:43:20Z draw · fix-pass · TOOL-dLinkedLibrary-1 · 22/186 · 20261205T234320Z-ccbfc1

2026-12-05T23:43:20Z dispatch · item 5e2aa676 TOOL-dLinkedLibrary-1 · reason memory/project/docs-undocumented.txt
2026-12-06T00:52:54Z draw · fix-pass · TOOL-dLinkedLibrary-1 · 23/186 · 20261206T005254Z-4c9311

2026-12-06T00:52:54Z dispatch · item a041e0fe TOOL-dLinkedLibrary-1 · reason tools/memory-tree/decision_rubric.py
2026-12-06T00:59:13Z draw · re-dispatch · TOOL-dLinkedLibrary-1 · 24/186 · 20261206T005913Z-235ad8
2026-12-06T01:49:02Z draw · fix-pass · TOOL-dLinkedLibrary-1 · 25/186 · 20261206T014902Z-de21c6

2026-12-06T01:49:02Z dispatch · item bfc9a167 TOOL-dLinkedLibrary-1 · reason tools/memory-tree/decision_rubric.py
2026-12-06T01:52:13Z draw · re-dispatch · TOOL-dLinkedLibrary-1 · 26/186 · 20261206T015213Z-a36711
2026-12-06T02:40:17Z draw · fix-pass · TOOL-dLinkedLibrary-1 · 27/186 · 20261206T024017Z-b5abb3

2026-12-06T02:40:17Z dispatch · item 83afb72f TOOL-dLinkedLibrary-1 · reason tools/memory-tree/decision_rubric.py
2026-12-06T02:43:11Z draw · re-dispatch · TOOL-dLinkedLibrary-1 · 28/186 · 20261206T024311Z-d30e96
2026-12-06T04:03:02Z draw · fix-pass · TOOL-dLinkedLibrary-1 · 29/186 · 20261206T040302Z-936ddf

2026-12-06T04:03:02Z dispatch · item 639ac9fe TOOL-dLinkedLibrary-1 · reason tools/memory-tree/decision_rubric.py tools/memory-tree/check-arms.py

2026-12-06T04:42:53Z brief · item TOOL-dLinkedLibrary-67 · reason 653cd889517a memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-67-build-brief.md

2026-12-06T04:55:28Z dispatch · item 9d31bb97 TOOL-dLinkedLibrary-67 · reason tools/memory-tree/gotchas.py memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-67.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-67-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/map/generated/symbols.json

2026-12-06T05:06:24Z brief · item TOOL-dLinkedLibrary-105 · reason bb83aa6992ce memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-105-build-brief.md

2026-12-06T05:25:20Z dispatch · item 67f0e0a8 TOOL-dLinkedLibrary-105 · reason tools/memory-tree/gotchas.py tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md memory/builds/dLinkedLibrary/spec/2026-12-05-spec-TOOL-dLinkedLibrary-105.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-105-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/map/generated/symbols.json

2026-12-06T06:04:10Z brief · item TOOL-dLinkedLibrary-5 · reason 31d694e8398d memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-5-build-brief.md

2026-12-06T06:17:57Z dispatch · item b0627f85 TOOL-dLinkedLibrary-5 · reason tools/memory-tree/library_views.py .memory-tree.conf tools/memory-tree/README.md memory/guides/SESSION-KICKOFF.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-5.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-5-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/map/generated/symbols.json

2026-12-06T07:11:08Z brief · item TOOL-dLinkedLibrary-5 · reason d4a7665f602f memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-5-build-brief.md
2026-12-06T07:30:40Z draw · re-dispatch · TOOL-dLinkedLibrary-5 · 30/186 · 20261206T073040Z-51b9da

2026-12-06T07:30:40Z dispatch · item e1d8fe2c TOOL-dLinkedLibrary-5 · reason memory/views/holds-now.md memory/views/reuse.md
2026-12-06T07:46:05Z draw · re-dispatch · TOOL-dLinkedLibrary-5 · 31/186 · 20261206T074605Z-0cb509

2026-12-06T07:46:06Z dispatch · item e1d8fe2c TOOL-dLinkedLibrary-5 · reason memory/views/holds-now.md memory/views/reuse.md .memory-tree.conf memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-5-acceptance-ledger.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-5.md memory/guides/SESSION-KICKOFF.md tools/memory-tree/README.md tools/memory-tree/library_views.py

2026-12-06T08:22:48Z brief · item TOOL-dLinkedLibrary-60 · reason e43931afaf39 memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-60-build-brief.md

2026-12-06T08:33:55Z dispatch · item 926092da TOOL-dLinkedLibrary-60 · reason tools/memory-tree/reuse_entries.py memory/map/generated/symbols.json
2026-12-06T08:47:18Z draw · re-dispatch · TOOL-dLinkedLibrary-60 · 32/186 · 20261206T084718Z-b72f29

2026-12-06T08:47:18Z dispatch · item 926092da TOOL-dLinkedLibrary-60 · reason memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-60.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md
2026-12-06T08:55:36Z draw · re-dispatch · TOOL-dLinkedLibrary-60 · 33/186 · 20261206T085536Z-e2038d

2026-12-06T08:55:37Z dispatch · item 926092da TOOL-dLinkedLibrary-60 · reason memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-60-acceptance-ledger.md

2026-12-06T09:30:48Z brief · item TOOL-dLinkedLibrary-106 · reason 6731beb4e26e memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-106-build-brief.md

2026-12-06T09:42:05Z dispatch · item c2e7969f TOOL-dLinkedLibrary-106 · reason memory/gotchas memory/builds/dLinkedLibrary/spec/2026-12-05-spec-TOOL-dLinkedLibrary-106.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-106-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md

2026-12-06T10:18:58Z brief · item TOOL-dLinkedLibrary-19 · reason 9e1256b24289 memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-build-brief.md

2026-12-06T10:52:01Z brief · item TOOL-dLinkedLibrary-106 · reason ce4b1a1c0628 memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-106-build-brief.md
2026-12-06T11:21:28Z draw · re-dispatch · TOOL-dLinkedLibrary-106 · 34/186 · 20261206T112128Z-8d42f3

2026-12-06T11:21:28Z dispatch · item 595d0511 TOOL-dLinkedLibrary-106 · reason memory/gotchas tools/memory-tree/record-kinds.toml .lexicon.conf memory/builds/dLinkedLibrary/spec/2026-12-05-spec-TOOL-dLinkedLibrary-106.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-106-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md

2026-12-06T11:50:10Z dispatch · item 595d0511 TOOL-dLinkedLibrary-19 · reason tools/codebase-map/map_lib.py tools/codebase-map/dossier_move.py tools/codebase-map/selftest.py tools/codebase-map/test_codebase_map.py tools/codebase-map/test_codebase_map.template.py tools/codebase-map/gen_map.py tools/codebase-map/README.md tools/codebase-map/replay-phrases.py tools/playbook/record_extract.py memory/map/features memory/map/README.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-19.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-acceptance-ledger.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-agent-cap.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-annotation-style.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-branch-reconcile.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-build-method.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-build-readme-surface.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-closed-loop-atlas.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-codebase-map.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-gate-lint.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-govkit.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-install-prefix.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-kit-placeholders.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-lexicon.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-loop.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-memory-recall.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-memory-tree-backlog.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-memory-tree-hygiene.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-memory-tree-merge-driver.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-playbook-mode.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-playbook.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-policy.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-process-monitor.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-push-main.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-review-harnesses.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-roles.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-row-grammar.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-run-gates-turnstile.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-run-gates.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-runlog.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-session-kickoff.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-spec-tokens.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-testsuite-counts.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-unattended-mandate.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-unattended-stops.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-unattended.md

2026-12-06T12:52:04Z brief · item TOOL-dLinkedLibrary-19 · reason 43aa08dcf007 memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-19-build-brief.md
2026-12-06T13:52:14Z draw · re-dispatch · TOOL-dLinkedLibrary-19 · 35/186 · 20261206T135214Z-0fa196

2026-12-06T13:52:14Z dispatch · item 758a7fd5 TOOL-dLinkedLibrary-19 · reason memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md
2026-12-06T14:17:52Z draw · re-dispatch · TOOL-dLinkedLibrary-19 · 36/186 · 20261206T141752Z-4bfef9

2026-12-06T14:17:52Z dispatch · item 758a7fd5 TOOL-dLinkedLibrary-19 · reason memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-acceptance-ledger.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-agent-cap.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-annotation-style.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-branch-reconcile.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-build-method.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-build-readme-surface.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-closed-loop-atlas.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-codebase-map.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-gate-lint.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-govkit.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-install-prefix.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-kit-placeholders.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-lexicon.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-loop.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-memory-recall.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-memory-tree-backlog.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-memory-tree-hygiene.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-memory-tree-merge-driver.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-playbook-mode.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-playbook.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-policy.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-process-monitor.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-push-main.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-review-harnesses.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-roles.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-row-grammar.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-run-gates-turnstile.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-run-gates.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-runlog.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-session-kickoff.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-spec-tokens.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-testsuite-counts.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-unattended-mandate.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-unattended-stops.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-unattended.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-19.md memory/map/README.md memory/map/features/agent-cap.md memory/map/features/annotation-style.md memory/map/features/branch-reconcile.md memory/map/features/build-method.md memory/map/features/build-readme-surface.md memory/map/features/closed-loop-atlas.md memory/map/features/codebase-map.md memory/map/features/gate-lint.md memory/map/features/govkit.md memory/map/features/install-prefix.md memory/map/features/kit-placeholders.md memory/map/features/lexicon.md memory/map/features/loop.md memory/map/features/memory-recall.md memory/map/features/memory-tree-backlog.md memory/map/features/memory-tree-hygiene.md memory/map/features/memory-tree-merge-driver.md memory/map/features/playbook-mode.md memory/map/features/playbook.md memory/map/features/policy.md memory/map/features/process-monitor.md memory/map/features/push-main.md memory/map/features/review-harnesses.md memory/map/features/roles.md memory/map/features/row-grammar.md memory/map/features/run-gates-turnstile.md memory/map/features/run-gates.md memory/map/features/runlog.md memory/map/features/session-kickoff.md memory/map/features/spec-tokens.md memory/map/features/testsuite-counts.md memory/map/features/unattended-mandate.md memory/map/features/unattended-stops.md memory/map/features/unattended.md tools/codebase-map/README.md tools/codebase-map/dossier_move.py tools/codebase-map/gen_map.py tools/codebase-map/map_lib.py tools/codebase-map/replay-phrases.py tools/codebase-map/selftest.py tools/codebase-map/test_codebase_map.py tools/codebase-map/test_codebase_map.template.py tools/playbook/record_extract.py

2026-12-06T15:31:21Z brief · item TOOL-dLinkedLibrary-38 · reason 90c5f6a9ab27 memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-38-build-brief.md

2026-12-06T15:31:26Z brief · item TOOL-dLinkedLibrary-50 · reason cf9e406398d0 memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-50-build-brief.md

2026-12-06T15:45:35Z dispatch · item ea9e9343 TOOL-dLinkedLibrary-50 · reason tools/codebase-map/dossier_move.py tools/codebase-map/README.md tools/codebase-map/test_codebase_map.py tools/codebase-map/test_codebase_map.template.py tools/codebase-map/map_lib.py memory/map/generated/symbols.json memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-50.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-50-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md

2026-12-06T16:02:06Z dispatch · item ea9e9343 TOOL-dLinkedLibrary-38 · reason tools/memory-tree/reuse_entries.py tools/memory-tree/README.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-38.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-38-acceptance-ledger.md

2026-12-06T17:25:44Z resume · item dLinkedLibrary · reason working · keepalive 315bbeb0 · manual

2026-12-06T17:33:24Z brief · item TOOL-dLinkedLibrary-20 · reason c3a7e19cdef9 memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-20-build-brief.md

2026-12-06T17:44:36Z dispatch · item e9788fb2 TOOL-dLinkedLibrary-20 · reason tools/playbook/namespaces.toml help/tags.md tools/playbook/README.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-20.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-20-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md

2026-12-06T18:34:05Z brief · item TOOL-dLinkedLibrary-4 · reason db205913b57b memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-build-brief.md

2026-12-06T18:50:21Z dispatch · item 6af09ff5 TOOL-dLinkedLibrary-4 · reason tools/memory-tree/annotations.py tools/memory-tree/marker-words.toml tools/lib/extract_code.py tools/codebase-map/extract_code.py tools/lexicon/extract_code.py tools/playbook/extract_code.py tools/memory-tree/extract_code.py tools/lib/resolve-python.test.sh tools/lib/tag_re.py tools/playbook/tag_index.py tools/drift-audit/drift_report.py tools/drift-audit/selftest.py tools/codebase-map/gen_map.py tools/codebase-map/dossier_move.py tools/memory-tree/record-kinds.toml tools/playbook/edge_grammar.py tools/playbook/tag_bundle.py tools/playbook/adopt-playbook.sh tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt .governance/policy.json tools/memory-tree/ANNOTATION-STYLE.template.md memory/guides/ANNOTATION-STYLE.md help/annotations.md help/README.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-4.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-4-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md

2026-12-06T19:25:37Z brief · item TOOL-dLinkedLibrary-4 · reason a7bb2c406baa memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-build-brief.md
2026-12-06T19:35:29Z draw · re-dispatch · TOOL-dLinkedLibrary-4 · 37/186 · 20261206T193529Z-dc546c

2026-12-06T19:35:29Z dispatch · item 7bc5ecf4 TOOL-dLinkedLibrary-4 · reason .governance/policy.json help/README.md help/annotations.md help/reference/policy.md memory/HYGIENE.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-4-acceptance-ledger.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-4.md memory/guides/ANNOTATION-STYLE.md tools/codebase-map/dossier_move.py tools/codebase-map/extract_code.py tools/codebase-map/gen_map.py tools/codebase-map/selftest.py tools/drift-audit/drift_report.py tools/drift-audit/selftest.py tools/lexicon/extract_code.py tools/lib/extract_code.py tools/lib/resolve-python.test.sh tools/lib/tag_re.py tools/memory-tree/ANNOTATION-STYLE.template.md tools/memory-tree/HYGIENE.template.md tools/memory-tree/annotations.py tools/memory-tree/extract_code.py tools/memory-tree/marker-words.toml tools/memory-tree/record-kinds.toml tools/playbook/adopt-playbook.sh tools/playbook/edge_grammar.py tools/playbook/extract_code.py tools/playbook/tag_bundle.py tools/playbook/tag_index.py tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt

2026-12-06T21:28:15Z brief · item TOOL-dLinkedLibrary-4 · reason bce0ad27e152 memory/builds/dLinkedLibrary/prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-4-fix-brief.md
2026-12-06T21:37:05Z draw · fix-pass · TOOL-dLinkedLibrary-4 · 38/186 · 20261206T213705Z-a11d23

2026-12-06T21:37:06Z dispatch · item c7572934 TOOL-dLinkedLibrary-4 · reason .lexicon.conf help/annotations.md tools/memory-tree/annotations.py memory/map/generated/symbols.json memory/map/generated/annotations.json

2026-12-06T22:08:04Z brief · item TOOL-dLinkedLibrary-17 · reason 2d2c119b447e memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-17-build-brief.md

2026-12-06T22:23:47Z dispatch · item df0d1d1a TOOL-dLinkedLibrary-17 · reason tools/playbook/edge_grammar.py tools/playbook/edges.toml help/tags.md tools/playbook/gov_tag.py tools/playbook/adopt-playbook.sh tools/memory-tree/annotations.py tools/memory-tree/kit.toml tools/memory-tree/gotchas.py tools/codebase-map/gen_map.py tools/memory-tree/row_grammar.py help/annotations.md .lexicon.conf memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-17.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-17-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md

2026-12-06T23:26:28Z brief · item TOOL-dLinkedLibrary-17 · reason 16ef9d1ffd6f memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-17-build-brief.md

2026-12-07T00:16:28Z brief · item TOOL-dLinkedLibrary-21 · reason 07a6ef5a6f1e memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-build-brief.md

2026-12-07T00:17:10Z brief · item TOOL-dLinkedLibrary-39 · reason 7db792f9eac3 memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-39-build-brief.md

2026-12-07T00:26:12Z dispatch · item 76aa7ef6 TOOL-dLinkedLibrary-39 · reason tools/memory-tree/annotations.py help/annotations.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-39.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-39-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md

2026-12-07T00:50:32Z rescope · item retire TOOL-dLinkedLibrary-41 · reason TOOL-dLinkedLibrary-17 and TOOL-dLinkedLibrary-18 landed all of its scope: check_note_spans refuses nested at depth 2 or more, SPAN_FAMILY leads carry their space, and marker-contract's nested pair row pins the depth origin (spec rev-2 F2 (a), principle.p18)

2026-12-07T01:08:48Z brief · item TOOL-dLinkedLibrary-44 · reason 63f533eea4e9 memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-44-build-brief.md

2026-12-07T01:17:24Z dispatch · item edb2e989 TOOL-dLinkedLibrary-44 · reason tools/memory-tree/annotations.py help/annotations.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-44.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-44-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md

2026-12-07T01:23:19Z brief · item TOOL-dLinkedLibrary-44 · reason 4d0c0b65b56a memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-44-build-brief.md

2026-12-07T02:13:03Z brief · item TOOL-dLinkedLibrary-11 · reason ca6fe4435f46 memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-build-brief.md

2026-12-07T02:22:00Z dispatch · item f61d2239 TOOL-dLinkedLibrary-11 · reason tools/memory-tree/annotations.py tools/memory-tree/kit.toml memory/project/annotation-resolve-legacy.txt memory/project/untouched-long-blocks.txt tools/memory-tree/check-memory-hygiene.sh .gitattributes tools/drift-audit/drift_report.py tools/drift-audit/README.md tools/drift-audit/selftest.py memory/project/drift-pins.txt tools/memory-tree/ANNOTATION-STYLE.template.md memory/guides/ANNOTATION-STYLE.md help/annotations.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-11-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md

2026-12-07T02:56:51Z brief · item TOOL-dLinkedLibrary-11 · reason 3fec4404d716 memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-build-brief.md
2026-12-07T03:11:48Z draw · re-dispatch · TOOL-dLinkedLibrary-11 · 39/186 · 20261207T031148Z-9b921e

2026-12-07T03:11:48Z dispatch · item fedfc3b3 TOOL-dLinkedLibrary-11 · reason tools/memory-tree/annotations.py tools/memory-tree/kit.toml memory/project/annotation-resolve-legacy.txt memory/project/untouched-long-blocks.txt tools/memory-tree/check-memory-hygiene.sh .gitattributes tools/drift-audit/drift_report.py tools/drift-audit/README.md tools/drift-audit/selftest.py memory/project/drift-pins.txt tools/memory-tree/ANNOTATION-STYLE.template.md memory/guides/ANNOTATION-STYLE.md help/annotations.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-11-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md

2026-12-07T03:19:12Z rescope · item defer TOOL-dLinkedLibrary-7 · reason consumes TOOL-dLinkedLibrary-11's budget arm and populations (its section 3 Edges), so it waits on 11's merge; set aside so TOOL-dLinkedLibrary-21, disjoint and independent, builds in parallel by the owner's 2026-12-06 request
2026-12-07T03:33:23Z draw · re-dispatch · TOOL-dLinkedLibrary-11 · 40/186 · 20261207T033323Z-b4f369

2026-12-07T03:33:23Z dispatch · item 518c96e7 TOOL-dLinkedLibrary-11 · reason tools/memory-tree/annotations.py tools/memory-tree/kit.toml memory/project/annotation-resolve-legacy.txt memory/project/untouched-long-blocks.txt tools/memory-tree/check-memory-hygiene.sh .gitattributes tools/drift-audit/drift_report.py tools/drift-audit/README.md tools/drift-audit/selftest.py memory/project/drift-pins.txt tools/memory-tree/ANNOTATION-STYLE.template.md memory/guides/ANNOTATION-STYLE.md help/annotations.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-11-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md

2026-12-07T03:54:37Z brief · item TOOL-dLinkedLibrary-11 · reason c84940569b8e memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-build-brief.md
2026-12-07T04:09:10Z draw · re-dispatch · TOOL-dLinkedLibrary-11 · 41/186 · 20261207T040910Z-c207f0

2026-12-07T04:09:10Z dispatch · item db928d51 TOOL-dLinkedLibrary-11 · reason tools/memory-tree/annotations.py tools/memory-tree/kit.toml memory/project/annotation-resolve-legacy.txt memory/project/untouched-long-blocks.txt tools/memory-tree/check-memory-hygiene.sh .gitattributes tools/drift-audit/drift_report.py tools/drift-audit/README.md tools/drift-audit/selftest.py memory/project/drift-pins.txt tools/memory-tree/ANNOTATION-STYLE.template.md memory/guides/ANNOTATION-STYLE.md help/annotations.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-11-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md

2026-12-07T05:01:49Z brief · item TOOL-dLinkedLibrary-11 · reason 80352ed7e5bb memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-build-brief.md

2026-12-07T05:35:37Z brief · item TOOL-dLinkedLibrary-11 · reason 874cfc2d5d4d memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-build-brief.md
2026-12-07T05:53:49Z draw · re-dispatch · TOOL-dLinkedLibrary-11 · 42/186 · 20261207T055349Z-08c007

2026-12-07T05:53:49Z dispatch · item 9246ccc9 TOOL-dLinkedLibrary-11 · reason tools/memory-tree/annotations.py tools/memory-tree/kit.toml memory/project/annotation-resolve-legacy.txt memory/project/untouched-long-blocks.txt tools/memory-tree/check-memory-hygiene.sh .gitattributes tools/drift-audit/drift_report.py tools/drift-audit/README.md tools/drift-audit/selftest.py memory/project/drift-pins.txt tools/memory-tree/ANNOTATION-STYLE.template.md memory/guides/ANNOTATION-STYLE.md help/annotations.md tools/memory-tree/corpus_ids.py memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-11-acceptance-ledger.md
2026-12-07T06:24:19Z draw · re-dispatch · TOOL-dLinkedLibrary-11 · 43/186 · 20261207T062419Z-43194c

2026-12-07T06:24:20Z dispatch · item 8ef458f2 TOOL-dLinkedLibrary-11 · reason memory/guides/SESSION-KICKOFF.md

2026-12-07T06:28:45Z brief · item TOOL-dLinkedLibrary-11 · reason 8ac709dfa197 memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-build-brief.md

2026-12-07T07:08:19Z fix-pass · item TOOL-dLinkedLibrary-11 · reason reds 1

2026-12-07T07:08:27Z brief · item TOOL-dLinkedLibrary-11 · reason 191253d4a430 memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-11-fix-brief.md
2026-12-07T07:16:43Z draw · fix-pass · TOOL-dLinkedLibrary-11 · 44/186 · 20261207T071643Z-de6ce3

2026-12-07T07:16:43Z dispatch · item de531c46 TOOL-dLinkedLibrary-11 · reason tools/govkit/usage.toml help/annotations.md

2026-12-07T07:33:34Z brief · item TOOL-dLinkedLibrary-21 · reason 192f1a6b46f9 memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-21-build-brief.md

2026-12-07T07:48:17Z dispatch · item 5f21106f TOOL-dLinkedLibrary-21 · reason tools/playbook/code_record.py tools/playbook/README.md help/code-languages.md help/README.md

2026-12-07T08:37:38Z brief · item TOOL-dLinkedLibrary-7 · reason 3a379f10f7aa memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-7-build-brief.md

2026-12-07T08:45:28Z dispatch · item 20f615f3 TOOL-dLinkedLibrary-7 · reason tools/gate-legs.json memory/guides/SESSION-KICKOFF.md tools/memory-tree/annotations.py tools/memory-tree/annotations.sh tools/memory-tree/kit.toml tools/govkit/registry.toml tools/hooks/annotations-read.js tools/hooks/annotations-read.fragment.json tools/hooks/annotations-read.test.sh tools/hooks/kit.toml tools/hooks/scratch-guard.js .claude/settings.json tools/govkit/subject-pins.tsv tools/run-gates/selftest-budgets.txt memory/map/features/annotation-style.md tools/runlog/follow_through.py tools/runlog/selftest.py tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt help/reference/policy.md .governance/policy.json memory/builds/dLinkedLibrary/BACKLOG.md help/annotations.md tools/govkit/usage.toml

2026-12-07T09:37:13Z rescope · item add TOOL-dLinkedLibrary-107 · reason TOOL-dLinkedLibrary-7 rev-6 F6 (a): the budget arm counts any comment block the run's cumulative diff touches, kit-version mints included, so it lands dark; this repair unit redefines a touched block, measures the predicate over the real tree, extends the budget-touched plant with a header-only touch, and re-declares the annotations leg as plain check

2026-12-07T11:27:29Z brief · item TOOL-dLinkedLibrary-7 · reason 0d55c79dc649 memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-7-fix-brief.md
2026-12-07T11:38:49Z draw · re-dispatch · TOOL-dLinkedLibrary-7 · 45/186 · 20261207T113849Z-d20c28

2026-12-07T11:38:49Z dispatch · item 585bf0b3 TOOL-dLinkedLibrary-7 · reason tools/gate-legs.json memory/guides/SESSION-KICKOFF.md tools/memory-tree/annotations.py tools/memory-tree/annotations.sh tools/memory-tree/kit.toml tools/govkit/registry.toml tools/hooks/annotations-read.js tools/hooks/annotations-read.fragment.json tools/hooks/annotations-read.test.sh tools/hooks/kit.toml tools/hooks/scratch-guard.js .claude/settings.json tools/govkit/subject-pins.tsv tools/run-gates/selftest-budgets.txt memory/map/features/annotation-style.md tools/runlog/follow_through.py tools/runlog/selftest.py tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt help/reference/policy.md .governance/policy.json memory/builds/dLinkedLibrary/BACKLOG.md help/annotations.md tools/govkit/usage.toml .lexicon.conf memory/project/docs-undocumented.txt memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-7-acceptance-ledger.md

2026-12-07T11:42:45Z brief · item TOOL-dLinkedLibrary-7 · reason c69927d35b8f memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-7-fix-brief.md

2026-12-07T12:56:50Z brief · item TOOL-dLinkedLibrary-107 · reason 14d1a05e0587 memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-build-brief.md

2026-12-07T12:56:54Z brief · item TOOL-dLinkedLibrary-8 · reason afc3b0a8d94f memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-8-build-brief.md

2026-12-07T13:06:58Z dispatch · item 7f0b3e8a TOOL-dLinkedLibrary-107 · reason tools/memory-tree/annotations.py tools/lib/kit_stamp_re.py tools/drift-audit/drift_report.py tools/lib/resolve-python.test.sh memory/project/untouched-long-blocks.txt tools/memory-tree/kit.toml tools/gate-legs.json memory/guides/SESSION-KICKOFF.md help/annotations.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-107-acceptance-ledger.md
2026-12-07T14:01:51Z draw · re-dispatch · TOOL-dLinkedLibrary-107 · 46/186 · 20261207T140151Z-cc4a9f

2026-12-07T14:01:51Z dispatch · item b314c143 TOOL-dLinkedLibrary-107 · reason tools/memory-tree/annotations.py tools/lib/kit_stamp_re.py tools/drift-audit/drift_report.py tools/lib/resolve-python.test.sh memory/project/untouched-long-blocks.txt help/annotations.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-107-widen-1.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-107-acceptance-ledger.md

2026-12-07T14:01:55Z brief · item TOOL-dLinkedLibrary-107 · reason 816dba3a8cff memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-build-brief.md
2026-12-07T14:24:29Z draw · re-dispatch · TOOL-dLinkedLibrary-107 · 47/186 · 20261207T142429Z-45c1d7

2026-12-07T14:24:30Z dispatch · item 407b4b30 TOOL-dLinkedLibrary-107 · reason tools/memory-tree/annotations.py tools/lib/kit_stamp_re.py tools/drift-audit/drift_report.py tools/lib/resolve-python.test.sh memory/project/untouched-long-blocks.txt help/annotations.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-107-widen-20.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-107-acceptance-ledger.md

2026-12-07T14:24:34Z brief · item TOOL-dLinkedLibrary-107 · reason 0fc339458e27 memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-107-build-brief.md

2026-12-07T15:04:47Z brief · item TOOL-dLinkedLibrary-14 · reason c65121403cdb memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-build-brief.md

2026-12-07T15:21:31Z dispatch · item 21c46230 TOOL-dLinkedLibrary-14 · reason tools/playbook/gov_code.py tools/lib/scan_words.py tools/lib/resolve-python.test.sh tools/drift-audit/drift_report.py tools/govkit/usage.toml tools/playbook/README.md help/code.md help/README.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-14-acceptance-ledger.md

2026-12-07T15:54:01Z brief · item TOOL-dLinkedLibrary-14 · reason 0d443485afea memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-14-build-brief.md
2026-12-07T16:39:26Z draw · re-dispatch · TOOL-dLinkedLibrary-14 · 48/186 · 20261207T163926Z-efa765

2026-12-07T16:39:26Z dispatch · item 91ecd16c TOOL-dLinkedLibrary-14 · reason tools/playbook/gov_code.py tools/lib/scan_words.py tools/lib/resolve-python.test.sh tools/drift-audit/drift_report.py tools/govkit/usage.toml tools/playbook/README.md help/code.md help/README.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-14-acceptance-ledger.md

2026-12-07T17:22:09Z brief · item TOOL-dLinkedLibrary-15 · reason 9b26f2fc37f3 memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-15-build-brief.md

2026-12-07T17:22:14Z brief · item TOOL-dLinkedLibrary-16 · reason 0e8f28d9e83d memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-16-build-brief.md

2026-12-07T17:32:02Z dispatch · item ec87d84c TOOL-dLinkedLibrary-15 · reason tools/playbook/code_enrich.py tools/playbook/gov_code.py tools/playbook/kit.toml tools/playbook/README.md tools/memory-tree/check-memory-hygiene.sh memory/guides/SESSION-KICKOFF.md tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt .governance/policy.json help/reference/policy.md tools/govkit/usage.toml help/code.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-15-acceptance-ledger.md

2026-12-07T17:44:35Z dispatch · item d755ebef TOOL-dLinkedLibrary-16 · reason tools/workflows/replay_scorer.py tools/workflows/README.md tools/workflows/kit.toml memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-16-code-replay-verdict.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-16-code-replay-manifest.json memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-16-acceptance-ledger.md
2026-12-07T18:54:39Z draw · fix-pass · TOOL-dLinkedLibrary-16 · 49/186 · 20261207T185439Z-1081da

2026-12-07T18:54:39Z dispatch · item 669b9c8f TOOL-dLinkedLibrary-16 · reason tools/workflows/replay_scorer.py memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-16-code-replay-verdict.md memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-16-code-replay-manifest.json

2026-12-07T19:02:42Z brief · item TOOL-dLinkedLibrary-46 · reason ff5ff038a512 memory/builds/dLinkedLibrary/prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-46-build-brief.md

2026-12-07T19:14:57Z dispatch · item e0ee4baa TOOL-dLinkedLibrary-46 · reason tools/playbook/code_record.py tools/playbook/kit.toml tools/run-gates/selftest-budgets.txt memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-46-acceptance-ledger.md

2026-12-07T20:49:08Z dispatch · item 33ec4dad TOOL-dLinkedLibrary-8 · reason tools/memory-tree/adopt_program.py tools/playbook/core.py tools/memory-tree/gov_record.py tools/memory-tree/build_records.py tools/memory-tree/tree_lib.py tools/memory-tree/record_kinds.py tools/memory-tree/record-kinds.toml tools/loop/loop.toml tools/loop/loop_lib.py tools/loop/README.md tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt .governance/policy.json help/reference/policy.md tools/memory-tree/README.md help/adopt.md help/README.md help/loop.md memory/map/generated/symbols.json memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-8-acceptance-ledger.md
2026-12-07T21:40:42Z draw · re-dispatch · TOOL-dLinkedLibrary-8 · 50/186 · 20261207T214042Z-8f3974

2026-12-07T21:40:42Z dispatch · item 287ea37c TOOL-dLinkedLibrary-8 · reason tools/memory-tree/adopt_program.py tools/playbook/core.py tools/memory-tree/gov_record.py tools/memory-tree/build_records.py tools/memory-tree/tree_lib.py tools/memory-tree/record_kinds.py tools/memory-tree/record-kinds.toml tools/loop/loop.toml tools/loop/loop_lib.py tools/loop/budget.py tools/loop/README.md tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt .governance/policy.json help/reference/policy.md tools/memory-tree/README.md help/adopt.md help/README.md help/loop.md memory/map/generated/symbols.json memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-8-acceptance-ledger.md

2026-12-07T23:24:03Z dispatch · item dbdbd161 TOOL-dLinkedLibrary-51 · reason tools/memory-tree/adopt_program.py help/adopt.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-51.md memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-51-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/map/generated/symbols.json

2026-12-07T23:39:39Z dispatch · item dbdbd161 TOOL-dLinkedLibrary-9 · reason tools/memory-tree/record_origin.py tools/memory-tree/tree_lib.py tools/memory-tree/record_find.py tools/memory-tree/gov_record.py tools/memory-tree/check-memory-hygiene.test.sh tools/memory-tree/kit.toml tools/gate-legs.json memory/guides/SESSION-KICKOFF.md tools/memory-tree/README.md tools/govkit/usage.toml help/record-origin.md help/README.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-9.md memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-9-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/map/generated/symbols.json
2026-12-08T00:48:11Z draw · re-dispatch · TOOL-dLinkedLibrary-9 · 51/186 · 20261208T004811Z-19c1c0

2026-12-08T00:48:11Z dispatch · item 3998d5c9 TOOL-dLinkedLibrary-9 · reason memory/map/features/memory-tree-hygiene.md tools/govkit/subject-pins.tsv tools/run-gates/selftest-budgets.txt tools/run-gates/ceiling-evidence.txt memory/map/generated/MAP.md memory/map/generated/inventories.json memory/builds/dLinkedLibrary/README.md

2026-12-08T01:26:26Z dispatch · item 3d5d8c78 TOOL-dLinkedLibrary-47 · reason tools/memory-tree/kit.toml tools/gate-legs.json tools/govkit/subject-pins.tsv tools/run-gates/selftest-budgets.txt tools/run-gates/foreign-prefix.gov.test.sh memory/map/features/memory-tree-hygiene.md memory/guides/SESSION-KICKOFF.md tools/run-gates/ceiling-evidence.txt memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-47.md memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-47-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/map/generated/symbols.json memory/map/generated/MAP.md memory/map/generated/inventories.json memory/map/generated/CARDS.md memory/builds/dLinkedLibrary/README.md

2026-12-08T01:41:09Z dispatch · item 3d5d8c78 TOOL-dLinkedLibrary-63 · reason tools/memory-tree/adopt_program.py help/adopt.md memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-63.md memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-63-acceptance-ledger.md memory/LIVE.md memory/backlog/TOOL.md memory/map/generated/symbols.json memory/map/generated/MAP.md memory/map/generated/inventories.json memory/map/generated/CARDS.md

2026-12-08T04:31:47Z dispatch · item 647188bf TOOL-dLinkedLibrary-37 · reason tools/memory-tree/record_origin.py help/record-origin.md tools/run-gates/selftest-budgets.txt memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-37.md memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-37-acceptance-ledger.md memory/builds/dLinkedLibrary/README.md memory/LIVE.md memory/backlog/TOOL.md memory/map/generated/symbols.json memory/map/generated/MAP.md memory/map/generated/inventories.json memory/map/generated/CARDS.md

2026-12-08T05:22:16Z dispatch · item 379eac1e TOOL-dLinkedLibrary-2 · reason .claude/agents/gov-reuse-scout.md .governance/policy.json help/README.md help/reuse.md tools/codebase-map/README.md tools/codebase-map/gen_map.py tools/codebase-map/house_index.py tools/codebase-map/map_lib.py tools/codebase-map/reuse_lookup.py tools/codebase-map/selftest.py tools/memory-tree/gen_build_index.py tools/memory-tree/tree_lib.py tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt tools/roles/README.md tools/roles/agents/gov-reuse-scout.agent.md tools/roles/handoff.py tools/workflows/kit.toml tools/workflows/reuse-bench.js memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-2.md memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-2-acceptance-ledger.md

2026-12-08T05:46:26Z dispatch · item 2897f7a4 TOOL-dLinkedLibrary-71 · reason tools/memory-tree/adopt_program.py help/adopt.md tools/run-gates/selftest-budgets.txt memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-71.md memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-71-acceptance-ledger.md
2026-12-08T06:13:43Z draw · re-dispatch · TOOL-dLinkedLibrary-2 · 52/186 · 20261208T061343Z-4cafde

2026-12-08T06:13:43Z dispatch · item 686fc820 TOOL-dLinkedLibrary-2 · reason .claude/agents/gov-reuse-scout.md .governance/policy.json help/README.md help/reference/policy.md help/reuse.md memory/map/features/codebase-map.md memory/project/docs-undocumented.txt tools/codebase-map/README.md tools/codebase-map/gen_map.py tools/codebase-map/house_index.py tools/codebase-map/map_lib.py tools/codebase-map/reuse_lookup.py tools/codebase-map/selftest.py tools/memory-tree/gen_build_index.py tools/memory-tree/tree_lib.py tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt tools/roles/README.md tools/roles/agents/gov-reuse-scout.agent.md tools/roles/handoff.py tools/workflows/kit.toml tools/workflows/reuse-bench.js memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-2.md memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-2-acceptance-ledger.md
2026-12-08T06:30:07Z draw · re-dispatch · TOOL-dLinkedLibrary-71 · 53/186 · 20261208T063007Z-20d349

2026-12-08T06:30:07Z dispatch · item 46070c7d TOOL-dLinkedLibrary-71 · reason tools/memory-tree/adopt_program.py help/adopt.md tools/run-gates/selftest-budgets.txt memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-71.md memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-71-acceptance-ledger.md

2026-12-08T06:59:19Z dispatch · item b2a91630 TOOL-dLinkedLibrary-72 · reason tools/memory-tree/adopt_program.py help/adopt.md tools/run-gates/selftest-budgets.txt memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-72.md memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-72-acceptance-ledger.md

2026-12-08T07:38:27Z dispatch · item 909e4fa4 TOOL-dLinkedLibrary-73 · reason tools/memory-tree/adopt_program.py memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-73.md memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-73-acceptance-ledger.md

2026-12-08T07:59:07Z dispatch · item 5a197fc7 TOOL-dLinkedLibrary-3 · reason .claude/skills/memory-recall/SKILL.md .codebase-map.conf .memory-tree.conf .unattended.conf AGENTS.md WIRE-INTO-PROJECT.md coding-governance-agents.template.md help/reference/drive.md help/reuse.md memory/HYGIENE.md memory/TEMPLATE-SPEC.md memory/guides/BUILD-METHOD.md memory/guides/SESSION-KICKOFF.md memory/guides/UNATTENDED-PROTOCOL.md memory/map/README.md memory/project/code-purpose-pending.txt memory/project/encoding-posture-sites.txt memory/project/encoding-stdout-sites.txt memory/project/positional-refs.txt memory/project/unread-params.txt memory/project/untouched-long-blocks.txt tools/check-install-prefix.test.sh tools/codebase-map/.codebase-map.conf.example tools/codebase-map/INVENTORY-DERIVATION.md tools/codebase-map/README.md tools/codebase-map/gen_map.py tools/codebase-map/kit.toml tools/codebase-map/map_extractors.py tools/codebase-map/map_lib.py tools/codebase-map/rank_harness.py tools/codebase-map/replay-phrases.py tools/codebase-map/reuse-lookup.agent.md tools/codebase-map/reuse_lookup.py tools/codebase-map/scen-adversarial.json tools/codebase-map/selftest.py tools/govkit/registry.toml tools/govkit/steps/retire_reuse_lookup.py tools/memory-recall/README.md tools/memory-recall/SKILL.template.md tools/memory-recall/check-recall.py tools/memory-tree/.memory-tree.conf.example tools/memory-tree/BUILD-METHOD.template.md tools/memory-tree/HYGIENE.template.md tools/memory-tree/README.md tools/memory-tree/SPEC-TEMPLATE.template.md tools/memory-tree/check-memory-hygiene.sh tools/memory-tree/check-memory-hygiene.test.sh tools/memory-tree/record-kinds.toml tools/unattended/.unattended.conf.example tools/unattended/PROTOCOL.template.md tools/unattended/README.md tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/workflows/README.md tools/workflows/lenses.toml tools/workflows/orient-counterfactual.js tools/workflows/tier2-review.js memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-3.md memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-3-acceptance-ledger.md

2026-12-08T08:30:40Z dispatch · item ee063ad6 TOOL-dLinkedLibrary-76 · reason help/adopt.md tools/memory-tree/adopt_program.py tools/run-gates/selftest-budgets.txt memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-76.md memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-76-acceptance-ledger.md
2026-12-08T09:25:07Z draw · fix-pass · TOOL-dLinkedLibrary-3 · 54/186 · 20261208T092507Z-d4c0b4

2026-12-08T09:25:07Z dispatch · item 7fb74823 TOOL-dLinkedLibrary-3 · reason .lexicon.conf memory/project/landed-steps.txt memory/project/positional-refs.txt memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-3.md

2026-12-08T10:07:38Z dispatch · item 4b9e305b TOOL-dLinkedLibrary-77 · reason tools/memory-tree/adopt_program.py memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-77.md memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-77-acceptance-ledger.md

2026-12-08T11:30:54Z dispatch · item 43ee97fd TOOL-dLinkedLibrary-78 · reason tools/memory-tree/adopt_program.py memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-78.md memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-78-acceptance-ledger.md

2026-12-08T12:13:40Z hold · item host-owner-action · reason until owner · reaped 315bbeb0 · resume none(owner)

2026-12-13T03:43:23Z resume · item dLinkedLibrary · reason held · keepalive ae0ec38a · manual

2026-12-13T04:02:34Z dispatch · item c5ddea0d TOOL-dLinkedLibrary-23 · reason tools/playbook/adopt_instructions.py tools/playbook/core.py tools/playbook/instruction_units.py tools/playbook/render_playbook.py tools/playbook/kit.toml tools/govkit/registry.toml tools/memory-tree/marker-words.toml tools/loop/loop.toml tools/gate-legs.json help/adopt.md help/README.md WIRE-INTO-PROJECT.md tools/govkit/usage.toml memory/guides/SESSION-KICKOFF.md tools/run-gates/selftest-budgets.txt memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-23.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-23-acceptance-ledger.md

2026-12-13T04:03:58Z brief · item TOOL-dLinkedLibrary-23 · reason 05241b9cb627 memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-23-build-brief.md

2026-12-13T04:38:45Z dispatch · item 2a8f9e48 TOOL-dLinkedLibrary-42 · reason tools/govkit/steps/retire_reuse_lookup.py memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-42.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-42-acceptance-ledger.md

2026-12-13T04:38:53Z brief · item TOOL-dLinkedLibrary-42 · reason 99a0302c0a4f memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-build-brief.md
2026-12-13T05:35:00Z draw · re-dispatch · TOOL-dLinkedLibrary-23 · 55/186 · 20261213T053500Z-13b196

2026-12-13T05:35:00Z dispatch · item 6a7b7103 TOOL-dLinkedLibrary-23 · reason tools/playbook/adopt_instructions.py tools/playbook/core.py tools/playbook/instruction_units.py tools/playbook/render_playbook.py tools/playbook/kit.toml tools/govkit/registry.toml tools/govkit/usage.toml tools/govkit/subject-pins.tsv tools/memory-tree/marker-words.toml tools/loop/loop.toml tools/gate-legs.json help/adopt.md help/README.md help/loop.md WIRE-INTO-PROJECT.md memory/guides/SESSION-KICKOFF.md tools/run-gates/selftest-budgets.txt tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-23.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-23-acceptance-ledger.md

2026-12-13T05:35:08Z brief · item TOOL-dLinkedLibrary-23 · reason 6b2a2b6a7d34 memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-23-rev7-build-brief.md
2026-12-13T06:00:39Z draw · re-dispatch · TOOL-dLinkedLibrary-23 · 56/186 · 20261213T060039Z-89c933

2026-12-13T06:00:40Z dispatch · item acfaca29 TOOL-dLinkedLibrary-23 · reason tools/playbook/adopt_instructions.py tools/playbook/core.py tools/playbook/instruction_units.py tools/playbook/render_playbook.py tools/playbook/kit.toml tools/govkit/registry.toml tools/govkit/usage.toml tools/govkit/subject-pins.tsv tools/memory-tree/marker-words.toml tools/loop/loop.toml tools/gate-legs.json help/adopt.md help/README.md help/loop.md WIRE-INTO-PROJECT.md memory/guides/SESSION-KICKOFF.md tools/run-gates/selftest-budgets.txt tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-23.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-23-acceptance-ledger.md memory/map/features/playbook.md

2026-12-13T06:50:27Z dispatch · item 6c45734b TOOL-dLinkedLibrary-83 · reason tools/memory-tree/adopt_program.py memory/project/code-purpose-pending.txt memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-83.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-83-acceptance-ledger.md

2026-12-13T06:51:59Z brief · item TOOL-dLinkedLibrary-83 · reason 14d60014c69c memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-83-build-brief.md

2026-12-13T07:47:43Z dispatch · item ad7c38da TOOL-dLinkedLibrary-84 · reason tools/memory-tree/adopt_program.py memory/project/code-purpose-pending.txt memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-84.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-84-acceptance-ledger.md

2026-12-13T07:49:15Z brief · item TOOL-dLinkedLibrary-84 · reason 1a4caabd6394 memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-84-build-brief.md

2026-12-13T08:38:52Z dispatch · item 438b5156 TOOL-dLinkedLibrary-85 · reason tools/memory-tree/adopt_program.py memory/project/code-purpose-pending.txt memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-85-acceptance-ledger.md

2026-12-13T08:39:41Z brief · item TOOL-dLinkedLibrary-85 · reason 9c14a85b857c memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md
2026-12-13T09:13:40Z draw · re-dispatch · TOOL-dLinkedLibrary-85 · 57/186 · 20261213T091340Z-012864

2026-12-13T09:13:40Z dispatch · item c60cf190 TOOL-dLinkedLibrary-85 · reason tools/memory-tree/adopt_program.py memory/project/code-purpose-pending.txt memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-85.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-85-acceptance-ledger.md

2026-12-13T09:14:29Z brief · item TOOL-dLinkedLibrary-85 · reason 9bf98a21d3c2 memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-85-build-brief.md

2026-12-13T09:43:36Z rescope · item retire TOOL-dLinkedLibrary-40 · reason TOOL-dLinkedLibrary-23's pass (213b6ea27) landed the legacy [[marker]] row in tools/memory-tree/marker-words.toml owned by TOOL-dLinkedLibrary-23, check_marker_words reads it clean and unit 23's acceptance ledger AC8 records the cut-row red, and the namespaces.toml marker row holds no legacy member: S1 to S3 and AC1 to AC4 hold at c78848eb8 with nothing left to build

2026-12-13T10:18:05Z rescope · item retire TOOL-dLinkedLibrary-57 · reason rev-3 F2 (agent, 2026-12-13, delegated): TOOL-dLinkedLibrary-42 built S3 and AC1 to AC3 at 74a38311b; S1's before-image read has nothing to read until TOOL-dLinkedLibrary-74 S11 records the conf on every row, and reading it unconditionally reds every update after an operator edit, the id 4 defect; the main loop re-aligns TOOL-dLinkedLibrary-69 S2 and TOOL-dLinkedLibrary-74 S11 and S29 at their turn

2026-12-13T10:31:51Z rescope · item retire TOOL-dLinkedLibrary-58 · reason rev-3 F2 (agent, 2026-12-13, delegated): TOOL-dLinkedLibrary-3 (b4199ec1c) and TOOL-dLinkedLibrary-42 (74a38311b) built S1 to S3 and AC1, AC2; S4 is one docstring sentence restating a fact tools/codebase-map/kit.toml#requires owns, and the defect it guarded, unit 42's section 5 text, is gone from its CLOSED rev

2026-12-13T10:50:29Z dispatch · item 31eb055e TOOL-dLinkedLibrary-89 · reason tools/memory-tree/adopt_program.py help/adopt.md memory/project/code-purpose-pending.txt memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-89.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-89-acceptance-ledger.md

2026-12-13T10:52:45Z brief · item TOOL-dLinkedLibrary-89 · reason eb8740f5ca41 memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-89-build-brief.md

2026-12-13T11:01:35Z brief · item TOOL-dLinkedLibrary-89 · reason 7d6e82a40db0 memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-89-build-brief.md

2026-12-13T12:20:24Z dispatch · item ca67e1df TOOL-dLinkedLibrary-53 · reason memory/project/dead-path-waivers.txt .governance/install.json tools/govkit/registry.toml .gitattributes memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-53.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-53-acceptance-ledger.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-53-widen-21.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-53-widen-22.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-53-widen-23.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-53-widen-24.md

2026-12-13T12:22:04Z brief · item TOOL-dLinkedLibrary-53 · reason 0305a5a3ae62 memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-53-build-brief.md

2026-12-13T13:50:07Z dispatch · item 2ae4189e TOOL-dLinkedLibrary-52 · reason tools/memory-tree/adopt_program.py tools/memory-tree/decision_rubric.py tools/memory-tree/README.md tools/playbook/adopt_instructions.py tools/playbook/instruction_units.py tools/memory-tree/design_lib.py tools/lib/resolve-python.test.sh tools/memory-tree/reuse_entries.py tools/memory-tree/annotations.py tools/memory-tree/library_views.py tools/memory-tree/gen_build_index.py tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt .governance/policy.toml .governance/policy.json .memory-tree.conf tools/memory-tree/.memory-tree.conf.example tools/codebase-map/.codebase-map.conf.example tools/memory-tree/gotchas.py tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/memory-tree/kit.toml tools/gate-legs.json memory/guides/SESSION-KICKOFF.md tools/run-gates/foreign-prefix.gov.test.sh tools/codebase-map/gen_map.py tools/codebase-map/INVENTORY-DERIVATION.md memory/map/README.md tools/codebase-map/house_index.py tools/playbook/gov_code.py tools/playbook/code_enrich.py tools/hooks/annotations-read.js tools/runlog/extract.py tools/runlog/runlog.py tools/workflows/replay_scorer.py tools/lib/region.py tools/drift-audit/drift_report.py tools/govkit/govkit.py tools/govkit/selftest.py tools/govkit/shims.py tools/memory-tree/tree_lib.py tools/playbook/render_playbook.py tools/roles/roles_lib.py tools/runlog/prose.py tools/memory-tree/marker-contract.test.sh tools/memory-tree/retrofit_progress.py memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-52.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-52-acceptance-ledger.md

2026-12-13T13:51:33Z brief · item TOOL-dLinkedLibrary-52 · reason 0249b88365b3 memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-build-brief.md
2026-12-13T14:40:24Z draw · re-dispatch · TOOL-dLinkedLibrary-52 · 58/186 · 20261213T144024Z-fad5a9

2026-12-13T14:40:24Z dispatch · item ea5c25fa TOOL-dLinkedLibrary-52 · reason tools/memory-tree/adopt_program.py tools/memory-tree/decision_rubric.py tools/memory-tree/README.md tools/playbook/adopt_instructions.py tools/playbook/instruction_units.py tools/memory-tree/design_lib.py tools/lib/resolve-python.test.sh tools/memory-tree/reuse_entries.py tools/memory-tree/annotations.py tools/memory-tree/library_views.py tools/memory-tree/gen_build_index.py tools/policy/catalogue.toml tools/policy/unsummarised-keys.txt .governance/policy.toml .governance/policy.json .memory-tree.conf tools/memory-tree/.memory-tree.conf.example tools/codebase-map/.codebase-map.conf.example tools/memory-tree/gotchas.py tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/memory-tree/kit.toml tools/gate-legs.json memory/guides/SESSION-KICKOFF.md tools/run-gates/foreign-prefix.gov.test.sh tools/codebase-map/gen_map.py tools/codebase-map/INVENTORY-DERIVATION.md memory/map/README.md tools/codebase-map/house_index.py tools/playbook/gov_code.py tools/playbook/code_enrich.py tools/hooks/annotations-read.js tools/runlog/extract.py tools/runlog/runlog.py tools/workflows/replay_scorer.py tools/lib/region.py tools/drift-audit/drift_report.py tools/govkit/govkit.py tools/govkit/selftest.py tools/govkit/shims.py tools/memory-tree/tree_lib.py tools/playbook/render_playbook.py tools/roles/roles_lib.py tools/runlog/prose.py tools/memory-tree/marker-contract.test.sh tools/memory-tree/retrofit_progress.py memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-52.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-52-acceptance-ledger.md help/reuse.md tools/codebase-map/README.md tools/hooks/annotations-read.test.sh

2026-12-13T14:40:33Z brief · item TOOL-dLinkedLibrary-52 · reason 5a37010921c8 memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-build-brief.md

2026-12-13T15:26:26Z brief · item TOOL-dLinkedLibrary-52 · reason a5bb22d639f9 memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-52-build-brief.md

2026-12-13T16:55:52Z brief · item TOOL-dLinkedLibrary-69 · reason b4f6f8a39974 memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-69-build-brief.md

2026-12-13T17:08:51Z brief · item TOOL-dLinkedLibrary-69 · reason 19f56d22f262 memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-69-build-brief.md

2026-12-13T17:19:10Z dispatch · item b33ff7f5 TOOL-dLinkedLibrary-69 · reason tools/govkit/steps/retire_reuse_lookup.py memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-69.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-69-acceptance-ledger.md

2026-12-13T18:20:53Z brief · item TOOL-dLinkedLibrary-70 · reason 13c259d33d6e memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-70-build-brief.md

2026-12-13T18:38:39Z dispatch · item 077eb5fb TOOL-dLinkedLibrary-70 · reason tools/govkit/steps/retire_reuse_lookup.py memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-70.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-70-acceptance-ledger.md

2026-12-13T19:55:13Z brief · item TOOL-dLinkedLibrary-64 · reason c2c2c3d6572a memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-64-build-brief.md

2026-12-13T19:57:22Z brief · item TOOL-dLinkedLibrary-64 · reason 767224b5d475 memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-64-build-brief.md

2026-12-13T20:10:10Z dispatch · item ed17e5f7 TOOL-dLinkedLibrary-64 · reason tools/memory-tree/annotations.py tools/memory-tree/reuse_entries.py tools/memory-tree/README.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-53-acceptance-ledger.md memory/gotchas/amendment-leaves-its-other-half-standing.md tools/memory-tree/adopt_program.py help/adopt.md tools/govkit/govkit.py tools/lib/region.py tools/drift-audit/drift_report.py tools/govkit/selftest.py tools/govkit/shims.py tools/memory-tree/tree_lib.py tools/playbook/render_playbook.py tools/roles/roles_lib.py tools/runlog/prose.py tools/memory-tree/marker-contract.test.sh tools/codebase-map/dossier_move.py tools/codebase-map/selftest.py tools/memory-tree/gotchas.py memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-64.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-64-acceptance-ledger.md

2026-12-13T21:46:31Z brief · item TOOL-dLinkedLibrary-74 · reason e4a67e344dc6 memory/builds/dLinkedLibrary/prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-74-build-brief.md

2026-12-13T22:01:31Z dispatch · item 8a3de6e6 TOOL-dLinkedLibrary-74 · reason tools/memory-tree/reuse_entries.py tools/memory-tree/adopt_program.py help/adopt.md tools/run-gates/kit.toml tools/codebase-map/dossier_move.py tools/codebase-map/selftest.py tools/memory-tree/check-verdict-epoch.sh memory/map/generated/symbols.json memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-74.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-74-acceptance-ledger.md

2026-12-13T22:16:53Z rescope · item retire TOOL-dLinkedLibrary-75 · reason rev-3 F2 (agent, 2026-12-14, delegated): the AC1 predicate prints nothing over tools and memory/map at a92696c8e, no .reuse.toml part is tracked under memory/map, and tools/memory-tree/reuse_entries.py already compares each part's tag exactly with its stem under the bad-tag and media-picker fixture arms; the main loop re-aligns TOOL-dLinkedLibrary-80 S5, S6 and AC3 and TOOL-dLinkedLibrary-86 S10 to S13 at their turn

2026-12-13T23:07:26Z brief · item TOOL-dLinkedLibrary-79 · reason 5f6a6f96c7e1 memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-79-build-brief.md

2026-12-13T23:07:34Z brief · item TOOL-dLinkedLibrary-80 · reason e48f324f6d26 memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-80-build-brief.md

2026-12-13T23:20:46Z dispatch · item 796ff9f7 TOOL-dLinkedLibrary-79 · reason tools/memory-tree/adopt_program.py help/adopt.md memory/map/generated/symbols.json memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-79.md memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-79-acceptance-ledger.md

2026-12-13T23:28:48Z dispatch · item 796ff9f7 TOOL-dLinkedLibrary-80 · reason tools/lib/resolve-python.test.sh tools/govkit/steps/retire_reuse_lookup.py memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-80.md memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-80-acceptance-ledger.md

2026-12-14T00:38:31Z brief · item TOOL-dLinkedLibrary-81 · reason ffd0691cf7bb memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-81-build-brief.md

2026-12-14T00:53:30Z dispatch · item 50860ccb TOOL-dLinkedLibrary-81 · reason tools/memory-tree/adopt_program.py memory/project/code-purpose-pending.txt memory/map/generated/symbols.json memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-81.md memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-81-acceptance-ledger.md

2026-12-14T01:33:13Z proposal · item tools/playbook/tag_index.py#scan_unfenced reads Markdown fences by the row readers' default rule (any ``` line closes), not tools/memory-tree/tree_lib.py#unfenced_lines(by_length=True); a rendered handoff log's longer fence holding an inner ``` fence is read as prose, so positional reds 8 unlisted BUILD-METHOD cites and pinned-facts 4 unpinned facts in the 81, 82 and 86 handoff logs · step close: red-fix lane on the positional and writing-practice legs, scan_unfenced passing by_length=True, its failing case a 4-backtick fence holding a 3-backtick one · reason the reds are a reader defect, not record text: the logs are rendered bytes the spawn guard matched, so they are not edited

2026-12-14T01:34:28Z brief · item TOOL-dLinkedLibrary-82 · reason b7b424c8d0be memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-82-build-brief.md

2026-12-14T01:45:50Z dispatch · item a41bfee2 TOOL-dLinkedLibrary-82 · reason tools/memory-tree/adopt_program.py memory/project/code-purpose-pending.txt memory/map/generated/symbols.json memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-82.md memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-82-acceptance-ledger.md

2026-12-14T02:14:06Z brief · item TOOL-dLinkedLibrary-86 · reason c3ce0ed16d4f memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-86-build-brief.md

2026-12-14T02:24:47Z dispatch · item 6f2aff5b TOOL-dLinkedLibrary-86 · reason tools/memory-tree/adopt_program.py help/adopt.md tools/lib/resolve-python.test.sh memory/project/code-purpose-pending.txt memory/map/generated/symbols.json memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-86.md memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-86-acceptance-ledger.md

2026-12-14T02:47:00Z proposal · item tools/lib/resolve-python.test.sh free-name read: a host the parity loop lists that yields zero blocks drops out silently (class parser-drops-rows-it-cannot-place); add a per-host 'no block read' red · step close: red-fix lane or a follow-up unit · reason TOOL-dLinkedLibrary-86's builder found it after its pass commit; the write gate refused the edit because 86 is CLOSED; today every listed host yields at least one block, so nothing is red yet

2026-12-14T03:03:35Z brief · item TOOL-dLinkedLibrary-87 · reason 629e38439480 memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-87-build-brief.md

2026-12-14T03:14:26Z dispatch · item 3db9b5de TOOL-dLinkedLibrary-87 · reason tools/memory-tree/adopt_program.py memory/project/code-purpose-pending.txt memory/map/generated/symbols.json memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-87.md memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-87-acceptance-ledger.md

2026-12-14T03:51:43Z brief · item TOOL-dLinkedLibrary-88 · reason 1307a4cc3142 memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-88-build-brief.md

2026-12-14T03:54:26Z brief · item TOOL-dLinkedLibrary-88 · reason b6312516de57 memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-88-build-brief.md

2026-12-14T04:04:07Z dispatch · item a80e0de6 TOOL-dLinkedLibrary-88 · reason tools/memory-tree/adopt_program.py memory/project/code-purpose-pending.txt memory/map/generated/symbols.json memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-88.md memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-88-acceptance-ledger.md

2026-12-14T04:30:50Z brief · item TOOL-dLinkedLibrary-90 · reason 9b027735cbc3 memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-90-build-brief.md

2026-12-14T04:42:27Z dispatch · item 1f4fd0a8 TOOL-dLinkedLibrary-90 · reason tools/memory-tree/adopt_program.py memory/project/code-purpose-pending.txt memory/map/generated/symbols.json memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-90.md memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-90-acceptance-ledger.md

2026-12-14T05:26:39Z brief · item TOOL-dLinkedLibrary-94 · reason fd9d8685d1a3 memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-94-build-brief.md

2026-12-14T05:36:30Z dispatch · item 6aeee6db TOOL-dLinkedLibrary-94 · reason tools/memory-tree/adopt_program.py memory/project/code-purpose-pending.txt memory/map/generated/symbols.json memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-94.md memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-94-acceptance-ledger.md

2026-12-14T05:56:27Z rescope · item retire TOOL-dLinkedLibrary-92 · reason rev-3 F2 (agent, 2026-12-14, delegated): TOOL-dLinkedLibrary-8 built S1 at a57b575f2, so every FX_CI_BOM_TREES blob keeps its BOM and CR bytes; S2's object-id proof guards no verdict, since run_git reads blobs in text mode and the census rows are identical with the CRs folded; S3 goes with S1 and S2

2026-12-14T06:09:53Z brief · item TOOL-dLinkedLibrary-91 · reason 3201b5e624bf memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-91-build-brief.md

2026-12-14T06:20:15Z dispatch · item 74bb63ce TOOL-dLinkedLibrary-91 · reason tools/memory-tree/adopt_program.py help/adopt.md memory/project/code-purpose-pending.txt memory/map/generated/symbols.json memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-91.md memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-91-acceptance-ledger.md

2026-12-14T06:38:47Z rescope · item retire TOOL-dLinkedLibrary-99 · reason rev-2 F2: TOOL-dLinkedLibrary-84 built S1 at 40b6a0a87 (read_block keeps a same-indent - list in a bare key's block); S2, S3 and S5 held by the built reader, S4's trees already built or vetoed by yagni

2026-12-14T06:55:14Z brief · item TOOL-dLinkedLibrary-93 · reason a5a3232ddfab memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-93-build-brief.md

2026-12-14T07:04:58Z dispatch · item 62f3ec4d TOOL-dLinkedLibrary-93 · reason tools/memory-tree/adopt_program.py help/adopt.md memory/project/code-purpose-pending.txt memory/map/generated/symbols.json memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-93.md memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-93-acceptance-ledger.md

2026-12-14T07:34:48Z brief · item TOOL-dLinkedLibrary-95 · reason 15e990184886 memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-95-build-brief.md

2026-12-14T07:44:34Z dispatch · item 27478738 TOOL-dLinkedLibrary-95 · reason tools/memory-tree/adopt_program.py memory/project/code-purpose-pending.txt memory/map/generated/symbols.json memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-95.md memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-95-acceptance-ledger.md

2026-12-14T08:12:08Z rescope · item retire TOOL-dLinkedLibrary-100 · reason rev-2: unit 96 at rev-4 builds no decode walk and no raw read for its helper table to extend; the census reads through read_blob, never tree_lib

2026-12-14T08:12:11Z rescope · item retire TOOL-dLinkedLibrary-97 · reason rev-2: unit 96 at rev-4 builds no decode walk for its decode table to close; run_git's universal-newline fold is the reading unit 93 chose

2026-12-14T08:12:13Z rescope · item retire TOOL-dLinkedLibrary-98 · reason rev-2: unit 96 at rev-4 builds no raw read to observe; on the census route a blob with or without its CRs reads the same rows

2026-12-14T08:23:47Z brief · item TOOL-dLinkedLibrary-96 · reason 2503a2cf2487 memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-96-build-brief.md

2026-12-14T08:38:28Z dispatch · item 659e4886 TOOL-dLinkedLibrary-96 · reason tools/memory-tree/adopt_program.py memory/project/code-purpose-pending.txt memory/map/generated/symbols.json memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-96.md memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-96-acceptance-ledger.md

2026-12-14T08:50:48Z rescope · item retire TOOL-dLinkedLibrary-101 · reason rev-2: unit 96 at rev-4 builds no raw read whose arms this unit stages, and unit 98 is WONTDO; the census reads through read_blob, and read_ci_jobs rstrips every line, so id 29 does not reach it

2026-12-14T09:23:27Z brief · item TOOL-dLinkedLibrary-102 · reason 63be51092aca memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-102-build-brief.md

2026-12-14T09:34:17Z dispatch · item ee653967 TOOL-dLinkedLibrary-102 · reason tools/memory-tree/adopt_program.py help/adopt.md memory/project/code-purpose-pending.txt memory/map/generated/symbols.json memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-102.md memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-102-acceptance-ledger.md

2026-12-14T10:34:14Z review · item dLinkedLibrary · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 1 · round-minors 4
2026-12-14T11:43:38Z draw · review-round · dLinkedLibrary · 59/186 · 20261214T114338Z-2751df

2026-12-14T11:43:41Z review · item dLinkedLibrary · reason verdict BLOCKED · blockers 1 · round-highs 2 · round-minors 0 · NON-CONVERGENT · highs 3 · minors 4 · to units · disposition promote

2026-12-14T11:46:19Z rescope · item add TOOL-dLinkedLibrary-112 · reason closing diff review round 2 finding 3 (BLOCKER), promoted at the NON-CONVERGENT exit: red-fix a28c8c611 changed the installed gate and not its template, and its record's Rerun line certified the leg fixed from three arms run by hand (class criterion-asserts-what-its-own-command-cannot-show)

2026-12-14T11:46:23Z rescope · item add TOOL-dLinkedLibrary-113 · reason closing diff review round 2 finding 1 (HIGH), promoted at the NON-CONVERGENT exit: tools/codebase-map/test_codebase_map.template.py diverged from the installed gate, so adopters received a gate that compares no annotations.json (disposition gate:codebase-map kit selftest)

2026-12-14T11:46:26Z rescope · item add TOOL-dLinkedLibrary-114 · reason closing diff review round 2 finding 2 (HIGH), promoted at the NON-CONVERGENT exit: a red-fix record reran hand-named arms green while its leg stayed red on the byte-identity arm (class hand-named-gate-list-green-while-the-bar-reds)

2026-12-14T11:46:30Z rescope · item add TOOL-dLinkedLibrary-115 · reason closing diff review round 1 finding 4 (HIGH), promoted at the NON-CONVERGENT exit: tools/govkit/steps/retire_reuse_lookup.py, step codebase-map/retire-reuse-lookup, is run by no suite (class observed-by-claim-no-arm-discharges)

2026-12-14T11:46:33Z rescope · item add TOOL-dLinkedLibrary-116 · reason closing diff review round 1 findings 1, 2, 3 and 5 (MEDIUM, MEDIUM, MEDIUM, LOW), batched into one unit at the NON-CONVERGENT exit: house_index --bench rmtree of an unchecked slug, the reuse-probed arm and render_slot answering sha - oppositely, the reuse-lookups row naming the deleted reuse_lookup.py, and the adopt program selftest budget row not re-measured

2026-12-14T12:26:00Z brief · item TOOL-dLinkedLibrary-112 · reason 79f129fdb9e1 memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-112-build-brief.md

2026-12-14T12:26:03Z brief · item TOOL-dLinkedLibrary-113 · reason 08c358fdd71b memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-113-build-brief.md

2026-12-14T12:26:06Z brief · item TOOL-dLinkedLibrary-114 · reason db4df61d14bf memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-114-build-brief.md

2026-12-14T12:26:10Z brief · item TOOL-dLinkedLibrary-115 · reason 3ad2493bf4b8 memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-115-build-brief.md

2026-12-14T12:26:13Z brief · item TOOL-dLinkedLibrary-116 · reason 8650a12874fe memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-116-build-brief.md

2026-12-14T13:40:40Z dispatch · item d92834dc TOOL-dLinkedLibrary-112 · reason tools/memory-tree/build_records.py tools/memory-tree/check-memory-hygiene.test.sh tools/policy/check_policy.py tools/govkit/usage.toml help/red-fix-lane.md tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md

2026-12-14T13:54:50Z dispatch · item 1cbf43a7 TOOL-dLinkedLibrary-113 · reason tools/codebase-map/check_gate_coverage.py tools/codebase-map/selftest.py tools/codebase-map/kit.toml tools/gate-legs.json memory/guides/SESSION-KICKOFF.md memory/map/generated/symbols.json

2026-12-14T14:02:19Z dispatch · item 1cbf43a7 TOOL-dLinkedLibrary-115 · reason tools/govkit/selftest.py memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-42-acceptance-ledger.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-69-acceptance-ledger.md memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-70-acceptance-ledger.md tools/run-gates/selftest-budgets.txt

2026-12-14T14:53:13Z dispatch · item bf40f25d TOOL-dLinkedLibrary-114 · reason tools/memory-tree/build_records.py tools/unattended/unattended.sh tools/memory-tree/check-memory-hygiene.test.sh tools/govkit/usage.toml help/red-fix-lane.md

2026-12-14T16:07:47Z dispatch · item 4926de28 TOOL-dLinkedLibrary-116 · reason tools/codebase-map/house_index.py tools/unattended/unattended.sh tools/unattended/unattended.test.sh tools/unattended/PROTOCOL.template.md memory/guides/UNATTENDED-PROTOCOL.md tools/unattended/README.md help/reuse.md tools/memory-tree/record-kinds.toml tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md tools/memory-tree/record_kinds.py tools/run-gates/selftest-budgets.txt memory/gotchas/tree-removal-path-from-an-unvalidated-input.md memory/gotchas/INDEX.md memory/map/generated/symbols.json
2026-12-14T16:56:05Z draw · re-dispatch · TOOL-dLinkedLibrary-116 · 60/186 · 20261214T165605Z-fe1125

2026-12-14T16:56:05Z dispatch · item 3240ebcf TOOL-dLinkedLibrary-116 · reason memory/project/dead-path-waivers.txt
2026-12-14T17:49:07Z draw · re-dispatch · TOOL-dLinkedLibrary-116 · 61/186 · 20261214T174907Z-57cdc7

2026-12-14T17:49:07Z dispatch · item 1e53b90b TOOL-dLinkedLibrary-116 · reason memory/map/generated/MAP.md memory/map/generated/inventories.json memory/map/features/codebase-map.md
2026-12-14T18:15:47Z draw · re-dispatch · TOOL-dLinkedLibrary-116 · 62/186 · 20261214T181547Z-9ff5cd

2026-12-14T18:15:47Z dispatch · item 319e4ba9 TOOL-dLinkedLibrary-116 · reason memory/map/generated/CARDS.md memory/map/generated/annotations.json memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md

2026-12-14T18:53:26Z rescope · item add TOOL-dLinkedLibrary-117 · reason TOOL-dLinkedLibrary-116 rev-4 F6: the ci-census plant of tools/memory-tree/adopt_program.py grew to 51 scratch trees (~40 min, units 86-102), past its adopt program selftest leg's 1672 s ceiling; a new unit cuts the plant's wall clock under the ceiling, keeps every case's assertion, and re-declares the budget row from one reading (F5)

2026-12-14T20:53:49Z dispatch · item 0ef150bc TOOL-dLinkedLibrary-117 · reason tools/memory-tree/adopt_program.py tools/run-gates/selftest-budgets.txt memory/gotchas/budget-row-not-remeasured-after-added-arms.md memory/gotchas/INDEX.md memory/map/generated/symbols.json memory/map/generated/MAP.md memory/map/generated/inventories.json memory/map/generated/CARDS.md memory/map/generated/annotations.json memory/LIVE.md memory/backlog/TOOL.md memory/builds/dLinkedLibrary/README.md memory/project/code-purpose-pending.txt memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-117.md memory/builds/dLinkedLibrary/build/2026-12-14-build-TOOL-dLinkedLibrary-117-acceptance-ledger.md memory/builds/dLinkedLibrary/prompts/2026-10-21-prompt-PLAY-dClosedLoop-1-packet.md

2026-12-15T20:05:28Z hold · item host-degraded · reason until probe host · reaped ae0ec38a · resume unattended-resume-dlinkedlibrary

2026-12-15T23:52:10Z resume · item dLinkedLibrary · reason held · keepalive 13f8b4a3 · manual

2026-12-16T00:32:06Z hold · item host-degraded · reason until probe host · reaped 13f8b4a3 · resume unattended-resume-dlinkedlibrary

2026-12-16T01:39:11Z resume · item dLinkedLibrary · reason held · keepalive 1a6db065 · manual

2026-12-16T15:16:05Z decision · item the four held red-fix records 21 to 24 (adopt instructions, codebase-map kit x2, build-index selftests) are owed a green from the flagged bar GATE_FULL=1 GATE_SELFTESTS=1 · reason the owner declined the slow-suites opt-in on 2026-12-16, in words: "no slow suites"; the close's bar at 09527e17 is GREEN over 130 legs, so gates-green is unmet only on these four held records, which no agent may pay without the opt-in
