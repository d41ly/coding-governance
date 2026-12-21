# TOOL-dGradedGrowth-1 — acceptance ledger

**Serves:** log TOOL-dGradedGrowth-1
**Made-by:** lease-dGradedGrowth
**Caused-by:** TOOL-dGradedGrowth-1

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon, which was green. Every
observation below is the builder's probe of 2026-12-20 from base `2b233f3428`: the Python program arm 55 runs,
taken out of the suite and run over a scratch fixture built as the arm builds its own, with the fixture's checker
swapped for the unit's, the base's, or a copy with one thing cut. Red on the base's checker: `body-key`,
`update`, `update-crlf`, `no-receipt`, `no-row`, `lost`, `install` and `install-owned`; the other five cases were
green on it, as the spec says. Every case was green on the unit's checker. Owed at the close: the arm inside its
own suite, with the RED-first observation of each `New arm:` line of the spec's section 7, and `check_roles.py`
over this tree, the `roles catalogue` leg.

**Evidences:** TOOL-dGradedGrowth-1
- AC1 — `growth not graded: kit-owned source` — the `update` and `update-crlf` cases exited 0 with the `BUDGET WARN` line; on the base's checker both exited 1 with `grew from 4612 to 9012` (DERIVED: the case program's run).
- AC2 — `holds no roles kit` — `install` exited 0 with the kit-owned reason and `install-owned` exited 0 with this one, naming the base; on the base's checker both exited 1 with `grew from 0 to 9012` (DERIVED: the case program's run).
- AC3 — `grew from` — `edited` exited 1 with one R5 defect, and so did `body-key`, a role grown under the `source` receipt; with the hash comparison made always true, `edited` went red.
- AC4 — `grew from 0 to` — `new-role` exited 1 with it; with the absent file answered as no kit, `new-role` went red.
- AC5 — `git show failed at the base` — `lost` exited 0 with it; on the base's checker it exited 1 with `grew from 0`.
- AC6 — `grew from` — `body-key` exited 1 with it; on the base's checker it exited 0 with a plain `BUDGET WARN`.
- AC7 — `BUDGET WARN` — the lowered, longer budget line exited 0 with no reason on the line, and `crlf` the same; with the `BUDGET_KEY_RE` substitution cut the first exited 1 with `grew from 4625 to 4631`, and with the carriage-return removal cut `crlf` went red (DERIVED: the two runs).
- AC8 — `growth not graded: no remote to compare against` — `no-remote` exited 0 with it, and `no-receipt`, `no-row` and `outside` with reasons 2, 3 and 1 (DERIVED: §4's table); with the reason cut from the warn line all four went red.
- AC9 — `growth not graded` — `git grep` found it in `tools/roles/README.md` and `help/size-caps.md`, each naming the install receipt as what decides ownership and saying an install or update of the kit is never a growth defect, as R5's docstring entry does.
- AC10 — `front-matter-key-matched-over-the-whole-file` — `gotchas.py --for-paths tools/roles/check_roles.py` listed it.
