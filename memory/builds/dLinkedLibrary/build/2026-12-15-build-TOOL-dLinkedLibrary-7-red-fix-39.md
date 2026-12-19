# TOOL-dLinkedLibrary-7 red-fix 39 — slow suites carry the opt-in block fixed in a1c58755

**Serves:** red-fix TOOL-dLinkedLibrary-7

- **Leg:** slow suites carry the opt-in block
- **Red line:** slow-suites: tools/memory-tree/annotations.py (annotations selftest) carries no opt-in block
- **Files:** memory/map/generated/symbols.json, tools/memory-tree/adopt_program.py, tools/memory-tree/annotations.py, tools/memory-tree/record_origin.py
- **Commit:** a1c58755fb541dd3fb52e63b882ef2daeaeb4f43
- **Rerun:** the leg's own command, `check-slow-suites.py`, prints `73 slow row(s) over 59 script(s) … — OK`, and each of the three `--selftest` verbs now exits 77 with `owner opt-in absent` (PINNED, at a1c58755). The three suites came from units 7, 8 and 9; each block is the canonical `suite_grant.py` copy, byte for byte
- **Caused-by:** TOOL-dLinkedLibrary-7
