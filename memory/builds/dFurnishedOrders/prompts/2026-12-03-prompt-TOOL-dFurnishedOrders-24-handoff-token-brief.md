**Serves:** journal TOOL-dFurnishedOrders-24
**Caused-by:** TOOL-dFurnishedOrders-24

# Brief: TOOL-dFurnishedOrders-24's hands-off bullet re-pointed at the checker's landed name

## The prompt

> Run a spec re-ground but do not resume any builds yet.

— the owner, 2026-12-03. The re-sweep after the fold batches found one hit the folds themselves created.

## The brief

### Goal

Revise TOOL-dFurnishedOrders-24 in place, one rev bump and one revision-log line, so that
`python tools/check-spec-tokens.py --spec <its path>` prints no hit for it on this branch.

### Items

1. The checker prints one `[handoff]` hit: the hands-off bullet to `TOOL-dFurnishedOrders-29` hands it the
   token `validate_return`, and unit 29's spec no longer names it. The fold of 2026-12-03 respelled unit 29's
   checker as `check_return`, the name `tools/roles/roles_lib.py#check_return` carries at HEAD. Respell the
   token in the bullet to match, and change nothing else in the bullet.
2. The status header keeps its status and every other cell: bump only `rev-<n>`. Add one line at the end of the
   revision log, in its existing form, naming this brief by its file stem.

### Acceptance

- `python tools/check-spec-tokens.py --spec <path>` prints no hit line naming TOOL-dFurnishedOrders-24.
- `git diff -- <path>` shows only the bullet's token, the status header's rev and the new revision-log line.

### Gates

memory hygiene · spec tokens (a spec's own names resolve)

### Non-goals

- No other spec, no commit, no stage, no index render, no record.
- No edit to unit 29's spec: its respelling stands.
