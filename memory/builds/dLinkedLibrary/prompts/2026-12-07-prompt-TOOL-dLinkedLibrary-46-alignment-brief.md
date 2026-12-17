**Serves:** journal TOOL-dLinkedLibrary-46
**Caused-by:** TOOL-dLinkedLibrary-46

# Alignment brief — TOOL-dLinkedLibrary-46, revised to rev-5 against units 14, 15 and 21 as specced and landed

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-46.md` (rev-4) to rev-5 so its build pass
can build it as written against the tree at the run branch's head `b1301b392`. Since its rev-4, `TOOL-dLinkedLibrary-21`
closed (merged at `e4651fef9`), `TOOL-dLinkedLibrary-14` moved to rev-5 and `TOOL-dLinkedLibrary-15` to rev-4.
Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as a
section 8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.

### Items

- **R1 — unit 21 as landed.** No `code_ctags.py` exists at the head under `tools/playbook/` or `tools/memory-tree/`:
  unit 21 (rev-5) records an unread language as a `none:<ext>` entry of the header's `languages` cell, read by
  `tools/playbook/code_record.py#derive_code_record`. Restate the Edges bullet consuming from unit 21, S1's module
  list, AC1, AC2 and the section 7 `New arm:` line to what unit 21 built, and drop every claim of a ctags pack
  selftest; cite unit 21's spec by section rather than restating its mechanism.
- **R2 — units 14 and 15 as specced.** Unit 14 rev-5 creates `tools/playbook/gov_code.py` with a `--selftest`, and
  unit 15 rev-4 creates `tools/playbook/code_enrich.py` beside it. Spell each module by its full path wherever the
  spec names it, and check S1's aggregate against the `New arm:` lines those two specs now carry.
- **R3 — the leg.** Re-read F3's pick against `tools/gate-legs.json` and `tools/playbook/kit.toml` at the head (the
  `playbook render selftest` leg and its argv), and restate S1 and S2 to the declaration as it stands.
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
- List the items and this brief in the section 9 rev-5 line.

### Acceptance

- Unit 46 is at rev-5 with every item folded; its section 9 rev-5 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-46` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 46.
