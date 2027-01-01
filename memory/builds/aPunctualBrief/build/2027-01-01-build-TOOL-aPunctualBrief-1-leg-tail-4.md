# TOOL-aPunctualBrief-1 leg-tail 4 — portability (shell lines only shrink) failed in run unattended-179882297902283919924-3170465

**Serves:** leg-tail TOOL-aPunctualBrief-1

- **Leg:** portability (shell lines only shrink)
- **Hash:** e749f0c112fe25f049f12f10435fefae98e65abe
- **Run:** unattended-179882297902283919924-3170465
- **Sha:** 8b4b65fb0b6cd0dff66f3c49effebfed6f5506cc
- **Cause:** run:aPunctualBrief

```
# run-gates | leg portability (shell lines only shrink) | exit 1
sh-hygiene: shell role — 174 tracked shell source(s), 159629 code line(s)
sh-hygiene: 1 shell-role finding(s).
  tools/roles/adopt-roles.test.sh: count fell, 5569 code line(s) under its row's 5571 — lower the row to 5569 in this commit, so the trimmed lines cannot regrow unrecorded
```
