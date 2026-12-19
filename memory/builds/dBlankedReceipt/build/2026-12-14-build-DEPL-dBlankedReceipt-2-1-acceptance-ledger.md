# DEPL-dBlankedReceipt-2 acceptance ledger

**Serves:** log DEPL-dBlankedReceipt-2
**Made-by:** lease-dBlankedReceipt
**Caused-by:** DEPL-dBlankedReceipt-2

The gov-builder pass over base `b170eb048`. `K`, `W` and the probes `P3`, `P4` and `P5` were run as
§6 spells them, from scratch files outside the worktree; `FIX` was `$TEMP/dbr2b`, holding the base
worktree at `2a194c4b`. The unit adds one suite arm, `check_descriptor_key_arms` in
`tools/govkit/selftest.py`; its RED-first observation and its seen-red line are the main loop's, at
the close.

S8's further key: `[config] owner`, spelled by nine descriptors and read by no tracked tool, took
the disposition rule's rule 2 and is declared `DOC_ONLY`: its value names, for a person, the kit
that owns a shared conf file. The record `2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-2` holds it. No other key reds.

**Evidences:** DEPL-dBlankedReceipt-2
- AC1 — `K .` — printed no finding and `graded 3518`; `W .` printed 3518 over 30 descriptors and 32 tables
- AC2 — `K "$FIX/base"` — printed the two `path` and two `names no source` findings at `table files row 0` and `row 1` of `memory-tree`, `requires_config_first` at `table adopt` of `unattended` and `delegate` at `table files row 1` of `settings-merge`, no other finding, and `graded 3520`, which `W "$FIX/base"` re-derived
- AC3 — `P3` — printed `<table> ok` for each of the 31 declared tables that do not declare `*`, `gate_leg.gov.reads` and `files` among them, and no `MISS`
- AC4 — `P4` — the planted copy printed exactly `entry 'settings-merge' table files row 2: names no source`; the unchanged copy, whose row 1 carries `include = []`, printed none
- AC5 — `P5` — printed one finding ending `never spells 'zz_unread' in quotes` and one naming `tools/govkit/no-such-reader.py` ending `does not exist`; with `zz_unread` set to `g.DOC_ONLY` only the second printed
- AC6 — `"$PY" -c` — the `ast` count of `check_descriptor_keys` calls in the body of `selfcheck` printed `1`, and `grep -n "descriptor keys: " tools/govkit/govkit.py` printed the note line
- AC7 — `git grep -n -E "requires_config_first|^delegate" -- 'tools/*.toml' 'tools/**/*.toml'` — printed nothing; the probe printed `doc`, `doc` and `{prefix}/check-kit-placeholders.py` for `DESCRIPTOR_KEYS[""]["why_two_ids"]`, `DESCRIPTOR_KEYS["optional"]["fallback"]` and `DESCRIPTOR_KEYS["files"]["placeholders"]`
- AC8 — `git grep -n '"needs-target"' -- tools/govkit/govkit.py` — printed nothing, and the three set comparisons printed `True` three times
- AC9 — `grep -n "DESCRIPTOR_KEYS" WIRE-INTO-PROJECT.md` — printed the descriptor-authoring paragraph's opening line, which names `govkit selfcheck` and `include`; `git grep -n -E "requires_config_first|delegate = " -- WIRE-INTO-PROJECT.md help` printed nothing
- AC10 — `git grep -n "gov:kit unattended@1.146" -- tools .claude` — printed nothing; the diff from the pass base adds `KIT_GOVKIT_VERSION = "1.15"`, `KIT_SETTINGS_MERGE_VERSION = "1.22"` and `KIT_UNATTENDED_VERSION=1.147`, one line each
- seen-red — `govkit selftest` — red `5513ab01a` — green `5513ab01a` — `check_descriptor_key_arms`, by direct check over a scratch gov copy without `memory/builds/`: with arm 3e's call cut from selfcheck the planted gov-copy key went unnamed, and one check failed
