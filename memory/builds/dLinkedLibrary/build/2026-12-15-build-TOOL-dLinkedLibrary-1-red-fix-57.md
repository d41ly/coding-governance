# TOOL-dLinkedLibrary-1 red-fix 57 — ratchet (never gains) fixed in 8ce0b28c

**Serves:** red-fix TOOL-dLinkedLibrary-1

- **Leg:** ratchet (never gains)
- **Red line:** ratchet (never gains) · unpinned-facts · gained · memory/archive/DECISIONS.2026-12-06.md	109 s (PINNED, the leg's output at dbbbb71f)
- **Files:** memory/builds/dLinkedLibrary/README.md, memory/builds/dLinkedLibrary/build/2026-12-15-build-TOOL-dLinkedLibrary-1-widen-34.md, memory/builds/dLinkedLibrary/build/2026-12-15-build-TOOL-dLinkedLibrary-13-widen-33.md, memory/builds/dLinkedLibrary/build/2026-12-15-build-TOOL-dLinkedLibrary-14-widen-35.md, memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-1.md, memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-13.md, memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-14.md, memory/project/date-cutoffs.txt, memory/project/positional-refs.txt, memory/project/unpinned-facts.txt
- **Commit:** 8ce0b28c108c852952a32f9a97759cd6fe2c408d
- **Rerun:** the leg's own command, `python3 ratchet.py never-gains` passes over 55 populations graded against 1f80ac23 (PINNED, at 8ce0b28c). Widen-34's 19 archive rows are a move, not a gain: the live decision log fell from 31 rows to 12 across the rotation (DERIVED, `git show 1f80ac23:memory/project/unpinned-facts.txt`)
- **Caused-by:** TOOL-dLinkedLibrary-1
