# TOOL-dWellOiledMachine-113 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-113
**Caused-by:** TOOL-dWellOiledMachine-113

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `98485b51e`. It writes no product path and edits no other spec: by S2
the rev bump of spec 103 was the spec pass's, and it landed at `b1b9c4771`; specs 96, 98 and 103 are CLOSED and stay
frozen (P19). This pass observes AC1 to AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>`, `<AC1 of 103>` and
`<preamble 96>` are as the spec's §6 defines them. Every command below ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-113
- AC1 — `<AC1 of 103>` piped to `grep -c "awk '/^## 6"` printed `1`, and piped to `grep -c "p'\" <spec 96>"` printed
  `0` (PINNED 2026-12-18): 103 AC1 counts the loader in spec 96's §6 preamble and no longer over the whole file.
- AC2 — `<preamble 96>` piped to `grep -c "sed -n '/^check_amended_before_built() {/,/^}/p'"` printed `1` (PINNED
  2026-12-18), with 103 S2's preamble load and 104 S1's fixture both in spec 96: over the whole of `<spec 96>` the
  same grep prints `2` (PINNED 2026-12-18), the preamble and §4's fixture, as §4 Evidence states.
- AC3 — the spec's `awk` over `<spec 103>`'s §9, flattened with `tr -s '\n ' ' '` and piped to
  `grep -c "TOOL-dWellOiledMachine-113 S1 (round-5 promotions audit, finding 20:"`, printed `1` (PINNED 2026-12-18).
  `git log -S` names `b1b9c4771` as the commit that added that line; it is an ancestor of `c5e8c0b12`, where spec
  103's amendments to spec 96 landed, and of unit 103's build commit `8cbb64e5a` (`git merge-base --is-ancestor`
  exits 0 for both).

Found while probing, folded by M3 with no criterion moved:
- S2 asks for a spec pass whose subject names this unit. `b1b9c4771`'s subject names it as a range, "units 109 to
  115", not by its id. No criterion reads the subject: AC3 reads spec 103's revision log, which names this unit.
- §10 still names spec 98's predicate over `build_commit` as the ordering seam; since §8 F1 rewrote AC3, no
  criterion calls it.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
