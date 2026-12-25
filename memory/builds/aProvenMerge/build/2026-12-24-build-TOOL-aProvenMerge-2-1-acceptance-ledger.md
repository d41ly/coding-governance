# TOOL-aProvenMerge-2 — acceptance ledger

**Serves:** log TOOL-aProvenMerge-2
**Made-by:** owner
**Caused-by:** TOOL-aProvenMerge-2

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is the
builder's pass-time run on 2026-12-24, node a, against scratch repositories and scratch bare remotes outside this tree.
AC1 to AC3 ran on the fixture of the spec's section 5. The base is the lander at ba7db1a011.

**Evidences:** TOOL-aProvenMerge-2
- AC1 — `push-main.sh --carry --slug tFix` — the move out of `zOther`'s folder read `zOther` and `FOREIGN`, exit 1, with the
  claim and without it. The base read `tFix`, exit 0, for both, and so did the lander without `--no-renames`.
- AC2 — `push-main.sh --carry --slug tFix` — `é.md` edited, and `é.md` moved out, each read `zOther` and `FOREIGN`, exit 1. For
  the name with a double quote, `resolve_commit_build` printed `zOther`. The base answered `tFix` for all three, and so did
  the lander without `-z`. With `core.quotePath=false` in its place only the double quote answered `tFix`.
- AC3 — `push-main.sh --carry --slug tFix` — the move inside `tFix`'s folder read `tFix`, exit 0, with the claim and without
  it, on both landers. A lander staged to refuse any move read `unknown` for both. One staged to list no folder read
  `unknown` for the case with no claim.
- AC4 — `repro.sh tools/push-main.sh` — the uncut script printed 15 lines, each starting with `ok` (PINNED, 2026-12-24).
- AC5 — `grep -n 'counts in both' help/landing.md` — it printed one line, in the section `Whose commit a merge is`.
- AC6 — `grep -c 'shows only the new place' memory/gotchas/verdict-reads-unpinned-git-settings.md` — it printed 0. At the
  base it printed 1.

**The new arms, each red and then green.** A scratch script cut the fixture functions, case 14 and the arms F7a to F7aj out of
`tools/push-main.test.sh` and ran them on the new lander in place of the suite. A shorter cut, case 14 and F7af to F7aj, ran on
the base and on two staged breaks.

| Arm | Red on | Its commit there |
|---|---|---|
| F7ag | the base | `tFix`, exit 0 |
| F7ah | the base | `tFix`, exit 0 |
| F7ai | the base | `tFix`, exit 0 |
| F7aj | the lander staged to answer `unknown` for any commit that moves a file | `unknown` and `FOREIGN`, exit 1 |

F7aj passed on the base, as the spec says. Its subject claims nothing, so it also needs the folder list to hold this build.

On the new lander every row of the longer cut passed, 40 of 40 (PINNED, 2026-12-24): case 14, F7a to F7af again, and the four
new arms.

Two more probes ran on the fixture. A merge that itself moves a file out of `zOther`'s folder read `zOther` and `FOREIGN`,
exit 1, with the claim and without it, where the base read `unknown` and `FOREIGN`. The move of AC1 kept its answer with
`diff.renames=copies` set in the repository.

F7af keeps its meaning. With the guard on `git diff` removed from the new lander, its row for ` --no-renames ` was red and its
other three rows passed.

Owed to the main loop: `push-main self-test` on the owner's typed opt-in, with its floor of 176 observed there and its time
read, and the legs `record door fixtures`, `portability (shell lines only shrink)`, `docs`, `help page commands`,
`recall floor` and `recall floor arms`.

What this does not check: the suite's own run of the arms after its earlier cases, and a submodule pointer in another build's
folder, which the spec leaves out.
