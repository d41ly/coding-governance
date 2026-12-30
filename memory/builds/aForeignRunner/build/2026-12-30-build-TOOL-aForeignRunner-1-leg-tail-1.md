# TOOL-aForeignRunner-1 leg-tail 1 — layer dependencies (the core never depends on an expansion) failed in run unattended-17986442746918954696-2440950

**Serves:** leg-tail TOOL-aForeignRunner-1

- **Leg:** layer dependencies (the core never depends on an expansion)
- **Hash:** 494ec12fdd92a6ac0ce5b359d467eb5c049181de
- **Run:** unattended-17986442746918954696-2440950
- **Sha:** f5b0ee618b0823b283fb280f717c2c5fc0a0daa0
- **Cause:** run:aForeignRunner

```
# run-gates | leg layer dependencies (the core never depends on an expansion) | exit 1
layers: RED tools/unattended/check-brief-recorded.test.sh@f3eba44c:1173 · probe · core kit unattended depends on non-core kit gate-lint, and no optional row of its descriptor names the file as part
layers: not read: a path computed at run time, JavaScript, a file no descriptor claims, a path that names no file the kit ships, and a bare kit name inside a string or a here-document
layers: 12 layer row(s), 32 kit descriptor(s); edges by kind: import 9 · dynamic 0 · probe 78 · copy 6 · shell 0 · requires-if 2; 94 allowed, 1 red; 0 contract red(s)
```
