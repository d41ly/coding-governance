# TOOL-dTwinnedHeads-2 — each branch taken out in turn, and the case of arm 28 that fails without it

**Serves:** log TOOL-dTwinnedHeads-2
**Caused-by:** TOOL-dTwinnedHeads-2

The main loop made every run below on 2026-12-24 at `ae8376f753`, in a scratch clone outside this worktree. Each run
called `check_brief_heads_arm` alone over one cut of the spec's section 4 table, and each cut was applied exactly once.

**Evidences:** TOOL-dTwinnedHeads-2
- seen-red — `roles render selftest` — red `ae8376f7539efbadc61004d80026031742aebdb0` — green `ae8376f7539efbadc61004d80026031742aebdb0` — the runner: its files replaced by pipes, its tree kill replaced by a kill of the direct child, and each older call given a run of its own
  - Red: the pipes failed `hang`, `hang-fork` and `tree-kill`; the direct kill failed `tree-kill`; the two calls failed `card-caller` and `task-caller`. No run failed another case.
  - Green: with no cut the arm printed `23 []`.
- seen-red — `roles render selftest` — red `ae8376f7539efbadc61004d80026031742aebdb0` — green `ae8376f7539efbadc61004d80026031742aebdb0` — the twenty-two branches of R18, one run each
  - Red: each run failed the cases the spec's table lists for its branch and no other. The branch no case held in TOOL-dTwinnedHeads-1, the `### Prompt` message, failed `prompt-head` and `prompt-declared`.
  - Green: with no cut the arm printed `23 []`.

`python tools/roles/check_roles.py` over the shipped tree at that commit exited 0 with `R18 7 sub-head(s), 7 key(s), 1 declared; 0 defect(s)`.
The whole `roles render selftest` and `roles adopter self-test` legs did not run: both are held for the owner's opt-in.
