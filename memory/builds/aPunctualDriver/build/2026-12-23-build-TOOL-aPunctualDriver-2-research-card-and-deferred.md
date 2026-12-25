# The card written by dispatch, and deferred specs refused early: what was tested and what won

**Serves:** research TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-6
**Caused-by:** TOOL-aCountedHours-7

kind: research-return

One researcher answered `2026-12-23-prompt-TOOL-aPunctualDriver-2-question` in a scratch clone. No candidate was built. Every figure is
PINNED 2026-12-23 on node a, which other sessions kept busy.

## Unit 2: the card

**The premise of row 4 no longer holds.** Since `b4729360a5` of 2026-11-10, `checkRouted` in `tools/hooks/scratch-guard.js` admits any buildable
unit that has a dispatch row in the build's run-state file, as long as the card routes that build with at least one unit line. So an append for
each unit is not needed, and one for each build is.

| Candidate | Test that could reject it | Result |
|---|---|---|
| A-1: change the texts alone | a product write with no route on the card and the unit dispatched | rejected: the write was denied |
| A-2: `--dispatch` appends for every unit | it costs what the hand append costs | rejected: an append took 67 s (PINNED 2026-12-23), and it drops a sibling in flight from the route |
| **A-3: `--dispatch` appends only where the card does not route this build yet** | a second dispatched unit, not on the card, is refused | survives: it was admitted |
| A-4: the gate reads the dispatch rows with no route on the card | the code supports it already | rejected: it would loosen a guard of another kit |
| A-5: the driver writes the card itself | it repeats the lock, the cap and the route rules | rejected by reading: `write_session_card` and `check_card_route` own them |

- The test is plain bash over `.claude/orientation-card.md` after `stage_or_fail`: skip where line 2 names this session and `## route` names this
  build with a unit. A route that names another build is denied, so the build is compared.
- Otherwise the kickoff check script's `--card --append --session <sid>` runs once, bounded. The route names the unit, its spec and, as its brief, the
  build's README, which rule R5 of that script accepts. The unit's own brief usually comes after the dispatch. The session id is `CLAUDE_CODE_SESSION_ID`.
- `run_bounded` closes standard input, so the section reaches the script through a file.
- A refused append left the card's bytes as they were. Any failure prints one line, and the dispatch stands with exit 0. That covers no card, no session
  id, no kickoff kit, a card with no READY line (rule R6) and a card at its cap. An `--append` with no card exits 2 and creates nothing.
- A refused dispatch never reaches the write.
- The brief skeleton in `skills/session-kickoff/manifest-check.sh` says to append again when the unit set changes. It should ask for that only
  when the build changes. Step 2 of the build Skill stays, because an attended build has no run-state file.
- Limit: later units are admitted and not listed on the card. A spawn whose marker names an `item=` tag needs its unit there.

## Unit 6: forked and deferred specs

| Candidate | Test that could reject it | Result |
|---|---|---|
| B-1: `--check-specs` refuses both with exit 1 | a caller reads exit 1 as do not commit | rejected by reading: the spec committer in `tools/workflows/instructions.toml` does |
| **B-2: `--check-specs` names both at exit 0, and `--dispatch` refuses a DEFERRED spec right after `check_unit_spec`** | another check before the slow one stops a deferred unit already | survives: today a DEFERRED unit started the checker and was recorded |
| B-3: `--dispatch` refuses only where `check_unit_deferred` holds | a DEFERRED spec with no defer row still reaches the builder | rejected: it was admitted, and the write gate denies on the spec status alone |
| B-4: refuse inside `check_unit_spec` | `--check-specs` then exits 1 | rejected, as B-1 |

- The facts are in memory already: `_cu_state` holds FORKED after `check_unit_spec`, and `SPEC_ST` holds the status after `load_spec_facts`.
- The line that says no spec carries a refusal is printed only where neither kind exists. Extra lines at exit 0 break no caller found.
- The refusal says to set the spec back to INPROGRESS first. An arm of `tools/unattended/unattended.test.sh` dispatches a DEFERRED unit and expects
  success, so it sets INPROGRESS first.
- Of 88 past dispatches after a defer row, 5 had a DEFERRED spec in the commit that carried the row (PINNED 2026-12-23).
- **The driver holds 351 refusal sites and its ceiling is 352** (PINNED 2026-12-23). This refusal takes the last one, so units 1 to 5 add none.
