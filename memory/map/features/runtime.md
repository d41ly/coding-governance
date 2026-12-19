# runtime — the one act launcher, and the spike that measured what it launches

```toml
feature = "runtime"
title = "The one act launcher, launch_act, which turns an act's work order into a claude -p argv under the backend runtime.spawn-backend names, and the platform spike whose measured rows the in-flight ledger and the admission queue arm on"
status = "shipped"
streams = ["tooling"]
decisions = ["TOOL-dWellOiledMachine-1"]

stage = ["step.build", "step.test"]

[claims]
gate-legs = ["runtime selftest", "runtime points registry", "runtime next tails", "runtime bindings fixtures", "runtime session-binding fixtures", "runtime hook-cap fixtures", "runtime workspace fixtures", "runtime graph fixtures", "runtime lifecycle fixtures", "runtime limits fixtures", "runtime owner fixtures", "runtime progress fixtures", "runtime waits fixtures", "commit keys name their act", "commit-keys selftest"]
kits = ["runtime"]
git-hooks = ["prepare-commit-msg"]
harness-hooks = ["SessionStart tools/runtime/session-binding.sh", "PreCompact tools/runtime/session-binding.sh", "SubagentStop tools/runtime/pyrun.sh", "PostToolUse tools/runtime/map-reads.js",
  "PostToolUse tools/runtime/mail-notice.js", "PreToolUse tools/runtime/gate-guard.js", "Stop tools/runtime/stop-guard.js", "StopFailure tools/runtime/stall-recorder.js"]
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["prefix-allowance-guard-speaks-one-shell.md"]
guides = []
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "tools/runtime/**",
]
```

## Constraints & why

**One launcher, and it starts nothing.** `launch_act` returns `(argv, env, backend)`; the caller runs
it. `run_live_session` in the policy kit was the launcher's first instance, so at the second the argv
core became `build_headless_argv` and the policy kit reaches it through the verb `launch.py argv`, run
as a subprocess: a kit imports no sibling kit (PLAY-dOrderedCharter-7).

**The backend is read at each launch, never cached.** `runtime.spawn-backend` comes from the policy
kit's `get` verb, so a refused value refuses the launch with `get`'s own line rather than a second
spelling of the catalogue's rule. A fan above 1 is `in-session` under every value, since a fan's
harness script lives in a Workflow.

**The grant rides the argv as ONE `--settings`.** Measured on 2.1.332: an untrusted workspace, every
scratch fixture, ignores its `.claude/` settings' `permissions` while still running their hooks, and
of two `--settings` the binary keeps the last. So the work order's `permissions` is the one source,
and a later source joins that mapping rather than adding a flag. No permission-skipping flag is
emitted, and the policy kit's live sessions dropped `bypassPermissions` for `LIVE_GRANT`.

**The spike's two arms share one decoder.** The live arm records case directories and the offline arm
reads recorded ones, so the fixtures are recordings and a planted red is one edited file. A case no
program can trigger (an owner's stop, six stalls) reads `unmeasured` and exits 3, never green.

**The rows live in `harnesses/claude-code.toml`, not in the spike's record.** The units that arm on
them read a row, never a record's prose.

## Shared seams

The policy kit's `get` verb is the one seam the launcher reaches into another kit through, and it is
reached as a subprocess: `launch.py` imports nothing outside its own directory, and finds `policy.py`
with the inline `resolve_kit_dir` block. In the other direction, `check_policy.py --live` reaches this
kit only through `launch.py argv`, run as a subprocess, so neither kit loads the other's code.

The spike's killed case kills the act's process tree with the inline `run_tree_kill` block, the third
carrier of `tools/lib/run_tree_kill.py`, held byte-identical by the resolver parity leg.

## Gaps

- `subagent-stop-owner-stopped` and `subagent-stop-stalled` are `unmeasured`: no program reaches an
  owner's stop or six stalls against the live API, so the units that arm on them arm without those cases.
- The rows are one binary's (2.1.332) on one node (win32). Re-measuring them per binary is a later unit.
- `launch_act` builds a launch and runs none; nothing yet supervises the process it describes.

## Reuse affordance

seam: `launch.py launch_act` — reuse for starting any act's role agent; extend via the work order's
fields and `build_headless_argv`, never a second argv builder.
seam: `launch.py argv` — reuse for a caller in another kit that needs the headless argv; extend via its
`--settings` mapping, joined into the one flag rather than added beside it.
