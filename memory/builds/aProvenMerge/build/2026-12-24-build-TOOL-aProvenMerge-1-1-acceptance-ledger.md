# TOOL-aProvenMerge-1 — acceptance ledger

**Serves:** log TOOL-aProvenMerge-1
**Made-by:** owner
**Caused-by:** TOOL-aProvenMerge-1

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is the
builder's pass-time run on 2026-12-24, node a, against scratch repositories and scratch bare remotes outside this tree.
AC1 to AC10 ran on the fixture of the spec's section 5, once with this worktree's lander and once with the base, the
lander at 152374bd13. The cases `repro.sh` does not hold, AC6, AC8 and AC9, were added to a scratch copy of it.

**Evidences:** TOOL-aProvenMerge-1
- AC1 — `push-main.sh --carry --slug tFix` — the named clean merge of the default branch read `tFix`, exit 0, on both landers.
- AC2 — `push-main.sh --carry --slug tFix` — `merge: TOOL-tFix-2 the unit` into local `main` read `tFix`, exit 0, on both.
- AC3 — `push-main.sh --carry --slug tFix` — `z.txt` put back, `-s ours` and a file no parent holds each read `unknown` and
  `FOREIGN`, exit 1. The base read `tFix`, exit 0, for all three.
- AC4 — `push-main.sh --carry --slug tFix` — the merge `records` read `unknown` and `FOREIGN`, exit 1. The base read `tFix`,
  exit 0.
- AC5 — `push-main.sh --carry --slug tFix` — the merge of the unlanded `zOther` commit read `unknown` and `FOREIGN`, exit 1.
  The base's own line for it read `tFix`.
- AC6 — `push-main.sh --carry --slug tFix` — one merge holding all four allowed edits read `tFix`, exit 0.
- AC7 — `push-main.sh --carry --slug tFix` — a resolved conflict beside an added file read `unknown` and `FOREIGN`, exit 1.
  The base read `tFix`, exit 0.
- AC8 — `push-main.sh --carry --slug tFix` — `z.txt`, marked by this build's own commit and rewritten without a conflict,
  read `unknown` and `FOREIGN`, exit 1. The base read `tFix`, exit 0.
- AC9 — `push-main.sh --carry --slug tFix` — the conflict in `zOther`'s folder kept at the first parent's copy read `unknown`
  and `FOREIGN`. The base read `tFix`. Both exited 1. For the file name with a double quote, `resolve_commit_build` printed
  `unknown`. It printed `tFix` at the base and with the quote pattern removed.
- AC10 — `push-main.sh --carry --slug tFix` — the octopus read `unknown` and `FOREIGN`. The base's line for it read `tFix`.
- AC11 — `resolve_commit_build 48d9696959 memory 444da5f154` — it printed `unknown`. The base printed `aCountedHours`.
- AC12 — `grep -n -i -e 'conflict' -e 'generated' -e 'who made' help/landing.md` — the section `Whose commit a merge is` shows
  the exceptions and all three limits.
- AC13 — `grep -c 'answered by the claim alone' memory/gotchas/a-combined-diff-read-as-what-a-merge-changed.md` — it printed 0.
  At the base it printed 1.
- AC14 — `push-main.sh --carry --slug tFix` — with one of the four git reads exiting 128, F7s's merge read `unknown` and
  `FOREIGN`, exit 1, in all four rows of F7af. Each row read `tFix` with its own guard removed.

**The new arms, each red and then green.** A scratch script cut the fixture functions, case 14 and the arms F7h to F7z out
of `tools/push-main.test.sh` and ran them in place of the suite. For F7s to F7z it also read each arm's merge with the base
lander and with twelve staged breaks of the built one. An arm is red where that reading is not the one it asks for.

| Arm | Red on | Its merge there |
|---|---|---|
| F7s | the check refusing every merge | `unknown`, exit 1 |
| F7t | the base; the tree not compared | `tFix`, exit 0 |
| F7u | the base; the tree not compared; only the claim's answer checked | `tFix`, exit 0 |
| F7v | the base; condition 2 removed | `tFix`, exit 1 from the `zOther` commit's own line |
| F7w | the check refusing every merge; then each of the four exceptions removed alone | `unknown`, exit 1 |
| F7x | the base; the tree not compared; one conflict excusing every path; the attribute read from the merge | `tFix`, exit 0 |
| F7y | the base; the tree not compared; the line refusing another build's folder removed | `tFix`, exit 1 from this build's edit of that folder |
| F7z | the base; the parent count not tested | `tFix`, exit 1 from the `zOther` commit's own line |

On the built lander each arm passed: F7s and F7w read `tFix` with exit 0, and the other six read `unknown` and `FOREIGN`
with exit 1. On the base F7s and F7w pass too, as the spec says.

F7h to F7r passed on the built lander, F7h with its landing.

Owed to the main loop: `push-main self-test` on the owner's typed opt-in, with its floor of 163 observed there, and the
pass legs `record door fixtures`, `portability (shell lines only shrink)`, `docs`, `help page commands`, `recall floor` and
`recall floor arms`.

## The fixes of the closing review, round 1

The review is `2026-12-24-review-TOOL-aProvenMerge-1-diff-review-round1.md`. The pass that fixed it ran on 2026-12-24, node a,
with the same kind of scratch script, cut again from `tools/push-main.test.sh` with the arms F7h to F7af. No suite and no
gate leg ran but the naming lexicon.

On the fixed lander every row of the script passed, 29 of 29 (PINNED, 2026-12-24): case 14, F7h to F7z again, and the new
rows below.

| Row | Fix | Red on | Its merge there |
|---|---|---|---|
| F7aa | H1, the named rule | the lander before this pass; its re-merge without `--attr-source` | `tFix`, exit 0 |
| F7ab | H1, the unnamed rule | the lander before this pass; its re-merge without `--attr-source` | `tFix`, exit 0 |
| F7ac | M1 | the lander before this pass; the diff without `--ignore-submodules=none` | `tFix`, exit 0 |
| F7ad | M2 | the check refusing every merge; one refusing every merge that brings a commit | `unknown` |
| F7ae | M3 | the diff without `--no-renames` | `tFix` |
| F7af, `^@` | M4 | the parent read's guard removed | `tFix` |
| F7af, `--no-merges` | M4 | the commit list's guard removed | `tFix` |
| F7af, `merge-tree` | M4 | the re-merge's guard removed | `tFix` |
| F7af, `--no-renames` | M4 | the diff's guard removed | `tFix` |

F7aa to F7ac were read on the arms' own merges, through `--carry`. A second reading called `resolve_commit_build` on merges of
the same shapes in another scratch repository, and the rows F7ad to F7af rest on it. There each break turned its own row
and no other, and the honest merge read `tFix` under all of them.

The shim of F7af prints the real answer before it exits 128. With no answer at all, a failed `merge-tree` is refused by the
diff after it, and that row could not turn red on its own guard.

The path loop was changed for the leg `shell hygiene (a loop fed by a command substitution)`. A probe of
`resolve_commit_build` read merges whose file is named `src-[z].txt`, `src-*.txt` or `a b.txt`. Each was credited where git
reported a conflict in it. The first two were refused where a hand rewrote them without one. So was `src-z.txt`, the name the
first would glob to, rewritten beside a conflict in the first.

The pin of H1 has one cost, seen in a probe. The tip marks a file `merge=ours` in the same landing that a clean merge brings
in, and this build changed that file too. Under a subject naming nothing the merge now reads `unknown`. Under
`merge: <unit id>` it reads `tFix`, since the file counts as generated. `help/landing.md` says so.

After the commit the staged breaks of F7af were read through `--carry` too, with the same verdicts. The main loop ran the leg
`shell hygiene (a loop fed by a command substitution)` on the fixed lander, and it passed. So did `portability (shell lines
only shrink)`, `help page commands` and `recall floor`.

Owed: `push-main self-test`, with its floor of 172, on the owner's typed opt-in. `record door fixtures` and `recall floor
arms` are self-tests and were not run either.

What this does not check: the suite's own run of the arms after its earlier cases, and its time. The arms of the
first pass add eight prepared merges, and those of the fix pass six more, to a suite whose leg ceiling is unchanged.
