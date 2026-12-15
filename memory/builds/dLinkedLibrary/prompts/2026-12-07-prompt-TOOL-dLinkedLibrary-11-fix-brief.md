**Serves:** journal TOOL-dLinkedLibrary-11
**Caused-by:** TOOL-dLinkedLibrary-11

# Fix brief — TOOL-dLinkedLibrary-11, after pass-legs

You fix ONE unit's pass-leg reds; the spec is the contract and this brief names only the reds the main loop measured.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Turn the product red that `pass-legs.sh --base 9bca85ec5` recorded over TOOL-dLinkedLibrary-11's pass (merged at
`de531c465`) green, in the run's own tree, with no change to any section 6 criterion's verdict.

### Items

- **F1 — `docs`: three page commands UNROWED.** `help/annotations.md` shows
  `python <prefix>/memory-tree/legacy_ledger.py seed --population <name>` twice, under "Seed both homes once", and
  `python tools/lib/legacy_ledger.py carry <population>` once, under the rename paragraph; neither entrypoint has a
  `[[usage]]` verb row in `tools/govkit/usage.toml`, so `tools/govkit/docs_leg.py#read_docs_state` reports
  `UNROWED` for each. Add one `[[usage]]` verb row per verb the page shows, `seed` on the adopter copy
  `{prefix}/memory-tree/legacy_ledger.py` and `carry` on gov's canonical `{prefix}/lib/legacy_ledger.py`, each
  `flags` list read from that file's own argument parsing, never typed from this brief. A row is graded once it
  exists, so anchor each row exactly once on `help/annotations.md`, with the fingerprint `docs_leg.py` derives, in
  the `<!-- usage: … -->` form the other pages use; anchor neither anywhere else and add no
  `memory/project/docs-undocumented.txt` row.
- The records red of the same run (the frozen handoff log's and the spec's figure "section 7 legs") is the main
  loop's, widened in `2026-12-07-build-TOOL-dLinkedLibrary-11-widen-15`; leave it.

### Acceptance

- `python tools/govkit/docs_leg.py` prints no `UNROWED`, `UNDOCUMENTED`, `TWICE`, `ORPHAN` or `STALE` line naming
  `legacy_ledger.py`, and every page command on `help/annotations.md` is tested against a row.
- One commit, its subject naming `TOOL-dLinkedLibrary-11`, its FINAL trailer block `Pass: TOOL-dLinkedLibrary-11`
  beside `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`. Stage explicit paths only.

### Gates

Run no full bar. Run only the command under Acceptance, a probe of this change. Give `git commit` a 600000 ms tool
timeout. The main loop declared the write set in `--dispatch` before your spawn.

### Non-goals

- Any other leg, any record under `memory/builds/`, and any file outside the dispatch's write set.
