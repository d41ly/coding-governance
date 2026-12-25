# TOOL-aSingleRefusal-7 — the refresh of the shared hooks never changes a hook that is running

**Status:** CLOSED · rev-2 · 2026-12-25 · node a · Tier-1 · base 0561beeb · streams tooling · order 6

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-aSingleRefusal-1-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-aSingleRefusal-1-1-acceptance-ledger.md) | log | TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2 TOOL-aSingleRefusal-3 TOOL-aSingleRefusal-4 TOOL-aSingleRefusal-5 |
| [2026-12-24-build-TOOL-aSingleRefusal-1-agent-ledger.md](../build/2026-12-24-build-TOOL-aSingleRefusal-1-agent-ledger.md) | log | TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2 TOOL-aSingleRefusal-3 TOOL-aSingleRefusal-4 TOOL-aSingleRefusal-5 |
| [2026-12-25-build-TOOL-aSingleRefusal-7-deviation-3.md](../build/2026-12-25-build-TOOL-aSingleRefusal-7-deviation-3.md) | deviation | — |
| [2026-12-25-build-TOOL-aSingleRefusal-7-widen-6.md](../build/2026-12-25-build-TOOL-aSingleRefusal-7-widen-6.md) | widen | — |
| [2026-12-25-build-TOOL-aSingleRefusal-7-widen-7.md](../build/2026-12-25-build-TOOL-aSingleRefusal-7-widen-7.md) | widen | — |
| [2026-12-25-prompt-TOOL-aSingleRefusal-7-1-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aSingleRefusal-7-1-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aSingleRefusal-7-2-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aSingleRefusal-7-2-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aSingleRefusal-7-3-builder.md](../prompts/2026-12-25-prompt-TOOL-aSingleRefusal-7-3-builder.md) | log | — |
| [2026-12-25-review-TOOL-aSingleRefusal-7-closing-diff-round4.md](../reviews/2026-12-25-review-TOOL-aSingleRefusal-7-closing-diff-round4.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

A session start in the primary tree rewrites each shared hook in place, while a push or a commit may be running it. Bash reads
a script as it runs it, so a push can end with 0 and skip its checks. Each hook is now replaced whole, and a running hook ends
as it began. The owner asked for this on 2026-12-25.

## 2. Scope (IN)

- **S1** — `write_trusted_hooks` in `tools/check-wiring.sh` writes every hook into a new folder beside the copy, makes it
  executable there, and moves all of them over the copy with one `mv -f`. Observed by AC1.
- **S2** — A failure before the move leaves every file of the copy as it was. Every failure takes the new folder away and
  returns 1 with a reason. Observed by AC2.
- **S3** — `help/runtime.md` says that a refresh replaces each hook whole. Observed by AC3.

## 3. Non-goals (OUT)

- The callers, the lines they print, and `core.hooksPath`.
- Taking a file out of the copy that the default branch no longer tracks. It stays, as now.
- A swap of the whole set at once. A commit that starts in that moment may run one new hook and one old, as now.

## 4. Design

Today each hook is written by `git cat-file blob` straight into the file the hook runs from
(`tools/check-wiring.sh@a11388ad:978`). The function keeps its name, its argument and its answer. Its body becomes:

```bash
  local ref mode type oid path tmp files=()
  ref=$(resolve_default_ref) || { printf '%s\n' "$ref"; return 1; }
  mkdir -p "$1" 2>/dev/null && tmp=$(mktemp -d "$1.XXXXXX" 2>/dev/null) || { echo "cannot create $1"; return 1; }
  while read -r mode type oid path; do
    [ "$type" = blob ] || continue
    path=${path#.githooks/}
    git cat-file blob "$oid" > "$tmp/$path" 2>/dev/null && chmod +x "$tmp/$path" 2>/dev/null ||
      { rm -rf "$tmp"; echo "cannot write $1/$path"; return 1; }
    files+=("$tmp/$path")
  done < <(git ls-tree "$ref" -- .githooks/ 2>/dev/null)
  [ "${#files[@]}" -gt 0 ] || { rm -rf "$tmp"; echo "$ref tracks no file under .githooks/"; return 1; }
  mv -f "${files[@]}" "$1/" 2>/dev/null || { rm -rf "$tmp"; echo "cannot move the new hooks into $1"; return 1; }
  rm -rf "$tmp"
  printf '%s\n' "$ref"
```

- The new folder stands beside the copy, on the same filesystem, so each move is a rename and the old file lives on for the
  shell that has it open.
- A failed `chmod` is now a failure. In place, the old file kept its mode. A moved file has only its own, and git skips a hook
  that is not executable.
- The comment above the loop, on `ls-tree` and `cat-file`, stays.

Three limits are left. A move that fails halfway leaves some hooks new and some old, each of them whole, and the next refresh
mends it. A refresh that is killed can leave its folder behind, which nothing reads. The
branch for a default ref that tracks no hook has no arm. It is as it was before this unit, but for taking the folder away.

A prototype ran on 2026-12-25 on Windows, in a scratch repository. Both arms below passed with it and failed with the present
function. A script overwritten in place while it slept ended with 0 and ran lines of the new file. The same script moved over
ended with its own exit, 7, and ran none.

### Files touched (estimate)

- `tools/check-wiring.sh`
- `tools/check-wiring.test.sh`
- `help/runtime.md`
- `memory/project/shell-role.txt`

`memory/project/shell-role.txt` takes the grown rows of the two shell files through `ratchet.py widen`, and the commit carries
the widen record. It also carries the deviation record that section 8 names, and the index files the generator renders over
the two records. No file here is on the kickoff manifest's watch line.

## 5. Acceptance criteria

- **AC1** — When a hard link is taken to the copy's `pre-commit`, the default branch changes that hook, and
  `check-wiring.sh --fix` runs in the fixture's primary tree, the link still holds the old bytes. The copy holds the default
  branch's, is executable, and has no folder beside it that opens with its name and a dot. On Windows
  the test for executable shows nothing, because bash calls any file with a shebang executable. There only the refused `chmod`
  of AC2 shows a lost mode.
  Red when: a hook is written in place.
- **AC2** — When the default branch changes `pre-commit` and adds `.githooks/zz-last`, and the loose object of that last blob
  is taken out of the fixture, `check-wiring.sh --fix` prints `the trusted copy was NOT refreshed` with `cannot write`.
  `diff -r` against a copy made before finds no difference, and no folder is left beside it.
  With the object back, and a stub first on `PATH` that exits 1 in place of `chmod` and then of `mv`, the note prints
  `cannot write` for the first and `cannot move` for the second. The copy is again unchanged, with no folder left.
  Red when: a hook reaches the copy before the last one is read, a refused `chmod` or a refused `mv` passes for a refresh, or
  the new folder stays.
- **AC3** — When `grep -n "replaces each hook whole" help/runtime.md` runs, it prints one line, in the paragraph on the
  trusted copy. That paragraph says that a running push or commit finishes with the hook it started with.
  Red when: the page still leaves a reader to guess what a refresh does to a running hook.

## 6. Gates

The bar runs once, at the end of the build. The pass legs run after this unit. No suite runs whole.

These suites stay owed. Each is held and runs only when `GATE_SELFTESTS` asks: check-wiring self-test first, then govkit
selftest and recall floor arms. The straggler-guard arms and the transition-audit arms are not held, so the bar runs them.

`memory hygiene` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `docs` · `check-wiring self-test` · `govkit selftest` · `straggler-guard arms` · `transition-audit arms` · `recall floor` · `recall floor arms`

New arm: tools/check-wiring.test.sh · covers AC1 AC2 · in the DW10 AC13 block, after its first `--fix`: the hard link across a refresh, and the blob that cannot be read, last in name order and written back afterwards by `git hash-object -w`, then a refused `chmod` and a refused `mv`, each by a stub first on `PATH`; staged by the present function put back, and by the test of each of the two commands cut · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-25 · initial draft, on the owner's request of that day.
- rev-2 · 2026-12-25 · §4 · AC1 · AC2 · §6 · fold: the records the commit also carries, per
  `2026-12-25-build-TOOL-aSingleRefusal-7-deviation-3`, and the arms and limits that
  `2026-12-25-review-TOOL-aSingleRefusal-7-closing-diff-round4` added; no design change.
