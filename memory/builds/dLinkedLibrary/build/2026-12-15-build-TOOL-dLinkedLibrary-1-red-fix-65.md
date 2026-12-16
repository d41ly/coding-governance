# TOOL-dLinkedLibrary-1 red-fix 65 — spec tokens (a spec's own names resolve) fixed in b6416651

**Serves:** red-fix TOOL-dLinkedLibrary-1

- **Leg:** spec tokens (a spec's own names resolve)
- **Red line:** spec-tokens: 15 unwaived hit(s), 0 stale row(s) (PINNED, the leg's output at f02ad60f)
- **Files:** memory/builds/dLinkedLibrary/README.md, memory/builds/dLinkedLibrary/build/2026-12-15-build-TOOL-dLinkedLibrary-1-widen-38.md, memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-1.md, memory/builds/dTotalRecall/prompts/2026-10-21-prompt-PLAY-dClosedLoop-1-packet.md, memory/project/spec-token-waivers.txt
- **Commit:** b6416651c2c66e6acce6f12304c4dd688932a830
- **Rerun:** the leg's own command, `check-spec-tokens.py`, exits 0, and `chain-packet.py --check dTotalRecall` reads its byte compare green (PINNED, at b6416651). The packet re-render follows aPrunedIndex's cf2f920c, which re-rendered it when the as-built blob it pins last moved
- **Caused-by:** TOOL-dLinkedLibrary-1
