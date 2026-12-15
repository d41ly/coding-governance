**Serves:** journal TOOL-dLinkedLibrary-65
**Caused-by:** TOOL-dLinkedLibrary-65

# Revision brief — TOOL-dLinkedLibrary-65, re-grounded on the micro-format gate as units 43 and 55 built it

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-65.md` (rev-1, base
`5fede642`) so it can be built as written at HEAD. The unit it repairs, TOOL-dLinkedLibrary-54, is retired
WONTDO (`e81f2014e`); TOOL-dLinkedLibrary-66, which this spec names as the standing arm, is WONTDO and
superseded by TOOL-dLinkedLibrary-55 (`aa21f79cf`), CLOSED at `165108ea7`. The defect still holds at HEAD:
`tools/check-microformats.sh` reads `block=$(region ...)` with no test that `region` is defined, so a copy
whose inline `region_sh` block is absent exits 2 naming the fence pair, the wrong cause. Fold each item
below, and re-read every other claim the spec makes about code at HEAD. Settle each fork under the
delegated mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`,
principle.p18), and record it as an §8 item RESOLVED (agent) with its fork record. The status stays
`DEFERRED`.

### Items

- **H1 — the block as unit 43 built it.** The inline `region_sh` block in `tools/check-microformats.sh`
  is TOOL-dLinkedLibrary-43's (its S3), and it defines `region` and `splice`. Restate §1, S1, the §3
  non-goal on the block's body, the §4 evidence and the "read after S1" sketch against the gate at HEAD,
  including the refusal text the `block=$(region ...)` line prints today.
- **H2 — the edges after 54's retirement and 66's supersession.** Re-point every edge, non-goal and §7
  line that names 54 or 66. Read what TOOL-dLinkedLibrary-55 built in `tools/check-microformats.test.sh`
  for the stripped-block copy, and say whether that arm already observes this unit's refusal or whether
  this unit owes a `New arm:` line asserting its wording. Read TOOL-dLinkedLibrary-74's spec and say
  whether the hand-off to it still holds.
- **H3 — every other code claim.** Re-cite each bare `:NNN` (the gate's exit table and set line, the
  `check-unattended.sh` body, the gate's refusals) as `path#symbol` or blob-pinned. Read which guard
  `tools/check-microformats.sh` trips in `tools/gate-legs.json` and make §7's leg line match. Touch no
  `KIT_*_VERSION` constant and no `gov:kit` marker: the lander mints versions (`tools/push-main.sh` head
  comment, TOOL-aMendedFleet-65).
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-2 line.

### Acceptance

- The spec is at rev-2, with a §9 line naming H1 to H3 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-65` admits it.

### Gates

Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD:
`python tools/check-spec-tokens.py` for the spec's own names, and `python tools/playbook/positional.py check`
with `python tools/playbook/writing_practice.py check pinned-facts` over the revised spec. A fork mark reads
`RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code span, followed on its item by
`options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. This is a spec revision; the builder runs after it.
- Any other spec, TOOL-dLinkedLibrary-74 included: its own revision is separate.
- Re-opening a resolved fork beyond what H1 to H3 move.
