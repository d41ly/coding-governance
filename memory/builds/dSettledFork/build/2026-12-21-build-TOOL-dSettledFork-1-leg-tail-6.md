# TOOL-dSettledFork-1 leg-tail 6 — portability (shell lines only shrink) failed in run unattended-179782444134183031632-26137

**Serves:** leg-tail TOOL-dSettledFork-1

- **Leg:** portability (shell lines only shrink)
- **Hash:** 9dce768724d3807628a5206a65ea19636db942cd
- **Run:** unattended-179782444134183031632-26137
- **Sha:** dd10c70863c79a4e0605d0bbca61e369c1a5ae6d
- **Cause:** run:dSettledFork

```
# run-gates | leg portability (shell lines only shrink) | exit 1
sh-hygiene: shell role — 164 tracked shell source(s), 137630 code line(s)
sh-hygiene: 1 shell-role finding(s).
  tools/unattended/unattended.sh: 12806 code line(s), above its row's 12804 — shell outside a shim only shrinks; move the logic to Python, or widen the row through the ledger
```
