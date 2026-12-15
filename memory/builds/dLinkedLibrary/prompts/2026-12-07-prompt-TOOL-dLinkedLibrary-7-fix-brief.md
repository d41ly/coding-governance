**Serves:** journal TOOL-dLinkedLibrary-7
**Caused-by:** TOOL-dLinkedLibrary-7

# Fix brief — TOOL-dLinkedLibrary-7, after pass-legs, in its own pass tree

You fix ONE unit's pass-leg reds; the spec is the contract and this brief names only the reds the main loop measured.

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Turn the reds that `pass-legs.sh --base b1301b392` recorded over TOOL-dLinkedLibrary-7's pass (tip `e00ccdba2`, branch
`worktree-wf_fddd24f2-592-1`) green, and bring the run's branch into that pass branch so `pass-tree.sh --merge` can
land it. Your pass tree is cut at that pass's tip `e00ccdba2`, so it holds the pass's two commits; work there only,
with no change to any section 6 criterion's verdict.

### Items

- **F0 — the reconcile, first.** `pass-tree.sh --merge` refused the pass: both sides changed
  `memory/builds/dLinkedLibrary/README.md`, and the pass side's `ids:` front-matter line (ask TOOL-dLinkedLibrary-108,
  which `tools/memory-tree/gen_build_index.py#apply_front_matter_ids` renders from the roster) lies outside a gen region.
  In your pass tree, `git merge --no-ff --no-commit branch/nifty-jennings-f8bf80` at the run branch's tip; the one
  conflict is that README.
  Resolve it by taking the run branch's copy and re-rendering, never by hand-merging it:
  `python tools/memory-tree/gen_build_index.py --write`, then `python tools/run-gates/regen.py --write`, stage
  every file they rewrite, and commit the merge with the trailer block `Pass: none` and the `Co-Authored-By` line.
  After this merge the run branch already carries ask 108's two `BACKLOG.md` rows (`0b4011bd0`): keep them once.
- **F1 — `install-prefix`: six kit-path spellings in `tools/hooks/annotations-read.test.sh`** (its lines staging the
  hook, the launcher and the policy kit: `$KITS/memory-tree/annotations.sh`, `$KITS/policy...`,
  `$S/hooks/annotations-read.js`). The gate's own remedy: derive each path from the file's own location, route a
  sibling kit through `resolve_kit_dir`, or spell it through a drained token; there is no waiver. Read how
  `tools/hooks/format-guard.test.sh` or another hooks-kit suite reaches its siblings and do the same.
- **F2 — the payload builder's arguments.** The same suite's flagged lines read `build_payload Readfile_path`: the tool
  name and its field glued, the class your pass already fixed once (`build_payloadBash`). Find every glued call,
  split it, and prove by a probe that each payload carries its path, so AC4's silence checks cannot pass vacuously.
- **F3 — `lexicon naming predicates` and `lexicon wiring`: verb offenders 1463 over pin 1458** (DERIVED, the
  pass-legs run). Find the five this pass added (`python tools/lexicon/lexicon.py --suggest <name> --as <cell>` for
  each new function in the files your pass wrote) and rename each to a verb-led name where a caller-safe rename
  exists. Re-measure the pin in `.lexicon.conf` only for a name that cannot be verb-led, with a comment naming
  TOOL-dLinkedLibrary-7, as the file's earlier re-measures are written. `.lexicon.conf` is in this fix's dispatch.
- **F4 — `writing practice`: five unpinned facts in your acceptance ledger**
  `memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-7-acceptance-ledger.md` (`11 calls`, `20 s`,
  `37 s`, `4 s` and one more `python tools/playbook/writing_practice.py check pinned-facts` names). Pin each on its line:
  an id, a path#symbol, PINNED or DERIVED.
- **F5 — `docs`: a DRAINED row.** `policy:annotations.lookup` is now anchored at `help/reference/policy.md`, so its row
  leaves `memory/project/docs-undocumented.txt`. Delete that one row.
- Owed by the main loop and not yours: unit 7's section 7 gate line gaining `annotations-read self-test` (spec tokens'
  guards join), and its status line's rev.

### Acceptance

- `python tools/playbook/writing_practice.py check pinned-facts`, `python tools/govkit/docs_leg.py`, and
  `python tools/lexicon/lexicon.py` (its naming arm) each print no finding over your files, run in the pass tree.
- A grep of `tools/hooks/annotations-read.test.sh` finds no `memory-tree/`, `policy/` or `hooks/` kit-path spelling, and
  the suite passes when run directly, each AC4 and AC5 assertion green.
- Each commit's FINAL trailer block carries `Red-fix: <leg>` lines for the legs it fixes, then `Pass: none`, then
  `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and nothing after it. Stage explicit paths only.

### Gates

Run no gate leg, no suite beyond `annotations-read.test.sh` run directly, and no bar. The pre-commit hook can run past
two minutes: give every `git commit` a 600000 ms tool timeout.

### Non-goals

- Any unit but TOOL-dLinkedLibrary-7; any file outside its dispatch's write set, `.lexicon.conf`,
  `memory/project/docs-undocumented.txt`, the ledger and the generated renders.
- The `budget` arm, unit 107's.
