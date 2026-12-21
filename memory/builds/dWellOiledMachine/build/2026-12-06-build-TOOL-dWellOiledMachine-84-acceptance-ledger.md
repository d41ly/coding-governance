# TOOL-dWellOiledMachine-84 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-84
**Caused-by:** TOOL-dWellOiledMachine-84

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py`, `lexicon OK`, and `--suggest <name> --as py.function` `OK` for each of the
two names this pass adds, `resolve_door_entry` and `check_namespace_coverage`). The criteria were observed on
2026-12-17 at base `c2fa9b663` with this pass's change applied, each through the unit's own fixture or a probe of
its own code.

Folded by M3, no design change:
- S1, the carriers: TOOL-dWellOiledMachine-992 S3 (commit `73c5498b3`) replaced the four-namespace list in
  `write_gov_ref` with two `case "$ref"` arms, the exact `refs/gov/bar-red) ;;` that runs no door and the prefix
  `refs/gov/*)` that runs it, in all five `gov_ref_sh` copies, not the three the spec names. A bash case pattern
  is already an exact entry or a prefix entry, so `refs/gov/attendance` runs the door at HEAD and no carrier is
  edited here; the byte identity of the five blocks is the parity leg's, not this pass's.
- S1, the door: 992 spelled the attendance entry of `DOOR_NAMESPACES` exact but matched the tuple with
  `str.startswith`, so `refs/gov/attendance` matched as a prefix and any longer ref beginning with it would too.
  `gov_record.py#resolve_door_entry` gives the two kinds, and `run_door` reads `DOOR_NAMESPACES` and
  `FLEET_NAMESPACES` through it. `check_writer_binding`'s rules name prefixes only, every one ending in `/`, so its
  rule table is unchanged: an attendance write falls to its general session rule.
- S2: the spec's attendance-foreign session is `s2` writing an override that names the owner's session `s1`; the
  session rule judges a record's `session` and `fleet-tag` against the writer, so a foreign session's override
  naming itself is admitted, and 84's non-goal keeps the rule as it stands.
- S3: the door entries the coverage case reads are the `case "$ref"` arms of `write_gov_ref` in each
  `gov_ref_sh` copy, the list that decides whether the door runs at all; since 992 every `refs/gov/` ref but the
  exempt one meets the door, and which rule it meets inside is out of this case's reach.

**Evidences:** TOOL-dWellOiledMachine-84
- AC1 — `python door_fixture.py --case attendance-foreign`, run as `tools/memory-tree/door_fixture.py`, wrote
  `refs/gov/attendance` from `s2` and printed `s2's override naming s1's session · exit 2 · write_gov_ref exit 2 · door — refused · refs/gov/attendance · cross-session` and `the
  attendance ref is unchanged · yes`, `held`, exit 0 (PINNED 2026-12-17).
- AC2 — `--case attendance-owner` printed `s1's second override on its tip · exit 0 · write_gov_ref exit 0 ·
  written` and `the attendance ref moved · yes`, `held`, exit 0 (PINNED 2026-12-17).
- AC3 — `grep -rn "refs/gov/attendance/" gov_record.py gov-ref.sh`, its files spelled
  `tools/memory-tree/gov_record.py` and `tools/lib/gov-ref.sh` from the repository root, printed nothing, exit 1
  (PINNED 2026-12-17).
- AC4 — `--case namespace-coverage` printed `population · 27 ref(s)`, the exempt row `refs/gov/bar-red` with its
  reason and no unmatched ref, `held`, exit 0 (PINNED 2026-12-17). A probe over a scratch `gov-ref.sh` whose door
  arm was narrowed to the old prefix list with `refs/gov/attendance/*` printed `refs/gov/attendance · no door
  entry in lib/gov-ref.sh` among its misses, and the case with `DOOR_EXEMPT` emptied printed
  `refs/gov/bar-red` for each of the five copies; both missed (PINNED 2026-12-17).
- S1 probe — `resolve_door_entry` over `DOOR_NAMESPACES` answered `refs/gov/attendance` for that ref, None for
  `refs/gov/attendance-x` and `refs/gov/attendance/x`, `refs/gov/leases/` for a lease ref; over the tuple with
  the attendance entry spelled `refs/gov/attendance/` it answered None for `refs/gov/attendance`, the staged
  break of §7's arm (PINNED 2026-12-17).

**Owed to the close (M6):** the RED-first observation of the new arm `tools/memory-tree/door_fixture.py` · AC1 AC2
AC4, staged against a namespace list matching by prefix only; AC4's case reads the carriers' arms, so its staged
break is a narrowed `case "$ref"` arm, which the probe above observed. The legs §7 names. `door_fixture.py` runs
under no leg (§7), so AC1 to AC4 rest on the direct runs above.
