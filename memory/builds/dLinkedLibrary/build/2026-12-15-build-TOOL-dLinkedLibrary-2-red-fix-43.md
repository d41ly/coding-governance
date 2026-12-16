# TOOL-dLinkedLibrary-2 red-fix 43 — install-prefix (shipped surface) fixed in 361aa7ec

**Serves:** red-fix TOOL-dLinkedLibrary-2

- **Leg:** install-prefix (shipped surface)
- **Red line:** install-prefix: a tracked file spells a kit path — tools/codebase-map/house_index.py#read_bug_classes spells memory-tree/gotchas.py
- **Files:** memory/guides/SESSION-KICKOFF.md, tools/codebase-map/house_index.py, tools/memory-tree/README.md, tools/memory-tree/check-memory-hygiene.sh, tools/memory-tree/check-memory-hygiene.test.sh, tools/policy/catalogue.toml
- **Commit:** 361aa7ecd482a80d123b11263002fc65fc766399
- **Rerun:** the leg's own command, `check-install-prefix.sh`, prints `clean — 663 tracked file(s) graded … 0 kit-path spelling(s)` (PINNED, at 361aa7ec). Probed: the bug-class head still names `tools/memory-tree/gotchas.py`, the kit copy lays out the same four kits and hides policy as `policy-hidden`, and a scratch repo still derives the lookup cutoff 2026-09-01 from `*/reuse_lookup.py`. `check-memory-hygiene.test.sh`, whose fixture moved, is a held suite owed on the owner's opt-in. The spellings came from units 1, 2, 3 and 7
- **Caused-by:** TOOL-dLinkedLibrary-2
