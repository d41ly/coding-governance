# TOOL-aNamedLanding-4 — acceptance ledger

**Serves:** journal TOOL-aNamedLanding-4
**Caused-by:** TOOL-aNamedLanding-4

No merge bar, no self-test suite and no gate leg but the naming lexicon ran in this pass. The new block was run alone through the
spec's AC3 runner, which executes the block's own lines and no other arm. Its red is over the `lexicon.py` of `abe8c663`, which this
pass starts from unchanged; its green is over this change.

**Evidences:** TOOL-aNamedLanding-4
- AC1 — `base 0 0` then `now 10 0` — ten shapes seen and no prose line, PINNED 2026-12-29. Before the rows went in, the same probe printed `now 0 0`.
- AC2 — `True True True True` — a plain, an `abstract`, an exported and an exported `abstract` class.
- AC3 — `2 []` — both checks pass, exit 0. Over the old file the runner stops at `patch target not found in lexicon.py`, exit 1. The first check, run there without the second, fails, names all ten shapes as unseen and reads `armed 1 of 1`, PINNED 2026-12-29.
- AC4 — `git diff --numstat abe8c663 -- tools/lexicon/lexicon.py` — `2`, `1` and the path, and `KIT_LEXICON_VERSION = "1.36"` is counted once, PINNED 2026-12-29. The text of `_SNIFF_WIDE` still stands in the file.
- AC5 — `python tools/lexicon/lexicon.py` — exit 0, `armed 659 of 674`, PINNED 2026-12-29, and its whole output is the same before and after the two rows.
- seen-red — `lexicon selftest` — red `f212127c51` — green `b4dc9adb52` — the pattern without the two rows, by the builder's direct run of the arm

Owed to the main loop: `lexicon selftest` and the other held legs of spec section 6, on the owner's opt-in, and `kit version markers`.
