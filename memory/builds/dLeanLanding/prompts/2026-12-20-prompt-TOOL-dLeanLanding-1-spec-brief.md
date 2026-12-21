# Spec brief — dLeanLanding: the shared design every unit's spec is written against

**Serves:** research TOOL-dLeanLanding-1 TOOL-dLeanLanding-2 TOOL-dLeanLanding-3 TOOL-dLeanLanding-4
**Made-by:** agent
**Caused-by:** TOOL-dLeanLanding-1

The design the owner approved is `memory/builds/aDietedBar/build/2026-12-20-build-TOOL-aDietedBar-2-landing-cost-design.md`: read its sections 3 and 5 whole, units U1 to U4 only. The request and its limits are in `2026-12-20-prompt-TOOL-dLeanLanding-1-request.md` beside this file. The build README's rules bind every unit. What follows was read in the code at the run's base; re-verify each claim before a spec cites it.

## The units, in order

| order | unit | mechanism | writes |
|---|---|---|---|
| 1 | `TOOL-dLeanLanding-1` | U1 | `tools/unattended/unattended.sh`, its suite, its README and any guide template that states the behaviour |
| 1 | `TOOL-dLeanLanding-2` | U2 | `tools/run-gates/run-gates.sh`, `tools/memory-tree/routed_commits.py`, their suites and READMEs |
| 2 | `TOOL-dLeanLanding-4` | U4 | `tools/unattended/unattended.sh`, its suite, its README, the verbs and protocol templates with their renders, the `help/` page that describes a close |
| 2 | `TOOL-dLeanLanding-3` | U3 | `tools/run-gates/run-gates.sh`, its suite and README, `tools/gate-legs.json`, every validator of a manifest key, the merge-bar guide and its template, the `help/` page that describes the bar |

Units 1 and 4 share the close driver. Units 2 and 3 share the runner. The two units of one order are disjoint, so each spec lists its write set exactly: kit versions, generated renders, map files, registry rows and the acceptance ledger included. Where two units of one order would both write one shared file, such as a map index or a registry, say so in section 4, and the main loop sequences them.

No unit writes `tools/roles/`, `tools/playbook/` or `tools/gate-lint/`: dGradedGrowth holds them. A need there is an ask, stated in one sentence of section 4.

## Unit 1 — the held-suite asks from one read

**The flaw.** `write_held_asks` calls `write_leg_ask` once per red held suite. Each call runs one `awk` per tracked `BACKLOG.md`, 181 of them here (PINNED at the run's base), and then `read_ask_back`, which starts the declared generator again for each candidate. 65 suites are red and filed (DERIVED, the design record), so a close starts the generator 65 times to learn that it has nothing to write.

**The seam.** The generator already prints the whole live listing in the same eleven-field rows: `$ASKS_CMD --tsv` with no `--ready`, one start of about ten seconds here (DERIVED, timed at the run's base). `read_ask_back` reads the id, the status, the home and the severity from such a row.

**What the spec decides, each from evidence:**
- Where the one read lives and when it is dropped. A new ask filed in the same close moves the backlog, so say whether a later lookup can be answered wrongly from the older read, and prove it. Every write keeps its own read-back as it is today.
- The summary match, `<form> <leg> ` and the first word of the text, moves nowhere: a leg whose name another extends is still never taken for it. The candidate scan over the backlogs becomes one process for the close instead of one per file and suite.
- Which callers use it. `write_leg_ask` also serves the flaky-leg, pin and deviation asks, and `write_inherited_asks` has its own reuse loop of the same shape. Prefer one reader for all of them, and say where it would change a line any of them prints.
- What a generator that refuses, prints nothing or prints a malformed row does: today each suite reads its own failure and files a fresh ask. Decide from the code what is safest, and never let an unreadable listing file 65 duplicates.
- `ASKS_CMD` blank keeps today's dark path.

**Proof.** A fixture backlog with red suites, some already filed: every printed row and every written byte equal today's, and a counting stub in place of the generator reads one start for the reuse path.

## Unit 2 — the warned files from one history walk

**The flaw.** `scan_leg_warnings` starts one Python process for each distinct warned subject. Each loads the memory tree's spec paths and walks `git log` for one file. 126 subjects cost about six minutes a bar (DERIVED, the design record); a green bar pays it too.

**The seam.** `routed_commits.read_newest_unit(repo, rev_range, path)` and its verb `--newest-unit <range> [<path>]`. `2026-12-20-build-TOOL-aDietedBar-2-warn-walk.py` beside the design record answered the same 126 subjects in 4.5 seconds in one process, with the spec paths loaded once and up to eight `git log` calls at a time (DERIVED). Its answers matched the bar's on all of them.

**What the spec decides:**
- The shape of the many-path form: one call naming every subject, answered in one line each. A path may hold a space, and the argument list has a limit on Windows, so say how the subjects travel.
- Whether one `git log` with many paths, or one per path in a small pool, is right, and the pool's bound. The bar's node may still hold a running process.
- The two kits version apart. An adopter can hold this runner beside an older memory-tree kit, whose `routed_commits.py` has no such form. Say what happens then, and prove it: the old per-subject answer or the `-` with its reason, never a wrong unit.
- Each subject keeps its own outcome: a unit, `-` with `no commit touching it names a specced unit`, or `-` with the failure. One bad subject spoils no other.
- The `GATE warn` lines, `WARN_N` and the `warn.<k>` rows are byte-identical to today's. The suite slices this function out and runs it alone, so it stays self-contained.

## Unit 3 — `leak shapes` alone, the rest at the node's width

**The flaw.** The leg `leak shapes (every leftover ends within its bound)` fails beside seven other legs, because its git-bash probes do not answer in time, so since 19 December 2026 every bar on node `d` has been run with `GATE_JOBS=1`. One leg's need makes every other leg wait.

**The mechanism the owner approved.** A key `exclusive` on a leg's manifest row. The pool runs every other leg at its width, drains, and then runs the exclusive legs one at a time. `GATE_JOBS=1` stays as the rollback. `leak shapes` declares the key.

**What the spec decides:**
- Where it sits in the dispatch loop. The reader walks in manifest order and prints a leg only when its result exists; the dispatch order is separate, and the code below the loop's comment about a leg reported dead shows how easily the two desynchronise. Say how an exclusive leg that is first in the walk neither hangs the reader nor is reported as having no result.
- `run_tail_retry` starts a deferred leg's retry beside at most one running job. It may not start beside an exclusive leg, nor an exclusive leg beside it. Say the order against `run_leg_retry` too, and what an exclusive leg's own timeout and retry do.
- What `chunk_close`, the wall, the memory pause, the census and the timing record do while the pool drains for it.
- What "alone" does not cover: another bar, another session's work on the node, and the leg's own pool, which `TOOL-aTetheredBrood-44` and `-47` hold. State it.
- The key's shape (`true` or absent), and every reader that validates a row's keys: the runner, `tools/govkit/`, `tools/run-gates/leg_factory.py`, the kit descriptors, the README's field table. An adopter's manifest without the key runs exactly as today. A malformed value is refused by name.
- The profile row for this node gives the width; nothing here changes `tools/run-gates/gate-profiles.txt`.

**Proof.** A fixture bar where legs record their start and end: no leg overlaps the exclusive one, the others do overlap, and the same fixture is green at `GATE_JOBS=1`. The real proof at the node's width is this build's own close, which the main loop runs and records.

## Unit 4 — the close's other items before the bar

**The flaw.** `DOD_CORE` opens with `gates-green`, and `verb_close` judges the items in that order, so an unmet cheap item is told after the whole bar. A dReboundCard close on 19 December 2026 passed every leg and was then refused for a missing reuse scout record.

**The mechanism the owner approved.** Every item that does not read the bar's result is judged first. If one is unmet, the close refuses before the bar, naming all of them at once, each with the text and the remedy it prints today. If all are met, the bar runs, and every item is judged again after it as today.

**What the spec decides:**
- Which items read the bar's result or its writes, from the code of each `dod_met` arm, with the evidence. Such an item is judged only after the bar, and the refusal before it says which items were not judged yet.
- Which arms write or stage something, fetch, or cost more than seconds, since each now runs twice. An arm whose second run would differ for a reason other than the tree changing is a defect to handle.
- Overridden items: an override still skips its item in both passes, and is recorded once.
- `gates-green`'s own preconditions, the clean tree and the prepared merge, are already free and stay inside it. Say whether the early pass leaves the tree as clean as it found it.
- The refusal for an early unmet item must not read as a bar verdict: no `gates-run` fact is written, and the one line that says the bar did not run says why.
- A build that overrides `gates-green`, and a hand-off node, behave as today.
- `print_drift_delta` and `print_reap_targets` keep their places, or the spec says why one moves.

**Proof.** A fixture run with one unmet item and a counting stub for `GATE_CMD`: the close refuses and the stub reads zero starts; with the item met, the stub reads one start, and the item broken by the stub itself is still caught after it.

## Shared rules

- Every spec is Tier-2, a shipped kit edit, with `order` as the table above gives it, dated 2026-12-20.
- No check is dropped or weakened. Where a spec moves one, it says when it ran before and when it runs now.
- Each spec names its own `New arm:` lines with the staged break that reds each, and says which are red on the code at the run's base. The suites `unattended.test.sh` and `run-gates.test.sh` are slow, so each arm can also be observed by its own slice or a direct probe, and the spec gives that command.
- No criterion's command is a gate leg, a suite or the bar.
- Each spec's reuse audit names the seam above and the recall terms used: `leak shapes GATE_JOBS contention serial retry pool width turnstile exclusive gates-green definition of done held ask auto-file newest unit warn attribution`. The query returned `TOOL-aTetheredBrood-44`, `-47` and `-19`, `TOOL-dWitnessedBar-29`, `-8`, `-30`, `TOOL-aSparedSpawn-3`, `TOOL-dDerivedDocket-24` and `-26`, `TOOL-aUnblockedFleet-8`, `TOOL-aMeteredTurnstile-6`; read the ones your unit touches.
- Every fork in section 8 is resolved by the writer with its evidence. Nothing waits on an ask or on the owner, except what the mandate withholds.
- A shell edit adds no new fork idiom inside a loop, and a new function's name passes the lexicon's verbs.
- A message an adopter can read names no vendored file as the thing to edit, and no adopter by name.
- `help/` and the kit README for each changed surface are part of the unit that changes it.
- Every figure a spec states carries PINNED, DERIVED or an id on its own line, red-when lines included. Each writer runs `python tools/playbook/writing_practice.py check pinned-facts`, `python tools/playbook/positional.py check` and `python tools/check-spec-tokens.py --spec <its spec>` before returning, and cites code as `path` with a symbol, never `path:line`.
- Plain language: short sentences, no idiom.
