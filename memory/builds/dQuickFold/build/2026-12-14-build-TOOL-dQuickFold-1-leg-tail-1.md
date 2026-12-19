# TOOL-dQuickFold-1 leg-tail 1 — portability (shell lines only shrink) failed in run unattended-179727326439220918045-803452

**Serves:** leg-tail TOOL-dQuickFold-1

- **Leg:** portability (shell lines only shrink)
- **Hash:** 273c9aab70704cc5a89f37ed8c0de6670f2fc613
- **Run:** unattended-179727326439220918045-803452
- **Sha:** 299d69ee32f3345c623b9d5dc1530629070f124e
- **Cause:** run:dQuickFold

```
# run-gates | leg portability (shell lines only shrink) | exit 1
sh-hygiene: shell role — 161 tracked shell source(s), 134889 code line(s)
sh-hygiene: 2 shell-role finding(s).
  tools/memory-tree/check-memory-hygiene.test.sh: 3908 code line(s), above its row's 3901 — shell outside a shim only shrinks; move the logic to Python, or widen the row through the ledger
  tools/workflows/unattended-build.test.sh: 3145 code line(s), above its row's 3137 — shell outside a shim only shrinks; move the logic to Python, or widen the row through the ledger
```
