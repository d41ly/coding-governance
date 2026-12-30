**Serves:** log TOOL-aSelfIndexedClose-2
**Caused-by:** TOOL-aSelfIndexedClose-2

# Acceptance ledger — the instructions order a brief the renderer takes

Node `a`, 2026-12-30, Python 3.15. The builder made each observation over the base 609c8f78ad and over its fix `f91b44d263`. The
main loop made those of AC1 and AC4 again. No gate, suite or bar ran. `<arm>` is the command of the spec's section 6.

**Evidences:** TOOL-aSelfIndexedClose-2

- AC1 — `python -B -c` over `check_brief_texts_arm` — 31 checks and no failure over the fix. Over the base texts it ends with 14 failures: six
  headings missing and one refused render for each of the two texts.
- AC2 — `gov-spec-writer.agent.md` with `limitations` made required, in a scratch copy — the arm names both texts and that key.
- AC3 — `grep -c 'later render'` over `.claude/skills/build/SKILL.md` — 1, and the old clause 0. The two cuts of step 6 hash equal.
- AC4 — `git grep -l 'other four sub-heads'` — prints nothing. The suite's `QF5` rows, its fold block run alone, pass over the fix, and the route row fails
  over the base harness.
- AC5 — `grep -c 'The prompt' help/deviation-close.md tools/workflows/README.md` — 1 for each. Both passages were read whole.
- seen-red — `roles render selftest` — red `c4623b6c69` — green `c4623b6c69` — the prompt heading taken out of the fold text, the items heading out of step 6, the option left bare in the fold text, and its value turned to the record in step 6, one at a time by a direct call of the arm

## One suite row the pass left red

The same direct run of the fold block ended `executed 15 assertions, st=1`. The row `FF3 AC6 ...orders a record whose Goal opens FOLD:` still
looks for the base's words, "Its Goal opens", which the new text spells with the heading `### Goal`. The base suite over the base harness ends
`st=0`, so the pass caused it. The bar holds that suite back, so no gate would name it. The build's fix pass owes the repair.
It made it: see below.

The whole of `unattended-build.test.sh` is owed and waits for the owner's typed opt-in. The main loop ran `render_agents.py --selftest` over
`c4623b6c69`, and it passed.

## Round 1's repairs

The builder of the fix pass made these observations on 2026-12-30, over its working tree at the parent `e4b8f9c1be`. No suite, bar or self-test ran.

- M1 and M2, `check_brief_texts_arm` called directly — 40 checks and no failure. Each text was then broken three ways, one at a time: the
  option left bare, the rule taken out, and its value turned to `<that record>`. Each of the six runs ended with 2 failures. The first names
  the broken text as stating no rule for a later render. The second says that the two texts state two rules.
- The red row and `QF5_ROUTE`, the fold block of the harness suite run alone, from `CHILD_FF3` to the last `QF5` row — over the new harness
  `executed 15 assertions, st=0`, the row `FF3 AC6 ...orders a record whose Goal opens FOLD:` among them. Over the harness at `f91b44d263` it
  ends `st=1`, and `QF5 AC7 the route survives whole, to the order's end` is the row that fails.
- The build's file `2026-12-30-build-TOOL-aSelfIndexedClose-2-deviation-3.md` says where the two texts and the arm's cut leave the wording of the spec's section 4.
