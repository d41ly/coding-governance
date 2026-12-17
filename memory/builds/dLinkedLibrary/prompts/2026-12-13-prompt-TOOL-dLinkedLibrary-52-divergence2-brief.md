**Serves:** journal TOOL-dLinkedLibrary-52
**Caused-by:** TOOL-dLinkedLibrary-52

# Divergence brief — TOOL-dLinkedLibrary-52, rev-11 against its second builder's return

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-52.md` (rev-10) to rev-11 at the run
branch's head `40c5ecf00`, so its next build pass can build every open row without a write the policy-file guard
refuses. The builder of workflow run `wf_33ee177d-32d` committed nothing and returned one divergence; the status
stays `INPROGRESS`.

### Items

- **E1 — S26, S27, AC13 and AC14: gov's policy value is the owner's.** S26 and S27 say gov's
  `.governance/policy.toml` sets `memory.library-views` and `gotchas.fields`. `tools/hooks/scratch-guard.js` refuses
  every tool write to that file; its door is `tools/loop/policy_edit.py` `set`, at the owner's terminal or on a live
  run's branch where the landed `policy-file.guard` is `agents-with-reason` or `agents-within-mandate`.
  `python tools/policy/policy.py get policy-file.guard --explain` reads `owner-only`, the catalogue default, so
  `policy_edit.py set` printed "not proven … nothing written" on the pass branch. Dropping the conf keys without gov's
  value switches gov's three library views off and stops `gotchas.py` requiring its fields, a regression.
  `policy.py get` also reads the landed revision, so AC13 and AC14 as written cannot observe a value at the pass tip.
- The builder named three options: (a) the owner sets both values before the merge, an owner turn this run cannot
  take; (b) the readers keep the conf keys as a fallback, which section 8 F3 vetoed; (c) gov's value becomes the
  catalogue default, which turns the views on for adopters whose `LIBRARY_VIEWS` ships blank. The main loop's
  recommendation is a fourth: (d) S26, S27, AC13 and AC13's half of AC14 leave this unit as HELD rows, with
  `.memory-tree.conf` and its example unchanged and `tools/memory-tree/tree_lib.py#read_policy_value`'s `many=True`
  arm leaving with them when no row left in this unit reads a list through it. The owner ask they hold names the two
  `policy_edit.py set` lines and the conf-line deletion that follows them, filed by the main loop at the merge
  beside the ask rows of S6, S31 and S44. Settle it as fork F12 under the delegated mandate, and say which BACKLOG
  shard takes the ask.
- AC14's other half, S29's `kind: note` refusal naming `kind: class` alone, stays; re-word AC14 to that half alone.
- Section 4 Files touched drops `.governance/policy.toml` and `.governance/policy.json`, and every other path only
  S26 or S27 wrote. Say in the return which paths left.
- The builder found every other open row buildable as written and its plants held: S1 to S3, S13 to S18, S21, S24,
  the `many=True` reader in the codebase-map kit, and the catalogue rows. Leave them, save where E1 moves one.
- The spec is at 49056 bytes against the 49152-byte ceiling (DERIVED, `wc -c` and
  `tools/memory-tree/check-memory-hygiene.sh` check 12). E1 removes text; add no row.
- A choice E1 leaves open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`. Cite every `file#symbol` by its full tracked path, write no numeric
  fact without an id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.`
  alias tag.
- List E1 and this brief in the section 9 rev-11 line.

### Acceptance

- Unit 52 is at rev-11; its section 9 rev-11 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-52` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this.
- `.governance/policy.toml`: the owner's.
- Any spec but unit 52.
