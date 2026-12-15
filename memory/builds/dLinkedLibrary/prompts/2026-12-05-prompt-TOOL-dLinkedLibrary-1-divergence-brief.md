**Serves:** journal TOOL-dLinkedLibrary-1
**Caused-by:** TOOL-dLinkedLibrary-1

# Revision brief — TOOL-dLinkedLibrary-1, the three divergences its build pass handed back

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-1.md` (rev-7, `245da113a`)
to rev-8 so its build pass can build it as written. The pass, workflow run `wf_17446d1f-3b0` at base
`74a659c33`, committed nothing and returned a divergence naming the three items below; it saved its draft of
both modules as a patch in the run's scratch directory. Fold each item, settle each fork under the delegated
mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and
record it as an §8 item RESOLVED (agent) with its fork record. The status stays `INPROGRESS`.

### Items

- **D1 — AC8's plant cannot reach `route`.** S8 refuses `route` unless `agree` passes, and S5 sets the pass at
  kappa 0.8. AC8's six-row plant, five rows agreed and one split, scores at most 0.7778 for every pair of
  `CLASSES` on the split row (DERIVED: the builder's probe of Cohen's kappa, the same that gives AC5's
  0.636), so the plant can only see `route` refused. Options the builder named: (a) the plant carries more
  agreed rows, so one split stays above the threshold; (b) the split row leaves AC8's plant and stays covered
  by `ratifies` and `owner-only`; (c) `route` settles a `revise` run's split rows as `awaiting the owner`,
  which changes S6's "No row moves until `agree` prints `pass`". Pick one, restate AC8 with labels whose
  kappa you compute and state DERIVED on its line, and keep S6 unless the pick moves it.
- **D2 — live `propose` refuses today.** `tools/playbook/instructions_edit.py#read_target` refuses a
  `--manifest` that names no kit id or `overlay`: the builder ran `instructions_edit.py propose add --manifest
  memory/map/features/x.reuse.toml …` at `74a659c33` and it printed `refused · --manifest … names no kit` and
  exited 2. S3, §4 "Rollout" ("Live at landing") and §5 say only that `accept` refuses on §8 F1's ask. State
  what `propose` does while F1's ask is open (refuse naming the ask, as the draft does, or write the record
  without an apply command), and make S3, §3 Edges, §5 and Rollout agree; AC3's stub-driven cases stand.
- **D3 — Files touched.** `memory/guides/SESSION-KICKOFF.md` lists `tools/memory-tree/check-memory-hygiene.sh`
  on its `watch:` line, so S10's edit owes the manifest's re-stamp, as TOOL-dLinkedLibrary-6's pass did. Add it.
- List D1 to D3 and this brief in the §9 rev-8 line. Cite code as `path#symbol` or blob-pinned, never a bare
  `path:line`. Write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line.

### Acceptance

- The spec is at rev-8, with a §9 line naming D1 to D3 and this brief. Every item is either folded or
  answered in §8.
- AC8's planted labels reach `pass` by the spec's own kappa arithmetic, stated DERIVED.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-1` admits it.

### Gates

Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD:
`python tools/check-spec-tokens.py` for the spec's own names. A fork mark reads
`RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code span, followed on its item by
`options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. This is a spec revision; the builder runs after it.
- Any other spec.
- Re-opening a resolved fork beyond what D1 to D3 move.
