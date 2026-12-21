# TOOL-dEarlyVerdict-8 — acceptance ledger

**Serves:** log TOOL-dEarlyVerdict-8
**Caused-by:** TOOL-dEarlyVerdict-8

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon, whose `--suggest`
answered OK for `check_lander_mint`. Every observation below is the builder's pass-time probe of this
unit's own code on 2026-12-14, node d, from base `c199818c`. AC1 to AC5 ran through a scratch script
that imports `routed_commits` from `tools/memory-tree` with `resolve_store` replaced by the store-off
stand-in `run_selftest` uses, and builds six repositories with `build_fixture` and `set_fixture_conf`
over the bare-mint arm's four commits under `%TEMP%`, the mint's subject `mint: kit versions onto
upstream/main at 1234abcd` and `M` a 40-hex value opening `1234abcd`. The selftest's new arm beside
the bare-mint arm is the spec's `New arm:` and is owed its RED-first observation, the
`check_lander_mint` branch deleted, and its GREEN run at the close. AC6's WHOLE run of the leg is a
gate run the role refuses and is owed at the close.

**Evidences:** TOOL-dEarlyVerdict-8
- AC1 — `read_key_table` — `commit_trailers.read_key_table()[0]` held `Gov-Mint`, and `tomllib` over `tools/playbook/edges.toml` read the trailer keys ending `Red-fix`, `Commit-Checked`, `Gov-Mint`.
- AC2 — `check_lander_mint` — the mint carrying `Pass: none` and `Gov-Mint: M` exited 0 with `GATE_PUSH_BASE` unset, its WHOLE line carrying `1 lander mint(s)`; with `GATE_PUSH_BASE` at the spec commit it exited 0 and both the RANGE line and the `WHOLE beside RANGE` line carried `1 lander mint(s)`. With `check_lander_mint` replaced by a stand-in answering False, the same mint exited 1 listing `no unit id — names no unit`.
- AC3 — `check_lander_mint` — `Pass: none` alone exited 1 in both halves listing the mint `no unit id`; `Gov-Mint:` opening `abcd1234`, and `Gov-Mint: 1234abcd`, each exited 1 in both halves, no line saying `lander mint`.
- AC4 — `check_lander_mint` — the subject `chore: versions` with both trailers exited 1 listing `no unit id`, and `Pass: TOOL-tFix-9` with `Gov-Mint: M` exited 1 listing `TOOL-tFix-9 — no spec defines it at HEAD`, in both halves.
- AC5 — `read_routed_commits` — with `routed_commits.read_key_table` returning the floor keys, AC2's mint exited 1 listing `no unit id — names no unit`, and no `ValueError` and no refusal was raised.
- AC6 — `ROUTED_COMMIT_WAIVED` — `grep -c "c9e179d518d2" .memory-tree.conf` printed 1; `check_conf` over the real conf read 26 waived shas holding it; `read_routed_commits` over `-1 c9e179d5` read `Pass: none`, no `Gov-Mint:` value, a committer date after the 2026-10-09 cutoff and paths under `ROUTED_PATHS`, its attribution empty and `check_lander_mint` False, so the WHOLE half names it and the waiver excuses it. The leg's WHOLE run naming no `c9e179d5` line under FAILED is owed at the close.
- AC7 — `BACKLOG.md` — `grep -n Gov-Mint BACKLOG.md` in the build's folder printed one row, ask `TOOL-dEarlyVerdict-9`, naming `tools/push-main.sh`'s mint and carrying its `accept` clause (deviation-12).
- AC8 — `help/tags.md` — `grep -n "Gov-Mint" help/tags.md tools/memory-tree/README.md` printed two lines of `help/tags.md`, the value-only keys' sentence and the one after it, and the README's `routed_commits.py` row, each naming the key and the lander's mint.
