# TOOL-aMendedHold-1 — the suite-grants pocket is a registered record kind

**Status:** CLOSED · rev-1 · 2026-12-02 · node a · Tier-1 · base 41554698 · streams tooling · order 1 · closes TOOL-aMendedHold-1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-build-TOOL-aMendedHold-1-alone-base-lines.md](../build/2026-12-02-build-TOOL-aMendedHold-1-alone-base-lines.md) | research | — |
| [2026-12-02-build-TOOL-aMendedHold-1-alone-base.tsv](../build/2026-12-02-build-TOOL-aMendedHold-1-alone-base.tsv) | research | — |
| [2026-12-02-build-TOOL-aMendedHold-1-alone-fix.tsv](../build/2026-12-02-build-TOOL-aMendedHold-1-alone-fix.tsv) | research | — |
| [2026-12-02-build-TOOL-aMendedHold-1-alone.py](../build/2026-12-02-build-TOOL-aMendedHold-1-alone.py) | research | — |
| [2026-12-03-build-TOOL-aMendedHold-1-owner-decisions.md](../build/2026-12-03-build-TOOL-aMendedHold-1-owner-decisions.md) | research | — |
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

`tools/memory-tree/record-kinds.toml` gains one witness row whose home is
`<git-common-dir>/suite-grants/*`. The leg `record-kinds` then no longer reds on the directory the
slow-suite opt-in hook writes, which is the leg's one unmatched pocket at the base.

## 2. Scope (IN)

- **S1** — One `[[record-kind]]` row, `suite-grants`, appended after the `return-check` row of
  `tools/memory-tree/record-kinds.toml`, in the shape of the common-dir witness rows. Observed by
  AC1 and AC3.
- **S2** — The `gen:record-kinds` region of `tools/memory-tree/HYGIENE.template.md` re-rendered by
  `record_kinds.py --write`, and the same region carried byte for byte into the dogfood copy
  `memory/HYGIENE.md`. Observed by AC2.

## 3. Non-goals (OUT)

- `tools/hooks/scratch-guard.js`, `tools/lib/suite-grant.sh` and `tools/lib/suite_grant.py`: where
  a grant is written and how it is read do not move.
- `GIT_OWN` in `tools/memory-tree/record_kinds.py`, and the pocket arm itself. The arm is right and
  is not edited.
- Any other row of the registry.
- A suite arm. The pocket arm's `pocket-stray` and `pocket-registered` plants already exist.
- Writing, reading for content, or deleting a grant file. The probe in AC1 lists the directory's
  name and never opens it.

## 4. Design

### The cause, and where the defect sits

The defect is in the product code, not in a suite: the leg is a checker run over the live tree and
it has no fixture.

`tools/hooks/scratch-guard.js#writeSuiteGrant` creates `<common dir>/suite-grants/` and appends one
line to `<session id>.tsv` there when an owner prompt carries the opt-in phrase. That writer landed
in commit `6076f42ea` (TOOL-aWarnedSuite-2) and its design is TOOL-aWarnedSuite-1. Neither unit
added a registry row for the new common-dir family.
`tools/memory-tree/record_kinds.py#check_pockets` reds every top-level entry of the common dir that
is not one of `GIT_OWN` and that no row's `<git-common-dir>/` home matches on its first segment.
The directory exists on a node only after an owner has typed the phrase there, which is why the red
appeared on node `a` and was not seen at landing.

The red read at the base, by the probe AC1 names, on 2026-12-02:

```text
pocket · suite-grants · no row
pocket · 84 entries of C:/projects/coding-governance/.git · 14 git's own · 69 matched · 1 unmatched
```

The arm's own message names the remedy: register the family as a witness row. Registering is the
declaration the registry exists to hold, and it is what commits `012184600` and `9b1f1a115` did for
`push-main-active` and `return-check`. It is not an exemption: the entry moves from unmatched to
matched by a row that the same leg then grades, and the registry's row count rises by one.

### The row

```toml
[[record-kind]]
name = "suite-grants"
tag = "record.suite-grants"
layer = "layer.runtime"
home = "<git-common-dir>/suite-grants/*"
id-rule = ""
schema = { form = "generated", fields = [] }
writer = "scratch-guard.js"
readers = []
readers-none = "a grant is read by check_suite_grant in a slow suite's opt-in block, never filled into a work order"
lifecycle = "out"
check = "record-kinds"
purpose = { text = "a session's slow-suite opt-in grants, one line per owner prompt, read by check_suite_grant", source = "help/slow-suites.md:34" }
```

Each cell is derived, not chosen:

| Cell | Value | Read from |
|---|---|---|
| `home` | `<git-common-dir>/suite-grants/*` | `tools/hooks/scratch-guard.js#writeSuiteGrant` joins the common dir, `SUITE_GRANT_DIR` and `<session id>.tsv` |
| `layer` | `layer.runtime` | `tools/hooks/kit.toml@HEAD:5`, and the `hook-state` row, whose writer is the same file |
| `schema.form` | `generated` | the hook alone writes the file; `return-check` and `lander-marker` use the same form |
| `writer` | `scratch-guard.js` | the `hook-state` row spells the same writer by its basename |
| `readers`, `lifecycle`, `check` | as above | the `return-check` row at the tail of the registry |
| `readers-none` | as above | `tools/lib/suite-grant.sh#check_suite_grant` reads the file, and the hook never reads it back, so the sibling rows' sentence would be false here |
| `purpose` | text, cited | `help/slow-suites.md@1b5218ba:34` states what the file holds |

The purpose is a text with a `<path>:<line>` source, which
`tools/memory-tree/record_kinds.py#check_purpose_cell` admits. It is not `pending`, so the
`purposes pending` count does not grow. It is not `source = "owner"`, because the owner gave no
purpose text. The text is 90 bytes, PINNED and measured 2026-12-02, under `PURPOSE_BYTES` of 120.

The builder hand-appends the row and then runs `record_kinds.py --write`, which re-renders the
template region. The region's count line moves from `59 kinds · 29 purposes pending` to
`60 kinds · 29 purposes pending`, DERIVED by `--write` from the registry. The region is then copied
into `memory/HYGIENE.md`; the two regions are byte-equal at the base. `record_kinds.py new` is not
used, because it writes `purpose.source = "owner"`.

### Files touched (estimate)

- `tools/memory-tree/record-kinds.toml`
- `tools/memory-tree/HYGIENE.template.md`
- `memory/HYGIENE.md`

### Alternatives rejected

- Adding `suite-grants` to `GIT_OWN`: the entry is not git's, and that list is the arm's skip
  list, so the leg would check less.
- Adding the glob to the `hook-state` row's home list: that row's `readers-none` says its writer
  reads it, which is false for a grant, and its purpose pends.
- Moving the grant file out of the common dir: the common dir is what lets a grant reach every
  worktree and subagent of a session (`help/slow-suites.md`), and the move would edit the grant
  mechanism this build may not route around.
- `purpose = { pending = "TOOL-dTotalRecall-110" }`, as most witness rows carry: it grows a pending
  population, and a tracked line already states the purpose.

## 5. Acceptance criteria

- **AC1** — When `python -c "import pathlib,sys,tomllib; sys.path.insert(0,'tools/memory-tree'); import record_kinds as rk; rows=tomllib.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))['record-kind']; l,r=rk.check_pockets('.',rows); print(chr(10).join([x for x in l if 'suite-grants' in x or 'entries of' in x]+r))" tools/memory-tree/record-kinds.toml`
  runs at the repo root, it prints `pocket · suite-grants · suite-grants` and `0 unmatched`, and no
  line opening `pocket suite-grants: no row`.
  Red when: the row is absent or its home's first segment is misspelled, so it prints
  `pocket · suite-grants · no row` and `1 unmatched`, observed 2026-12-02 at `41554698`.
  fixture: the common dir of node `a` holds the directory today. A role agent cannot plant one,
  since `scratch-guard.js` refuses a write to a `suite-grants/` path.
- **AC2** — When `python tools/memory-tree/record_kinds.py --write` runs and then
  `git diff --exit-code -- tools/memory-tree/HYGIENE.template.md` runs against the builder's staged
  tree, the diff exits 0. When
  `grep -c 'record.suite-grants' tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md` runs, it
  prints 1 for each file, and both files carry `60 kinds · 29 purposes pending`.
  Red when: the region is not re-rendered, or the dogfood copy is not carried, so the diff exits 1
  or a count prints 0.
  figure: 60 and 29 are DERIVED by `--write` from the registry; a row landing first moves both.
- **AC3** — When `grep -c '^\[\[record-kind\]\]' tools/memory-tree/record-kinds.toml` runs, it
  prints 60, and `git diff 41554698 -- tools/memory-tree/record-kinds.toml` holds no removed line.
  Red when: a row is dropped or edited to make room, so the count is below 60 or the diff carries a
  `-` line.
  figure: 59 at the base is PINNED, measured 2026-12-02; 60 is that plus this row.

## 6. Gates

The main loop, not a pass, runs the leg alone: `python tools/memory-tree/record_kinds.py --check`
exits 1 at `41554698` and 0 at the fix commit, and its count line opens `record-kinds: 60 rows`
where the base printed 59. Both readings land in a record under `build/`. The leg
`recall floor arms` is red at the base for a cause TOOL-aMendedHold-12 owns.

`record-kinds` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-02 · initial draft.

## 9. Reuse audit

`tools/codebase-map/reuse_lookup.py "register a common git dir pocket as a record-kind witness row"`
ranked name-token neighbours only and named no seam for this. The seam is the common-dir witness
rows of `tools/memory-tree/record-kinds.toml`, which the pocket arm's refusal names as the remedy:
`hook-state`, `lander-marker` and `return-check`. The row copies their cells, and the pocket arm
needs no change. The precedent spec is TOOL-aIndexedAnchor-4. No existing seam fits a wider change,
and none is made.

Recall terms used: record-kinds pocket witness row common-dir suite-grants review-join script-views empty population fixture
