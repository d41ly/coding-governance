# TOOL-dIndexedDesign-36 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-36
**Caused-by:** TOOL-dIndexedDesign-36

Every observation is the builder's, on 2026-12-26, node d, over this tree at base `34079f0c86` with the pass's edits in
place.

**Evidences:** TOOL-dIndexedDesign-36
- AC1 — `grep -c` — over `tools/memory-tree/BUILD-METHOD.template.md`: "THIN unit and on nothing else" is found on no
  line, where the base holds it on one, and "UNCARRIED or unaudited unit" is found on one line.
  Note, TOOL-dIndexedDesign-46 S27: AC1 and AC2 were read again over the paragraph joined by `tr '\n' ' '`: the template and the render each
  hold the clause once and the old one nowhere.
- AC2 — `grep -n "UNCARRIED or unaudited unit"` — the render of `adopt-memory-tree.sh --render` and the template print the
  same text at the same line number.
- AC3 — `wc -c memory/guides/BUILD-METHOD.md` — the render stands inside the byte and line figures of M1's budget line; it
  grew by the size `TOOL-dIndexedDesign-36` §4 Evidence states for the clause, under the cap of its S3, and its line count
  is the base's.

The legs of the spec's section 7 are owed to the close, and so is the roles render leg over the re-rendered agent files.
