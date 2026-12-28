# TOOL-dIndexedDesign-52 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-52
**Caused-by:** TOOL-dIndexedDesign-52

Every observation is the builder's, on 2026-12-27, node d, at base `a25baf8482`. S1 and S2 landed in the pass commit of
TOOL-dIndexedDesign-46, as the spec's Rollout says, and were read there with nothing missing, so this pass changes no code and
writes S3's note. The probe ran this base's `gen_build_index.py` as a command over one scratch repository, `tfix-52` under
`%TEMP%`, holding one chain build whose spec carries its clause and has no coverage reading; each case was committed before it was
read. The build is `dFix` and not the criterion's `tFix`, as this pass's deviation record says. A dated `SPEC_AUDIT_DEFAULT`
stood in the environment throughout, and no case read it. No suite, no slice of one and no gate leg ran.

**Evidences:** TOOL-dIndexedDesign-52
- AC1 — `gen_build_index.py --design-exit` — over `spec-audit: yes` it exited 2 on `spec-audit, source readme, reads yes`, and over
  a bare `spec-audit:` on `reads (empty)`; over `spec-audit: 2026-10-01` it printed `lens ARCH-dFix-1@rev-1 · none`. With
  `review.design = "off"` over the `yes` README it exited 0 and printed no lens line. A dated project default beside the `yes` line
  changed nothing. With an undated README value made to read absent in a scratch copy of the source, each undated case exited 0.
- AC2 — `gen_build_index.py --design-exit` — `SPEC_AUDIT_DEFAULT="soon"` exited 2 on `SPEC_AUDIT_DEFAULT, source project, reads 'soon'`;
  `return 0` before the key exited 2, the read `cut short`, as an `exit`, an unbound reference and a syntax error did. The dated
  default followed by `false` printed the lens line, and so did a single-quoted one, one before a last comment and one ending in a
  backslash. No conf, a blank key and a last blank assignment each read absent. With a cut-short read made to read absent, each
  of its cases exited 0.
- AC3 — `grep -n "TOOL-dIndexedDesign-52 S3"` — over the ledger of TOOL-dIndexedDesign-46 it prints the note, a continuation line
  under AC9's answer that names `spec-audit: yes`; this pass wrote it.

The arms in `test_coverage_region` read each refusal by its words. Their caller `_read_mode` gives a refusal the code 1, so the exit
code 2 of S1 is this probe's reading and no arm's.

Checked against the class the spec's Evidence names, two readers of one config with one re-derived: the quoting, comment, last-wins
and cut-short cases above are its table, and each read as the shell reads it.

Owed to the close: the legs of the spec's Gates section, and the RED-first reading of the arm on its `New arm:` line.
