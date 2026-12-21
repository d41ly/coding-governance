# TOOL-dWellOiledMachine-102 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-102
**Caused-by:** TOOL-dWellOiledMachine-102

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `e77754370`. It writes no product path and edits no other spec: by S2
the rev bump of spec 96 was the spec pass's, and it landed at `c5e8c0b12`; specs 93 and 96 are CLOSED and stay
frozen (P19). This pass observes AC1 to AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>` and `<S4 of 96>`
are as the spec's §6 defines them. Every command below ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-102
- AC1 — `<S4 of 96>` piped to `grep -c "not TOOL-dWellOiledMachine-93"`, to `grep -c "build_commit"` and to
  `grep -c "Observed by AC5, AC8"` each printed `1` (PINNED 2026-12-18).
- AC2 — `grep -c '^\*\*Status:\*\* CLOSED' <spec 93>` printed `1` (PINNED 2026-12-18). The last commit touching
  `<spec 93>` is `4ab47571e`, unit 93's own build commit, so no amendment of it landed after the build (§8 F2).
- AC3 — the spec's `awk` over `<spec 96>`'s §9, flattened with `tr -s '\n ' ' '` and piped to
  `grep -c "TOOL-dWellOiledMachine-102 S1 (finding 12:"`, printed `1` (PINNED 2026-12-18). `git log -S` names
  `c5e8c0b12` as the commit that added that line.

Found while probing, folded by M3 with no criterion moved:
- S1 quotes the S4 text spec 96 was to carry: the commit pair, strictly before unit 93's build commit. At HEAD 96 S4
  instead says that order cannot hold, because unit 93 built at `4ab47571e` before any amendment
  (TOOL-dWellOiledMachine-103 §8 F1), and that the parse lands in unit 96's own build. It still names the commit pair,
  `build_commit` and "Observed by AC5, AC8", so AC1 holds. Spec 96 is frozen, so its S4 stands as written.
- 96 S4 cites `build_commit` as `tools/unattended/lib-unattended.sh#build_commit`, not the `:1186` line this spec
  quotes. No criterion reads the anchor.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
