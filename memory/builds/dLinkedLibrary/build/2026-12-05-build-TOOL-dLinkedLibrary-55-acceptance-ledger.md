# TOOL-dLinkedLibrary-55 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-55
**Caused-by:** TOOL-dLinkedLibrary-55

No merge bar, no self-test suite and no gate leg but the naming lexicon ran in this pass. Its probes
ran on 2026-12-05 from base `16be11c2e8f770058f3f76b72deae020555eff78`, each a run of the criterion's
own command at the worktree root, or a fixture repository composed under the run's temp directory by a
scratch probe. The arm spells the library's directory name once, in the variable `LD`, so the suite
carries no `<kit>/<file>` literal for the `install-prefix (shipped surface)` leg's rule 3 to count; the
copy it writes still holds the exact source line S2 names. Every line marked OWED is the main loop's at
the close, as are the legs of the spec's Gates section that this ledger names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-55
- AC1 — `# >>> region_sh` — the spec-writer's probe `probe-rev3.sh`, run over this worktree with its scratch under `%TEMP%/mf55`, copied HEAD's `tools/check-microformats.sh` (unchanged by this pass, so the tip's bytes) alone into `pfx/kits`: the copy alone exited 0; the copy with every line from `# >>> region_sh` to `# <<< region_sh` replaced by the source line exited 2, printing the source line's `No such file or directory` line and then `region: command not found`; that stripped copy beside the tip's `tools/lib/region.sh` placed at `pfx/kits/lib` exited 0 (DERIVED from the builder's probe). The arm itself, cut from the suite and run against the tip's gate and broken copies of it by a scratch harness: green on the tip's gate; its first assertion red on a gate whose block is replaced by the source line; its second red, at exit 0, on a gate whose markers are renamed so the strip leaves the block (DERIVED from the builder's probe). OWED: the `New arm:` in `tools/check-microformats.test.sh`, seen RED at the close, and the `micro-format gate selftest` leg.
- AC2 — `pfx/kits` — at the pass's tip `grep -n "pfx/kits"` printed the arm's `PK="$TMP/pfx/kits"` line, `grep -n "# >>> region_sh"` the awk strip step, `grep -c "set -u"` printed 1 (PINNED at the pass's tip), the suite's own, and `grep -n "^FLOOR_ASSERTIONS="` printed `FLOOR_ASSERTIONS=22` (DERIVED: the floor at base plus the arm's two assertions). A probe calling `tools/lib/region.py#check_exclusion` on the strip line took it as X6, a parity-block read, the census's only hit in the suite (DERIVED from the builder's probe). OWED: the `python resolver (behaviour + inline parity + idiom ban)` leg's tree-wide census at the close.
