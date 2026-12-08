**Serves:** journal TOOL-dWellOiledMachine-37
**Caused-by:** TOOL-dWellOiledMachine-37

# Brief: dWellOiledMachine's build run amends spec 37 after its builder's hand-back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 37's builder handed rev-4 back before any write (run wf_b4b4e687-1fa, base `8bd322b3b`). The preflight runs
inside `tools/runtime/launch.py#launch_act` (F2), but the spec leaves out callers that change when it does, and one
caller meets a rule the spec never weighed. Amend spec 37 so it can be built at HEAD without reddening a leg its own
section 7 lists.

### Items

1. S1 and Files touched. `check_launch_preflight(argv, env, harness, workspace)` needs a workspace that
   `launch_act(item, work_order, harness, env)` does not have. `tools/runtime/supervise.py` launches each act in an
   allocated worktree through `tools/runtime/act.py#build_act_launch(..., repo=ws)`. Without a change, the preflight
   reads the settings of the process's current directory and repairs that directory's worktree pointers (S7), not the
   act's. S1 says `launch_act` gains a workspace argument and `build_act_launch` passes its `repo`. Add
   `tools/runtime/act.py` to Files touched.
2. S4 and the act fixture. `act.py`'s fixture passes `ACT_STUB_PID` in the environment it hands to
   `build_act_launch`, and its stub reads that variable back. The S4 allowlist strips it, so the stub writes no pid
   file and the runtime selftest reds. S4 says fixture-only keys are added after the filter, by the fixture and never
   by `derive_launch_env`. Name the act fixture's key as the instance.
3. Files touched and `tools/runtime/selftest.py`. Its `test_launch` copies only `launch.py` and
   `baseline.settings.json` into the scratch kit directory. Once `launch.py` imports `preflight.py`, every launch
   probe there fails on import. Add `selftest.py` to Files touched, and say that the copy includes `preflight.py`.
4. A new section 8 fork, F4: measurement launchers and the S2 hook rule. `tools/runtime/spike.py#run_case` launches
   every live case through `launch_act`, in a fixture repository whose settings wire a `PermissionRequest` capture
   hook. Measuring that event is the spike's purpose. S2 refuses "a `PermissionRequest` hook other than the
   dispatcher's", so it refuses every spike case. The main loop decided this fork by BUILD-METHOD's fork rule (M3),
   under the charter's security practice (deny by default, the narrowest grant). `launch_act` takes an explicit
   admission of named hook commands, empty by default. Only `spike.py`'s fixture passes one, naming its own capture
   hook. Every other caller keeps the full refusal, and F2 holds: no launcher bypasses `launch_act`. The options were
   (a) this admission, (b) spike calling a lower-level argv builder, which F2 rejects, and (c) changing the spike's
   capture, which stops it measuring the event. Record the fork with its options and the decision. Add `spike.py` to
   Files touched. Say that `tools/runtime/conformance.py` wires no `PermissionRequest` hook today and so needs no
   admission.
5. S3 and AC2. `launch.py`'s `HARNESSES` names only `claude-code`, so a Codex launch is refused as having no
   launcher before any preflight runs. AC2 observes S3 by calling `check_launch_preflight` directly, and says so.
   Under F1, S3's trusted set comes from the `hook-trust-store` capability row, never from a typed path. Say which
   file the measured row will name, or that the rule refuses every Codex launch while the row is unmeasured. State how
   `hook-trust-store` differs from the `hook-trust` capability that `tools/runtime/harness.py` already declares, or
   reuse that row if they are one fact.
6. Smaller folds. The Inventory reuses `launch.py`'s existing `LaunchRefused`, which `act.py`, `conformance.py` and
   `supervise.py` already catch, and mints no second one in `preflight.py`. Re-cite by `path#symbol` or a section
   heading, never a bare line number: the `runtime.act-auth` table in `tools/policy/catalogue.toml`, `policy.py`'s
   `check_value`, and the `check_policy.py` cite in the section 10 reuse audit.
7. Keep everything rev-4 settled. Add a file to Files touched, and its leg to section 7, only where an item above
   needs it.
8. Bump the revision once, leave the status word as it stands, and add one revision-log line naming the sections
   moved and this brief by its file stem.
9. Cite a guide's section by its alias tag. Pin every figure with (PINNED 2026-12-08) or DERIVED.
10. Run `python tools/check-spec-tokens.py --spec <path>` and
    `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 37 reads one revision higher, and:
- S1 names the workspace argument and `build_act_launch` passing its `repo`. Files touched lists `act.py`,
  `selftest.py` and `spike.py`.
- S4 says fixture keys are added after the filter.
- A section 8 fork F4 records the measurement-launcher admission and its decision.
- AC2 observes S3 through `check_launch_preflight` directly.
- No bare line number is cited, and both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs once,
at the close.

### Non-goals

No code. No spec but 37. No edit to a CLOSED spec. No change to the preflight's rules beyond the items named here.
