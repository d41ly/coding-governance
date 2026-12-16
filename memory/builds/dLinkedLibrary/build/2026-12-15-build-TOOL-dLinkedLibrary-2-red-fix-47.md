# TOOL-dLinkedLibrary-2 red-fix 47 — policy check fixed in e5b59e23

**Serves:** red-fix TOOL-dLinkedLibrary-2

- **Leg:** policy check
- **Red line:** policy-check: arm_mirror_parity · catalogue_blob: differs from the render at HEAD
- **Files:** .governance/policy.json
- **Commit:** e5b59e23f17af52f0ee4b63a610afced0b86b236
- **Rerun:** the leg's own command, `check_policy.py`, exits 0 with no arm reporting a finding (PINNED, at e5b59e23). The blob moved with red-fix 43's `reuse.house-index-dirs` usage edit, whose catalogue row unit 2 added
- **Caused-by:** TOOL-dLinkedLibrary-2
