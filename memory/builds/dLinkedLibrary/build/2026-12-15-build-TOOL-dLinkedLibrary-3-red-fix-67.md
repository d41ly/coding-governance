# TOOL-dLinkedLibrary-3 red-fix 67 — dead-path carriers (deleted files still named) fixed in bb5b5d13

**Serves:** red-fix TOOL-dLinkedLibrary-3

- **Leg:** dead-path carriers (deleted files still named)
- **Red line:** dead-paths: a file outside memory/ names a path this repo DELETED — tools/govkit/registry.toml#retired surfaces (PINNED, the bar's log at d9c484e3)
- **Files:** help/reference/policy.md, memory/builds/dLinkedLibrary/README.md, memory/builds/dLinkedLibrary/build/2026-12-15-build-TOOL-dLinkedLibrary-3-widen-39.md, memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-3.md, memory/project/dead-path-waivers.txt
- **Commit:** bb5b5d13f30444c41f3280e204497d52e3e034ee
- **Rerun:** the leg's own command, `check-dead-paths.sh` exits 0, and both ratchet legs pass over widen-39's rows (PINNED, at bb5b5d13). Eight rows keyed on the pre-red-fix text were dropped, six keys widened and three backticked lines rowed by hand under the same record, as widen-23 did
- **Caused-by:** TOOL-dLinkedLibrary-3
