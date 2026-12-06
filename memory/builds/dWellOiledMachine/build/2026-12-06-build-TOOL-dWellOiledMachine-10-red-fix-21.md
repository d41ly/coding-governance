# TOOL-dWellOiledMachine-10 red-fix 21 — govkit selfcheck fixed in 3edf6498

**Serves:** red-fix TOOL-dWellOiledMachine-10

- **Leg:** govkit selfcheck
- **Red line:** govkit: the default set holds 'settings-merge', which requires 'runtime', and does not hold 'runtime'
- **Files:** tools/govkit/registry.toml
- **Commit:** 3edf6498b5f33b36c475bae962c09ed7cef435bc
- **Rerun:** python tools/govkit/govkit.py selfcheck → exit 0
- **Caused-by:** TOOL-dWellOiledMachine-10
