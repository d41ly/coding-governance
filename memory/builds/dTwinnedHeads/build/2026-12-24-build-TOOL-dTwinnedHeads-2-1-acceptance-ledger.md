# TOOL-dTwinnedHeads-2 — acceptance ledger

**Serves:** log TOOL-dTwinnedHeads-2
**Caused-by:** TOOL-dTwinnedHeads-2

One builder pass over `b10fb080e2`. No merge bar, no gate leg, no self-test suite and no slice of one ran in
it; each line below is a direct probe of the pass's working tree. Arm 28 was called alone by the command of the
spec's section 6, which stands in for the `roles render selftest` leg. No branch was taken out in this pass:
the red of each case on the branch it expects is the main loop's at the close.

**Evidences:** TOOL-dTwinnedHeads-2
- AC1 — `check_brief_heads_arm` — with `hang`, `hang-fork` and `tree-kill` among its cases the whole arm took 11.8 s on this node, over two checkers that each sleep 60 s (PINNED, the fixture), and no case failed. OWED: the red of the piped form and of the missing kill.
- AC2 — `check_brief_heads_arm` — `card-caller` and `task-caller` passed; the runner over the shipped kickoff checker also exited 0 for `--task-skeleton`, and `resolve_card_path` answered this session's card. OWED: the red of a call that makes its own run.
- AC3 — `check_brief_heads_arm` — `prompt-head` and `prompt-declared` passed, and both assert that no line holds one of the three remedies that do not work. OWED: the red of each fallback text.
- AC4 — `23 []` — printed by the section 6 command. OWED: every cut of the section 4 table, in a scratch clone.
- AC5 — `run_tree_kill_py` — the criterion's command printed `True`. The parity row of that name was not run.
- AC6 — `grep -n '### Prompt' tools/roles/check_roles.py tools/roles/README.md help/roles.md` — it printed one line for each file, and each states the exception.
