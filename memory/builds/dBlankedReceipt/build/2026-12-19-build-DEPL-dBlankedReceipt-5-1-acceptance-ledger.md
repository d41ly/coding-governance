# DEPL-dBlankedReceipt-5 acceptance ledger

**Serves:** log DEPL-dBlankedReceipt-5
**Made-by:** owner
**Caused-by:** DEPL-dBlankedReceipt-5
**Origin:** written

The gov-builder pass over base `f651fbfca`. The §6 harness was run as the spec spells it, from the
worktree root, with `TEMP` set to its POSIX spelling so `tar` and `sed` could read the exported base
kit `B` of `16191ff7`; `K` is the unit's kit. Every case printed, at both kits, the build-index line
`render owed under --staged — <spec> is staged as A`, which the harness's `grep -F tFixture-6` also
matches; AC1, AC4 and AC5 are read on check 12's own line, `<spec> (§10 Reuse audit`, as deviation 11
records. The suite arm in `check-memory-hygiene.test.sh` and its RED-first observation are the main
loop's, at the close.

**Evidences:** DEPL-dBlankedReceipt-5
- AC1 — `fx "$K" merge` printed no check 12 line naming `tFixture-64.md`; `fx "$B" merge` printed one, holding `(a reuse_lookup citation`
- AC2 — `fx "$K" held` and `fx "$B" held` each printed one line naming `tFixture-65.md` holding `(a reuse_lookup citation`
- AC3 — `fx "$K" indel` and `fx "$B" indel` each printed one line naming `tFixture-67.md` holding `(a reuse scout record citation` and `2026-09-01`, and no check 12 line naming `tFixture-68.md`
- AC4 — `fx "$K" shallow` and `fx "$B" shallow` each printed `the §10 lookup cutoff is SKIPPED — this is a shallow repository` and no check 12 line naming `tFixture-69.md`
- AC5 — `fx "$K" deleting` and `fx "$B" deleting` each printed no check 12 line naming `tFixture-66.md`
- AC6 — `git log -1 --format='%P' ed012c6d7` printed `16191ff71dc3347ae990907b0d3de9448000b884 9f4dbd808c73325a7436f26cac4038299ba8afd0`
- AC7 — `grep -c "the tree being committed" tools/memory-tree/check-memory-hygiene.sh` printed `1`; `grep -n -i "merge" help/reuse.md` printed lines 89 and 90 of the "The section 10 cutoff" bullet
- AC8 — owed to the close: `check-dead-paths.sh` is a gate. A probe read every waiver row of the engine and its suite against the trimmed lines of each file, and each row's text occurs exactly its count of times, the two rows for the removed `c12_lcut` and `c12_ldel` lines gone and the two new lines waived through widen 4

A non-staged probe: after committing the `indel` fixture, `check-memory-hygiene.sh --only 12` over the unit kit still named `tFixture-67.md`; after committing the `merge` fixture's merge, it named nothing for `tFixture-64.md`.
