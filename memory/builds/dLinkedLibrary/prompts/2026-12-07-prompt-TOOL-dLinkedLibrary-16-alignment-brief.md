**Serves:** journal TOOL-dLinkedLibrary-16
**Caused-by:** TOOL-dLinkedLibrary-16

# Alignment brief — TOOL-dLinkedLibrary-16, revised to rev-7 against unit 14's rev-5 paths and the head

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-16.md` (rev-6) to rev-7 so its build pass
can build it as written against the tree at the run branch's head `b1301b392`. Since its rev-6, `TOOL-dLinkedLibrary-14`
moved to rev-5, which places `gov_code.py` in the playbook kit. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as a
section 8 item RESOLVED (agent) with its options line. F3 is the owner's (2026-11-05): keep its pick, (b), and move
only what a path change moves. The status stays `DEFERRED`.

### Items

- **R1 — unit 14's paths and verbs.** Unit 14 rev-5 creates `tools/playbook/gov_code.py`. Re-read that spec's S-items
  for the functions and verbs S3 calls (`derive_callers`, `derive_callees`, `derive_tests`, and the `callers`,
  `tests` and any `callees` verb), and restate the Edges bullet, S3 and F4's reading to what unit 14 now specs,
  each by full path and symbol.
- **R2 — the requires_if rows.** F3's two declared rows name the kits `replay_scorer.py` reads in process. With
  `gov_code.py` in the playbook kit, re-derive which kit each row names from `tools/workflows/kit.toml` and the
  `requires_if` grammar `tools/govkit/govkit.py` grades, and restate S3 and Files touched to it.
- **R3 — the factory and the transcript readers.** Re-verify the scorer factory's TOOL-dFairHearing units, and
  `measure_existence_searches` and `read_transcript_calls` of TOOL-dTotalRecall-17, at the head by full path and
  symbol; a precondition that is not built at the head is a divergence, named.
- Re-verify every other claim the spec makes about current code at the run branch's head and cite it as `path#symbol`;
  a claim that no longer holds is an R item of its own, named in the revision line. Every bare `path:line` cite is
  re-spelled as a path with a symbol or a section, or blob-pinned, and a section sign before a digit is spelled by
  name. Leave every `KIT_*_VERSION` constant and `gov:kit` marker to the lander. Keep `memory/map/generated/` outputs
  out of Files touched, the pass running their generator. Check every Files touched path against the `watch:` list
  of `memory/guides/SESSION-KICKOFF.md`; a watched path owes that manifest's re-stamp, named in Files touched.
  Re-derive the section 7 leg line from the paths left, and name each hand-off change to the units its Edges block
  lists in the revision line.
- Write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line, and cite every `file#symbol` by
  its full tracked path.
- List the items and this brief in the section 9 rev-7 line.

### Acceptance

- Unit 16 is at rev-7 with every item folded; its section 9 rev-7 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-16` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 16.
