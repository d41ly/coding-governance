# TOOL-dLinkedLibrary-1 red-fix 85 — dead-path carriers (deleted files still named) fixed in 03db9e95

**Serves:** red-fix TOOL-dLinkedLibrary-1

- **Leg:** dead-path carriers (deleted files still named)
- **Red line:** dead-path carriers outran its bound with no output (PINNED, close bar at bb692598 and a lone probe at 611ea87c: the 1.59 MB tracked list passed as one awk -v argument never spawned)
- **Files:** memory/LIVE.md, memory/builds/dLinkedLibrary/README.md, memory/builds/dLinkedLibrary/build/2026-12-16-build-TOOL-dLinkedLibrary-11-widen-44.md, memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md, memory/project/dead-path-waivers.txt, tools/check-dead-paths.sh
- **Commit:** 03db9e9508daa042f59afd24a52279aaf8d1c3f8
- **Rerun:** GREEN · alone at 03db9e95 · `bash tools/check-dead-paths.sh` exit 0 in 9 s, 74 needles, 75 waivers
- **Caused-by:** TOOL-dLinkedLibrary-1
