# Leg line: the answered-call suite's leg, which four unbuilt specs name files for and do not list

**Serves:** research TOOL-dFurnishedOrders-23
**Caused-by:** TOOL-dFurnishedOrders-6

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. `--dispatch` refused unit TOOL-dFurnishedOrders-23 because the spec-token checker reds its section 7, and the same check over every unbuilt spec found the other three.

## The brief

### Goal

Add `answered-calls self-test` to the section 7 leg line of each spec listed here. Unit TOOL-dFurnishedOrders-6 built that leg, and each spec's files touched trip its guard:

- `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-23.md`, because section 4 names `tools/roles/answered-calls.js`
- `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-29.md`, because section 4 names `tools/roles/answered-calls.js`
- `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-32.md`, because section 4 names `tools/roles/answered-calls.js`
- `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-37.md`, because section 4 names `tools/roles/spawn-guard.js`

### Items

1. Add only that leg to the leg line of section 7, in the line's own form. Where the paragraph below the line says the leg is not in the manifest and is named in prose, drop that paragraph or keep only the part still true: the leg is in `tools/gate-legs.json` now. No other section, criterion, estimate or `New arm:` line changes.
2. One rev bump and one revision-log line for each spec, saying which leg was added and which file trips it. The status word stays as it is.
3. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers.
4. Edit the four listed spec files only, commit nothing and render no index: the main loop does both.
5. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

`python tools/check-spec-tokens.py --spec <path>` exits 0 for each of the four specs, or the spec is returned under `refused` with the line that shows why.

### Gates

The spec-token check of the acceptance, over each spec. The bar runs once, at the close.

### Non-goals

No code, no design change, and no spec outside the four.

### Limitations

Items 4 and 5.
