# TOOL-dIndexedDesign-1 leg-tail 7 — layer dependencies (the core never depends on an expansion) failed in run unattended-17983812595974444880-294053

**Serves:** leg-tail TOOL-dIndexedDesign-1

- **Leg:** layer dependencies (the core never depends on an expansion)
- **Hash:** 1cbcf2a6c3cadc8a1dfe56255391dd9c50652233
- **Run:** unattended-17983812595974444880-294053
- **Sha:** 6fcd3feb61b798328003330abfd1422e12650724
- **Cause:** run:dIndexedDesign

```
# run-gates | leg layer dependencies (the core never depends on an expansion) | exit 1
layers: RED tools/memory-tree/marker-contract.test.sh@d8fa6710:823 · probe · core kit memory-tree depends on non-core kit runlog, and no optional row of its descriptor names the file as part
layers: RED tools/memory-tree/marker-contract.test.sh@d8fa6710:824 · probe · core kit memory-tree depends on non-core kit memory-recall, and no optional row of its descriptor names the file as part
layers: not read: a path computed at run time, JavaScript, a file no descriptor claims, a path that names no file the kit ships, and a bare kit name inside a string or a here-document
layers: 12 layer row(s), 31 kit descriptor(s); edges by kind: import 9 · dynamic 0 · probe 74 · copy 6 · shell 0 · requires-if 2; 89 allowed, 2 red; 0 contract red(s)
```
