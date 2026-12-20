# TOOL-dWellOiledMachine-99 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-99
**Caused-by:** TOOL-dWellOiledMachine-99

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `10161fdb8`. It writes no product path: by S1 and S2 the superseding
S3 and §5 lines are this spec's own text, and spec 95 is CLOSED and stays frozen. This pass observes AC1 to AC4 at
HEAD on 2026-12-18 and closes the spec. `<spec N>` and `<X of 99>` are as the spec's §6 defines them, each bullet
cut by `awk` from its column-0 label to the next column-0 `- **` label or heading and flattened with
`tr -s '\n ' ' '`. Every command below ran from the repository root.

**Evidences:** TOOL-dWellOiledMachine-99
- AC1 — `<S1 of 99>` piped to `grep -c "neither TOOL-dWellOiledMachine-90 nor TOOL-dWellOiledMachine-93"` printed
  `1`, and to `grep -c "build_commit"` printed `1` (PINNED 2026-12-18).
- AC2 — `<S2 of 99>` piped to `grep -o "ancestry half" | wc -l` printed `2`, and to `grep -c "build commit"` printed
  `1` (PINNED 2026-12-18).
- AC3 — `git log --reverse --format=%s 0d8692025..HEAD -- <spec 90>` piped to the spec's unit-95 `grep -E` and
  `head -1` printed one subject, that of `24ceb3147`: "spec(dWellOiledMachine): TOOL-dWellOiledMachine-95 hands spec
  90's S1 whole to unit 93 and deletes spec 93's revert, before unit 90 builds"; that subject piped to the spec's
  `grep -cE` for units 90 and 93 printed `0` (PINNED 2026-12-18). `0d8692025` is still the commit adding spec 95, by
  `git log --diff-filter=A --format=%h -- <spec 95>` (PINNED 2026-12-18).
- AC4 — `for c in cd9a7e690 01fb6edd9 9a3f2457e eba3fa9b6; do git merge-base --is-ancestor 24ceb3147 $c || echo $c; done`
  printed nothing, and each of the four is a distinct `TOOL-dWellOiledMachine-90` build commit, so the ancestry is
  strict (PINNED 2026-12-18).

Found while probing, folded by M3 with no criterion moved: §2 S1, §4 Evidence and §10 cite `build_commit` at
`tools/unattended/lib-unattended.sh:1186`; at HEAD it is defined at line 1850 (PINNED 2026-12-18). The behaviour S1
and §4 rely on holds there: the record-surface exclusion still keeps a build-folder-only commit from being a unit's
build commit. The spec is frozen beyond its status header, so the cite stands as written and is named here.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
