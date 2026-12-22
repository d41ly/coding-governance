# TOOL-dWellOiledMachine-122 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-122
**Caused-by:** TOOL-dWellOiledMachine-122

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `59a4fcd05`. It writes no product path and edits no other spec: by S2
the rev bump of spec 121 was the spec passes', and specs 115 and 121 are CLOSED and stay frozen (P19). This pass
observes AC1 to AC3 at HEAD on 2026-12-18 and closes the spec. `<spec N>`, `<X of spec N>` and `<§K of spec N>` are
as the spec's §6 defines them; a bullet is sliced from its label to the next column-0 `- **` label or heading and
flattened with `tr -s '\n ' ' '`. Every command below ran from the repository root in Git Bash.

**Evidences:** TOOL-dWellOiledMachine-122
- AC1 — `<AC4 of spec 121>` piped to `grep -cF "grep -o 'python -c"` printed `1`, to
  `grep -c "keeps the .ok. exemption"` printed `1`, and to `grep -c "over .<spec 90>. and over .<spec 115>."`
  printed `0` (PINNED 2026-12-18). Liveness: over `git show fe079c7c5^:<spec 121>` the same three greps printed `0`,
  `0` and `1` (PINNED 2026-12-18), so the criterion reads red on the AC4 that counted over the whole of spec 115.
- AC2 — `<§4 of spec 115>` piped to `grep -o 'python -c "[^"]*"'` cut one span (PINNED 2026-12-18), the walk; piped
  on to `grep -c "not in ok"` it printed `0` and to `grep -c "subprocess calls"` it printed `1`, and
  `grep -c "not in ok" <spec 115>` printed `3` (PINNED 2026-12-18). Liveness: over `git show 454dbf8d7:<spec 115>`
  the cut walk counted `not in ok` `1` and `subprocess calls` `1`, and the whole file `5` (PINNED 2026-12-18), so the
  criterion reads red on the walk that kept the exemption; a scratch section holding no `python -c "` span, cut the
  same way, counted `subprocess calls` `0` (PINNED 2026-12-18), so an empty cut reads red too.
- AC3 — `awk '/^## 9\./{p=1;next} /^## 10\./{p=0} p' <spec 121> | tr -s '\n ' ' ' | grep -c "TOOL-dWellOiledMachine-122 (finding 1:"`
  printed `1` (PINNED 2026-12-18): spec 121's revision log records this unit's amendment; at `fe079c7c5^` it printed
  `0` (PINNED 2026-12-18).

All probes together ran in 1 s of wall time (PINNED 2026-12-18).

Found while probing, folded by M3 with no criterion's intent moved:
- S2's route: the amendment entered spec 121 at `fe079c7c5` (`git log -S "TOOL-dWellOiledMachine-122 (finding 1:"`
  over spec 121), whose subject reads "units 122 to 126", naming this unit by range, spells none of
  `TOOL-dWellOiledMachine-90` to `-94`, touches spec 121, and carries `Pass: none` (PINNED 2026-12-18). It lands after
  unit 90's build `cd9a7e690` (`git merge-base --is-ancestor fe079c7c5 cd9a7e690` exits 1), so it did not precede the
  first code pass as S2 states; that is the ordering §8 F1 records and settles by AC3's rewrite.
- Files touched names spec 121 and the build README; spec 121 is CLOSED and frozen and was not written, and the
  README changes only by the build index render.
- §10 cites the ordering predicate's library by line, and that line has drifted. At HEAD it is found by symbol:
  `build_commit` in `tools/unattended/lib-unattended.sh` (DERIVED, by grep). No criterion reads the line cite.
- The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets it CLOSED.
- The brief was already recorded for this unit by the `--brief` verb before the pass began (RUN.md's brief row for
  `TOOL-dWellOiledMachine-122`), so the pass did not record it a second time.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
