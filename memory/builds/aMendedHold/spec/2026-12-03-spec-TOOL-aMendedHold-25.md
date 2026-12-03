# TOOL-aMendedHold-25 — four inline blocks are byte-identical to their canonicals again, each drift closed in the direction its history gives

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 24

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-aMendedHold-25-widen-4.md](../build/2026-12-03-build-TOOL-aMendedHold-25-widen-4.md) | widen | — |
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `python resolver (behaviour + inline parity + idiom ban)` reports four inline blocks that
differ from their canonical source. Three copies of `resolve_python` lack a step the canonical
gained, and one copy of `guarded_write_py` holds a fix its canonical never received. Each block is
made identical again in the direction its history gives. The leg's exit stays 1 on four further
readings this unit does not own, which section 3 lists.

## 2. Scope (IN)

- **S1** — The `resolve_python` block of `tools/loop/adopt-loop.sh`,
  `tools/unattended/check-brief-recorded.sh` and `tools/unattended/check-pass-order.sh` holds the
  bytes of the block of `tools/lib/resolve-python.sh`. Observed by AC1.
- **S2** — The `guarded_write_py` block of `tools/lib/guarded_write.py` gains the descriptor guard
  its copy in `tools/playbook/instructions_edit.py` holds, and the block of
  `tools/loop/policy_edit.py` gains the same lines. Observed by AC1 and AC2.
- **S3** — The canonical resolver, the copy that is already right, and the grader do not move.
  Observed by AC3.

## 3. Non-goals (OUT)

- **Four further readings keep this leg red, and none is this unit's.** The build's rule is one
  cause to one unit, and no roster row names any of these. Each is a reading from the leg's log of
  2026-12-03, not a diagnosis.

  | Reading | First line |
  |---|---|
  | wrong-shell coverage, two lines | `tools/workflows/check-review-join.sh carries a refuse_wrong_shell block and is no member of the derived population` |
  | change-feed census | `a governance ref writer skips the change feed: tools/push-main.sh@a9970088:1943`, with five planted-case lines naming the same site |
  | launcher idiom ban | `a python launcher is invoked without being resolved`, eleven sites in five suites |
  | prefix token idiom | `a {prefix} token is resolved by hand outside a marked block`, sixteen sites, two of them the alone-run drivers under `memory/builds/` |

- No edit to `tools/lib/resolve-python.test.sh`. Its parity loop is the grader that reads red, and
  it is right.
- No edit to `tools/lib/resolve-python.sh` or `tools/playbook/instructions_edit.py`.
- No change to what `check_terminal_proof` answers for a command line's standard error, which
  always has a descriptor.
- No kit version bump. Versions are minted at landing, and nothing lands in this build.

## 4. Design

### The reading, diagnosed

The parity loop of `tools/lib/resolve-python.test.sh` extracts each marked block with its `blk`
helper and compares it to the canonical's (`tools/lib/resolve-python.test.sh@15057afb6ef4:651`).
The same extraction was run outside the suite on 2026-12-03 and gave two diffs.

**`resolve_python`, three copies behind.** Each of the three copies lacks the same fourteen lines:
the `GATE_RESOLVED_PY` memo, which begins at `tools/lib/resolve-python.sh@49bb704693f6:42`. The
memo arrived with commits 0aa13fe3a and 5287b44f8, TOOL-aMeasuredDrag-11 and TOOL-aMeasuredDrag-12,
on 2026-11-15. Neither commit touches any of the three files. Commit 3d335c77b,
TOOL-dDeclaredLoop-23, gave the two `tools/unattended/` scripts their block on 2026-11-13, and
commit 8cba31709, TOOL-dDeclaredLoop-1, created `tools/loop/adopt-loop.sh` with its block the same
day. Both were written on a branch whose base predates the memo. The two lines of work met in a
merge, and a merge re-syncs no inline copy.

**`guarded_write_py`, the canonical behind.** The copy in `tools/playbook/instructions_edit.py`
holds four lines the canonical lacks: it reads the stream's descriptor inside a `try`, and answers
`tty-cli` for a stream that has none. Commit 0d97fd672 added them on 2026-11-18 as an inline red
fix for the leg `govkit acceptance matrix`, and edited that one copy. Its message gives the reason:
an in-process stream has no descriptor, so the `GetConsoleMode` test raised on win32. The canonical
(`tools/lib/guarded_write.py@e461b1bdeb80:35`) and the second copy
(`tools/loop/policy_edit.py@f2b0db223fd4:99`) still call `sys.stderr.fileno()` bare.

A probe on 2026-12-03 gave each of the three files a standard error that is a terminal and has no
descriptor. The canonical and `policy_edit.py` raised `UnsupportedOperation`; `instructions_edit.py`
answered `tty-cli`. PINNED, measured on node `a`, which is win32.

### Product or suite

The defect is in the product code, in both halves. A copy-installed kit carries these blocks inline
because the shared library directory ships to nobody, and the contract is that each copy is the
canonical's bytes. Five product files break it. The suite reads that correctly.

### The fix

**S1.** In each of the three scripts, the lines from `# >>> resolve_python` through
`# <<< resolve_python` take the bytes of the same span of `tools/lib/resolve-python.sh`. Nothing
outside the markers moves. The copies gain the memo every other copy has carried since 2026-11-15.

**S2.** The direction is forward: the canonical takes the copy's lines. Reverting the copy would
bring back the red that commit 0d97fd672 fixed. The four lines and the one changed call are taken
from `tools/playbook/instructions_edit.py@4d0923c2a301:122` and its three lines above, into
`check_terminal_proof` of the canonical and of `tools/loop/policy_edit.py`. After it the three
blocks are one text.

What moves for `tools/loop/policy_edit.py`: a standard error that is a terminal and has no
descriptor now answers `tty-cli` where it raised. Only a stream object made inside a Python process
has no descriptor. A command line's standard error has one, and for it the win32 console test runs
as before. The same answer has been live in the playbook kit's instruction command since
2026-11-18.

### The parity probe

The probe below is the suite's own extraction, run over the five blocks and nothing else. Saved
under the run's scratch directory as `parity-probe.sh` and run from the repository root, it is the
direct check of S1 and S2.

```bash
#!/usr/bin/env bash
blk() { awk -v s="$1" '$0 ~ ("^# >>> " s){f=1} f{print} f && $0 ~ ("^# <<< " s){exit}' "$2" | tr -d '\r'; }
check() { [ "$(blk "$1" "$2")" = "$(blk "$1" "$3")" ] && echo "same  $1 $3" || echo "DRIFT $1 $3"; }
for f in tools/loop/adopt-loop.sh tools/unattended/check-brief-recorded.sh tools/unattended/check-pass-order.sh; do
  check resolve_python tools/lib/resolve-python.sh "$f"
done
for f in tools/playbook/instructions_edit.py tools/loop/policy_edit.py; do
  check guarded_write_py tools/lib/guarded_write.py "$f"
done
```

### The proof probe

Saved as `proof-probe.py` beside it and given the three Python files as arguments, this is the
direct check of what S2 changes.

```python
import importlib.util, io, sys
class Terminal(io.StringIO):
    def isatty(self): return True
real = sys.stderr
for p in sys.argv[1:]:
    spec = importlib.util.spec_from_file_location("probe_subject", p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    sys.stderr = Terminal()
    try:
        got = repr(m.check_terminal_proof())
    except Exception as exc:
        got = "raised " + type(exc).__name__
    finally:
        sys.stderr = real
    print(p, "->", got)
```

### Alternatives rejected

- Reverting the copy in `tools/playbook/instructions_edit.py` to the canonical. It restores a known
  red in another leg and deletes a recorded fix.
- Editing the parity table so a row tolerates a difference. That is the grader edited so its own
  red goes away.
- A sync tool that rewrites every inline copy from its canonical. No such tool exists in
  `tools/lib/`, five blocks do not need one, and it would be a second mechanism.

### Files touched (estimate)

- `tools/loop/adopt-loop.sh`
- `tools/unattended/check-brief-recorded.sh`
- `tools/unattended/check-pass-order.sh`
- `tools/lib/guarded_write.py`
- `tools/loop/policy_edit.py`

## 5. Acceptance criteria

- **AC1** — When `bash parity-probe.sh` of section 4 runs from the repository root, it prints five
  lines and each begins `same`.
  Red when: any block differs from its canonical by one byte, where the base prints four `DRIFT`
  lines and one `same` line, for `tools/loop/policy_edit.py`.
- **AC2** — When `python proof-probe.py` of section 4 runs over `tools/lib/guarded_write.py`,
  `tools/loop/policy_edit.py` and `tools/playbook/instructions_edit.py`, each line ends `'tty-cli'`.
  Red when: a block calls `sys.stderr.fileno()` outside the `try`, where the base prints `raised
  UnsupportedOperation` for the first two.
  - `fixture:` a win32 node. Elsewhere the function answers on `isatty` alone and the probe cannot
    go red. Node `a` is win32.
- **AC3** — When `git diff --numstat 41554698f -- tools/lib/resolve-python.sh
  tools/lib/resolve-python.test.sh tools/playbook/instructions_edit.py` runs, it prints nothing.
  Red when: the canonical resolver, the grader or the already-right copy is edited.
- **AC4** — When the leg runs alone at the fix commit, its log holds no line matching `inline copy
  of .* drifted`, where the base log holds four.
  Red when: any `FAIL inline copy` line stands.
  - `permission:` the main loop runs the leg; a role agent runs no suite.
  - `fixture:` the leg's exit stays 1 on the four readings of section 3, so this criterion reads
    the log's lines and not the exit. The suite prints its assertion count only on a pass, so no
    count is compared while those readings stand.

## 6. Gates

The main loop observes the first leg below alone at the close, by its argv in
`tools/gate-legs.json` with `{prefix}` as `tools`. It owes no `drifted` line at the fix commit
against four at the base. Its exit is 1 at both, on the readings section 3 lists, which go to the
build's record as causes with no unit. Both readings land under `build/`. The unit adds and moves
no arm: each of the four parity comparisons is red at the base and is its own regression arm.

`python resolver (behaviour + inline parity + idiom ban)` · `lexicon naming predicates`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is the inline-block contract itself: the marker pair and the canonical named on each
marker line, held by the `PARITY_ROWS` table of `tools/lib/resolve-python.test.sh`. The unit
restores five blocks to it and builds nothing. `tools/codebase-map/reuse_lookup.py "an inline copy
of a shared block held byte-identical to its canonical"` ranked `render_static_block` of
`tools/roles/roles_lib.py` and byte readers of the govkit fixtures, none of which writes an inline
copy, so no sync seam exists to extend. Recall returned the held-red asks TOOL-aHomedAnchor-13 and
TOOL-aLevelledCopy-15 for this leg and the TOOL-aDrainedSluice-6 decision that the resolver is
carried inline and gated.

Recall terms used: exit-scan trap exits.tsv opt-in refused inline parity resolve_python
guarded_write junction symlink skeleton coproc reserved leak-rows red twin
