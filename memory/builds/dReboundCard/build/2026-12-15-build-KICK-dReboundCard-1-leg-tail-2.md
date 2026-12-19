# KICK-dReboundCard-1 leg-tail 2 — portability (shell lines only shrink) failed in run unattended-179727959553655325272-1128514

**Serves:** leg-tail KICK-dReboundCard-1

- **Leg:** portability (shell lines only shrink)
- **Hash:** 98c87ebb25581b959514b596981507fdb2623fc4
- **Run:** unattended-179727959553655325272-1128514
- **Sha:** 68f9380fa7a7711453049154bcfa8778ebf4215c
- **Cause:** run:dReboundCard

```
# run-gates | leg portability (shell lines only shrink) | exit 1
sh-hygiene: shell role — 161 tracked shell source(s), 135059 code line(s)
sh-hygiene: 3 shell-role finding(s).
  skills/session-kickoff/card-store.fixture.sh: 1007 code line(s), above its row's 977 — shell outside a shim only shrinks; move the logic to Python, or widen the row through the ledger
  skills/session-kickoff/manifest-check.sh: 2864 code line(s), above its row's 2799 — shell outside a shim only shrinks; move the logic to Python, or widen the row through the ledger
  skills/session-kickoff/manifest-check.test.sh: 1908 code line(s), above its row's 1818 — shell outside a shim only shrinks; move the logic to Python, or widen the row through the ledger
```
