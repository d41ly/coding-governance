# DEPL-dShippedRelease-132 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-132
**Caused-by:** DEPL-dShippedRelease-132

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each plant is a
scratch report read by the door, once with LF and once with CR LF line ends.

**Evidences:** DEPL-dShippedRelease-132
- AC1 — `--facts` — `python tools/workflows/review_replay.py --facts <plant>` over an opening with a `gotchas.py --for-diff <a8>..<b8>`
  line and the 40-hex range line prints the 40-hex pair. It does so in either order, with the short ends in capitals, and where one
  spelling cuts the base and the other cuts the head.
- AC2 — `--facts` over `memory/builds/dAlignedCarrier/reviews/2026-09-30-review-TOOL-dAlignedCarrier-1-closing-diff-round1.md`,
  read once by hand, prints one pair, `87c245b3e950cbf7bc46b8216db8b4e4fba253dd` to `3c45a567159e7156bd40a5189fd61c2ac3365d9a`.
- AC3 — `--facts` prints `ambiguous` for the range line beside a second range. The second one shares the base, shares the head, or
  ends where this one starts, short or whole. It prints the same where a short spelling of the first range stands there too.

**What was found built.** DEPL-dShippedRelease-109 landed the fold of S1 in `read_report_range`, and the comparison is as that unit
left it. The refusal of S2 stands too, by DEPL-dShippedRelease-110. This pass adds the arm `facts-range-fold`, the rule in both
docstrings and in the kit's README, and this tally.

**The tally of section 4, counted again** by `read_report_range` over the same population. The read at `04fefcde5c` gives the
figures the spec holds.

| Opening holds | At `04fefcde5c` (PINNED) | At `1e301ed916` (PINNED) |
|---|---|---|
| one pair, by `tools/workflows/replay_scorer.py#read_report_range` | 313 | 326 |
| two spellings of one pair, by `tools/workflows/replay_scorer.py#read_report_range` | 6 | 6 |
| no pair, `none` or `symbolic`, by `tools/workflows/replay_scorer.py#read_report_range` | 95 | 95 |
| two or more distinct pairs, by `tools/workflows/replay_scorer.py#read_report_range` | 5 | 5 |
| all, by `tools/workflows/replay_scorer.py#read_report_range` | 419 | 432 |

The five ambiguous records are the ones the spec names, so no report filed since is refused for a second range. In no record does each
spelling cut another end: only the arm holds that case. S3's correction stands in the spec of this unit, and the closed spec of
DEPL-dShippedRelease-109 is not touched.

**The arm's plants against a break**, each put in a scratch copy of the scorer and read by the same door. The pairs compared whole
misread each folded plant. One spelling required to be the whole pair misread the plant that cuts both ways. The first pair taken, and
one shared end taken for enough, each printed a pair for a second range.

**Owed.** The legs of section 7, and the RED and the green of the `New arm:` line, `facts-range-fold`, all at the close.
