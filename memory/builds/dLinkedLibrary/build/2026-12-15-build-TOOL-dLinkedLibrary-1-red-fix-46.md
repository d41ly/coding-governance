# TOOL-dLinkedLibrary-1 red-fix 46 — policy check fixed in 2a158b40

**Serves:** red-fix TOOL-dLinkedLibrary-1

- **Leg:** policy check
- **Red line:** policy-check: arm_presets · 16 finding(s) — preset.velocity · memory.library-views: lacks this presettable key
- **Files:** memory/builds/dLinkedLibrary/README.md, memory/builds/dLinkedLibrary/build/2026-12-15-build-TOOL-dLinkedLibrary-1-widen-29.md, memory/builds/dLinkedLibrary/build/2026-12-15-build-TOOL-dLinkedLibrary-1-widen-30.md, memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-1.md, memory/project/legacy-homes.txt, memory/project/unnamed-keys.txt, tools/policy/presets.toml
- **Commit:** 2a158b405a57b85aea88051596fbe2747f19a92c
- **Rerun:** the leg's own command, `check_policy.py`, now reports only `arm_mirror_parity · 1 finding`, the catalogue blob, which the next red-fix re-renders; the presets, legacy-homes and reader-join arms report 0 (PINNED, at 2a158b40)
- **Caused-by:** TOOL-dLinkedLibrary-1
