# TOOL-aLighterUnit-3 widen 2 — shell-role widened

**Serves:** widen TOOL-aLighterUnit-3

- **Population:** shell-role
- **Keys:** `tools/workflows/unattended-build.test.sh`
- **Reason:** the suite takes the fold, checklist and commitSpecs arms its spec names under New arm: 22 assertions (PINNED 2026-12-23) over the stub agent the suite already holds, which no other file can run
- **Caused-by:** TOOL-aLighterUnit-3
