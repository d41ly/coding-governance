# TOOL-dIndexedDesign-45 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-45
**Caused-by:** TOOL-dIndexedDesign-45

Every observation is the builder's, on 2026-12-26, node d, over this tree at base `d2c4aa2212` with the pass's edits in
place.

**Evidences:** TOOL-dIndexedDesign-45
- AC1 — `grep -c` — over `tools/unattended/PROTOCOL.template.md`: neither stale clause is found on any line, where the
  base holds each on one, and the joined file holds the pointer "the further states the verbs guide lists".
- AC2 — `grep -c` — the same three greps over `memory/guides/UNATTENDED-PROTOCOL.md` answer the same, and `cmp` finds
  the render byte-equal to its template.
- AC3 — `wc -c` — the CR-stripped render is smaller than the same count at the base, by the saving
  `TOOL-dIndexedDesign-45` S3 states, so it stands under its row in `tools/template-size-limits.txt`.

The legs of the spec's section 7 are owed to the close.
