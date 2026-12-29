# DEPL-dShippedRelease-54 deviation 1214 — the emitted workflow names the runner by its own path and not by the prefix

**Serves:** deviation DEPL-dShippedRelease-54

- **Departs from:** `DEPL-dShippedRelease-54@rev-5` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** The change of `ci_emit.py` is S1 alone, no surface a reader of `help/` meets moves, and the template spells the folder of the runner after the token `{{PREFIX}}`.
- **After:** The token `{{BAR_RUNNER}}` takes its place, filled with the path `resolve_kit_dir` answers in the project, and a render with no runner in that project is refused, exit 2. `help/emitted-ci.md` says so.
- **Cause:** builder discovery
- **Reason:** A template that spells a kit's folder sends the job to nothing where that kit sits elsewhere, and the install-prefix leg refuses it. A project at gov's own layout keeps its bytes.
- **Evidence:** `tools/integrations/ci/ci_emit.py#resolve_render_values`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-54
- **Made-by:** lease-dShippedRelease
- **Origin:** written
