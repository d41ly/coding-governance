**Serves:** diff-review TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aUntrackedPacket-1

# Diff review, round 3: TOOL-aUntrackedPacket-1, the commit that repaired round 2's items

Tier-2 · 2026-12-24 · on `branch/fix-packet-bd1303` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range is one commit, `b80004ce9f`. It repairs what round 2 confirmed. Round 2's report is not on this branch: it is `2026-12-24-review-TOOL-aUntrackedPacket-1-diff-review-round2.md` at commit `c4936f25ea`.

Line refs are pinned to blobs at the reviewed sha `b80004ce`. `packet.py`, `open.py`, `schedule.py`, `carries.py`, `deviations.py`, `asbuilt.py` and `bare-ids.py` are the seven dClosedLoop instruments under `memory/builds/dClosedLoop/build/`. A **re-pin** (`packet.py --repin <instrument>`) inside a live chain run runs the graded commands on the old and the new version of an instrument. If it reads `same`, the pin moves with no reason given. **CP13** is the arm of `tools/chain-packet.test.sh` that guards this compare.

**Reviewed range:** `aa8261027d5caf454d8e94d03540aa66731efbaf...b80004ce9f9b1113b0ab1dbd34aeedad937a9028`. **ROUND 3.**

## Verdict: CLEAN WITH FIXES

**Nothing here should stop the push.** Two items were confirmed, and neither is a false `same` today.

- **R3-M1 (MEDIUM, does not stop the push):** CP13 does not hold what the new whole-render command for `open.py` prints, beyond one README.
- **R3-L1 (LOW, does not stop the push):** the registry's list of the records CP13 reads was not updated with the suite header.

### Is each round 2 item closed?

| Round 2 item | State | Why | Stops the push? |
|---|---|---|---|
| R2-H1, `schedule.py` left out of three rows | closed | The rows of `carries.py`, `deviations.py` and `bare-ids.py` now hold `schedule.py`'s table (`packet.py@56e2e6c6:630`). | no |
| R2-H2, a changed render hidden behind the first differing line | closed | The whole as-built view is written and its bytes compared (`packet.py@56e2e6c6:624`). Every file `open.py` renders for the opening is printed whole and compared (`:627`). The guard on the second is thin: R3-M1. | no |
| R2-H3, the arm that certified the incomplete table | closed | CP13 now records which instruments each command really executes, through helpers, functions and child processes, and requires the command in each one's row. | no |
| R2-M1, exits and openings unguarded | closed | CP13's literal table holds both fields, and its loop adds exit 2 and each admitted exit with a refusal text. | no |
| R2-M2, a re-pin of `bare-ids.py` always times out | left open on purpose | The fix brief puts it out of scope. It reads `unmeasured`, so it fails closed. | no |

"Closed" rests on reading the code, and no confirmed finding contradicts it. The commit message says each new check was seen red by a direct probe. It also says the suite itself has not run, so CP13 has no full run on this commit yet.

### Can a re-pin still read `same` over an output nobody compared?

**Yes, in one place, and it is older than this commit.** Some modes of `open.py` and `deviations.py` are in no graded row:

- `open.py --carriers`, `--carriers --check`, `--families` and `--driver-builds`, and the owed rows that only `open.py --write` adds;
- `deviations.py` run without `--report`, with or without `--policy`.

An edit that changes only one of those outputs would read `same`. All five lenses raised this, as ids 1, 2, 3, 5 and 7. The skeptics found the facts true and refuted all five as out of scope: the base commit `aa8261027d` had the same gap, and this commit neither opened nor widened it. The docstring of `packet.py` names the limit, `a change the graded commands neither print nor write`. The five are therefore not counted, graded or listed as items here. One skeptic called the gap a real leftover that merits its own follow-up. It does not stop this push.

**Did this commit open a new way to a false `same`?** No confirmed finding shows one.

## Review shape

Intensity **full** · raw **8** · confirmed **3** · refuted **5** · merged **0** · unverified **0** (0 uncertain) · precision **0.38**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |
| correctness | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |
| seams | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| verification | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| intent | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |

The 3 confirmed findings form **2 items**. R3-L1 holds two of them.

Adjudicated, by item: **0 BLOCKER · 0 HIGH · 1 MEDIUM · 1 LOW** (2 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 0 HIGH · 1 MEDIUM (id 6) · 2 LOW (ids 4, 8)** (3 findings).

Every finding keeps its binding grade.

### Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Verdict hygiene: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 3 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 3 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 31 items, acquired by the harness from `--for-diff` over the range, each assigned to exactly one of 5 lenses: security 7, correctness 6, seams 6, verification 6, intent 6.
- By design: the caller's byDesign.
- Shown to synthesis: 5 refuted findings and 0 same-address pairs. No refuted finding is a twin of a confirmed one. The five concern `open.py` and `deviations.py` modes that no row runs, and R3-M1 concerns the text of a row that does run.
- Dispositions: unclassed is `refuse`. 31 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

No lens or batch died, and no verdict was demoted or discarded. Nobody ran a real `--repin` or a self-test suite for this review, because the brief forbade both.

## MEDIUM

### R3-M1. CP13 does not hold what the `open.py` render command prints (id 6) — does not stop the push

- **Where:** `tools/chain-packet.test.sh@b2cd9f39:825`, where CP13 names each graded command. The command itself is `OPENING_DRIVER`, `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@56e2e6c6:128`.
- **What is wrong:** `OPENING_DRIVER` is a short inline script. It loads `open.py` and prints every file the opening renders, then the contract rows. It is the whole fix of R2-H2 for `open.py`, and CP13 never checks its text or its full output:
  - The table check turns any `-c` command into the fixed label `open.py derive_opening`, without reading the script.
  - The row check covers the label, the written path, the exits and the opening line.
  - The run check compares the output with itself.
  - The one planted difference, `LATER["open.py"]` at line 850, changes the README of a single build.
- **Consequence:** a later edit could make the script skip every `BACKLOG.md`, the owed backlog or the contract rows, and CP13 would stay green. A changed backlog render could then read `same` again. `open.py --check` does not cover for it: for the owed backlog it looks only for the ask and SEV rows, and for any other file it prints only the first differing line.
- **Why it does not stop the push:** the shipped script is correct. The finder ran it, and it printed the README and BACKLOG files and the contract rows. This is a missing guard for a later edit.
- **Fix (judged SOUND by the skeptic):** in CP13, load `open.py` and assert that the command's whole stdout equals the opening line, then every path and text that `derive_opening(date)` returns, then the contract rows. Normalise line endings first, for Windows. The finder also offered three planted differences instead. The skeptic called that weaker, because it would miss a script that skips another build's README.
- **Left-shift gate:** that assertion, in the `chain-packet self-test` leg. See it red first by a direct probe, with a script that skips paths ending in `BACKLOG.md`.

## LOW

### R3-L1. The registry's list of the records CP13 reads is out of date (ids 4, 8) — does not stop the push

- **Where:** `tools/govkit/registry.toml@9c2aad86:816`, the `why` text of the `chain-packet self-test` row. The updated copy of the list is at `tools/chain-packet.test.sh@b2cd9f39:81`.
- **What is wrong:** CP13 now runs every graded command in the suite's scratch tree, so it also reads each build's deviation records and the chain builds' `BACKLOG.md` files. This commit added that to the suite header and not to the registry row. Spec S10 requires the registry row's prose to say what the scratch tree reads.
- **Consequence:** the leg is not selected by a change that moves only records, so both lists tell the reader which record changes need `GATE_FULL=1`. Someone who reads only the registry row and changes a deviation record or a chain build's `BACKLOG.md` would not learn that the leg skipped it. The guard, the command and the leg's behaviour are unchanged.
- **Fix (judged SOUND by the skeptics of both ids):** add the suite header's sentence to the `why` text: since CP13 runs every graded command, the scratch tree also reads what those read, each build's deviation records and the chain builds' `BACKLOG.md` files among them. `leg_factory.py` renders no registry prose, so no generated file goes stale. Id 8 also offers pointing the row at the suite header as the one owner of the list. If that form is taken, the row must still name `memory/project/chain.toml` and the pins file, because the spec's AC13 asks for both.
- **Left-shift gate:** no gate fits, because this is prose in two places. The checklist class `a-folded-field-leaves-its-row-shape-docs-behind` covers it. Keeping the list in one place would remove the class here.

## Order of repair

Neither item has to land before the push. Both are small and fit one later commit: R3-M1's assertion in CP13, and R3-L1's sentence in the registry row.

review-shape kind=diff-review round=3 intensity=full at=synth raw=8 confirmed=3 refuted=5 merged=0 unverified=0 blocker=0 high=0 medium=1 low=2 agents=10 out-tokens=73877 trigger=- shape=- efforts=- role-sha=-
review-round round=3 limit=- prior=- count=0 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@56e2e6c6:626 | medium | - | refuted | PRE-EXISTING, so out of scope for this fold review; the facts themselves are true. Observed at HEAD: open.py's rows are --check, --summary and derive_opening, and deviations.py's only row is --report <live slug>. open.py's derive_entries is called only from cmd_carriers (lines 661 and 669), and print_population only from the default and --fixture runs, so no graded command reaches either. At base aa8261027d, derive_graded_commands already held only --check and --summary for open.py and --report for deviations.py. open.py and deviations.py are unchanged across the range. The diff therefore neither introduced the omission nor made it reachable: it only added rows (derive_opening, --write --out, and schedule.py among the loaders). The finding itself says the gap predates the commit. The docstring lists a change the graded commands neither print nor write as unchecked, so the diff makes no new false claim. This does not stop the push. Fix: it adds --carriers --check but not plain --carriers, whose render_carriers text --check never prints, and it leaves --families ungraded although the claim names it. | instance | - | - |
| 2 | correctness | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@56e2e6c6:626 | medium | - | refuted | PRE-EXISTING, so out of scope for this fold review; the facts themselves are true. Observed: derive_entries in open.py has no caller but cmd_carriers, so an edit to a carrier selector changes no graded output, and the plain deviations.py run (print_population) is in no row. The same omission stands at base aa8261027d, where open.py's rows were --check and --summary and deviations.py's was --report <slug>. Neither instrument changed in the range. The commit only widened the table, so it neither created this route to `same` nor made it newly reachable, and the finding says the gap predates the commit. The docstring already lists a change the graded commands neither print nor write as unchecked. This does not stop the push. It is the same root gap as id=1. Fix: it covers both carrier modes and the default deviations run, but leaves open.py --driver-builds and --families, and the exit rule of deviations.py --policy refuse, ungraded. | instance | - | - |
| 3 | seams | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@56e2e6c6:626 | high | - | refuted | PRE-EXISTING, so out of scope by the harness's scope rule. The observation itself holds. The open_py rows at packet.py@56e2e6c6:626-627 are --check, --summary and derive_opening. In open.py, derive_entries is called only from cmd_carriers (lines 661 and 669), and no graded row reaches it. `open.py --carriers` runs, exits 0 and prints 129 entries over 927 paths. I did not repeat the finder's planted-change probe; the call graph shows the same gap. But at the base aa8261027d, packet.py@f64a8760:608 graded open.py by --check and --summary alone, so --carriers, --families, --driver-builds and add_owed_rows were already ungraded there. This diff leaves open.py unchanged and only adds the derive_opening row, so it neither opened nor widened the gap. The finder says the same: 'The gap is older than this commit'. The docstring at packet.py@56e2e6c6:80 also declares the limit that a change the graded commands neither print nor write goes unseen, and the fix brief's item 3 limits the open.py work to what derive_opening gives. It should not stop this push. It is a real leftover that merits its own follow-up. On the fix: the three openings match the real output, but the rows leave `--carriers --check` (its own comparison and exit in cmd_carriers) and add_owed_rows (reached only by cmd_write) ungraded. | instance | - | - |
| 4 | seams | tools/govkit/registry.toml@9c2aad86:816 | low | low | confirmed | This diff introduced the disagreement. tools/govkit/registry.toml, in the `chain-packet self-test` row, still gives the closed list: the specs of dGroundRules and dTrueNorth, README first lines and front matter, chain.toml, the pins file, the v2 design file and DECISIONS.md. It then says 'After a change to any of them the route is the bar with GATE_FULL=1'. The diff's stat holds no tools/govkit path. The same commit extended the parallel list in the header of tools/chain-packet.test.sh with what CP13's graded commands read, each build's deviation records and the chain builds' BACKLOG.md files among them. The cause is also new: at the base, CP13 checked the command table only as a list, and it now runs every graded command in fixture T through packet.run_graded. Spec S10 says the registry row's prose says what fixture T reads, so that prose is now incomplete. The effect is documentation only: the guard, the argv and the leg's behaviour are unchanged. It should not stop the push. The fix brings the second of the two copies level with the first, and the spec says leg_factory.py renders no registry prose, so no generated file goes stale. | sound | - | class:a-folded-field-leaves-its-row-shape-docs-behind |
| 5 | verification | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@56e2e6c6:625 | medium | - | refuted | Pre-existing, so out of scope for this fold review. The facts hold: open.py's --families, --driver-builds and --carriers, and the default run of deviations.py, are in no `outputs` row, and derive_entries/render_carriers are called only from cmd_carriers. But derive_graded_commands at aa8261027d (line 595 there) already graded only `open.py --check` and `--summary` and only `deviations.py --report <slug>`. This diff removed none of those rows; it added derive_opening, asbuilt --write and the schedule loader edges. open.py and deviations.py are unchanged between the two commits (empty diff). The omission is therefore unchanged at the base and was not made reachable here. The finding itself says the gap predates this commit. It should not stop the push. On the fix, judged separately: adding rows for these modes and having CP13 require every argparse mode to be a row or a named exemption would cover the class. | sound | - | - |
| 6 | verification | tools/chain-packet.test.sh@b2cd9f39:825 | medium | medium | confirmed | Introduced by this diff: OPENING_DRIVER and its CP13 handling are both new. From the source, CP13 reduces any argv whose second item is `-c` to the literal label `open.py derive_opening`, and never reads the driver's text (r[1][2]). The row check covers only the label, written path, exits and opening regex. The run check compares the outcome with itself. The one planted open.py difference, LATER["open.py"], wraps render_readme for the single slug in sys.argv[2]. So a driver that skipped every BACKLOG.md, the owed backlog or the contract rows would leave every one of these checks green. The consequence is real: check_opening looks only for the ask and SEV rows of OWED_BACKLOG, and prints only the first differing line of any other file, so the driver is the only graded output showing the rest of those renders. The shipped driver prints every path and text plus the contract rows, so no false `same` exists today. This is a guard gap for a later edit, its effect is contained, and it should not stop the push. The first form of the fix, comparing the command's whole stdout with derive_opening's result, holds everything the driver must print; it needs line endings normalised on Windows. The alternative with three plants is weaker, because it would miss a driver that skips another build's README, so the first form is the one to take. | sound | - | gate:chain-packet self-test |
| 7 | intent | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@56e2e6c6:626 | medium | - | refuted | Pre-existing, so out of scope. The facts hold: at HEAD the open.py row is --check, --summary and the derive_opening driver, and derive_entries and render_carriers are called only from cmd_carriers. But at base aa8261027d packet.py line 608 already gave open.py only --check and --summary, so --families, --driver-builds, --carriers and --carriers --check were equally ungraded. This diff only added a command to that row, open.py itself is unchanged, and nothing here made the gap newly reachable. The finding itself says 'This commit did not open the gap'. The packet.py docstring also lists 'a change the graded commands neither print nor write' among what it does not check. On the fix: its four new rows cover the cited modes but leave add_owed_rows, reached only through --write, still ungraded, though the claim names it. | instance | - | - |
| 8 | intent | tools/chain-packet.test.sh@b2cd9f39:81 | low | low | confirmed | The diff extends the header of tools/chain-packet.test.sh (lines 78-83) to say that, since CP13 runs every graded command, fixture T also reads each build's deviation records and the chain builds' BACKLOG.md files. The diff also makes that true: CP13 now runs the graded commands in T through run_graded, which the base probe did not do. The `why` of `chain-packet self-test` in tools/govkit/registry.toml still gives the old closed list, ending at memory/DECISIONS.md, and the diff stat does not include that file. Spec S10 requires that 'the registry row's prose says what fixture T reads'. The prose is therefore stale because of this commit. It changes no gate selection or behaviour, so it should not stop the push. Adding the same clause to the row, or pointing the row at the suite header, brings the two statements back into agreement. | sound | a-folded-field-leaves-its-row-shape-docs-behind | class:a-folded-field-leaves-its-row-shape-docs-behind |
