# TOOL-dLinkedLibrary-116 red-fix 49 — govkit selfcheck fixed in 4aba3546

**Serves:** red-fix TOOL-dLinkedLibrary-116

- **Leg:** govkit selfcheck
- **Red line:** govkit: tools/codebase-map/house_index.py names an adopter by name 8 time(s) — a shipped file reaches every adopter
- **Files:** tools/codebase-map/house_index.py
- **Commit:** 4aba3546e2559718d147d1a2a95b67fd5972b1b7
- **Rerun:** the leg's own command, `govkit.py selfcheck`, exits 0 (PINNED, at 4aba3546). Probed through `read_cases` and `run_bench`: a case with a `core_point_sha` and no `core_repo` is refused naming the case, as is one whose `core_repo` is `../x`, and a missing host clone exits 2 naming it. The aScoutedSeam case files predate the field, so a re-run of them names it
- **Caused-by:** TOOL-dLinkedLibrary-116
