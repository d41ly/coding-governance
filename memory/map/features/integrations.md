# integrations — adapters to outside services, and the release of a landed commit through environments

```toml
feature = "integrations"
title = "The header every adapter to an outside service carries, with its check and factory, and the release program, which promotes a landed green commit through a project's environments behind a lease and the engine's compare-and-swap"
status = "shipped"
streams = ["deployer"]
decisions = ["DEPL-dShippedRelease-6", "DEPL-dShippedRelease-8", "DEPL-dShippedRelease-15", "DEPL-dShippedRelease-19", "DEPL-dShippedRelease-22"]

stage = ["step.deploy"]

[claims]
gate-legs = ["integrations adapters", "integrations release", "compose-systemd engine fixtures", "emitted ci pins", "emitted ci self-test", "ci import registration", "ci import fixtures", "tracker mirror selftest"]
kits = ["integrations"]
git-hooks = []
harness-hooks = []
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["partial-listing-read-as-complete.md", "project-fact-homed-in-a-kit-owned-file.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = ["tools/integrations/**", "help/release.md", "help/emitted-ci.md", "help/ci-import.md", "help/tracker-mirror.md"]
```

## Reuse affordance

seam: `tools/integrations/adapters.py#check_adapter_header` — reuse for any adapter row that reaches outside the repository;
extend via a kind in `ADAPTER_KINDS` and the field that kind alone needs, never a second header.

seam: `tools/integrations/adapters.py#run_adapter_argv` — reuse for running any such adapter: bounded, its own secret alone in
its environment, a run that gave no answer told apart from one that did; extend via the row's `run`, never a second runner.

seam: `tools/integrations/release.py#run_engine_verb` — reuse for every call of a deploy engine; extend via the engine's own
adapter, never a second caller.

seam: `tools/integrations/engines/compose_systemd.py#run_host_script` — reuse for a call that must compare and change something on
a host in one step; extend via a verb of the host script beside it, never a second way to reach a host.

seam: `tools/integrations/release.py#write_release` — reuse for any record of a landed commit released somewhere, an
artifact's address in place of an environment among them; extend via `RELEASE_FIELDS` and the `release` record kind.

seam: `tools/integrations/ci_import.py#read_job_lines` — reuse for any question of what one GitHub job runs, asked of its text and
never by running it; extend via a row of `CI_TEST_PATTERNS`, never a second reader of a job's steps.

seam: `tools/integrations/ci_import.py#read_job_conclusion` — reuse for what a named job concluded at a commit; extend via
`RUN_EVENTS`, with the read itself left to the run-gates kit's `read_api`.

seam: `tools/integrations/tracker_mirror.py#derive_ask_mirror` — reuse for every ask of a commit as one list for something outside
the repository; extend via `ASK_FIELDS`, and send it on from the file it is written to, never from a second read of the asks.

seam: `tools/integrations/ci/ci_emit.py#read_action_pins` — reuse for any reading of a pinned action; extend via a row of
`tools/integrations/ci/action-pins.toml`, never a sha typed beside it.

seam: `tools/integrations/ci/ci_emit.py#check_emitted` — reuse for holding a workflow file to the pins and to a read-only token;
extend via the leg's `--workflow`, never a second reader of `uses:` lines.
