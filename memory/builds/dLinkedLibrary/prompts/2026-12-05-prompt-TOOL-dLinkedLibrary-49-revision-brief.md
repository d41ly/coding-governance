**Serves:** journal TOOL-dLinkedLibrary-49
**Caused-by:** TOOL-dLinkedLibrary-49

# Revision brief — TOOL-dLinkedLibrary-49, re-grounded on `--observe` as TOOL-dLinkedLibrary-24 built it

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-49.md` (rev-2, base
`5fede642`) so it can be built as written at HEAD. The unit it repairs, TOOL-dLinkedLibrary-24, is CLOSED
at `4fde77003`, so `tools/memory-tree/gotchas.py#cmd_observe` and `tools/memory-tree/gotchas.py#derive_gate_status`
now exist and this spec was written before them. Fold each item below, and re-read every other claim the
spec makes about code at HEAD. Settle each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record
it as an §8 item RESOLVED (agent) with its fork record. The status stays `DEFERRED`.

### Items

- **K1 — the verb as unit 24 built it.** Read `cmd_observe`: its docstring already names this unit as the
  owner of the exit reading and of both runs' bound, and its planted run records `refused` on any non-zero
  exit, unbounded. Restate §1, S1, S2 and the §4 evidence against it. Read `derive_gate_status`: say
  whether S3 already holds as built, and if it does, drop or narrow S3 rather than re-building it.
- **K2 — the record line and the reason.** `tools/memory-tree/gotchas.py#OBSERVED_RE` grades the
  `observed:` line as `<verdict> <blob8> <argv8> <date>` and no reason field. S1 and the §4 table spell
  `unobservable: <reason>`. Decide where the reason lives (the printed `observed —` line only, the record
  line, or both) so the record line `derive_gate_status` and hygiene read still parses; if the record
  line changes, the regex, its readers and every class record carrying `observed:` move with it, and the
  spec says so.
- **K3 — the criteria's verb and every other code claim.** `gotchas.py` has no `--fixture` or `--plant`
  verb; its `--observe` arms live in `tools/memory-tree/gotchas.py#cmd_selftest` against stub legs.
  Re-point AC1 to AC3 and the `New arm:` line at the selftest arms. Re-cite each bare `:NNN`
  (`tools/gate-legs.json`'s ceiling line, `gotchas.py`'s `load_leg_names` line) as `path#symbol`, a leg
  name or blob-pinned. §5's migration line cites an S8 this spec does not have: correct it. Read whether
  the edges to TOOL-dLinkedLibrary-61 and -64 still hold. Touch no `KIT_*_VERSION` constant and no
  `gov:kit` marker: the lander mints versions (`tools/push-main.sh` head comment, TOOL-aMendedFleet-65).
  Read which guards `tools/memory-tree/gotchas.py` and `tools/memory-tree/HYGIENE.template.md` trip in
  `tools/gate-legs.json` and make §7's leg line match.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-3 line.

### Acceptance

- The spec is at rev-3, with a §9 line naming K1 to K3 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-49` admits it.

### Gates

Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD:
`python tools/check-spec-tokens.py` for the spec's own names, and `python tools/playbook/positional.py check`
with `python tools/playbook/writing_practice.py check pinned-facts` over the revised spec. A fork mark reads
`RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code span, followed on its item by
`options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. This is a spec revision; the builder runs after it.
- Any other spec, TOOL-dLinkedLibrary-61 and -64 included: their own revisions are separate.
- Re-opening a resolved fork beyond what K1 to K3 move.
