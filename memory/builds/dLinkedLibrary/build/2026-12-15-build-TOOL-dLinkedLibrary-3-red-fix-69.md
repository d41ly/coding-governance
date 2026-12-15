# TOOL-dLinkedLibrary-3 red-fix 69 — memory hygiene fixed in b935c282

**Serves:** red-fix TOOL-dLinkedLibrary-3

- **Leg:** memory hygiene
- **Red line:** HYGIENE, the stale-row arm of `doc.hygiene#the-check-catalog-all-in-tools-memory-tree-check-memory-hygiene-sh-this-file-is-the-prose-home`: memory/project/corpus-path-unresolved.txt row for dead-path-waivers.txt no longer resolves to nothing — the citation was repaired; delete the row (PINNED, the bar's log at 0d02e1ce)
- **Files:** memory/project/corpus-path-unresolved.txt
- **Commit:** b935c282e3bed31dc6f09fb627fcf3f0a6bdd3ff
- **Rerun:** the leg's own command, `check-memory-hygiene.sh`, exits 0, and both ratchet legs pass (PINNED, at b935c282). Red-fix 67 should have rerun this leg: its widen-39 dropped the waiver rows that held the citation, which left widen-32's row stale, and the second bar caught it
- **Caused-by:** TOOL-dLinkedLibrary-3
