# TOOL-dMendedMail-14 — acceptance ledger

**Serves:** journal TOOL-dMendedMail-14
**Caused-by:** TOOL-dMendedMail-14

This pass ran no merge bar and no self-test suite. `second-pass.sh` is the probe of the spec's section 4, cut from
it unchanged into a scratch directory and run from the top of the working tree this commit was made from. AC1 reads
the composition at HEAD, so before this commit it was read in a scratch clone of the branch whose tip held the same
`tools/loop/loop.toml`; the base reading is the same command in the working tree before the first edit.

**Evidences:** TOOL-dMendedMail-14
- AC1 — the `python -c` command of section 6, in the scratch clone — printed `False []`. At the base it printed
  `True` and one `counted` pair naming the cycle.
- AC2 — `bash second-pass.sh <empty dir>` — the three `--review` calls and the `--trigger` call exited 1, 0, 1, 1
  with, in order, `derive --disposition promote, and this call names fold`; `BOUNDED` and `disposition fold`; `this
  subject already carries a terminal review round`; `--trigger takes no subject whose review loop already ended`.
  The row count printed `1`, in 17 s (PINNED, node d, 2026-12-23). With the body of `check_review_ended` replaced by `return 1` in the scratch
  clone, the terminal refusal was gone, the trigger call exited 0 and printed a pin line, and the third call was
  stopped by the rework budget instead, which cannot read claims in a repository with no remote.
- AC3 — the `python -c` command of section 6 — printed `['next-round', 'released', 'at-bound', 'probe'] True
  {'next-round': 'review-round'} item.review.fold`, and `grep -c "check_review_ended" tools/loop/loop.toml`
  printed `1`. At the base they printed `False` in the second place, and `0`.

In the scratch clone `python tools/loop/termination.py check` still reported this cycle's pending row, as stale:
TOOL-dMendedMail-6 deletes it. The legs `loop definition`, `loop transition tables` and `loop termination` are OWED.
