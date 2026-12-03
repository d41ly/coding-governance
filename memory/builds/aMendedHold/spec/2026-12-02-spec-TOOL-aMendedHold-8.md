# TOOL-aMendedHold-8 — the edge resolver derives its namespace state on a connection its caller supplied

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 7

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `tags bundle selftest` fails alone at 41554698 on one of its 15 rows, the plant
`bundle-dangling-target`, which dies on `KeyError: 'armed'` inside the edge resolver. The resolver
reads a namespace state that only its own lazy open sets, and the tag bundle hands it an open
connection. The resolver changes to derive that state whoever opened the connection.

## 2. Scope (IN)

- **S1** — `tools/playbook/edge_grammar.py#read_tag_rows` derives the namespace state whenever the
  resolve context holds none, whether the context's connection was opened there or supplied by the
  caller. Observed by AC1.
- **S2** — `tools/playbook/edge_grammar.py#build_resolve_context` returns a context that names the
  state as absent, so the read in `resolve_edge` cannot miss its key. Observed by AC1.
- **S3** — Every other plant of the leg reads as it does at the base, and the leg is green alone at
  the fix commit with its 15 rows (PINNED). Observed by AC2 and AC3.

## 3. Non-goals (OUT)

- No edit to `tools/playbook/tag_bundle.py`: neither its two call sites nor the plant, its
  expected exit or its expected line in `SELFTEST_ROWS`.
- No change to what `resolve_edge` answers for any target. The `unarmed` answer for a registered
  namespace that defines no tag, and the red for a tag no row holds, keep their words.
- No new plant and no new selftest row. The row that is red at the base is the regression arm.
- No change to `tools/playbook/tag_index.py`.

## 4. Design

### The reading, diagnosed

The plant writes one edge, `instructs=practice.nosuch`, and runs `check --only target-resolves`. It
wants exit 1 and a line naming `memory/notes/site.md:1` and the target
(`tools/playbook/tag_bundle.py#run_bundle_plant`). The check runs
`tools/playbook/tag_bundle.py#run_edge_arm`, which builds a resolve context and then stores the
caller's open index connection in it (`tools/playbook/tag_bundle.py@ef9b3776:217` and `:218`).

`edge_grammar.py#read_tag_rows` opens the index, loads the view and sets `rc["armed"]` inside one
guard, `if rc["con"] is None` (`tools/playbook/edge_grammar.py@f4aacc27:636` to `:640`). With a
supplied connection the guard is false, so the key is never set. `edge_grammar.py#resolve_edge`
reads `rc["armed"]` only when a tag target resolves to no row
(`tools/playbook/edge_grammar.py@f4aacc27:662`), which is the dangling case and no other. A probe
of the plant alone on 2026-12-02 printed that traceback, ending at line 662.

The read arrived with commit 289db6c05, TOOL-dTotalRecall-114 S27, which added the `unarmed`
answer for an empty namespace. The supplied connection is older: commit dc84ea200,
PLAY-dOrderedCharter-25. The later unit set the new key on one of the two ways a context gets its
connection.

### Product or suite

The defect is in the product code. The plant states the contract correctly: a dangling tag target
is one red line and exit 1. Outside the fixture the same path serves the `check --only
target-resolves` arm of `tools/playbook/gov_tag.py#run_kit_verb`, so a real tree holding one
dangling tag target gets a traceback where it is owed a red line. The second call site,
`tools/playbook/tag_bundle.py#read_bundle_rows`, supplies a connection the same way
(`tools/playbook/tag_bundle.py@ef9b3776:84` and `:85`), and is spared only because it resolves
targets that name a tag it has already found.

### The fix

`build_resolve_context` gains the key `armed`, holding `None`. `read_tag_rows` keeps its lazy open
for a context with no connection, and derives the state through
`tools/playbook/tag_index.py#derive_namespace_state` whenever `rc["armed"]` is `None`, from the
context `tools/playbook/tag_index.py#derive_context` returns for `rc["root"]` and `rc["ns_path"]`.
One derivation serves both branches, so the lazy path calls `derive_context` once, as it does now.
The fix sits in the one function both call sites route through, and `tag_bundle.py` is untouched.

A supplied connection must have its view loaded, since the state is counted over the served view.
Both call sites hand over the connection `gov_tag.py#run_kit_verb` opened and loaded, as the
comment at `tools/playbook/tag_bundle.py@ef9b3776:85` says.

A probe on 2026-12-02 wrapped `read_tag_rows` with that derivation, in a scratch script and with no
edit to the tree, and ran three plants. `bundle-dangling-target` exited 1 and printed the line the
selftest row wants. `bundle-unregistered-type` exited 1 and `bundle-manifest` exited 0, each with
its base line.

`tools/playbook/edge_grammar.py` ships as an engine file of the kit `playbook-render`. Whether an
engine edit of this size owes a move of `KIT_PLAYBOOK_RENDER_VERSION` is UNVERIFIED here; the pass
legs after the commit answer it, and the builder moves the constant only where a leg names it.

No page under `help/` changes: the fix restores the red line the check already documents.

### Alternatives rejected

- Setting `rc["armed"]` at the two call sites in `tag_bundle.py`. That is two copies of one
  derivation, and the next caller that supplies a connection meets the same `KeyError`.
- Reading the key with a default in `resolve_edge`. A missing state would then read as armed, and
  a namespace that defines no tag would answer red where `unarmed` is its contract.

### Files touched (estimate)

- `tools/playbook/edge_grammar.py`

## 5. Acceptance criteria

- **AC1** — When `python tools/playbook/gov_tag.py --fixture --plant bundle-dangling-target` runs,
  it exits 1, prints no `Traceback`, and prints the line ending `target-resolves: rc=1, named
  memory/notes/site.md:1 and instructs=practice.nosuch; with instructs=practice.land: rc=0`.
  Red when: the state is still set only under the lazy open, so the plant dies on `KeyError:
  'armed'`, the base reading.
  - `cost:` under two minutes; the plant builds a throwaway repository and its index.
- **AC2** — When the same command runs with `--plant bundle-unregistered-type` and then with
  `--plant bundle-manifest`, the first exits 1 with its `type-registered: rc=1` line and the second
  exits 0 with its `cites equal to refs` line.
  Red when: the edit disturbs the lazy open or the supplied connection for a target that resolves.
- **AC3** — When the leg `tags bundle selftest` runs alone, it exits 1 at 41554698 and 0 at the fix
  commit, and its last line at the fix commit reads `PASS — the tag plants, 15 rows`.
  Red when: any of the 15 rows (PINNED) reads a different exit or lacks its line.
  - `permission:` the main loop runs the leg; a role agent runs no suite.
  - `figure:` DERIVED, the row count is read from the leg's own last line; the base printed
    `1 of 15`.

## 6. Gates

`tags bundle selftest` · `policy fixtures` · `lexicon naming predicates`

The main loop observes the first leg red at the base and green at the fix commit, alone, and
records both readings under `build/`. This unit adds no arm: the row `bundle-dangling-target` of
`SELFTEST_ROWS` is red at the base and is the regression arm.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-02 · initial draft.

## 9. Reuse audit

The seam is `tools/playbook/edge_grammar.py#read_tag_rows`, the one function every resolve of a tag
target routes through, and `tools/playbook/tag_index.py#derive_namespace_state`, which already
computes the state. `tools/codebase-map/reuse_lookup.py` was asked "resolve an edge target against
the tag index with a caller-supplied connection" and ranked `load_index` and `derive_index_path` of
`tools/playbook/tag_index.py`; neither holds the state, so no second seam fits. Recall returned the
TOOL-dTotalRecall-114 spec's S27 passage, which shows the state written after `load_view` only.

Recall terms used: resolve_edge armed namespace unarmed tag index bundle target-resolves
edge_grammar build_resolve_context derive_namespace_state dangling
