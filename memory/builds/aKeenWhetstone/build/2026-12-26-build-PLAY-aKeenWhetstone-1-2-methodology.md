# Methodology — continuous improvement of touched code

**Serves:** log PLAY-aKeenWhetstone-1
**Caused-by:** PLAY-aKeenWhetstone-1

This is a design record. It binds nobody until a later build ships it.

The evidence is in [the research record](2026-12-26-build-PLAY-aKeenWhetstone-1-1-research.md); E and G ids are its
rows. A row read only as an abstract or a summary says so at each citation. A figure marked DERIVED was counted by a
probe or an instrument, and its row names the source.

## 1. Scope

An improvement makes code better by a measure, with its behaviour unchanged. There are three kinds:

- **More compact:** fewer lines or fewer definitions do the same work.
- **More efficient:** the same result takes fewer processes, fewer file reads or less computation.
- **Faster:** the same result arrives in less time on the same machine.

Behaviour is what a caller can observe: output, exit status, files written, messages, and what is refused.

These are not improvements here:

- a feature, however small;
- a bug fix. A bug met on the way is handed to the route bugs already have, and the improvement goes on without it or
  is dropped;
- a rename for taste;
- a style pass.

The method covers code that work has touched, whether the code is new or old. It covers finding an improvement,
testing it and applying it with no owner turn, inside the boundary under Authority.

## 2. Rules the evidence supports

| Id | Rule | Evidence |
|---|---|---|
| R1 | measure before changing, and let the measurement say where to look | [E4]: over 68% of the expert's gain is in functions the agent never edits. [E5] (abstract): a profiler summary is part of what raised the match with expert patches |
| R2 | one improvement per commit, never mixed with a feature | [E1]: 53.9% of refactoring instances sit in commits that never say so. [E8]: refactoring commits have higher odds of inducing a later fix. [E9]: independent shards are each tested and cheap to roll back |
| R3 | green tests are not proof of unchanged behaviour | [E3]: 18.58% to 35.14% of refactorings were not equivalent, and the existing suites missed 21.65% of those. [E2]: 73.5% were merged, while 24.17% of files gained new Pylint issues |
| R4 | a speed claim is a difference between intervals, on the machine that took them | [E7]: best-of-n style reporting misled in up to 16% of comparisons. [E6] (summary): few reference patches stay valid on every machine type. G17: on a busy machine one unchanged command took 95.8 s and then 51.0 s |
| R5 | keep it small | [E8]: commit size explains part of the higher odds of a later fix. [E9]: mechanical change is cut into independent shards |
| R6 | look where change is frequent | [E13] (summary): in a correlational study, low-quality code takes 124% longer to change. G14 (DERIVED): 1,658 file touches of one month fell on 297 files |
| R7 | stop at a bound, and make the bound a budget rather than the first gain | [E9]: outstanding shards are capped. [E10]: stop before the rabbit hole. [E5] (abstract): going on past the first passing patch is part of what helped |
| R8 | keep the losses, with their measurements | [E14] (abstract): an archive of variants stood behind the rise from 20.0% to 50.0% |
| R9 | an improvement never repairs or removes a check that would judge it, be it a test, a comparison or a timer | [E5] (abstract): with timing feedback alone, 18 high-scoring patches were hacks, 14 of them caching across runs |
| R10 | before changing a file, find out whether another build's open work holds it | G11: another build worked on the same file within 24 hours for 279 of 840 file-and-build pairs. [E10]: long-lived branches make an improvement conflict |
| R11 | read the same signals for what got worse, not only for what could be better | [E12]: one platform serves both finding savings and fixing regressions |

## 3. The cycle

The shape is that of [E15]: a direction, the current condition, the next target, then one obstacle and one experiment
at a time. One pass through the cycle carries one candidate.

| Step | Takes in | Hands on | Who | Ends when |
|---|---|---|---|---|
| Notice | the touched files and the signals of each class | a list of candidates, each with its file, class and signal reading | command: a signal is a count or a scan | every signal has been read once over content not looked at before |
| Qualify | the candidate list | the candidates worth a change, in order of expected gain | command: known non-findings, held files and owner surfaces are looked up. An agent judges only a class no command can | each candidate is kept, dropped with a reason, or sent to the owner |
| Predict | one qualified candidate and its measured state now | a written prediction: the class, the observable, the expected gain and the reading that would drop the change | agent: it has to read the code | the prediction is recorded, before Change starts |
| Change | the prediction | one commit that holds one improvement | agent: it writes code | the commit exists, or the budget for the candidate is spent |
| Prove | the old and the new code, and the prediction | the readings that the class's proof asks for | command: the author of a change does not grade it | every part of the proof has a reading, or one of them fails |
| Keep or drop | the readings and the prediction | a kept commit, or the old code restored | command: it compares readings with the prediction | the tree holds one version and the reason is written |
| Learn | the outcome and all its readings | a record of the candidate, and updated measures for its class | command: it copies readings and counts them | the record exists, for a dropped candidate as for a kept one |

Commands do every step they can, because an agent has a price (G13). The prediction comes first because a target
written after the reading can always be met. A dropped candidate is recorded with its measurements exactly as a kept
one is, so that nobody pays for the same loss twice (R8).

The moment the cycle starts is left to the plans. The sources differ on it and none compares the choices: [E10]
improves near the touch, and [E11] runs background tasks that open small changes.

## 4. Classes of improvement

| Class | Signal | Proof | Usual gain | Main risk |
|---|---|---|---|---|
| dead code | a repository-wide search prints no reference to a definition outside itself | comparison, suites, no gaming; size before and after | fewer lines to read and keep working | it is reached by a name built at run time, from a configuration file or from another repository |
| true duplication | a duplicate-function scan, with the deliberate inline copies taken out | comparison at every caller, suites, no gaming; size before and after | one place to change in place of several | the copies differ on purpose, or the merge ties two kits together |
| needless process spawns | a count of processes started by one run | all four parts, and the process count before and after | fewer processes, so less waiting | the child process gave isolation, a clean environment or an exit status that a caller reads |
| repeated reads or parses | a count of file opens in one run, set against the number of distinct files | all four parts, and the open count before and after | fewer reads and parses in one run | the file changes between two reads, so the second one was needed |
| algorithmic cost | a profiler summary, or run time taken at two input sizes | all four parts, with timing at more than one input size | a gain that grows with the input | order, ties or an empty input come out differently |
| verbose code | line and branch counts for each function; no command settles it, so an agent judges | comparison, suites, no gaming; size before and after | fewer lines to read | a guard or an error message is lost because it looked like noise |
| stale flexibility | a search prints one single value for a parameter, flag or setting at every caller | comparison, suites, no gaming; size before and after | fewer paths to test and to read | the option is a public surface, which goes to the owner |

Deliberate inline copies between kits are not a finding: they are 191 of the 210 groups that a duplicate scan of this
repository prints (G9).

No source gives a usual gain by class, so that column names a kind of gain and no figure. Duplication is worth its own
signal because agents rarely go after it unasked: it is the motive in 1.1% of agent refactorings against 13.7% of human
ones [E1].

## 5. The proof standard

The Proof column under Classes of improvement names these four parts:

- **Comparison.** Run the old and the new code over the same inputs and compare everything a caller can observe. Plant
  inputs that make the output change, and see the comparison report them. A comparison that has never reported a
  difference may be one that cannot. This part exists because existing suites miss changed behaviour [E3].
- **Timing.** Time the old and the new code in pairs, alternating them, in repeated fresh runs. Report intervals and
  name the machine [E7]. Two intervals that overlap show no gain, and the claim is then not shown rather than false.
  Where the class has a count, report the count too: on a busy machine, process and file counts moved by at most 7%
  over seven commands, while the wall time of one of them moved from 95.8 s to 51.0 s (G17).
- **Suites.** Run the suites the change can reach, which are those of the changed file and of everything that calls it.
  A pass runs no suite, and an unattended run is granted a touched kit's suite only at `VERIFYING`, one at a time (G7).
  That limits when this part can be read. The moment itself is a matter for the plans.
- **No gaming.** The new code holds no cache that outlives a run, and the change does not touch the test or the timer
  that judges it [E5] (abstract).

A class whose gain is size and not speed owes Comparison, Suites and No gaming, and a size measured before and after.
Every part has to hold. A part that could not be run is a missing part and never a pass.

## 6. Authority

An improvement needs no owner turn when it passes the strictly beneficial test in section 11 of
`memory/guides/UNATTENDED-PROTOCOL.md` (G1). That section owns the test and its wording; this record only points at it.
The following go to the owner in every case:

| Goes to the owner | Why |
|---|---|
| a public surface | people and other repositories rely on it, and no local reading shows who |
| a gate or its threshold | it judges the improvement, so changing it would let the change grade itself (R9) |
| a security, data or write surface | a mistake there can be impossible to undo, and a speed or size reading does not show it |
| a behaviour change | it is not an improvement in the sense of this record, however good it is |

Built work is not rewritten in place: a later change is a new unit with its own spec (G2). An improvement to code that a
finished unit built follows that rule too.

## 7. What makes the process fast and efficient

- **Start an agent only for a qualified candidate.** The median costs of one agent are, by G13:
  builder 790 s and 35.3k output tokens, reviewer 131 s and 9.6k, skeptic 94 s and 7.4k (DERIVED). An agent is worth
  starting when a command has already found the place and the predicted gain, over the runs or reads to come, is larger
  than that price.
- **Read cheap signals first.** A count or a search comes before a profiler, and a profiler before an agent. An
  unguided agent also looks in the wrong place [E4].
- **Never look twice at the same bytes.** Key each look on the content of the file and the version of the signal. Look
  again when one of the two changes, and at no other time.
- **Share the bar the change already pays for.** The bar runs once per build (G8), and the checkers that
  every bar runs take 22 s to 117 s each (G16, DERIVED). An improvement that needs a bar of its own pays that again.
- **Give each build a budget.** Fix the number of candidates and the agent time before the first look (R7). What is left
  when the budget ends is recorded as not looked at, never as clean.
- **Stop on a dry spell.** After a run of looks that keep nothing, stop looking in that class. The reading is under
  Measures and stop rules.

A collision has a price as well. The file an improvement touches is held by another build's open work in 28.7% of cases
when it lands at the pass, in 24.9% when it lands with the build and in 28.9% at the next 03:00Z (G15). These are
measured facts and choose nothing here.

## 8. Measures and stop rules

No source supplies a threshold. Each figure in the last column is `proposed` and is the owner's to set.

| Measure | Taken by | Switches off when |
|---|---|---|
| yield per look | command: kept changes over looks, for each class | `proposed`: 20 looks in a row keep nothing; stops that one class |
| share of kept changes later reverted or fixed | command: a history search for later commits that revert or fix a kept one, which needs each kept commit to name its class | `proposed`: 2 of the last 20 kept changes; stops that one class. The same reading over all classes stops the whole process |
| cost per kept change | command: agent time from the ledgers, over kept changes | `proposed`: the median is above 790 s, the median builder in G13 (DERIVED), for two builds in a row; stops the whole process |
| share of candidates dropped at Prove | command: drops over candidates that reached Prove, for each class | `proposed`: more than half of the last 10; stops that one class, because its signal or its prediction is poor |
| share of signals that survive Qualify | command: qualified candidates over noticed ones, for each class | `proposed`: fewer than 1 in 10 of the last 50; stops that one class until its signal is repaired |

A class that is switched off is reported as off, so that its silence is not read as clean code.

## 9. How it can fail

| Failure | Caught by |
|---|---|
| a wrong change passes green tests | R3, by the comparison with planted inputs; R5 keeps what must be compared small |
| a speedup that is a cached answer or a changed timer | R9, by the No gaming part of the proof |
| noise read as a gain | R4, by paired runs and intervals |
| the process costs more than it returns | R7, by the budget; R1, because the gain is predicted before it is paid for |
| it collides with a build in flight | R10, by the check for a holder; R5 keeps the overlap small |
| churn that improves nothing measured | R1, because no reading means no candidate; R6 keeps the looks where change is frequent |
| an improvement hides inside other work | R2, by one improvement per commit |
| the same losing change is tried again | R8, by the record of dropped candidates |
| an earlier gain is lost and nobody sees it | R11, by reading the signals for what got worse |

A rule catches only what somebody runs. Whether the planted inputs are good ones is not something these rules can see.

## 10. What is unknown

| Unknown | Answered by |
|---|---|
| which moment to look is better: no source compares the touch, the end of a change and a cadence | the history replay |
| how much of the work each moment can reach, and how often it meets another build | the history replay |
| how often an improvement breaks behaviour in gov's own code: its commits do not separate improvements | the real-code sample |
| how much real files of this repository yield, and in which classes | the real-code sample |
| how often a kept change is reverted or fixed later | not answered in this build |
| whether the proposed stop readings are well set | not answered in this build |
| what the body of [E6] (summary) says beyond its summary | not answered in this build |
| what a platform like that of [E12] costs to run | not answered in this build |

The history replay and the real-code sample are the two parts of the trial that `PLAY-aKeenWhetstone-3` runs. The trial
supplies the comparison, and the owner chooses.

[E1]: https://arxiv.org/html/2511.04824v1
[E2]: https://arxiv.org/html/2605.21453v1
[E3]: https://arxiv.org/html/2602.15761
[E4]: https://arxiv.org/html/2511.06090v1
[E5]: https://arxiv.org/abs/2607.19653
[E6]: https://arxiv.org/abs/2607.01211
[E7]: https://dri.es/files/oopsla07-georges.pdf
[E8]: https://arxiv.org/pdf/2009.11685
[E9]: https://abseil.io/resources/swe-book/html/ch22.html
[E10]: https://martinfowler.com/bliki/OpportunisticRefactoring.html
[E11]: https://openai.com/index/harness-engineering
[E12]: https://engineering.fb.com/2026/04/16/developer-tools/capacity-efficiency-at-meta-how-unified-ai-agents-optimize-performance-at-hyperscale/
[E13]: https://arxiv.org/abs/2203.04374
[E14]: https://arxiv.org/abs/2505.22954
[E15]: https://en.wikipedia.org/wiki/Toyota_Kata
