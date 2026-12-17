# TOOL-dLinkedLibrary-1 leg-tail 9 — portability (shell lines only shrink) failed in run unattended-179742064053870425580-3873

**Serves:** leg-tail TOOL-dLinkedLibrary-1

- **Leg:** portability (shell lines only shrink)
- **Hash:** 15d4676724f5a44fca3b567d38e850a5b22bb8b6
- **Run:** unattended-179742064053870425580-3873
- **Sha:** 103a8336e6650e82aedbfdf639b34afbb929c0e1
- **Cause:** run:dLinkedLibrary

```
# run-gates | leg portability (shell lines only shrink) | exit 1
sh-hygiene: shell role — 164 tracked shell source(s), 135593 code line(s)
sh-hygiene: 2 shell-role finding(s).
  tools/unattended/adopt-unattended.test.sh: 566 code line(s), above its row's 565 — shell outside a shim only shrinks; move the logic to Python, or widen the row through the ledger
  tools/unattended/gate-guard.test.sh: 648 code line(s), above its row's 635 — shell outside a shim only shrinks; move the logic to Python, or widen the row through the ledger
```
