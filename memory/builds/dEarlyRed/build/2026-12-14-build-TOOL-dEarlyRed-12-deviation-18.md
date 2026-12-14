# TOOL-dEarlyRed-12 deviation 18 — AC6's writer probe runs with a slug the slug grammar admits and lifts the staging-name binder beside the three named functions

**Serves:** deviation TOOL-dEarlyRed-12

- **Departs from:** `TOOL-dEarlyRed-12@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC6 lifts write_grant_authority, check_slug_shape and resolve_landed_log alone and calls write_grant_authority with the slug x, expecting the file written
- **After:** the probe lifts those three and derive_temp_path, stubs GIT and load_slug_class with the slug grammar asked of id_grammar.py, and calls with the slug xRun; x is refused as the design requires
- **Cause:** builder discovery
- **Reason:** the slug grammar check_slug_shape applies needs three letters or a camel form, so the design refuses x and AC6 as written cannot pass; check_slug_shape calls load_slug_class and resolve_landed_log calls GIT, both in lib-unattended.sh, and the temp-name lint admits a staging name only through a binder, so the writer reuses derive_temp_path
- **Evidence:** tools/unattended/unattended.sh#write_grant_authority
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-12
- **Made-by:** lease-dEarlyRed
