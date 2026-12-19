# TOOL-dLinkedLibrary-3 red-fix 31 — step-gate fixed in 8abc4aba

**Serves:** red-fix TOOL-dLinkedLibrary-3

- **Leg:** step-gate
- **Red line:** step-gate: RED installable:{prefix}/codebase-map/reuse_lookup.py vanished with no [[upgrade]] or [[retired]] row naming it in surfaces
- **Files:** tools/govkit/registry.toml
- **Commit:** 8abc4abad918ab9188c3eeb2d075021b5d1207ab
- **Rerun:** `python3 tools/govkit/step_gate.py` exits 0 with every vanished member witnessed (PINNED, at 8abc4aba); under `python` 3.12 the leg refuses before grading, because `map_lib`'s dataclasses will not load through an unregistered module spec, and the bar resolves 3.15
- **Caused-by:** TOOL-dLinkedLibrary-3
