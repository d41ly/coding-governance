**Serves:** log TOOL-aForeignRunner-1
**Caused-by:** TOOL-aForeignRunner-1

# Acceptance ledger — a cause this clone cannot know is not judged

Node `a`, 2026-12-30, over the fix pass `a1e3b5ac`, at the spec's rev-2, after a first reading at the pass commit `cfaf8d46`. The builder and
the spec writer made the observations of AC3 and AC5, and the main loop those of AC1, AC2 and AC4. No suite and no merge bar ran.

**Evidences:** TOOL-aForeignRunner-1

- AC1 — `python tools/memory-tree/record_causes.py --fixture --plant cause-not-local` — exit 0, `PASS · every state`: the `none`, `other` and
  `card` states read `4 cause(s) not judged` and `0 causeless · 0 orphan(s)`; `own` reads `0 cause(s) not judged` and `4 causeless · 3 orphan(s)`; the
  `door` line refuses.
- AC2 — `python tools/memory-tree/record_causes.py --fixture --plant cause-malformed` — exit 0, `PASS · every state`: both READMEs red and a count
  of zero in each.
- AC3 — `check_cause_target('.', '00000000-0000-4000-8000-000000000000')` — `this node holds no session 00000000-0000-4000-8000-000000000000`,
  going on `, and no commit HEAD reaches names it in a Gov-Session trailer`.
- AC4 — `python tools/memory-tree/record_causes.py --check` — in a fresh clone at the pass commit, exit 0: five READMEs named, `5 cause(s) not
  judged · this clone holds no session binding of node a`, `0 causeless · 0 orphan(s)`. That clone at `0ac52fdf` read `3 causeless · 175 orphan(s)`. In this
  clone, exit 0, `0 cause(s) not judged`.
  Read again at `a1e3b5ac`, past the merge of main that also reads the `Gov-Session` trailers: `record_causes.py --check` exits 0 in a fresh clone
  with `0 cause(s) not judged` and `0 causeless · 0 orphan(s)`, since a commit names each session, and
  exits 0 with a count of 0 in this clone. `--plant cause-in-trailer` prints `PASS · every state`.
- AC5 — `grep -c 'not judged'` over the three files — 3, 3 and 11, and 0 for each at the base.
