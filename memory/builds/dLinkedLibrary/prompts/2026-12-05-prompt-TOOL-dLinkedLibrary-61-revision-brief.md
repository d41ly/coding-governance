**Serves:** journal TOOL-dLinkedLibrary-61
**Caused-by:** TOOL-dLinkedLibrary-61

# Revision brief — TOOL-dLinkedLibrary-61, re-grounded on `run_tree_kill_py` as TOOL-dDeclaredLoop-42 extracted it and on `run_bounded` as TOOL-dLinkedLibrary-49 built it

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-61.md` (rev-2, base
`5fede642`) so it can be built as written at HEAD. The kill it plans to extract was extracted by another
build, and the bound it repairs was built by TOOL-dLinkedLibrary-49 (CLOSED at `da6a6f4c2`). Fold each item
below, and re-read every other claim the spec makes about code at HEAD. Settle each fork under the delegated
mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and
record it as an §8 item RESOLVED (agent) with its fork record. The status stays `DEFERRED`.

### Items

- **K1 — the kill block as TOOL-dDeclaredLoop-42 extracted it.** `tools/lib/run_tree_kill.py` is the
  canonical of a block marked `# >>> run_tree_kill_py` / `# <<< run_tree_kill_py`;
  `tools/run-gates/regen.py` and `tools/loop/loop_witness.py` already carry it inline, and
  `tools/lib/resolve-python.test.sh`'s `PARITY_ROWS` already holds the `run_tree_kill_py` row, which finds
  every carrier by its marker. S1 (wrap `regen.py`'s kill) and S3 (add a row) are therefore built already:
  drop them or restate them as observations, rename the block `tree_kill_py` to `run_tree_kill_py`
  throughout, restate AC2 against the existing row grading `gotchas.py`'s new copy, and trim Files touched to
  what is still written. Re-read §4's alternatives and §8 F2 against the extracted canonical.
- **K2 — the bound as TOOL-dLinkedLibrary-49 built it.** Read `tools/memory-tree/gotchas.py#run_bounded`
  (a `subprocess.run` with `capture_output=True` and `timeout`, returning None past the bound, its
  docstring naming this unit), `#derive_observe_verdict` and `#cmd_observe`, and the selftest arms unit 49
  added for a usage leg and a hang leg. Restate S2 as the body of `run_bounded` replaced (file-routed
  `Popen`, `run_tree_kill` on `TimeoutExpired`, still returning None so `derive_observe_verdict` reads
  `past <n>s` unchanged), and AC1 against the verdict text unit 49 prints. Say whether unit 49's hang arm
  already stages AC1's child-only failing case, or whether the `observe-tree-hang` grandchild case is new.
- **K3 — citations and legs.** §1, S1, S3, §4's evidence and §10 cite bare `:NNN` and `file:NNN` spans
  (`regen.py`, `resolve-python.test.sh`, `kit.toml`): re-cite each as `path#symbol`, a marker, a quoted
  line or blob-pinned. Touch no `KIT_*_VERSION` constant and no `gov:kit` marker: the lander mints versions
  (`tools/push-main.sh` head comment). Re-derive §7's leg line from the guards `tools/gate-legs.json`
  declares for Files touched, and state the new selftest arm's wall-clock against the `gotchas selftest`
  leg's manifest `ceiling`. Re-read the edges to TOOL-dLinkedLibrary-49, -67 and -74.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-3 line.

### Acceptance

- The spec is at rev-3, with a §9 line naming K1 to K3 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-61` admits it.

### Gates

Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD:
`python tools/check-spec-tokens.py` for the spec's own names, and `python tools/playbook/positional.py check`
with `python tools/playbook/writing_practice.py check pinned-facts` over the revised spec. A fork mark reads
`RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code span, followed on its item by
`options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. This is a spec revision; the builder runs after it.
- Any other spec, TOOL-dLinkedLibrary-67 and -74 included: their own revisions are separate.
- Re-opening a resolved fork beyond what K1 to K3 move.
