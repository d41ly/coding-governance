# TOOL-dWellOiledMachine-103 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-103
**Caused-by:** TOOL-dWellOiledMachine-103

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `a09b52f2f`. It writes no product path and edits no other spec: by S3
the rev bump of spec 96 was the spec pass's, and it landed at `c5e8c0b12`; specs 93, 96 and 98 are CLOSED and stay
frozen (P19). This pass observes AC1 to AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>` and `<AC5 of 96>`
are as the spec's §6 defines them. Every command below ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-103
- AC1 — `<AC5 of 96>` piped to `grep -cF 'arm.split(" · ")[0]'` printed `1` and to `grep -c "head -1"` printed `0`;
  `grep -c "<BASE>" <spec 96>` printed `0`; and the spec's `awk` over `<spec 96>`'s §6 preamble, piped to
  `grep -c "sed -n '/^check_amended_before_built() {/,/^}/p'"`, printed `1` (PINNED 2026-12-18). Over the whole
  of `<spec 96>` the loader string counts `2`, its preamble and §4's fixture, as §4 Evidence states (PINNED
  2026-12-18). The loader, eval'd from `<spec 98>`, defines `check_amended_before_built`.
- AC2 — `grep -cF 'arm.split(" · ")[0]' tools/memory-tree/design_lib.py` printed `0` (PINNED 2026-12-18), after
  unit 96 built at `b243166b8`; `grep -c "derive_arm_suite_path(arm)"` over the same file printed `1` (PINNED
  2026-12-18).
- AC3 — the spec's `awk` over `<spec 96>`'s §9, flattened with `tr -s '\n ' ' '` and piped to
  `grep -c "TOOL-dWellOiledMachine-103 S1 and S2 (finding 20:"`, printed `1` (PINNED 2026-12-18). `git log -S` names
  `c5e8c0b12` as the commit that added that line.

Found while probing, folded by M3 with no criterion moved:
- S1 quotes the AC5 text spec 96 was to carry, a call of `check_amended_before_built 93 96 93`. At HEAD 96 AC5 is the
  wave 5b supersession instead: the verbatim parse gone from `design_lib.py` and `derive_arm_suite_path(arm)`
  present, as this spec's rev-6 line records. AC1 counts that text, so it holds. Spec 96 is frozen.
- The title's ordering does not hold: `c5e8c0b12` is not an ancestor of unit 93's build commit `4ab47571e`
  (`git merge-base --is-ancestor` exits 1), which §8 F1 and F2 already settle; it is an ancestor of unit 96's build
  commit `b243166b8`, which carries the correction.
- §10 cites `build_commit` at `tools/unattended/lib-unattended.sh:1186`; at HEAD it is defined at line 1850 (PINNED
  2026-12-18). No criterion reads the line.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
