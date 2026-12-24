# TOOL-dTwinnedHeads-1 — the rule seen red on each staged break, and green over the shipped tree

**Serves:** log TOOL-dTwinnedHeads-1
**Caused-by:** TOOL-dTwinnedHeads-1

The main loop made every run below on 2026-12-24 at `47f1760966`, in a scratch clone outside this worktree.

**Evidences:** TOOL-dTwinnedHeads-1
- seen-red — `roles catalogue` — red `47f17609665f3c615360bbf0946f62a4d87b658f` — green `47f17609665f3c615360bbf0946f62a4d87b658f` — `python tools/roles/check_roles.py` over the four breaks of the spec's AC1
  - Red: `extra` exited 1 naming `### Deadline` on the kickoff checker; `dropped` and `unread` each exited 1 naming `limitations` on `roles_lib.py`. Before the unit, at ab31937ab6, `extra` exited 0 with `0 defect(s)`.
  - Green: the shipped tree exited 0 with `R18 7 sub-head(s), 7 key(s), 1 declared; 0 defect(s)`. With the kickoff checker taken out, `unarmed` exited 0 and printed the `R18 unarmed` note.
- seen-red — `roles render selftest` — red `47f17609665f3c615360bbf0946f62a4d87b658f` — green `47f17609665f3c615360bbf0946f62a4d87b658f` — `check_brief_heads_arm` called alone, with one branch of the rule taken out of `check_roles.py` per run
  - Red: with the call to `check_brief_heads` out, all fifteen cases failed. Each of twelve more cuts failed the case or cases that expect its branch, and no other.
  - Green: with no cut it printed `15 []`.

One cut failed nothing: the clause that refuses a `### Prompt` sub-head under `## The brief`. No case holds it.
The whole `roles render selftest` and `roles adopter self-test` legs did not run: both are held for the owner's opt-in.
