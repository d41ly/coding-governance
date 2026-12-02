**Serves:** log KICK-aKeptRoute-1
**Caused-by:** KICK-aKeptRoute-1

# Acceptance ledger — KICK-aKeptRoute-1, the stored card's one write door

Node `a`, 2026-12-02. Every observation below was made in the fourth build pass, on the working
tree over `051296fab` holding the unit's whole change, before its commit. The change is the third
pass's patch, applied clean to every product path. Each plant was run alone by direct CLI,
`bash skills/session-kickoff/card-store.fixture.sh --plant <case>`, under a 300 s bound. No suite,
no bar and no `--selftest` ran.

**Evidences:** KICK-aKeptRoute-1

- AC1 — `skills/session-kickoff/manifest-check.sh` — the first grep printed 0 and the second printed
  1: no line truncates or appends to `$CARD_FILE`, and `write_card_file` has one call, inside
  `write_session_card`.
- AC2 — `write_dir_lock_wait` — in the function's own text it is at line 6, the first
  `extract_card_parts` at line 13, the `mv -f` onto `$CARD_FILE` at line 61, `write_card_file` at
  line 65 and the one `remove_dir_lock` at line 66.
- AC3 — `tools/lib/gov-feed.sh` — the diff of the two `gov_feed_sh` blocks printed nothing and
  exited 0, over a block of 496 lines.
- AC4 — `tail-replay` — exit 0 in 108 s, three lines, each ending `held`: one for the fresh
  observation, one for the untracked and one for the commit.
- AC5 — `tail-lookup` — exit 0 in 87 s, two lines, each ending `held`: the oriented and the
  sentinel observation. `position-disagrees` exited 0 in 60 s with two lines,
  `follow-foreign-after-cached` in 71 s with four and `follow-foreign-after-offline` in 94 s with
  four, every line ending `held`. The last row of each `follow-foreign-after-` plant is the revised
  one: the lookup keeps t1's authored tail and takes the published `## pointers` section.
- AC6 — `tail-pointers` — its `AC6 write` line and its `AC6 write, planted` line each ended `held`.
- AC7 — `tail-pointers` — exit 0 in 145 s, five lines, each ending `held`, three of them the
  boundary, the pointers verb and the follow observation.
- AC8 — `tail-race` — exit 0 in 111 s, under the 300 s bound, two lines, each ending `held`: the
  staged round, and the 4 unstaged rounds with `lost: none`. `tail-lookup` ran beside its unstaged
  rounds.
- AC9 — `check_card_kept` — the seven rows that call it all printed `held`: the three of
  `tail-replay`, the oriented row of `tail-lookup`, and the boundary, pointers verb and write rows
  of `tail-pointers`. The function compares the card file's body to the stored card in the same
  test as the authored tail.
- AC10 — `tail-lock` — exit 0 in 56 s, and its `AC10 held` line ended `held`.
- AC11 — `tail-lock` — its `AC11 dead` line ended `held`.
- AC12 — `FLOOR_ASSERTIONS` — the grep printed the pin at 449 under a line reading
  `+5: RAISED by KICK-aKeptRoute-1 S8`; `git show 7c685cecc:skills/session-kickoff/manifest-check.test.sh`
  holds it at 444.
- AC13 — `help/orientation-card.md` — the grep printed 1. The staged diff's stat, read before the
  commit, names `memory/guides/SESSION-KICKOFF.md` with 2 lines changed, its `last-audit` re-stamped
  to `051296fab`.
- AC14 — `tools/run-gates/selftest-budgets.txt` — the staged diff's stat, read before the commit,
  names the file with 2 lines changed. The grep for `KICK-aKeptRoute-1` printed 1, the awk printed
  6045, and the diff of `tools/gate-legs.json` against `7c685cecc` printed nothing.

- seen-red — `manifest-check self-test` — red `7c685cecc037` — green `0b37e146e5c7` — this build's `card-store.fixture.sh` run by direct CLI over the base's engine and hook from a detached worktree: `tail-replay`, `tail-lookup`, `tail-pointers`, `tail-race`, `tail-lock` and `incident` each exited 1 with a MISSED line, and each held at the green commit by the builders' direct runs; the suite itself did not run

## What this ledger does not claim

- No row of `tail-race` or `tail-lock` calls `check_card_kept`, so AC9 is observed over the plants
  of AC4 to AC7 alone. `tail-race` reads the route's unit count and the `item —` line, and
  `tail-lock` compares the stored card to a copy.
- The budget row's 515 s is the third pass's reading of the five plants, kept as written. This
  pass read them again at 507 s summed, with plants overlapping, so neither sum is a measurement of
  the suite.
- No plant was run at the base in this pass. The RED-first observation of the five `tail-` plants
  is the close's, by the spec's `New arm:` line.
- The kickoff suite did not run, so the floor of 449 has no reading against the suite's own count.
