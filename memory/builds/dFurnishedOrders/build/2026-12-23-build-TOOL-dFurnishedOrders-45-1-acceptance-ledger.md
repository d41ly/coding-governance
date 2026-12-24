# TOOL-dFurnishedOrders-45 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-45
**Caused-by:** TOOL-dFurnishedOrders-45

No merge bar, no self-test suite and no gate leg but the naming lexicon was run in this pass. The observations are probes over scratch target repositories, built under `%TEMP%` and removed, and over this repository, on node d, 2026-12-23, from base `fbfd2762f6`. The arm `check_retired_args_step` was called alone, outside its suite: it passed over this pass's tree, and over the step and `target_context` of the base it failed on AC3 and on the last two cases of AC7 alone. With the harness test of the hit dropped and the copied `home` compared as it is spelled, each control copy and the renamed copy failed. OWED at the close, none of them run: the gates of the spec's section 7, and the arm's RED-first observation inside `govkit selftest`.

**Evidences:** TOOL-dFurnishedOrders-45
- AC1 — `witness <target> checklist` — over a target tracking a copy of the memory-recall `kit.toml` under `scripts/recall/` beside a suite spelling `"checklist":`, exited 0; with the copy's `home` changed to `elsewhere` it exited 1 naming that suite. S1 is observed by it, and unit 41 held it.
- AC2 — `python tools/govkit/steps/retired_dispatch_args.py witness . checklist` — from the repository root, and again with the root spelled absolute with backslashes, each exited 0 with a scan line. The volume holding `%TEMP%` on this node gave the scratch target no 8.3 short name, so that case was not observed. S2 and S3 are observed by the first two, and unit 41 held them.
- AC3 — `GIT_INDEX_FILE` — set to the index of a second scratch repository, the witness printed the hit and the scan line it prints without it, `kit source tools/` in it; over the step of the base the scan line named `kit.toml homes`. S4 is observed by it.
- AC4 — `git grep -n "dFO-45 AC4" -- tools/govkit/selftest.py` — printed the control check of the arm; each control copy of unit 40 AC2 and AC3 and of unit 41 AC3 and AC5 exited 0 where the planted copy exited 1. The refused-prefix case of unit 40 AC2 has no control, which this unit's deviation record states. S5 is observed by it.
- AC5 — `git grep -n -E "read_shipped_descriptors\([^)]*\)\[" -- tools/govkit/` — printed nothing. S6 is observed by it, and unit 43 held it.
- AC6 — `derive_tool_root` — with `tracked=True` over the target whose ignored `nested/` holds a copy of `tools/govkit/` answered `tools`, and without it refused, counting two candidates; `git grep` found no `registry.toml` in the step. S7 is observed by it, and unit 41 held it.
- AC7 — `witness <target> checklist` — over a deploy descriptor cut off mid-table, over `kit.memory-recall` set to a string and over `kit` set to one, exited 1 each time naming the file, the last two naming their key, with no traceback and no scan line. `plan` and `apply` over the last two exited 2 with the same refusal. S8 is observed by it.
