# TOOL-aPunctualDriver-4 — acceptance ledger

**Serves:** log TOOL-aPunctualDriver-4
**Made-by:** owner
**Caused-by:** TOOL-aPunctualDriver-4
**Origin:** written

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation is the builder's, on
2026-12-23, node a, over scratch repositories.

**Evidences:** TOOL-aPunctualDriver-4
- AC1 — `python tools/policy/check_policy.py --fixture reader-coverage-added` — each sub-case of the table gave its answer, and so did a tenth
  the spec does not list: a live spec that declares a directory above the catalogue, red. 0 assertions were wrong. The
  fix pass added five sub-cases to `reader-coverage-added`, and all fifteen gave their answer.
- AC2 — `check_reader_coverage` — over a scratch clone at `7ff956656d` with the remote's main at `1f80ac2362` it found
  `memory.library-views` and `gotchas.fields` and nothing else, and at the parent commit it found nothing.
- AC3 — NOT MET. `python tools/run-gates/pass_legs.py --report` answers `over-cap` for `policy check`, and `hook destinations` stays selected.
  `--check` and `--budget` exit 0, with 28 legs at 551.3 s of 600 s (PINNED 2026-12-24). The main session timed the command alone at
  `c2f460779a`: 25 completed runs took 46.8 to 171.0 s, on a node other sessions were loading (PINNED 2026-12-24). This row first read as
  met, on the fastest of them. The cost row now holds the slowest, by deviation 12, and TOOL-aPunctualDriver-8 carries what is left.
- AC4 — `unattended.sh --preflight` — named the first unit alone with both keys, right before `preflight OK` at exit 0. With the first
  declaration removed it printed the `none of 2 live spec(s)` line. Since the fix pass, over two DEFERRED specs that leave the
  file undeclared and no live one, `--preflight` prints `none of 2 DEFERRED spec(s), none being live,` in its place.
- AC5 — `unattended.sh --plan <slug>` — alone and with `--paths` the output equals that of the driver at `c7f69e1249` over the same fixture. The
  `git diff --name-only 2199c446a0` over the guard's files and `.governance/` printed nothing.
- AC6 — `grep -c "added since"` — printed 3 for `tools/policy/README.md` and 3 for `help/policy.md`, which names the three ways out.
  `grep -c "owner-only write"` printed 2 for each verbs guide, and the two are equal byte for byte.
- seen-red — `policy fixtures` — red `90aac723de` — green `90aac723de` — `check_reader_coverage` grades no added key, `new = set()`, and 8 assertions of `reader-coverage-added` were wrong (PINNED 2026-12-23)

**The fixture case, seen red.** Each rule was cut alone in the checker's source and all ten sub-cases ran over it:

- the added keys not graded: the eight sub-cases that grade one were wrong.
- the three ways out dropped from the finding: the five red ones were wrong.
- the live carrier not asked: `added-live-reader` was red.
- any live carrier taken: both sub-cases of the unit's own spec and `added-no-path` were green.
- a spec with no path taken: `added-no-path` was green.
- the directory test cut: `added-under-own-directory` was green.
- the status test cut, and `all` read as `any` over the DEFERRED carriers: `added-closed-beside-deferred` was green each time.
- the DEFERRED disposition cut: `added-deferred` was red.
- the test for the owner's spec cut: `added-foreign-owner` was red.
- the compare with the base cut: `added-on-main` was red.

**The driver's arms, seen in scratch.** The new arms ran alone, in four parts, over a small fixture of their own. All 7 assertions
passed on this driver. With the list setting the driver's `status`, the assertion on the exit status failed at 1. Three more breaks
were read by calling `print_owner_writes` alone over the arms' specs:

- the status filter cut: the DEFERRED unit was listed beside the live one.
- the one read given the first spec alone: the second unit was missing.
- the DEFERRED specs left out where none is live: the count line stood where two units were expected.

A base with no catalogue, with one that is not TOML and with one that is not UTF-8 each printed `no added key was graded:` and its reason. A key
of a landed owner that the branch added kept the `landed at` text.
The list over the 91 specs of dLinkedLibrary at `1f80ac2362` named unit 52 alone, with both keys and three more words (PINNED 2026-12-23).

**The fix pass after the closing review.** Items L2, M2, M3, M5, M4 and L1 of the review's round 1. The changed blocks of the
driver suite ran alone in scratch, over its own helper functions and a small fixture, and every assertion passed on this driver.
Each break below was staged in a copy of the driver, or of the checker's source, or in the fixture's git:

- L2, the count line calling DEFERRED specs live: the new preflight arm failed on `none of 2 live spec(s)`.
- M2, the reset at the next heading cut in `write_card_route`: the card that leaves its route section got no route, and only that
  arm failed. The owner line's test cut: another session's card got none, and only that arm failed.
- M3, `git log --topo-order --cherry-pick` failing under a full `--resume`: all four uses of `check_main_unchanged` failed on the
  `is unknown` line. The origin moved away: all four failed on the `was not fetched` line. The old arms passed over both.
- M5, in `check_handoff_product`: the witness's refusal ignored, the failure of `rev-list` ignored, that of `diff-tree`
  ignored, and `--root` cut. Each made its own case fail. The last three settled a hand-off that must be refused.
- M4, the line that gives the reason cut from `check_reader_coverage`: the four sub-cases of `RC_UNCOMPARED` were wrong, and the
  other eleven were right.
- L1, the pattern test cut from `derive_live_readers`: `added-under-own-glob` was green, and it alone was wrong.

No arm showed a function under test wrong, so the one change of shipped behaviour is the count line. The driver gains no refusal
site: its `fail` calls number the same as at `5de7c367ce`.

What this does not check: a kit that sits in no repository, which `reader-coverage-added` leaves out, the suite's own run, the whole
of `policy fixtures`, and the cost the new case adds to that leg.
