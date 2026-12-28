**Serves:** diff-review TOOL-aFaithfulMirror-1
**Caused-by:** TOOL-aFaithfulMirror-1

# aFaithfulMirror — Tier-2 closing diff review, round 3

*2026-12-27. Subject: fix pass 2, which answers the one finding of round 2. This is one self-review by the main loop and no
adversarial one: the diff moves the fixed bytes of a fixture and two pinned values, and no product code. No reviewer, skeptic
or synthesizer ran.*

**Range reviewed: `7f02c2161aa47c6156cbfcbb1072fd559db53670...e04be55261e03ffd2fdcf4748105df20974f6ab8`**

**Round: 3.**

## Verdict: CLEAN

No finding. Round 2's M1 is closed.

- The main loop wrote its own variants of the walk, not the builder's, and compared step 5's answer under each in one
  process. Ignoring `from` imports, reading the top level alone, following a relative import and letting the last
  directory win each turned it red.
- A control that reads every static import another way, over the whole syntax tree, gave the pinned answer. So the pin
  answers to the rule and not to how the walk is written.
- The pins hold under Python 3.12 and 3.15.
- `neighbour-version` exits 0 at e04be55261. With the reader's memory-tree in place of the registry's, steps 2 to 5 fail.

What this round did not do: read the diff through the security and intent lenses, which rounds 1 and 2 left out too.
