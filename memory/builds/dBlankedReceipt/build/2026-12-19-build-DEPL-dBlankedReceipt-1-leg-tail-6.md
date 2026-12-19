# DEPL-dBlankedReceipt-1 leg-tail 6 — portability (shell lines only shrink) failed in run unattended-17976875518941578925-2017

**Serves:** leg-tail DEPL-dBlankedReceipt-1

- **Leg:** portability (shell lines only shrink)
- **Hash:** 539891604e8498aed9491d1972587f6adaa5fa16
- **Run:** unattended-17976875518941578925-2017
- **Sha:** db1e6f56d43b29a0fa2283df78f6dc53524d5051
- **Cause:** run:dBlankedReceipt

```
# run-gates | leg portability (shell lines only shrink) | exit 1
sh-hygiene: shell role — 164 tracked shell source(s), 135699 code line(s)
sh-hygiene: 2 shell-role finding(s).
  tools/memory-tree/check-memory-hygiene.sh: 2295 code line(s), above its row's 2286 — shell outside a shim only shrinks; move the logic to Python, or widen the row through the ledger
  tools/memory-tree/check-memory-hygiene.test.sh: 4012 code line(s), above its row's 3937 — shell outside a shim only shrinks; move the logic to Python, or widen the row through the ledger
```
