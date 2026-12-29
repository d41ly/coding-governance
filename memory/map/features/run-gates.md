# run-gates — the merge bar as a deployable kit

```toml
feature = "run-gates"
title = "The gate runner, its harnesses, and the adopter that keeps a target's verdict reader honest"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-aPacedTurnstile-1", "TOOL-aPacedTurnstile-2", "TOOL-aPacedTurnstile-4", "TOOL-aPacedTurnstile-5", "TOOL-aPacedTurnstile-6", "TOOL-aPacedTurnstile-3", "TOOL-aPacedTurnstile-7", "TOOL-aPacedTurnstile-16", "TOOL-dLoggedFlight-3", "DEPL-dShippedRelease-26"]

stage = ["step.test"]

[claims]
gate-legs = ["kit wiring (every descriptor's check)", "run-gates gov canary", "run-gates adopter e2e", 
  "profile-bar selftest",
  "every held leg is budgeted, every budget row resolves", "run-selftests self-test",
  "selftest harness self-test", "extract-arms self-test",
  "leg ceilings clear their evidenced maximum", "run-gates run-log line",
  "receipt sync (installed files match the receipt)", "currency (releases behind gov)", "pre-push bar self-test",
  "held-halves selftest", "measure-legs selftest",
  "python reads (a name never bound, an import outside its guard)",
  "gate-leg conformance", "leg-factory selftest", "product-test contract (tests.product)", "platform matrix",
  "slow suites carry the opt-in block"]
kits = ["run-gates"]
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["bounded-through-a-pipe-is-unbounded.md", "a-runner-knob-owes-a-push-class.md",
  "hookspath-resolves-into-another-checkout.md",
  "ab-arm-never-did-the-work.md",
  "empty-field-collapses-unless-it-is-last.md",
  "suite-invalidated-by-a-commit-under-it.md",
  "fixture-removes-the-path-under-test.md",
  "format-derived-from-arity.md",
  "worktree-crlf-outside-the-gated-population.md",
  "a-new-leg-trips-a-growing-set-of-meta-gates.md",
  "signal-trap-runs-the-exit-handler-twice.md",
  "async-job-starts-with-sigint-ignored.md",
  "decision-re-derived-by-a-second-process.md",
  "canary-waits-on-a-rendezvous-not-a-clock.md", "sweep-issues-no-cost-verdict.md",
  "changed-mode-selection-ignores-doc-reads.md",
  "fail-count-reads-a-pattern-the-row-never-prints.md",
  "hand-typed-count-of-an-enumerated-population.md", "inherited-env-retargets-a-check.md",
  "timestamp-units-mixed-in-one-comparison.md"]
guides = ["MERGE-BAR.md"]
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  ".githooks/pre_push_bar_selftest.py",
  "tools/run-gates/run-gates.sh",
  "tools/run-gates/run-selftests.sh",
  "tools/run-gates/lib-attribute.sh",
  "tools/run-gates/run-selftests.test.sh",
  "tools/run-gates/selftest-budgets.txt",
  "tools/run-gates/derive-ceilings.py",
  "tools/run-gates/ceiling-evidence.txt",
  "tools/run-gates/ceiling-margin.txt",
  "tools/lib/lib-selftest.sh",
  "tools/lib/lib-selftest.test.sh",
  "tools/lib/extract-arms.sh",
  "tools/lib/extract-arms.test.sh",
  "tools/run-gates/adopt-run-gates.sh",
  "tools/run-gates/kit.toml",
  "tools/run-gates/profile_bar.py",
  "tools/run-gates/profile_bar.test.sh",
  "tools/run-gates/bar-wall-evidence.txt",
  "tools/run-gates/precommit.py",
  "tools/run-gates/product_tests.py",
  "tools/run-gates/check_currency.py",
  "tools/run-gates/gate-profiles.txt",
  "tools/run-gates/gate-fingerprint.sh",
  "tools/run-gates/run-gates.runlog.test.sh",
  "tools/run-gates/run-held-wsl.sh",
  "tools/run-gates/held_halves.py",
  "tools/run-gates/platform_matrix.py",
  "help/platforms.md",
  "tools/run-gates/windows-only-legs.txt",
  "tools/run-gates/measure_legs.py",
  "tools/run-gates/fixtures/measure-legs/*",
  "tools/run-gates/post-merge.sh",
  "tools/run-gates/owed_rows.py",
  "tools/run-gates/py_reads.py",
  "tools/run-gates/pass_shell.py",
  "tools/run-gates/attr_cache.py",
]
```

Prose: memory/builds/dLinkedLibrary/build/2026-12-06-build-TOOL-dLinkedLibrary-19-dossier-run-gates.md

## Reuse affordance

seam: `KITDIR`/`ROOTN`/`KITREL`/`LEGS_FILE` — the four-line prefix derivation; reuse whenever a kit
file must resolve a sibling of its own install dir, and extend by copying the block verbatim so the
gov canary's source-parity arm keeps covering it.
seam: `GATE_LEGS` — reuse whenever a harness must drive the real runner without re-entering the bar;
extend by pointing it at a fixture manifest, never by adding a second seam.
seam: `[gate_runner_seed]` — reuse for any kit that needs a target-side declaration emitted at intake
time; extend by adding keys the deployer resolves, leaving runner-side placeholders untouched.
seam: `tools/run-gates/platform_matrix.py#derive_platform_rows` — reuse for any question of what is known of a platform at a
commit; extend with a row of `point.flow.platform-runners`, or a value of `platforms.verify` and its reading.
