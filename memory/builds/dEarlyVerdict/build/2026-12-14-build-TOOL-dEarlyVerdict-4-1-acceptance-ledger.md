# TOOL-dEarlyVerdict-4 — acceptance ledger

**Serves:** log TOOL-dEarlyVerdict-4
**Caused-by:** TOOL-dEarlyVerdict-4

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is
the builder's pass-time probe of this unit's own code on 2026-12-14, node d, from base `e9c5025a`: AC1 by the
verb's CLI over a scratch repository built with the plant's own `write_cutoff_fixture`, outside the
repository; AC2, AC5 and AC6 over the real index; AC3 in a scratch clone of the base running this pass's
`ratchet.py`; AC4 by the hook run in a scratch repository built as the new arm builds it, against this pass's
hook and the base's; AC7 by its grep. Two suite arms are owed a RED-first observation at the close, named by
the spec's `New arm:` lines: `ratchet.py --fixture --plant cutoff-row`, red on the base where the plant and
the verb do not exist, and the `.githooks/pre-commit.test.sh` selection arm, red with the hook's block taken out.

**Evidences:** TOOL-dEarlyVerdict-4
- AC1 — `cutoff-dates --staged` — a staged row value `1` exited 1 printing `.fix.conf<TAB>FIX_CUTOFF · 1 is not a YYYYMMDD calendar day`; `20260230`, `2026121` and `020261214` exited 1 naming each value; `0` exited 1 with the parser's `line 2:` refusal; `99991231` and `20260102` exited 0 with `1 rows`; a worktree `1` over a staged `20260102` exited 0.
- AC2 — `cutoff-dates --staged` — over the real index it exited 0 printing `cutoff-dates · memory/project/date-cutoffs.txt · 41 rows` (PINNED, 2026-12-14).
- AC3 — `DEVIATION_BUILDS_CUTOFF` — its row set to `1` and staged in a scratch clone, the verb exited 1 printing `.memory-tree.conf<TAB>DEVIATION_BUILDS_CUTOFF · 1 is not a YYYYMMDD calendar day`.
- AC4 — `.githooks/pre-commit` — with `GOV_KITROOT=tools` in the scratch repository's gate-env.sh (deviation 7), a commit staging `memory/project/date-cutoffs.txt` printed `RATCHET STUB cutoff-dates --staged`, and one staging only `README.md` printed no stub line; the base hook printed no stub line for either.
- AC5 — `measure-cutoffs` — its stdout and stderr at this pass were byte-identical to the base's, 41 rows (PINNED, 2026-12-14) and no stderr line.
- AC6 — `time` — the verb's real time over the real index was 0.404 s on its first run, then 0.272 s, 0.264 s and 0.278 s; the bound is one second.
- AC7 — `cutoff-dates` — the grep names line 272 of `tools/memory-tree/README.md` and lines of `help/commit-checks.md`; `commit-checks` names the index line of `help/README.md`.
- seen-red — `ratchet selftest` — red `527e0c25c` — green `f2500596a` — `ratchet.py --fixture --plant cutoff-row` run directly: on the base it exits 2, no such plant and no `cutoff-dates` verb; restored, it passes 8 checks
