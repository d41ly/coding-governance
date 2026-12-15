**Serves:** journal TOOL-dLinkedLibrary-53
**Caused-by:** TOOL-dLinkedLibrary-53

# Revision brief — TOOL-dLinkedLibrary-53, rev-5 against the passes that built or moved its observed rows

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-53.md` (rev-4) to rev-5 at the run
branch's head `e550e0966`, so its build pass builds only the gaps still open and observes each row against the tree
as it now stands. The status stays `DEFERRED`.

### Items

- **B1 — what already holds.** S5: `tools/memory-tree/marker-words.toml` holds the `legacy` row
  (TOOL-dLinkedLibrary-23, `213b6ea27`), and the `marker` row of `namespaces.toml` holds no `legacy` member, as the
  main loop observed when it retired TOOL-dLinkedLibrary-40 (`51efd6fa8`). S7: TOOL-dLinkedLibrary-5 is CLOSED at
  rev-5 and its section 7 leg line already carries `policy fixtures`, so S7's rev bump is owed by nobody. Restate
  both as observations kept, not builds.
- **B2 — S6 names a file that moved, and a class wider than its list.** `tools/dead-path-waivers.txt` does not
  exist; the waivers live in `memory/project/dead-path-waivers.txt`, which `tools/check-dead-paths.sh` reads.
  `bash tools/check-dead-paths.sh` exits 1 at `e550e0966`, and every carrier it names spells a basename
  TOOL-dLinkedLibrary-3 took out of the tree: the step program `tools/govkit/steps/retire_reuse_lookup.py`, the
  receipt fixture, `tools/govkit/registry.toml`, `help/reuse.md`, and also `tools/codebase-map/kit.toml`,
  `.governance/install.json`, `tools/memory-tree/check-memory-hygiene.sh`, its `.test.sh`,
  `tools/memory-tree/record-kinds.toml` and `tools/memory-tree/HYGIENE.template.md`, which S6's list omits (the
  carriers and their hit counts are DERIVED by that run). Re-run it, gate the class rather than the instance: each
  carrier the check names either keeps the name for a stated reason, with a waiver row, or is repointed at what
  replaced the file, and S6's criterion is that run exiting 0. The `WIRE-INTO-PROJECT.md` lines S6 cites by number no
  longer hold the harness files: find the passage by content, or drop the clause if none remains.
- **B3 — S8 is open.** `.gitattributes` holds no line for `memory/project/code-purpose-pending.txt` or
  `memory/project/code-purposes.tsv`.
- **B4 — S11 needs its observation re-checked.** `memory/guides/UNATTENDED-PROTOCOL.md` is larger than its row in
  `tools/template-size-highwater.txt` (both DERIVED: `wc -c` and the row), while `bash tools/check-template-size.sh`
  prints OK naming only the charter template. Read what that check measures for the guide before keeping S11's
  criterion, and say which it is.
- S1 to S4, S9 and S10 are observations: re-check each against `e550e0966` and keep, narrow or drop it, and keep F3's
  resolution as written.
- Update Files touched from B2 to B4. If B1 to B4 leave nothing to build, settle retirement as a fork under the
  delegated mandate and say so in section 1 and section 9: the main loop runs `--rescope`.
- Keep the spec under the hygiene size warning: tighten prose you touch rather than add beside it.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated)`.
- List B1 to B4 and this brief in the section 9 rev-5 line, with any Edges mirror moved.

### Acceptance

- Unit 53 is at rev-5; its section 9 rev-5 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-53` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above, save the read-only `tools/check-dead-paths.sh` and
`tools/check-template-size.sh` runs B2 and B4 name.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 53, save an Edges mirror the revision moves, named in the return.
