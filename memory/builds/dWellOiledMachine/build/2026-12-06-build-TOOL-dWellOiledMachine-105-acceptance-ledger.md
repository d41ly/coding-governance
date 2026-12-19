# TOOL-dWellOiledMachine-105 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-105
**Caused-by:** TOOL-dWellOiledMachine-105

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `a29f0e036`. It writes no product path and edits no other spec: by S3
the rev bump of spec 97 was the spec pass's, and spec 97 is CLOSED and stays frozen (P19). This pass observes AC1 to
AC4 at HEAD on 2026-12-18 and closes the spec. `<spec N>` and `<S24 of 97>` are as the spec's §6 defines them. Every
command below ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-105
- AC1 — `<S24 of 97>` piped to `grep -c "none of TOOL-dWellOiledMachine-91 to -94"`, to `grep -c "build_commit"` and
  to `grep -c "Observed by AC15, AC16"` each printed `1` (PINNED 2026-12-18).
- AC2 — `awk '/^- risks/{p=1} /^- testing/{p=0} p' <spec 97> | tr -s '\n ' ' '` piped to
  `grep -c "no amendment naming this unit precedes"` printed `1` (PINNED 2026-12-18).
- AC3 — the loop over `<spec 94>` from the floor `0d8692025` (floor count `1`, PINNED 2026-12-18) printed the
  message of `d067236a0`, the amendment tree's wave 5b spec pass, at which spec 94's §9 first names unit 97 more
  often than at the floor; that message piped to `grep -c '^Pass: none$'` printed `1`, and its first line piped to
  the units-91-to-94 grep printed `0` (PINNED 2026-12-18).
- AC4 — with the predicate loaded from `<spec 98>` as its §6 states, `check_amended_before_built 97 105 94` exited
  `0` (PINNED 2026-12-18). Instrumented, the predicate's floor was `05ab0d1f8`, the commit adding spec 105; the
  amendment it found `c5e8c0b12`, at which spec 97's §9 first names TOOL-dWellOiledMachine-105; and unit 94's build
  commit `25001f26b`, which `c5e8c0b12` is an ancestor of.

Found while probing, folded by M3 with no criterion moved:
- S1 quotes an S24 that routes rev bumps of all four specs 91 to 94. At HEAD 97 S24 reads the wave 5b narrowing:
  spec 94 is the one spec amended, specs 90, 91 and 93 are CLOSED and superseded, spec 92 is WONTDO and withdrawn,
  and unit 97's own pass writes S15's code. S2's quoted risks line likewise reads "skips the wave 5b spec pass builds
  unit 94" at HEAD. AC1 and AC2 grep the clauses both texts share, and both print 1. Spec 97 is frozen.
- S1 and §10 cite `build_commit` at `tools/unattended/lib-unattended.sh:1186`; at HEAD it is defined at line 1850
  (DERIVED, `grep -n "^build_commit()"`), and 97 S24 cites it by the `#build_commit` anchor. No criterion reads the
  line.
- S3 asks that the rev bump's subject name this unit. `c5e8c0b12`'s subject reads "units 102 to 108" and spells no
  `TOOL-dWellOiledMachine-105`; it names none of units 91 to 94 either. AC4 reads the ordering, which holds.
- The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets it CLOSED.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
