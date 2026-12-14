# TOOL-dEarlyVerdict-6 — acceptance ledger

**Serves:** log TOOL-dEarlyVerdict-6
**Caused-by:** TOOL-dEarlyVerdict-6

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon, whose `--check` printed
`P1 verb graded=13538 offenders=1448` and `lexicon OK`. Every observation below is the builder's pass-time
probe of this unit's own code on 2026-12-14, node d, from base `768f41dc`: AC1, AC2, AC3, AC5 and AC6 in a
scratch clone of the base, outside the repository, running this pass's `lexicon.py`, `<probe>` the staged
file `memory/builds/dEarlyVerdict/build/zz-probe.py`; AC4 by this pass's hook run in a scratch repository
holding a stub `tools/lexicon/lexicon.py` and the tracked resolver, reached through `GOV_KITROOT=tools`;
AC7 by its greps and the usage block. Two suite arms are owed a RED-first observation at the close, named
by the spec's `New arm:` lines: the four `dEV6` checks in `tools/lexicon/selftest.py`, red on the base
where `--staged` is the usage refusal, exit 2 (that block, run alone against the base's `lexicon.py`,
failed its first check on the usage text); and the two `AC4` checks in `.githooks/pre-commit.test.sh`,
red on the base, whose hook has no such block.

**Evidences:** TOOL-dEarlyVerdict-6
- AC1 — `check_staged_names` — `<probe>` holding `def frobnicate_rows(): pass` exited 1 printing `<probe>:1 · frobnicate_rows · leading token 'frobnicate' is not in the declared VERBS table` and `1 definition(s) added · 1 offender(s)`.
- AC2 — `check_staged_names` — restaged holding `def read_rows(): pass`, it exited 0 printing `1 path(s) · 1 definition(s) added · 0 offender(s)`.
- AC3 — `read_rename_sources` — `--offenders` at the base listed 11 keys in the dWitnessedBar replay program; with a comment line appended and staged it exited 0 printing `0 definition(s) added · 0 offender(s)`; moved by `git mv` to `...-replay-moved.py`, `git diff --cached -M` printing `R099`, it exited 0 the same; with `read_rename_sources` patched to return no rename it exited 1 with `15 definition(s) added · 11 offender(s)`.
- AC4 — `.githooks/pre-commit` — a commit staging `memory/builds/tB/build/zz-probe.py` and `-dash.sh` printed `LEXICON STUB --staged -- memory/builds/tB/build/-dash.sh memory/builds/tB/build/zz-probe.py` and committed; a commit staging only `memory/builds/tB/build/log.md` printed no stub line; a stub exiting 1 refused the commit.
- AC5 — `check_staged_names` — `time` over AC2's probe measured real 0.289 s, 0.305 s and 0.379 s, and 0.501 s on the first, cold run: under one second.
- AC6 — `check_staged_names` — `<probe>` holding the blob at `cb7b7019c` exited 1 naming `git`, `commits`, `remap_text`, `remap` and `one`, `6 definition(s) added · 5 offender(s)`.
- AC7 — `tools/lexicon/README.md` — `git grep -n -e '--staged' -- tools/lexicon/README.md` printed lines 448 and 450; `git grep -n 'lexicon' -- help/commit-checks.md` printed lines 46, 50 and 60; `lexicon.py --help` exited 2 with a usage block naming `--staged -- <path>...`.
- seen-red — `lexicon selftest` — red `527e0c25c` — green `f2500596a` — a slow suite's arm observed by a direct check: a staged build instrument defining `frobnicate_rows`, graded by the base's `lexicon.py --staged`, exits 2, no such mode; by this build's, it exits 1 naming the offender
