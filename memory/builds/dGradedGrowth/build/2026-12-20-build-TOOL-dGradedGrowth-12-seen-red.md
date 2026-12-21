# TOOL-dGradedGrowth-12 — five positional plants seen red on their breaks and green restored

**Serves:** log TOOL-dGradedGrowth-12 TOOL-dGradedGrowth-3
**Made-by:** lease-dGradedGrowth
**Caused-by:** TOOL-dGradedGrowth-12

`T` is `8c7ef926a6916da913942e19b52fc4b8a77e5859`, this unit's first commit, which holds the two new plants and their
rows. No suite ran, whole or in part: no `*.test.sh` file, no slice of one and no self-test flag. Every red and green
below was made on 2026-12-20 in a scratch clone of `T` outside the repository, deleted at the end. Each break is one
edit a script refused to write unless it matched exactly one place, and each was undone, with `git diff` empty, before
the next.

Each plant ran through `gov_tag.py --fixture --plant`, and the probe compared its exit and its output with the two
fields of each of its rows in `tools/playbook/positional.py#SELFTEST_ROWS`. A row number counts that plant's rows from
1. What this record does not show: the rows were read off each plant's own run, so it does not show that the leg
reaches them. The bar's run of the leg at the close shows that.

**Evidences:** TOOL-dGradedGrowth-3
- seen-red — `tags positional selftest` — red `8c7ef926a6916da913942e19b52fc4b8a77e5859` — green `8c7ef926a6916da913942e19b52fc4b8a77e5859` — `positional-line-break`, B1: `read_git_grep` splits git's output with `splitlines()`
  - Red: rows 2, 4 and 5 failed. The reference after the Unicode break and the one after the lone carriage return were not printed, and the count line read `2 unlisted`.
  - Green: all seven rows read ok, the count line reading `4 unlisted` and `1 handed copies`.
  - Control: rows 1, 3, 6 and 7 stayed ok, so this break cannot fail them.
- seen-red — `tags positional selftest` — red `8c7ef926a6916da913942e19b52fc4b8a77e5859` — green `8c7ef926a6916da913942e19b52fc4b8a77e5859` — `positional-line-break`, B2: the read in `read_handed_lines` is text mode
  - Red: rows 5 and 6 failed. The handoff's copy was printed as an `unlisted` reference, and the count line read `5 unlisted` and `0 handed copies`.
  - Green: all seven rows read ok, the copy printed as `positional — handed:` at line 12, the line `git grep` counts.
  - Control: rows 1, 2, 3, 4 and 7 stayed ok. Rows 1, 3 and 7 stayed ok under B1 too, so neither break shows those three able to fail.
- seen-red — `tags positional selftest` — red `8c7ef926a6916da913942e19b52fc4b8a77e5859` — green `8c7ef926a6916da913942e19b52fc4b8a77e5859` — `positional-handed-listed`, B3: the test `if r in sources` of `check_positional` is never true
  - Red: all three rows failed. The plant exited 1, called the listed row `gone from the tree`, counted `1 stale`, and ended on `listed: rc=1, the note absent`.
  - Green: all three read ok, the plant exiting 0 with the `positional — listed copy:` line and `0 stale`.
- seen-red — `tags positional selftest` — red `8c7ef926a6916da913942e19b52fc4b8a77e5859` — green `8c7ef926a6916da913942e19b52fc4b8a77e5859` — `positional-no-roles`, B4: the `except LookupError` of `load_roles_lib` catches another type
  - Red: both rows failed. The plant ended in a `LookupError` traceback at exit 1. Row 1's text was still printed, so that row failed on the exit alone.
  - Green: both read ok, the plant exiting 2 with `tags: refused` and a sentence naming `roles_lib.py`.

**Evidences:** TOOL-dGradedGrowth-12
- seen-red — `tags positional selftest` — red `8c7ef926a6916da913942e19b52fc4b8a77e5859` — green `8c7ef926a6916da913942e19b52fc4b8a77e5859` — `positional-forked-return`, B5: the read in `read_grandfathered` is text mode
  - Red: its one row failed. The plant exited 1 with the citation `unlisted` and `0 grandfathered`.
  - Green: it read ok, the plant exiting 0 with one `positional — grandfathered:` line at line 2 of the record.
  - Control: all seven rows of `positional-line-break` and all four of `positional-forked-before` stayed ok under B5. That is the gap M3 of the review reports.
- seen-red — `tags positional selftest` — red `8c7ef926a6916da913942e19b52fc4b8a77e5859` — green `8c7ef926a6916da913942e19b52fc4b8a77e5859` — `positional-grep-fails`, B6: the raise on `returncode > 1` in `read_git_grep` is never taken
  - Red: both rows failed. The plant exited 0, printed `the section reader answered 0 rows` and ended `tags: green`.
  - Green: both read ok, the plant exiting 2 with `git grep failed:` from the section reader and from the whole check.
- seen-red — `tags positional selftest` — red `8c7ef926a6916da913942e19b52fc4b8a77e5859` — green `8c7ef926a6916da913942e19b52fc4b8a77e5859` — `positional-grep-fails`, B7: `read_positional` catches the `TagError` and reads no hits
  - Red: row 1 failed, the plant printing `the section reader answered 0 rows`.
  - Green: both read ok.
  - Control: row 2 stayed ok at exit 2, since the file:line reader refuses first. Row 1 is there for this break.
