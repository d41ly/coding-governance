# the read hook's grammar answer moves under the common dir's gov folder, a home every branch already registers

**Serves:** research TOOL-dLightToll-6
**Caused-by:** TOOL-dLightToll-6

## The prompt

The sibling session dFreeFlow reported on 2026-12-21 that dGradedGrowth's close went red on the record-kinds leg. The cause was `<git-common-dir>/annotations/grammar-86dab4fa5240a505.json`, the file unit 6's hook keeps. The common dir is shared by every worktree, and the record-kinds pocket arm reds each top-level entry of it that the graded tree's own `record-kinds.toml` registers no home for. dLightToll registers `<git-common-dir>/annotations/*` in red-fix 6ee2c098ae, but only on its own branch. Once the hook lands, every session writes the file on every call, so each branch that has not merged main reds record-kinds until it does. The owner chose to fix this before landing.

## The brief

### Goal

FIX: the hook keeps its grammar answer at `<git-common-dir>/gov/annotations-grammar-<id>.json`, not `<git-common-dir>/annotations/grammar-<id>.json`. The `gov/*` home is registered by the gov-index kind on every branch since 305b6e9d13 (2026-11-22), so a kept answer creates no top-level entry that any branch's pocket arm can refuse. `<id>`, the key, the file's JSON shape, the temp-then-rename write and every miss rule stay as rev-2 states them. The session list `annotations/pushed-<session>.txt` is the base's and stays where it is.

### Items

1. `memory/builds/dLightToll/spec/2026-12-20-spec-TOOL-dLightToll-6.md`, rev-2 to rev-3: section 4's file path, the section 4 names table's `grammar-<id>.json` row, the ACs that name `.git/annotations` or `annotations/grammar-`, and one new AC with its Red-when for the move [planned TOOL-dLightToll-6]
2. `tools/hooks/annotations-read.js`: the kept file's path, and the doc comment of `readGrammar` [planned TOOL-dLightToll-6]
3. `tools/hooks/annotations-read.test.sh`: the arms that find or count the kept files read them at the new path, and one arm for the move [planned TOOL-dLightToll-6]
4. `help/annotations.md`: the "What it keeps" bullet names the new path [planned TOOL-dLightToll-6]

### Acceptance

- F1 After one kept call under `voluntary` in a fixture, `<git-common-dir>/gov/annotations-grammar-<id>.json` exists and the common dir has no `annotations` entry. Red when: the base of this fix, 5f8249fcae, runs the same call, because it creates `annotations/`.
- F2 Every arm of rev-2's ACs that reads a kept file reads it at the new path and passes as before.
- F3 `grep -n 'gov/annotations-grammar-' help/annotations.md` prints a line of the read hook section.
- F4 `git show --stat` of the fix commit names no file under `tools/` but the hook and its suite.

### Gates

The legs the hook, its suite and the help page trip, from `python tools/check-spec-tokens.py --list`, with record-kinds run over the working tree after a kept call. The held `annotations-read` suite is not run: its new and changed arms are observed RED and GREEN by a direct check.

### Non-goals

- Any change to `record-kinds.toml`: `gov/*` already registers the home on every branch, and the red-fix's `annotations/*` home stays for the base's session list.
- Moving `annotations/pushed-<session>.txt`.
- Any change to the key, the miss rules or the hook's output.
- A commit: the main loop commits.
