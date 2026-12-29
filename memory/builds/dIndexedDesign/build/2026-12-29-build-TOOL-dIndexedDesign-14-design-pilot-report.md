# The design pilot's outcome — an agent reading the spec tells no more than a count of past findings

**Serves:** research TOOL-dIndexedDesign-14
**Caused-by:** TOOL-dIndexedDesign-14

The pilot was fixed at 6ab508bab6 before its run. Run wf_4a4f7002-5f6, 48 agents at medium effort, three at a time: 14 minutes,
2,764,477 tokens (PINNED, that run's own usage line), 48 of 48 answers valid. `python <the pilot's .py> score` prints the first table again.

## What was measured

Precision, hits over classes named, over the pilot's 24 cases, 7 of them controls:

| Design | first 1 | first 2 | first 3 | first 5 |
|---|---|---|---|---|
| anchor ranking, today's lookup | 0.0% | 2.1% | 2.9% | 3.4% |
| most confirmed so far, no agent | 8.3% | 8.3% | 11.1% | 10.0% |
| `intent`, the committed prompt | 8.3% | 6.2% | 8.3% | 7.5% |
| `intent-history`, the prompt and the counts | 8.3% | 12.5% | 9.7% | 10.8% |

The two designs with no agent, over the 174 cases the pilot did not use:

| Design | first 1 | first 2 | first 3 | first 5 |
|---|---|---|---|---|
| anchor ranking | 4.6% | 4.3% | 4.2% | 3.7% |
| most confirmed so far | 16.8% | 16.7% | 16.4% | 13.1% |

## By the rule fixed before the run

- `intent` loses: 7.5% at five names, under the count's 10.0%.
- `intent-history` beats both by a hair, 13 hits to the count's 12. A resample of the cases puts it above the count 57% of
  the time, which is no evidence of a difference.
- No design reaches 20% at any cut, so none goes to a full replay. The resample's 95% range for `intent-history` at five
  names is 6% to 16%.

## What limits the reading

- 24 cases and one run a design. It rules out a large gain over the count and not a small one.
- Six answers may have read part of another case's index: agents running together saved it under one file name in the
  shared scratch folder. Two read a file another had just written, and four more had shared a name within seconds.
  Without those six cases no design passes 14% at any cut, so the outcome stands. A later run gives each agent its own file name.
- No agent opened a review, a log or any repository file beyond the specs, read from the 48 transcripts.
- The count names the same three classes for each of the last 50 cases: `observed-by-claim-no-arm-discharges`,
  `two-answers-to-one-question` and `amendment-leaves-its-other-half-standing`. It is standing advice and not a forecast.

## The committed replay's own faults, found on the way

- Its baseline is the anchor ranking, which a plain count beats three to one, so an agent step could arm and still be
  worse than the count.
- 14 of its 198 cases hand an agent more than 1 MB of specs (PINNED at 6ab508bab6, the sizes of each case's `spec`). One answer that does not parse unarms the whole replay.
- By simulation, 47 cases with two runs arm a design of 25% true precision nine times in ten, so 198 buys little.

## Recommendation

Retire the agent step unarmed, S9's outcome, without the 396-agent run. If the catalogue is to reach spec writers, give
them the three most confirmed classes as standing advice, which costs no agent. Both are the owner's call.
