**Serves:** log TOOL-aPunctualBrief-2
**Caused-by:** TOOL-aPunctualBrief-2

# Acceptance ledger — no builder's work order before the row is committed

Node `a`, 2027-01-01, over the unit's own pass, before its commit, at the spec's rev-1. The builder made each observation. No suite and no
merge bar ran.

**Evidences:** TOOL-aPunctualBrief-2

- AC1 — `bash <scratch>/wo.sh <tree> <scratch>` — `never` and `staged` each print `exit 1` for `facts`, `render` and `for`, every refusal
  naming the unit, `no-row`, the `--brief` command and the records commit; `committed · facts` prints `exit 0`. Deviation 2 says why the tree is
  an absolute path.
- AC2 — `bash <scratch>/wo.sh <tree> <scratch>` — its last case prints `absent · facts · exit 0` and the one note, `no brief row was asked for:
  no unattended kit holding brief_row.py in this install`.
- AC3 — `grep -n 'brief row' tools/roles/README.md help/roles.md` — both files say that a builder's work order waits for the committed row and
  name both commands, and `cmp` of the verbs template and its copy prints nothing.

Seen red by direct runs of the new arms alone, no suite around them: arm 32 of `render_agents.py`, 11 assertions green, and 8 red with
`check_brief_row` answering nothing; arm 80 of `adopt-roles.test.sh`, 4 green, and its `refused` and `unanswered` red with the call taken out
of the `facts` branch.

Owed: `render_agents.py --selftest` whole, and the roles adopter suite, whose floor rises from 477 to 481.
