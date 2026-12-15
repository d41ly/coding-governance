**Serves:** journal TOOL-dLinkedLibrary-52
**Caused-by:** TOOL-dLinkedLibrary-52

# Divergence brief — TOOL-dLinkedLibrary-52, rev-10 against its builder's return

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-52.md` (rev-9) to rev-10 at the run
branch's head `ea5c25faa`, so its next build pass can build every open row inside a write set it names. The
builder of workflow run `wf_a35d8858-ec8` committed nothing and returned six divergences, each read-only against
`ea5c25faa`; the status stays `INPROGRESS`.

### Items

- **D1 — S31 and AC15, the first direction.** No leg of `tools/gate-legs.json` carries a `class.*` tag in its
  `tests`; every tag there is `feature.*`. 49 records (DERIVED, the builder's probe) under `memory/gotchas/` carry a `gate:` naming a manifest leg
  (DERIVED, the builder's probe at `ea5c25faa`), so "a class whose `gate:` leg's `tests` lacks `class.<name>` reds"
  reds all 49 on gov's own tree, and the legs are declared in `tools/*/kit.toml` descriptors outside the write set.
  Narrow S31, or name every descriptor it writes in section 4 Files touched; say which.
- **D2 — S30 and AC15.** S30's own predicate names 10 classes at `ea5c25faa`, and 5 carry neither `gate:` nor
  `partly-gated` (DERIVED, the builder's probe): `a-terminal-spec-named-by-a-pass-splits-the-waiver-joins`,
  `budget-row-not-remeasured-after-added-arms`, `check-format-grades-two-populations`,
  `hand-named-gate-list-green-while-the-bar-reds` and `observation-before-the-last-fold-of-the-same-commit`. Say
  whether "carries `gate:` or reads `partly-gated`" is a `--check` red or an observation, and, if a red, name the
  records it writes; `memory/gotchas/` records sit outside the write set.
- **D3 — S44 and AC20.** `help/reuse.md` says the two house-index listings are read from `.codebase-map.conf`, and
  `tools/codebase-map/README.md` names them; both go stale when S44 lands, and the charter's `[docs]` practice
  owes the help page. Name both in section 4 Files touched. gov's `.codebase-map.conf` declares neither key at
  `ea5c25faa`, and `policy.py get` prints a list one member per line, so an empty list prints nothing: name the value
  gov's `.governance/policy.toml` sets, or the catalogue default, that AC20 reads.
- **D4 — S26, S27 and S44, the reader.** `tools/memory-tree/tree_lib.py#read_policy_value` and
  `tools/codebase-map/house_index.py#read_policy_value` both refuse an answer that is not exactly one token, so a
  list key such as `memory.library-views` cannot be read through them as written. Say how a list key is read.
- **D5 — S16 and AC8, the ordinal.** A purely positional ordinal renumbers the second of two identical `---`
  paragraphs to the bare key once the first is ruled, and `tools/playbook/adopt_instructions.py#set_ruling` then
  refuses it as ruled already, which is AC8's own red. Give the rule that counts the ordinal.
- **D6 — AC23.** It cites "the hook's fixture", but `tools/hooks/annotations-read.test.sh` is outside the write set
  and carries no `New arm:` line. Name the suite in section 4 and give it a `New arm:` line, or re-word AC23 to a
  probe the pass can make.
- The builder found the other open rows (S1 to S3, S13 to S15, S17, S18, S21, S24, S29, S33 to S35, S37, S38, S42,
  S45, S47, S48 and S50 to S53) buildable as written; leave them, save where a fix above moves one.
- S7, S8 and AC4, and the ask rows of S6, S31 and S44, stay the main loop's at the merge: `memory/DECISIONS.md` and
  the authored backlog shards are shared mutable records no pass may claim
  (`doc.build-method#m6-passes-commits-parallelism`, `parallel-when-disjoint` clause 3). Say so where the spec
  assigns them.
- The spec sits at 48535 bytes against the 49152-byte ceiling (DERIVED, `wc -c` and
  `tools/memory-tree/check-memory-hygiene.sh` check 12). Narrow before you add. If D1 to D6 cannot fit under the
  ceiling, the split is a fork: settle it under the delegated mandate, name the rows each half takes in section 8,
  and say so in section 1 and section 9; the main loop runs `--rescope add`.
- A choice D1 to D6 leave open is a fork, written in section 8 and resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`. Cite every `file#symbol` by its full tracked path, write no numeric
  fact without an id, a path#symbol, PINNED or DERIVED on its line, and cite a build-method section by its `doc.`
  alias tag.
- List D1 to D6 and this brief in the section 9 rev-10 line.

### Acceptance

- Unit 52 is at rev-10; its section 9 rev-10 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-52` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this.
- Any spec but unit 52, save an Edges mirror the revision moves, named in the return.
