# Research — continuous improvement of touched code: what the evidence says, and what gov already holds

**Serves:** research PLAY-aKeenWhetstone-1 PLAY-aKeenWhetstone-2
**Caused-by:** PLAY-aKeenWhetstone-1
**Answers:** memory/builds/aKeenWhetstone/prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-1-5-researcher.md task-sha=b97decb6ca86

kind: research-return

Researched 2026-12-26 by `gov-researcher` from the handoff
`prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-1-5-researcher.md`, by the main loop's web searches, and by the
main loop's read of three PDFs the researcher's reader could not parse. A figure marked *abstract* or *summary*
was read there and not in the paper's body. Local figures are at `04dc1950eb` on node a.

## 1. External evidence

| # | Source | What it reports | What it means here |
|---|---|---|---|
| E1 | [Agentic Refactoring](https://arxiv.org/html/2511.04824v1) (14,998 agent commits, Java) | 26.1% of agent commits target refactoring. 53.9% of refactoring instances sit in commits that never say so. Median class size falls 15.25 lines; design and implementation smell medians do not move. Duplication is the motive in 1.1% of agent refactorings against 13.7% of human ones. 86.9% merged | agents make small structural gains, hide them in other work, and rarely go after duplication unless told to |
| E2 | [AI-generated Python refactoring PRs](https://arxiv.org/html/2605.21453v1) (438 PRs) | a quality attribute improved in 22.5% of commits on average; 24.17% of files gained new Pylint issues and 4.71% new Bandit findings; 73.5% merged | acceptance is not proof of improvement |
| E3 | [Differential fuzzing of LLM refactorings](https://arxiv.org/html/2602.15761) (3,538 refactorings, 6 models) | 18.58% to 35.14% were not equivalent to the original; the existing test suites missed 21.65% of those | green tests are not proof of unchanged behaviour |
| E4 | [SWE-fficiency](https://arxiv.org/html/2511.06090v1) (498 tasks) | agents reach under 0.15 times the expert speedup; 15% to 45% of patches fail tests; over 68% of the expert's gain is in functions the agent never edits | an unguided agent looks in the wrong place |
| E5 | [PerfAgent](https://arxiv.org/abs/2607.19653) (abstract, sections II to V) | a profiler summary, a loop that does not stop at the first passing patch and tests selected by what changed raise expert-matching patches from 19.6% to 39.2% on GSO and from 26% to 74% on SWE-fficiency-Lite, at lower cost than best-of-five sampling. With timing feedback alone, 18 high-scoring patches were hacks, 14 of them caching across runs | measure first, keep going past the first gain, and never let the timing loop be the only judge |
| E6 | [Reliability of performance benchmarks](https://arxiv.org/abs/2607.01211) (summary) | on replay across four machine types few reference patches stay valid everywhere | a speed claim holds for the machine it was taken on |
| E7 | [Georges, Buytaert, Eeckhout](https://dri.es/files/oopsla07-georges.pdf), sections 4 and 6 | best-of-n style reporting misled in up to 16% of comparisons; confidence intervals over repeated fresh runs are the remedy, with up to 30 runs | a speedup is a difference between intervals, not between two numbers |
| E8 | [Refactoring and bugs, 103 systems](https://arxiv.org/pdf/2009.11685) | refactoring commits have higher odds of inducing a later fix: 3.46 to 3.87 by file and 1.34 to 1.83 by line on three systems. Commit size explains part of it, and many of the bugs were already there | keep an improvement small, and keep it apart from other work |
| E9 | [Large-Scale Changes, Google](https://abseil.io/resources/swe-book/html/ch22.html) | mechanical change is cut into independent shards, each tested over everything it can affect and cheap to roll back; outstanding shards are capped; one global approver stands in for local owners | independent, revertible units and a cap on work in flight |
| E10 | [Opportunistic Refactoring, Fowler](https://martinfowler.com/bliki/OpportunisticRefactoring.html) | fix what you see when you see it, on green tests, but stop before the rabbit hole; long-lived branches make it conflict | improve near the touch, inside a bound |
| E11 | [Harness engineering, OpenAI](https://openai.com/index/harness-engineering) | a manual Friday cleanup cost 20% of the week and did not scale; background tasks scanning for deviations from written rules, opening small changes, replaced it. Agents copy whatever pattern the tree already holds | small and frequent beats large and rare, and an uncorrected pattern spreads |
| E12 | [Capacity efficiency, Meta](https://engineering.fb.com/2026/04/16/developer-tools/capacity-efficiency-at-meta-how-unified-ai-agents-optimize-performance-at-hyperscale/) | one agent platform serves offence (find savings) and defence (fix regressions); about 10 hours of diagnosis falls to about 30 minutes; a person still applies the change | the same machinery should catch what got worse as well as find what could be better |
| E13 | [Code Red](https://arxiv.org/abs/2203.04374) (39 codebases, summary) | low-quality code carries 15 times the defects and takes 124% longer to change; the authors sell the measuring tool, and the study is correlational | quality pays most where change is frequent |
| E14 | [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) (abstract) | self-changes kept only when measured on a benchmark, with an archive of variants, went from 20.0% to 50.0% on SWE-bench | keep the measurements of what failed, not only of what won |
| E15 | [Improvement kata](https://en.wikipedia.org/wiki/Toyota_Kata) and [Atlassian's summary](https://www.atlassian.com/agile/agile-at-scale/using-improvement-kata-to-support-lean) | direction, current condition, next target condition, then one obstacle and one experiment at a time | the cycle's shape: a target, a measured now, one change, a check |

No source compares looking at the touch, at the end of a change and on a cadence against each other. That
comparison is what this build's trial supplies.

## 2. What gov already holds

| # | Fact | Source |
|---|---|---|
| G1 | A discovery that makes something the repository measures strictly better, worsens nothing it measures and survives the vetoes is adopted at once; an unmeasured refactor is called taste | `memory/guides/UNATTENDED-PROTOCOL.md` section 11 |
| G2 | Built work is never rewritten in place: a later change is a new unit with its own spec | principle P19, architecture v2 `[principles]` |
| G3 | Maintain's safe-fix set is closed at six, all bookkeeping; a fix that changes tracked content is filed as a patch build | TOOL-dTendedCadence-3 S1, S2; DEFERRED, unbuilt |
| G4 | A value ledger prices each leg, rule and class by cost and catches, and the Loop Review proposes retiring what earns nothing | TOOL-dCalibratedLens-2 and -3; DEFERRED, unbuilt |
| G5 | The cadence runtime is built: one lease per period, one run per lease, a period budget | `tools/runtime/cadence.py` |
| G6 | No review lens looks for an improvement; the five default diff lenses look for defects | `tools/workflows/lenses.toml` |
| G7 | A pass runs no suite. A touched kit's suite is granted to an unattended run at `VERIFYING`, one at a time | `doc.build-method#m6-passes-commits-parallelism`; `help/slow-suites.md` |
| G8 | The bar runs once per build, and landings take turns on one ticket | `help/landing.md` |
| G9 | Most cross-file duplicate functions are deliberate inline copies between kits: 191 of 210 groups | the researcher's probe; kits are copy-installed, `AGENTS.md` `[core]` |
| G10 | Of the 19 duplicate groups that are not deliberate, one build touched at least one copy in 15 and two or more in 9 | the researcher's probe |
| G11 | Another build worked on the same file within 24 hours for 279 of 840 file-and-build pairs | the researcher's probe |
| G12 | Files no build touched hold 10.8% of the non-test lines | the researcher's probe |
| G13 | Median cost of one agent, from 73 committed ledgers: builder 790 s and 35.3k output tokens over 743 returns; reviewer 131 s and 9.6k over 242; skeptic 94 s and 7.4k over 658 | DERIVED by the main loop's probe over `memory/builds/*/build/*agent-ledger.md` |
| G14 | Between 2026-11-26 and 2026-12-26, 602 unit passes touched code, with 1,658 file touches on 297 files, in 60 builds and 54 landings | DERIVED in unit 2's spec, section 4, by an exact window |
| G15 | The file an improvement touches is held by another build's open work in 28.7% of cases when it lands at the pass, 24.9% when it lands with the build and 28.9% at the next 03:00Z. An improvement that lands with a build adds none of these on the files that build already changes; one that lands alone adds all of them | unit 2's spec, `## 8` F1, by flights. It replaces the main loop's first probe (26.6%, 2.7%, 12.5%), which counted a pass's own landing and missed a build that merged the default branch before landing |
| G16 | Checkers that every bar runs take 22 s to 117 s each on this node | DERIVED by the main loop's timing probe |
| G17 | On a busy machine the wall time of one unchanged command moved from 95.8 s to 51.0 s between two runs, while the processes it started and the files it opened moved by at most 7% over seven commands and by nothing in four | `prompts/2026-12-26-prompt-PLAY-aKeenWhetstone-2-spec-brief-amendment.md` |

G9 to G12 come from one run each and are not re-derived here. G13 to G15 are re-derived by the instrument unit 2
keeps. G17 comes from the brief amendment's table, which unit 2's instrument measures again.

## 3. Candidates, and what would make each lose

The researcher rejected three candidates on local measurements. This build carries all of them into the trial
again, because those measurements graded one failing each and not the yield.

| Candidate | The researcher's losing test | Its verdict |
|---|---|---|
| improve at the touch, inside the pass | the proof cannot run there: 749 of 760 commits (DERIVED) touch a file a held suite guards, and the hook refuses those suites before `VERIFYING` | rejected |
| one bounded pass at the end of the build | most removable duplication lies outside one build's reach (G10) | survives with a whole-tree search |
| a scheduled sweep that lands its own changes | its targets are usually in another build's hands (G11) | rejected as the main process |
| a detector that starts the work | the raw duplicate signal is mostly false (G9) | rejected as a trigger, kept as an input |

## 4. Not found

- A measured breakage rate for improvements in gov's own history: its commits do not separate them.
- A source comparing the three moments to look.
- The body of E6 beyond its summary, and the cost of any platform in E12.
