# TOOL-aStraightErrand-3 — acceptance ledger

**Serves:** log TOOL-aStraightErrand-3
**Caused-by:** TOOL-aStraightErrand-3

The builder's observations at 72e9ad4671, in a fixture clone. No suite ran.

**Evidences:** TOOL-aStraightErrand-3
- AC1 — `prepare-commit-msg` — with the option, `Gov-Session:` stands above `Pass:` and the charter's trailer is last; with `--where start` cut from the hook copy, `Gov-Session:` is last
- AC2 — `prepare-commit-msg` — over a message with no trailer the line stands in a block of its own; a message already carrying a `Gov-*` trailer is unchanged byte for byte
- AC3 — `help/runtime.md` — the hook's bullet says the lines go ahead of the message's other trailers, so the charter's stays the last line
- seen-red — `commit-keys selftest` — red `62acdee9b0` — green `62acdee9b0` — the option `--where start` cut from the hook, then restored; the `hooks` plant failed with the session trailer last, and 11 of 11 plants held after
