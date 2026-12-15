# TOOL-dLinkedLibrary-2 red-fix 68 — help reference pages fixed in bb5b5d13

**Serves:** red-fix TOOL-dLinkedLibrary-2

- **Leg:** help reference pages
- **Red line:** render-playbook: reference · DRIFT help/reference/policy.md: the page differs from a render of its registry (PINNED, the bar's log at d9c484e3)
- **Files:** help/reference/policy.md, memory/builds/dLinkedLibrary/README.md, memory/builds/dLinkedLibrary/build/2026-12-15-build-TOOL-dLinkedLibrary-3-widen-39.md, memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-3.md, memory/project/dead-path-waivers.txt
- **Commit:** bb5b5d13f30444c41f3280e204497d52e3e034ee
- **Rerun:** the leg's own command, `render_playbook.py --reference --check` reads 4 pages checked, 0 drifted (PINNED, at bb5b5d13). The render runs under python3: under 3.12, map_lib's dataclasses refuse to load through an unregistered spec, which the bar's resolved interpreter does not hit
- **Caused-by:** TOOL-dLinkedLibrary-2
