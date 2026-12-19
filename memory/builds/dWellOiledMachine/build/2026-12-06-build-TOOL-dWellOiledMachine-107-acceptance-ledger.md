# TOOL-dWellOiledMachine-107 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-107
**Caused-by:** TOOL-dWellOiledMachine-107

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `98485b51e`. It writes no product path and edits no other spec: by S4
the rev bump of spec 97 was the spec pass's, and spec 97 is CLOSED and stays frozen (P19). This pass observes AC1 to
AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>` is as the spec's §6 defines it. Every command below ran
from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-107
- AC1 — `grep -c "^### Fixture"`, `grep -c "^- \*\*AC16\*\*"` and `grep -c "testing — AC1 to AC16"` over
  `<spec 97>` each printed `1` (PINNED 2026-12-18). The script under 97's `### Fixture` is byte-identical to this
  spec's §4 script (`diff` exits 0), as S1 states.
- AC2 — the script under `<spec 97>`'s `### Fixture`, cut out with `awk` and run with `bash` from the repository
  root, printed `ordered []`, `late [94]`, `unamended [94]` and a last line
  `spec(dWellOiledMachine): TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93
  TOOL-dWellOiledMachine-94`, exit 0, and left no `abb97.*` directory under `%TEMP%` (PINNED 2026-12-18).
- AC3 — with the predicate loaded from `<spec 98>` as its §6 states, `check_amended_before_built 97 107 94` exited
  `0` (PINNED 2026-12-18). Instrumented, the predicate's floor was `05ab0d1f8`, the amendment it found `c5e8c0b12`
  and unit 94's build commit `25001f26b`, which `c5e8c0b12` is an ancestor of.

Found while probing, folded by M3 with no criterion moved:
- S4 asks that the rev bump's subject name this unit. `c5e8c0b12`'s subject reads "units 102 to 108" and spells no
  `TOOL-dWellOiledMachine-107`; it names none of units 91 to 94 either. AC3 reads the ordering, which holds.
- S2 quotes AC16's red case as "three of four amendments in order"; at HEAD 97 AC16 reads the wave 5b narrowing to
  an amendment of spec 94, which this spec's F2 and rev-6 line record. AC1 and AC2 do not read that clause. Spec 97
  is frozen.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
