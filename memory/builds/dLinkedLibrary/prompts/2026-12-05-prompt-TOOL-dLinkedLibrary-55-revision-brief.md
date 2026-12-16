**Serves:** journal TOOL-dLinkedLibrary-55
**Caused-by:** TOOL-dLinkedLibrary-55

# Revision brief — TOOL-dLinkedLibrary-55, its failing case re-staged after its build pass diverged

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-55.md` (rev-2, base `5fede642`)
so it can be built as written at HEAD. Its build pass returned a DIVERGENCE: S2's staged copy, the gate with
`. "$(dirname "$0")/lib/region.sh"` inserted after `set -u`, exits 0, because `tools/check-microformats.sh`
runs `set -u` with no `set -e`, bash's `.` on a missing file returns 1 and the script carries on, and the gate's
inline `region_sh` block still defines `region`. The builder reproduced it at `5fede642` and at HEAD
`6fadfdf42`; the arm as written reds the `micro-format gate selftest` leg on a correct gate. Fold each item
below, re-read every other claim the spec makes about code at HEAD, and settle each fork under the delegated
mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18),
recorded as an §8 item RESOLVED (agent). The status stays `INPROGRESS`.

### Items

- **R1 — the failing case, re-staged.** `TOOL-dLinkedLibrary-66` (DEFERRED, order 5) already specs the
  repair: its S1 writes the second copy by deleting every line from `# >>> region_sh` to `# <<< region_sh`
  and writing the source line in their place; its S2 asserts exit 2 and that the output names `region`, one
  assertion, so the floor stays at 55 S3's value; its S3 reads no message wording of the gate's. BUILD-METHOD
  M4 corrects an UNBUILT sibling's spec in place, so fold 66 S1 to S3 into 55 S2 and AC1, and say in §3's
  Edges and §9 that the hand-off to 66 is folded here. State what 66 is left with (likely nothing; the main
  loop retires it as superseded by this unit).
- **R2 — unit 74 S1.** It answers 55 AC1 AMENDED naming unit 66. Once R1 folds, 55's own AC1 is the
  stripped-block form, so S1 of unit 74 has nothing to amend: say so in §3's Edges so unit 74's revision
  can drop it.
- **R3 — the retired siblings.** `TOOL-dLinkedLibrary-54` and `TOOL-dLinkedLibrary-56` are WONTDO
  (`e81f2014e`, `10573d883`): unit 43's pass put the `region_sh` block inline in the gate, and no shipped file
  sources `tools/lib/region.sh`. Restate §1, §3 and §4 Rollout and §5's risk line against that: the gate the
  arm copies is the one unit 43 left, and the arm is green at the pass tip, not "until unit 54 lands".
  `TOOL-dLinkedLibrary-65`, the gate's own guard and message, stays its own unit; S3 of R1 keeps this arm
  independent of it.
- **R4 — every other code claim.** Re-cite each bare `path:line` the spec carries as `path#symbol` or
  blob-pinned: in `tools/check-microformats.test.sh` the names `GATE`, `TMP`, `WORK`, `fixture`,
  `say_ok`, `say_fail` and `FLOOR_ASSERTIONS` (20 at HEAD `6fadfdf42`, PINNED), in
  `tools/check-microformats.sh` its `set -u` and its `git rev-parse --show-toplevel` root, and the govkit entry
  `tools/govkit/entries/check-microformats.kit.toml`. AC1's hand reproduction reads the gate at HEAD, not
  at `5fede642`, since unit 43 changed it. If §7's leg line misses a leg a touched file's guard trips, add it.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an id,
  a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-3 line.

### Acceptance

- The spec is at rev-3, with a §9 line naming R1 to R4 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.

### Gates

Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD: the builder's draft
`C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-55-draft.patch` and probe
`C:/Temp/claude/s/585128233364/scratchpad/probe55.sh` show the stripped copy exiting 2 at a lib-less prefix;
`python tools/check-spec-tokens.py` for the spec's own names, and `python tools/playbook/positional.py check`
with `python tools/playbook/writing_practice.py check pinned-facts` over the revised spec.

### Non-goals

- Code. This is a spec revision; the builder runs after it.
- Unit 66's and unit 74's own specs: the main loop retires or revises them after this lands.
