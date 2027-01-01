# TOOL-aStraightErrand-1 — where a role agent's time goes, and why

**Serves:** research TOOL-aStraightErrand-1
**Caused-by:** TOOL-aStraightErrand-1

kind: research-return

Every figure here is PINNED, measured on node a on 2026-12-26 from the transcripts this node holds of the `gov-*` agents
that ended between 16 and 26 December 2026. A run longer than two hours is left out, since it holds a pause.

## The answer

The owner is right, and the two expensive roles are the worst. A builder spends 45 to 47% of its wall on something other than
building, and a spec writer 56 to 68%. The verifiers do their job: a reviewer 17 to 28%, a skeptic 9 to 28%.

| Role | Runs | Wall | Median run | Median calls | Not its job, before 24 December noon | After |
|---|---|---|---|---|---|---|
| builder | 288 | 102.6 h | 901 s | 47 | 45% | 47% (PINNED) |
| spec writer | 224 | 41.3 h | 444 s | 30 | 56% | 68% (PINNED) |
| reviewer | 257 | 14.9 h | 147 s | 16 | 28% | 17% (PINNED) |
| skeptic | 224 | 11.5 h | 76 s | 8 | 28% | 9% (PINNED) |
| prompt writer | 352 | 8.7 h | 63 s | 6 | 60% | 65% (PINNED) |
| researcher | 23 | 5.2 h | 635 s | 49 | 32% | none ran (PINNED) |
| synthesizer | 54 | 4.3 h | 165 s | 10 | 34% | 70% (PINNED) |

The line at 24 December noon is where dFurnishedOrders landed. It was built to end this, and it moved nothing. The next
section but one says why.

The same split by calls and by the characters the tools hand back, means a run over the whole eleven days, every row PINNED:

| Role | Calls | Not its job | Characters read | Not its job |
|---|---|---|---|---|
| builder | 63.6 | 24.4 | 329,000 | 132,000 |
| spec writer | 36.6 | 15.6 | 281,000 | 116,000 |
| reviewer | 17.8 | 4.0 | 235,000 | 45,000 |
| skeptic | 9.3 | 2.5 | 95,000 | 29,000 |
| prompt writer | 5.4 | 2.3 | 50,000 | 15,000 |
| researcher | 50.2 | 15.4 | 470,000 | 128,000 |
| synthesizer | 10.2 | 5.2 | 92,000 | 56,000 |

## What the time that is not the job goes to

Share of the role's wall, with the calls an agent makes:

| Cause | Builder | Spec writer | Synthesizer |
|---|---|---|---|
| Learning a procedure: a guide, a hook, a conf, a `--help`, the source of the tool it was told to run | 16%, 12.6 calls | 16%, 8.1 calls | 12%, 3.2 calls |
| Reading older records to copy their form | 12%, 7.3 calls | 9%, 3.8 calls | 45%, 2.5 calls |
| Running a check or a render that the commit hook runs again | 11%, 5.7 calls | 14%, 3.5 calls | none |
| A check its role text orders | 2%, 1.4 calls | 15%, 3.8 calls | none |
| Waiting on or polling its own background work | 6%, 3.5 calls | 3%, 1.0 call | none |
| Writing the record itself | 2%, 0.4 calls | none | none |

So a builder makes about 20 calls to find out how to do the paperwork and less than one to do it. Finding the code is not the (PINNED)
problem: reading code is 4 to 9% of its wall, and the agent goes to the right files at once.

Two thirds of builders, 68%, also had a commit refused, 1.1 times each. A commit call is 10% of a builder's wall.

## Why

1. **The work order never says how the pass is closed.** It hands the job, the spec and the return shape. How a deviation record,
   a widened ledger row and the commit message are written is nowhere in it. The role text says only "the trailers the build
   method and the charter facts you were given require".
2. **The doors do not say either.** `gov_record.py new deviation --help` prints ten generic flags and none of the eleven fields
   the kind demands, nor the closed sets three of them take. So the agent greps an old record, then the tool's source.
3. **The furnished slots are empty by default.** Of 1,728 work orders written since 1 December, 11 name an item. The `code` and
   `legacy` slots open only for an order that names one, and the drive line of `tools/roles/kit.toml` that the charter renders
   names none. In every builder order in the tree that carries the slots, 26, the `code`, `legacy` and `code-notes` slots
   read `not-installed` and the `memory` slot `searched-empty`. The entry-time probe of this request confirms that count at
   `04dc1950eb`.
4. **Filling the slot would not have helped.** With an item named, the `code` slot of the order of
   `TOOL-aNumberedPlace-1` holds 16 KB: every function of the two files in line order, its range and its callers, and no line of (PINNED)
   code. It is the grep the agent does in one call.
5. **The answered-call hook has never fired.** `roles.answered-calls` reads `refuse`, and the folder its decisions go to does
   not exist on this node, because no order hands a range it could answer from.
6. **The same checks are ordered twice.** The role text orders some and the commit hook runs others, and no text says which the
   hook owns, so agents run them all.

## One run, as an example

`TOOL-aSingleRefusal-7` changes 15 lines of one shell function, and its spec holds the new function whole. Its builder took (PINNED)
1,305 s and 39 calls over two passes. In the first pass the edit was done and proven after 458 s. The next 230 s went to the (PINNED)
paperwork: an older commit's message, an older deviation record, the source and the help of two record tools, two help pages,
one record and the commit.

## What this does not show

- The classes come from the text of a call, not from the agent's reason for it, and a call that does several things shares its
  time equally. Forty calls drawn at random were read against their class. The errors were in the verifiers' classes, where a
  read of a tool's source was taken for a run of it, and the rule was narrowed for that. A builder's shares can still be off by a
  few points.
- A tool the agent itself edits is its job and is not counted. A tool it only studies because its unit changes a neighbour is counted.
- Wall holds the machine's load. The calls do not.
- The time of the main session around the agents is `TOOL-aCountedHours-25`'s subject and is not measured again here.

## What dClosedLoop says about it

The architecture already has the answer in words: P26, every exchange between roles is a typed record; P27, load is precise;
P29, a role acts on what it is handed. The clause `cl-dClosedLoop-0199` replaced the role files' protocol pointers with rendered
slices, and `cl-dClosedLoop-0172` renders the order per item. What no clause carries is the act that ends a pass. The pieces of
it live in five tools, two hooks and three guides, and the one agent that needs them is handed none.
