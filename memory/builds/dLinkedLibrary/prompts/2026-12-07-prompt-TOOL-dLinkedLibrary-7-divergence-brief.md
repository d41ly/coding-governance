**Serves:** journal TOOL-dLinkedLibrary-7
**Caused-by:** TOOL-dLinkedLibrary-7

# Divergence brief — TOOL-dLinkedLibrary-7, revised to rev-6 for the budget arm its leg would turn on

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-7.md` (rev-5) to rev-6 so its build pass
can build it as written. The rev-5 build pass (Workflow run `wf_e064750d-483`) stopped before any write: S1 requires
`python tools/memory-tree/annotations.py check` to be green before the leg is declared, and at the run branch's head
it exits 1 on the `budget` arm alone. Settle the fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as a
section 8 item RESOLVED (agent) with its options line. The status stays `INPROGRESS`.

### What the pass observed

- The arm is `tools/memory-tree/annotations.py#check_block_budget`, its limit
  `tools/memory-tree/annotations.py#BLOCK_MAX_LINES`, its base `tools/memory-tree/annotations.py#resolve_arm_base`:
  the merge-base of HEAD and `origin/main`, which is this build run's BASE, `1f80ac2362ca`.
- Its summary line: touched blocks 756, long blocks 1889, findings 42, legacy 1889 (DERIVED, the pass's run of
  `annotations.py check` at `4a4a53563`). Every other arm prints no finding.
- The touched set is the whole run's cumulative diff, not one unit's: a header block that any commit since BASE
  touched counts, the lander's kit-version mints among them. Of the 42 findings, 17 sit at line 1 of their file, a
  module header block (DERIVED, the same run).
- Whole-file comment regions count as one block: `.lexicon.conf` holds a 455-line block at line 57 (DERIVED, the
  same run), and `tools/lib/resolve-python.test.sh` a 131-line block at line 522 (DERIVED, the same run).
- The two `[[ledger]]` populations of `tools/memory-tree/kit.toml` (`annotation-resolve-legacy`,
  `untouched-long-blocks`) excuse an untouched block only, by the arm's own definition.
- So declaring the leg as rev-5 S1 states turns the push-boundary bar of this build's landing red, and every later
  landing whose diff touches a long header block red again.

### Items

- **R1 — the fork.** Write section 8's new F-item and settle it. The options the pass named, to be weighed and
  extended where the code shows another:
  - (a) the leg declared over the arms that are green today, each through `check --only <arm>` or a new arm-set
    flag, with `budget` held dark behind a default-off switch until a repair unit redefines "touched" and turns it on;
  - (b) this unit repairs the arm itself, inside its write set (it already writes `tools/memory-tree/annotations.py`):
    a block counts as touched only when a hunk's changed lines fall inside the block's own lines and change comment
    text, so a marker mint or a code edit next to a header does not count;
  - (c) the 42 blocks shrunk to the limit, across the files they sit in;
  - (d) the arm's base moved from the merge-base with `origin/main` to the unit's own pass base.
  Weigh each against the charter's `[gate]` and `[class]` practices and against what the next landing would see.
  (c) writes product files no unit of this build owns and leaves the class open; (d) leaves the bar's own run with
  no unit base to read.
- **R2 — the follow-on.** If the pick needs a repair unit, name it in the F-item as a section 8 recommendation the
  main loop files through `unattended.sh --rescope <slug> --act add`, and state this unit's hand-off to it in the
  Edges block. If the pick changes the arm here, add the arm's new behaviour to S1 or a new S-item with its own
  acceptance criterion, a fixture plant that stages a header-only touch (`--fixture --plant budget-touched` is the
  existing plant to extend or mirror), and name it on the section 7 `New arm:` line.
- **R3 — S1's precondition.** Restate S1's "green before the leg is declared" to what the pick makes true at the
  run branch's head, and keep the ceiling measured at the first clean run.
- **R4 — the rest of rev-5 holds.** The pass verified every other precondition of rev-5 at the head; change nothing
  else except what R1 to R3 move. Re-derive the section 7 leg line from the paths left, and keep Files touched to
  the dispatch's write set or name each path added.
- List the items and this brief in the section 9 rev-6 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, and cite every `file#symbol` by its full tracked path.

### Acceptance

- Unit 7 is at rev-6 with the fork settled; its section 9 rev-6 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-7` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 7.
