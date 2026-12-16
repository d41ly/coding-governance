# TOOL-dLinkedLibrary-67 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-67
**Caused-by:** TOOL-dLinkedLibrary-67

No merge bar, no self-test suite and no gate leg ran in this pass, and `gotchas.py --selftest` did not
run either: the harness's task overrides the brief's leave for it. Its probes ran on 2026-12-06 from
base `9d31bb97d0bbe153bb6e98245f9e4a1aa7d325e6` on node a (Windows), where the spec names node d: each a
`python -I` call at the worktree root, or a scratch probe that builds the `observe-tree-hang` case's
fixture with `tools/memory-tree/gotchas.py#_scratch` and runs `tools/memory-tree/gotchas.py#cmd_observe`
over it with `run_bounded` spied, the fixture removed after. Every line marked OWED is the main loop's
at the close, as are the legs of the spec's Gates section that this ledger names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-67
- AC1 — `resolve_observed_argv` — `python -I -c` loading `tools/memory-tree/gotchas.py` and `tools/memory-tree/corpus_ids.py` by path printed the bash-led argv headed `C:/Program Files/Git/bin/bash.exe`, the `python3` one headed `sys.executable`, and `["git", "status"]` unchanged, and `True True True` for the three comparisons the criterion names (DERIVED from the builder's probe). A bare `bash` reaching `Popen` is AC2's `observe-resolves` arm's red. With `GOV_BASH` set to a path that does not run, `cmd_observe` ran nothing, printed `unobservable` with `resolve_bash`'s `Problem` text as the reason, and recorded `observed: unobservable …`: the spec's S1 `Problem` path takes the reading `derive_observe_verdict` gives every other non-verdict outcome, since that table has no cannot-start row (DERIVED from the builder's probe).
- AC2 — `observe-resolves` — the scratch probe of the `observe-tree-hang` fixture saw both runs reach `run_bounded` headed by `C:/Program Files/Git/bin/bash.exe`, the reason `past 2s` with `resolved: C:/Program Files/Git/bin/bash.exe` beneath it, a return in 3.5 s, and the grandchild's pid absent from `tasklist` one second later; the same probe with `resolve_observed_argv` replaced by an identity copy, the arm's staged break, saw both heads a bare `bash`, which the arm's head comparison reads RED (DERIVED from the builder's probe, on node a). OWED: the `New arm:` arm `observe-resolves` in `tools/memory-tree/gotchas.py#cmd_selftest` seen RED at the close, the rebuilt `observe-tree-hang` arm, and the `gotchas selftest` leg.
