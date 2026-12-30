**Serves:** log TOOL-aForeignRunner-1
**Caused-by:** TOOL-aForeignRunner-1

# Acceptance ledger — a cause this clone cannot know is not judged

Node `a`, 2026-12-30, over the pass commit `cfaf8d46`. The builder made the observations of AC1, AC2, AC3 and AC5, and the main loop those of
AC4 and a second reading of AC1 and AC2. No suite and no merge bar ran.

**Evidences:** TOOL-aForeignRunner-1

- AC1 — `python tools/memory-tree/record_causes.py --fixture --plant cause-not-local` — exit 0, `PASS · every state`: the `none` and `other` states
  name three causes and count them, with no orphan; `own` shows three reds, a count of zero and three orphans; the `door` line refuses.
- AC2 — `python tools/memory-tree/record_causes.py --fixture --plant cause-malformed` — exit 0, `PASS · every state`: both READMEs red and a count
  of zero in each.
- AC3 — `check_cause_target('.', '00000000-0000-4000-8000-000000000000')` — `this node holds no session 00000000-0000-4000-8000-000000000000`.
- AC4 — `python tools/memory-tree/record_causes.py --check` — in a fresh clone at the pass commit, exit 0: five READMEs named, `5 cause(s) not
  judged · this clone holds no session binding of node a`, `0 causeless · 0 orphan(s)`. That clone at `0ac52fdf` read `3 causeless · 175 orphan(s)`. In this
  clone, exit 0, `0 cause(s) not judged`.
  Read again at `a1e3b5ac`, past the merge of main that also reads the `Gov-Session` trailers: `record_causes.py --check` exits 0 in a fresh clone
  with `0 cause(s) not judged` and `0 causeless · 0 orphan(s)`, since a commit names each session.
- AC5 — `grep -c 'not judged'` over the three files — 3, 3 and 11, and 0 for each at the base.
