# TOOL-dWellOiledMachine-106 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-106
**Caused-by:** TOOL-dWellOiledMachine-106

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `93803ece4`. It writes no product path and edits no other spec: by S3
the rev bump of spec 97 was the spec pass's, and spec 97 is CLOSED and stays frozen (P19). This pass observes AC1 to
AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>` and `<AC15 of 97>` are as the spec's §6 defines them, and
the predicate is loaded from `<spec 98>` as its §6 states. Every command below ran from the repository root in Git
Bash.

**Evidences:** TOOL-dWellOiledMachine-106
- AC1 — `<AC15 of 97>` piped to `grep -c 'check_amended_before_built $n 97 $n'` printed `1`, to
  `grep -c "for n in 94;"` printed `1`, and to `grep -c "head -1"` printed `0`; `grep -c "<BASE>" <spec 97>` printed
  `0`; and the loader count over 97's §6 preamble alone printed `1` (each PINNED 2026-12-18). Over the whole of spec
  97 the loader count prints `2` (PINNED 2026-12-18), the second copy on the first line of §4's fixture, as §4's
  Evidence states.
- AC2 — `check_amended_before_built 94 97 94` exited `0` (PINNED 2026-12-18). Instrumented, the predicate's floor
  was `0d8692025`; the amendment it found `d067236a0`, the amendment tree's wave 5b spec pass, at which spec 94's §9
  first names unit 97 more often than at the floor; and unit 94's build commit `25001f26b`, which `d067236a0` is an
  ancestor of.
- AC3 — `check_amended_before_built 97 106 94` exited `0` (PINNED 2026-12-18). Instrumented, the floor was
  `05ab0d1f8`, the commit adding spec 106; the amendment it found `c5e8c0b12`, the waves 4b and 4c spec pass, at
  which spec 97's §9 first names TOOL-dWellOiledMachine-106; and `c5e8c0b12` is an ancestor of `25001f26b`.
- 97 AC15's own loop, `for n in 94; do check_amended_before_built $n 97 $n || echo $n; done`, printed nothing
  (PINNED 2026-12-18).

Found while probing, folded by M3 with no criterion moved:
- S1 quotes an AC15 looping over `91 92 93 94`; at HEAD 97 AC15 loops over `94` alone, by 97 §8 F4, as rev-6 of this
  spec records. AC1 counts the narrowed loop. S2's quoted preamble likewise reads at HEAD with "or the 2026-10-26 file
  for specs 33 and 47" added to the `<spec N>` definition; the loader clause AC1 counts is the one S2 quotes.
- AC1's red case names a call for a unit whose spec is CLOSED. Spec 94 reads CLOSED at HEAD, as unit 94's build
  closed it; the red case reads units 91 to 93, CLOSED or WONTDO before unit 97's amendment could land (§8 F1), and
  AC2 observes the amendment of spec 94 precedes its build.
- S3 asks that the rev bump's subject name this unit. `c5e8c0b12`'s subject reads "units 102 to 108" and spells no
  `TOOL-dWellOiledMachine-106`; it names none of units 91 to 94, and carries `Pass: none`. AC3 reads the ordering,
  which holds.
- §10 cites `build_commit` by a line number in the unattended library that has drifted; at HEAD the function is
  found by `grep -n "^build_commit()" tools/unattended/lib-unattended.sh` (DERIVED). No criterion reads the line.
- Files touched names spec 97 and the build README; spec 97 is frozen and was not written, and the README changes
  only by the build index render.
- The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets it CLOSED.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
