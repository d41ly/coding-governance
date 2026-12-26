# DEPL-dShippedRelease-103 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-103
**Caused-by:** DEPL-dShippedRelease-103

The builder pass begun on 2026-12-26, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each
line below was seen through `deploy_items.py --fixture --plant <case>`, a bare remote and two clones with `RUN_CLAIMS` on.

**Evidences:** DEPL-dShippedRelease-103
- AC1 — `head-refused-same-tree` — a red bar refuses the head and its entry leaves. `land --build fixture` run again on the
  same tree appends an entry at the tail and waits, `admit` letting the build before it go first. That build gone, `land`
  adds no other entry and lands.
- AC2 — `exit-key` — of three trees of one build, a row `refused` and a row `owner` each take out their own, and
  `derive_landing_queue` still holds the later ones. A row `landed` takes out the rest, and the other build's entry stands
  throughout.
- AC3 — `admit-crash` — with `admit` stubbed to exit 1, 2 and 7 in turn, `land` is refused each time, the queue ref does not
  move, and the build is still the head once `admit` answers again.

Each plant reads MISSED with its mechanism cut out in a scratch process: the presence test reading an entry that left, the
row read for the whole slug, and every refusal read as admitted. The other plants whose code moved were run beside these,
`head-refused`, `admission-refused`, `admission-exits`, `two-enqueue`, `owner-leave`, `class-refused`, `class-held-already`
and `no-turn-claims-off`, and each holds.

**The arm.** The `New arm:` line is written: the three plants run in `deploy_items.py --selftest`. Its RED and its green
there are OWED to the close.
