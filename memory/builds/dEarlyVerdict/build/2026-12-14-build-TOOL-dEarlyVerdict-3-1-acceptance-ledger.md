# TOOL-dEarlyVerdict-3 — acceptance ledger

**Serves:** log TOOL-dEarlyVerdict-3
**Caused-by:** TOOL-dEarlyVerdict-3

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is
the builder's pass-time probe of this unit's own code on 2026-12-14, node d, from base `aef96bf9`: AC1 and AC2
by a `python` probe importing `deviation_join`; AC3 by the module's own `--fixture` CLI; AC4 by one probe over
the history at `527e0c25`; AC5 over a temporary index outside the repository, built as section 6 states it;
AC6 by its grep. One suite arm is owed a RED-first observation at the close, named by the spec's `New arm:`
line: the `cite-only` and `cite-figure` plants, run by `routed_commits.py --selftest`, with `check_material`
comparing the stripped bytes without `derive_cited_form`.

**Evidences:** TOOL-dEarlyVerdict-3
- AC1 — `derive_cited_form` — a figure followed by `(PINNED, x)` and by a `(PINNED: a.md@0123abc:9)` citation read equal; so did two backticked shas, a figure with and without a bare mark, a sentence on one line and wrapped onto two, and section 4's first two plant lines. `of 8660` against `of 8661`, `was trimmed` against `was cut` and `12345678` against `12345679` read unequal.
- AC2 — `check_material` — the citation edits of `b0faefd01` replayed alone over `b0faefd01^`'s text read False; with `of 8660` then made `of 8661` it read True, and the real pair read True.
- AC3 — `--plant cite-only` — `--fixture --plant cite-only --policy refuse` exited 0 with no member of FIX-dTrueNorth-46; `--plant cite-figure` exited 1 printing `at FIX-dTrueNorth-47@rev-1 (spec-revised): recorded by nobody`.
- AC4 — `git log --no-merges --since=2026-12-01 527e0c25` — over the 1227 revisions of a spec under `memory/builds/*/spec/` with both texts present, 560 read material at BASE's test and 538 after; the 22 that flipped are of `3154c5765` (4), `295ecad06` (15), `0e7b1a1ae` (1) and `0cc9bb8ff` (2), and none flipped the other way.
- AC5 — `--staged` — `$S` staged in a temporary index through the `sed` that turns `(PINNED: tools/` into `(DERIVED: tools/`, one line changed, exited 0 with `1 admitted · 0 refused`.
- AC6 — `citation form` — the grep printed lines of `help/deviation-close.md`, the README's `deviation_join.py` row and the module docstring, each naming `derive_cited_form` or the citation form and that a changed figure stays material.
- seen-red — `routed-commits selftest` — red `527e0c25c` — green `f2500596a` — the `cite-only` and `cite-figure` plants run directly: on the base `deviation_join.py --fixture --plant cite-only` exits 2, no such plant; restored, cite-only exits 0 and cite-figure exits 1 naming its rev-1 member
