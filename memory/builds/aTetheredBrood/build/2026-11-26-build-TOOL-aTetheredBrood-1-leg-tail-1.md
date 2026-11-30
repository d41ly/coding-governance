# TOOL-aTetheredBrood-1 leg-tail 1 — portability (shell lines only shrink) failed in run unattended-179570549259491225845-1512045

**Serves:** leg-tail TOOL-aTetheredBrood-1

- **Leg:** portability (shell lines only shrink)
- **Hash:** d97e90ac642f111649c30c6c3d11077d4acef867
- **Run:** unattended-179570549259491225845-1512045
- **Sha:** b1513d01d97b3368ebe4233d0242f786c50d1c77
- **Cause:** run:aTetheredBrood

```
# run-gates | leg portability (shell lines only shrink) | exit 1
sh-hygiene: shell role — 156 tracked shell source(s), 125595 code line(s)
sh-hygiene: 1 shell-role finding(s).
  tools/process-monitor/adopt-process-monitor.test.sh: 371 code line(s), above its row's 370 — shell outside a shim only shrinks; move the logic to Python, or widen the row through the ledger
```
