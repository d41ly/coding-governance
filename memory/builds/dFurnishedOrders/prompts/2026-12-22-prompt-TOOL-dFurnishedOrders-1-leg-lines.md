# Leg lines: the gate legs ten unbuilt specs name files for and do not list

**Serves:** research TOOL-dFurnishedOrders-1
**Caused-by:** TOOL-dFurnishedOrders-1

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. `--dispatch` refused unit TOOL-dFurnishedOrders-1 because the spec-token checker reds its section 7, and the same check over every unbuilt spec found the other nine.

## The brief

### Goal

Add to the section 7 leg line of each spec listed here the gate leg its files touched already trip:

- `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-1.md` gains `govkit selftest`, because section 4 names `AGENTS.md`
- `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-6.md` gains `adopt instructions selftest`, because section 4 names `tools/govkit/registry.toml`
- `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-11.md` gains `govkit selftest` and `drift-audit selftest`, because section 4 names `tools/lib/legacy_ledger.py` and `tools/memory-tree/legacy_ledger.py`
- `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-29.md` gains `adopt instructions selftest`, because section 4 names `tools/govkit/registry.toml`
- `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-37.md` gains `adopt instructions selftest`, because section 4 names `tools/govkit/registry.toml`
- `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-39.md` gains `govkit selftest`, because section 4 names `tools/run-gates/regen.py`
- `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-46.md` gains `adopt instructions selftest`, because section 4 names `tools/govkit/registry.toml`
- `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-48.md` gains `adopt instructions selftest`, because section 4 names `tools/govkit/registry.toml`
- `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-50.md` gains `adopt instructions selftest`, because section 4 names `tools/govkit/registry.toml`
- `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-58.md` gains `adopt instructions selftest`, because section 4 names `tools/govkit/registry.toml`

### Items

1. Add only the named leg to the leg line of section 7, in the line's own form. No other section, criterion, estimate or `New arm:` line changes.
2. One rev bump and one revision-log line for each spec, saying which leg was added and which file trips it. The status word stays as it is.
3. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.
4. Edit the ten listed spec files only, commit nothing and render no index: the main loop does both.
5. Another spec writer folds unit TOOL-dFurnishedOrders-4's records into its own spec in this tree at the same time: leave that spec alone.

### Acceptance

`python tools/check-spec-tokens.py --spec <path>` exits 0 for each of the ten specs, or the spec is returned under `refused` with the line that shows why.

### Gates

The spec-token check of the acceptance, over each spec. The bar runs once, at the close.

### Non-goals

No code, no design change, and no spec outside the ten.

### Limitations

Items 4 and 5.
