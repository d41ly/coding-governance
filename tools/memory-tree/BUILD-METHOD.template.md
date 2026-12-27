<!-- gov:kit memory-tree@2.216 -->
[{{MEMORY_ROOT}}/guides/BUILD-METHOD.md · Level 3 · Read whole before a build of more than one pass; yields to levels 0 to 2]
# The build method — how a multi-pass build runs

## M1 — What this is

Binding for any build of more than one pass, attended or not. The kickoff skill defines a READY unit and the charter a DONE one;
this is the middle. It is a PROCEDURE — nothing here grades a run, and the merge bar is {{GATE_RUNNER}}.
**Budget: ≤31744 bytes, ≤400 lines**, a LOCAL constraint and not rule 6's — that rule gives a guide far more, and this file is stricter for its own reason: M7 re-reads it
WHOLE at every pass boundary and a method too expensive to re-read is skipped exactly when it is needed.
It rose from ≤20 KB / ≤250 lines when M12 landed, to ≤24 KB / ≤310 on 2026-08-21, the LINE half to
≤350 on 2026-08-25, and the BYTE half to ≤27648 on 2026-09-05, then both to ≤30720 / ≤400 on 2026-09-22, and the BYTE half to ≤31744 on 2026-11-17 — all owner calls, because the figure is
a stated constraint of a document rather than a measurement of one. The 2026-08-21 raise: two builds
added rules concurrently and both parents fitted the old cap alone, so nothing was droppable and the
constraint moved instead of the content.
**The 2026-09-05 raise is the first one a checker can read**, and it is written
in BYTES for that reason: ≤24 KB was ambiguous between 24576 and 24000, and this file measured 24553,
which is under one reading and over the other. 27648 is 27 KiB, matching the KiB-round convention of
the rows already declared beside it, and it funds the M6 route sentence and the directive anchors.
**The BYTE half binds first** — at this file's ~100 B prose line the bytes run out well before the
line figure does, so part of that figure is headroom the bytes do not grant.

`M<n>` is a section of THIS file, `§<n>` of another document. **The one rule about this file:** nothing here is
stated anywhere else in this repo — every generic obligation is POINTED AT via M11, and a rule appearing both here
and in an M11 carrier is a defect HERE. Drift resolves by deletion, not adjudication.

**The loop.** Decompose and classify the spec set (M2) → ground it with the two probes (M5) → author each DUE unit,
thicken THIN, resolve its forks (M2, M3) → audit what was authored when `spec-audit:` is declared (M4) → build in passes, committing and
regrounding at each boundary (M6, M7) → review the cumulative diff (M8) → derive the wrap-up (M9). A unit's
steps before "build in passes" precede its first code; a reground re-runs none: that re-opens closed forks.

## M2 — The spec set — decompose, detect, classify, act

**Decompose first**, before anything is classified: **one mechanism per spec**, a spec audit's minors batch (M4) excepted. A separate document, gate, adopter
or generated artifact is a separate unit with its own id and spec. Two mechanisms in one spec make a "unit built"
pass unreviewable — the closing diff cannot tell which half a finding lands on.
Grouping asks into one unit is written ONLY as that unit's `closes` list.

**Detect.** The roster is the build README's authored Units table where one exists, else the conforming specs under
`{{MEMORY_ROOT}}/builds/<slug>/spec/`. **`ids:` is not it either** — it is DERIVED and rewritten by the index generator, so it
answers "which ids exist", never "which units are planned", and a planned unit cannot be added to it by hand. A unit's spec is the file under `spec/` whose status header carries the id. Shape, tiers and sub-spec form are
`{{MEMORY_ROOT}}/TEMPLATE-SPEC.md`. Rebuild the roster after any fork resolution that adds a unit.

**Classify, first match wins.** Write it into the build README's BUILD-LEVEL RULES slot before acting on it — a canon closes the HEADING set, never slot bodies, so this needs no slot.

1. **MISSING** — no conforming spec carries the id.
2. **THIN** — Scope, Acceptance criteria or Gates is empty, a placeholder, or names nothing observable.
3. **FORKED** — Open questions carries an unresolved item.
4. **READY** — none of the above, and §10 Reuse audit is filled where the format requires it.

**Act.** **MISSING → author the spec once the unit is DUE, its parents built or being built, then re-classify;** until
then it is a scope row of the roster naming its parents. A unit `--plan` prints DEFERRED holds back only a unit
that names it a parent. *Authoring a spec is allowed:* the rule that a run may not
write its own mandate is about AUTHORIZATION — the mandate authorizes, the spec is the WORK. Write it at the tier
{{MANIFEST_PATH}} assigns, same slug and folder.
**THIN → fill it as a `rev-N` bump on the existing file** with its §9 line, never a second file for a unit that has
one. **FORKED → M3.** **READY → build what it says**; to
diverge, change the spec first (rev bump + §9 line), then code. **AMEND → RETIRE (status `WONTDO`), SUPERSEDE
(replacement authored, original retired) or ADD**, when building uncovers what speccing could not; each owes a
recorded amendment, a revised plan a re-design inventory; a `design.reentry` diff sets its level. An id in the units
region at the pinned BASE may never LEAVE it, so retiring is a status flip.

**Before a spec is rewritten or a unit dispatched, compare the remaining specs with one commit**; a unit with nothing left
to build closes in an untrailed records commit, which is no pass. The rule is the unattended verbs guide's, "While it runs".

**Hard floor.** Never build a MISSING or THIN unit, nor spec it afterwards. When ACCEPTANCE or GATES cannot be *derived* from the goal, the code or the prior records, the
disposition is the unattended protocol's §13 exit 5 — read it there. This file does not restate it and must not
contradict it.

**Sub-specs must AGREE with the main spec** — the `sub-specced` directive's rule, and it is here. Before a unit's first code pass, cross-read on four axes: **scope** (nothing
a sub-spec puts IN is OUT in the overview or a sibling) · **interface** (any name, path, signature or config key
spelled twice is spelled identically, a feature's from its feature design) · **ordering** (no sub-spec depends on a unit sequenced after it) ·
**acceptance** (the overview's is implied by the union of the sub-specs'). A disagreement is a defect in exactly ONE
document: fix that one, bump its rev, name what disagreed in its §9 line. Never build the intersection and never let
code arbitrate between two specs; a disagreement that is a choice rather than an error is a fork (M3).

## M3 — Forks — the decision rule, and the limit of your authority

Sweep §8 of every authored spec before its unit's code, forks M2 just created included; `forks-resolved` is
that sweep, discharged here or not at all. Resolved mid-build is a rewrite;
resolved before it, a decision.

**What is delegated.** A standing mandate delegates the owner's resolver authority for the named build only —
the forks its specs state, AND that build's own scope by M2's AMEND acts. Two bounds: the README's GOAL statement is what a run may not amend (under a canon it IS the immutable description slot, folded there because two slots that must agree are one fact twice), and an option that needs an act in a withheld class is never picked, the classes being those of "What still waits for the owner"
of {{UNATTENDED_PROTOCOL}}. Every other fork is the run's.
A `may:` grant in an owner-committed README lifts veto 2 for what it names; protocol §1 is the rule.
A declared ceiling is the owner's to move unless the file declaring it states which rows a run may raise and on what terms; a raise on those terms changes no governance carrier.
With no mandate, forks go to the owner and this is preparation.

**Ratify the most FEATURE-RICH option** — most stated acceptance criteria satisfied, fewest follow-ups left open —
after these vetoes, in order. Discard any option that:

1. fails an acceptance criterion or gate already written in the spec, or violates a §3 Non-goal;
2. needs a new external dependency, install location, public surface, or a change to a governance carrier;
3. widens a security, data or write surface beyond what the unit's risk tier priced.

**Under a mandate vetoes 2 and 3 rank an option LAST instead of discarding it**: one that trips either is picked only
where no other survives, recorded with the veto it trips. Veto 1 and a withheld class always discard. With no mandate
vetoes 2 and 3 are owner turns. Tie-break: fewer open questions, then reuse of a seam M5 found.
**No survivors → defer the unit against an ask the run files, recorded as its pick**, never the least-bad option.
At the close, take the exit named by the close-decision table {{UNATTENDED_PROTOCOL}} points at.

**A FACT-QUESTION is a fork a stated PROBE decides — the one kind a run may resolve without an owner.** Mark it
with the `FACT-QUESTION · ` prefix the §8 readers recognise; legal only when the spec names the probe, the
observation that decides it, and a LIVENESS assertion that the probe can produce a negative. Take the winner only
when it falls out of the observation; the moment a preference is needed the rule above governs.

**A probe READS, it does not build.** It measures existing artifacts and may not construct an arm of the fork to
watch it behave: building one is not an M6 pass kind, so it inherits no commit, no regrounding and no gate, and it
puts code before the fork is resolved — a rewrite, not a decision.

**Counter-rule.** An observation that decides a fork by making a signal read ZERO is refused: that is the
vacuous-selector class, and a probe cannot tell "satisfied" from "matched nothing". A real fork here was resolved
AGAINST the better measurement for that reason, so a testing rule without this exception gets it wrong.

**Mark it in place**, in the shape `{{MEMORY_ROOT}}/TEMPLATE-SPEC.md` §8 states with what its readers grade.

## M4 — The spec audit — owed only where the build or its project declares it

**When**, and `specs-reviewed` is owed only then: `review.design` is `owed`, `owed-above-tier` over a Tier-2 spec, or
`opt-in` (its default) and a `slug` README the owner landed carries `spec-audit: <date>`, or `.unattended.conf` on the
default branch a dated `SPEC_AUDIT_DEFAULT` and the README no key (TOOL-aBlindedTrial-7). Else none is owed. **The opt-in is
the OWNER's** (TOOL-aWardedAudit-4): a run never writes the key nor passes `specAudit` on its own reading, unless its prompt record quotes the owner asking (check 89); an audit that
seems owed goes to the wrap-up. **Which**, once declared: every spec with no review record naming it; a spec whose rev moved since its last review —
by anything but that review's own fold or its disposal's sibling edit — or that you authored this run, is unreviewed.

**The harness needs a DECLARED subject.** `tier2-review.js` audits a spec only when the call names the spec kind,
spelled in its own `args` header. Undeclared, it acquires a diff and primes code-shaped lenses, so no spec
is reviewed by it.

**Run it as a `Workflow` script, not as direct `Agent` spawns.** The direct-spawn budget is keyed per PROMPT TURN
and an unattended run has no next prompt to reset it: three direct audits exhaust it mid-set. Agents
inside a `Workflow` sidechain are not counted. Shape and caps: {{REVIEW_PROTOCOL}}.

**Lenses: 3–5, primed with the mandate, the overview and the spec format.** The catalogue is `SPEC_LENSES` and `COVERAGE_BRIEF` in
`{{TOOL_ROOT}}workflows/tier2-review.js`.
Lenses probe read-only: no write under the repo, temp files in the run's scratch, commands bounded, no bar or suite.

**Record it** under `{{MEMORY_ROOT}}/builds/<slug>/reviews/` per `{{MEMORY_ROOT}}/HYGIENE.md` check 5's filename grammar, opening with
the literal line `## Verdict: CLEAN` — or `CLEAN WITH FIXES`, or `BLOCKED`. M9
derives from it. **Carry the binding line** check 21 requires —
`**Serves:** spec-audit <each id you reviewed>@rev-<the revision you read>` — what makes "unreviewed" answerable from the tree.
Grammar: `{{MEMORY_ROOT}}/HYGIENE.md`, "Record bindings". **Fold fixes into the spec** (rev bump + §9 line) on a round that is not an exit, then
re-invoke; **STOP** once a synthesis pass calls the design clean; the exit disposes what stands.

**A BLOCKED verdict has a disposition.** A SPEC subject takes `review.design.rounds` rounds (protocol §8) and exits BOUNDED; the DIFF review converges: a round re-arms only on a count STRICTLY SMALLER than the round before, never merely "changed" (2, 1, 2 satisfies that forever). **At a DIFF exit every CONFIRMED finding is DISPOSED BY SEVERITY, on CONVERGED too**: a BLOCKER is PROMOTED to a unit whose mechanism closes it; everything below it is repaired in ONE fix pass before the round is recorded (owner, 2026-12-22). **A FIX PASS**, also the route of any repair of a just-built unit, takes no spec: a brief naming each finding, the unit back at INPROGRESS, a commit with its `Pass:` trailer, a deviation record where the repair departs from the spec. What it cannot repair is an ask in the build's `BACKLOG.md`; `review.unverified` routes an unverified finding. None is parked, waived or retired; the verbs guide states the counts. Scope that lands on main later joins a later build. **A fix does not re-arm the loop** — the next round measures it.

**A SPEC exit disposes by NATURE, severity apart** (owner, 2026-11-01), on the outstanding count and never the verdict word. A finding NEEDS A NEW MECHANISM when its fix adds a document, gate, adopter, generated artifact, verb or write path no unit's Scope names; every other finding is LOCAL. A LOCAL finding, a BLOCKER too, folds at the disposal into each spec it touches: rev bump and a revision-log line naming the record and the finding. A NEW MECHANISM finding is PROMOTED: a BLOCKER or HIGH to its own unit, the rest batched into ONE, TWO over disjoint write sets (`review.findings` can change that count). A repair unit corrects an UNBUILT sibling's spec itself, rev bump and revision-log line naming the repair and the record; a CLOSED spec stays frozen, and its correction is a new unit on top.

**The CHAIN stops on a derived verdict.** Each generation is a FRESH subject, so no round bound bounds a chain. `--chain-verdict`, reading only what `--record-round` recorded and the roster, answers in this order: a live roster spec no round audited and this round did not promote, or one of the previous round's promotions and BLOCKER-or-HIGH folds this round did not audit, audit it with the last step's set; no BLOCKER or HIGH and nothing promoted, STOP; from round 2, every BLOCKER's and HIGH's specs inside the previous round's promotions and BLOCKER-or-HIGH folds, STOP, this round's disposal still running, its promotions built from their specs as written and, where `specs-audited` is owed, closed under a recorded override of it; at `review.spec-audit.chain-ceiling` rounds, HOLD for the owner; otherwise audit what this round promoted or folded for a BLOCKER or HIGH.

**CONVERGED is terminal for its subject, rev bumps included**: a blocker confirmed on it afterwards
takes the severity rule's disposition on the DIFF review, the nature rule's through the chain on a SPEC subject, and never another round; `--review`
refuses the round and names this route.

## M5 — Recall and reuse

The obligation is `reuse-first`, written as `{{MEMORY_ROOT}}/TEMPLATE-SPEC.md` §10 and machine-checked there. Satisfy it once for the SET, not per
spec: the reuse half is the gov-reuse-scout's record, the why half a recall query:

```bash
python {{TOOL_ROOT}}codebase-map/house_index.py  # the index the scout reads; its record: <date>-build-<id>-reuse-scout-<x>.md
python {{TOOL_ROOT}}memory-recall/query.py "<question in plain English>" --terms "<8-14 words in this corpus's jargon>"
```

The recall CLI is offline and cannot coin terms — you write them, 8–14, or it exits 2 saying so. **Write into the
spec's §10** the seam you will extend, cited by its scout record or path, or an explicit "no existing seam fits" with the evidence —
**and the recall terms you used**, because composing them is the expensive half and M7 re-runs the query.

**The context for a path set**, kickoff's entrypoints or, for the asks, a spec's Files touched:

```bash
python {{KIT_DIR}}/gotchas.py --for-paths <paths>            # entrypoints only; a spec names its own, `### Bug classes`
python {{KIT_DIR}}/gen_build_index.py --asks --path <paths>  # the open asks targeting them, ranked and capped
```

**A probe exits 0 on a miss**, so "nothing found" is an ANSWER to record,
never a failure to retry with softer words; and **a hit can be STALE**, so verify a claim about current code
against source first and say in §10 where the two disagreed. The rest of the probe-failure
taxonomy is in `{{KIT_DIR}}/README.md`.

**"No existing seam fits" is where M12 begins.** A build whose solution is already chosen stops here; one
started from an owner's prose has not chosen yet, and M12 is how it does.

## M6 — Passes, commits, parallelism

**A PASS is exactly one of:** a spec authored · a spec reviewed · a review's fixes folded in · a unit built · the
closing diff review. Nothing else is a pass.

**A unit takes two commits**, fix passes and a unit with nothing left to build (M2) aside: its pass commit,
the unit id in the subject (`passes-committed`), and one RECORDS commit between passes, `Pass: none`,
holding the last unit's fold and CLOSED status and the next one's specs, dispatch and briefs. Before the
pass commit the builder checks its change against the classes its spec names, its work order's
`### bug-classes` block, and fixes what it finds in that commit.

**A pass runs no merge bar, no self-test suite and no gate beyond its role's allowlist**, which a
hook enforces on every role agent. An agent pass verifies with a fixture or a probe of its own code
and returns any need for a gate or suite verdict to the main loop; a new arm's RED-first observation
is the main loop's, at the close (M8). After a unit pass's commit the main loop starts the pass legs over
it in the background, in the run's own tree, and goes on; a pass worktree is merged back unwaited. A unit
that consumes from the checked one, or declares a file it declared, waits for the verdict: an instruction,
no refusal, since a killed check must never wedge a run. One with no verdict is started again; all return
before the closing bar. A red leg may be fixed inline: protocol §12. While a pass is being built in the
run's own tree, a red is fixed after that pass returns. The
bar runs ONCE, after the last unit is terminal: at the close under a mandate, at the push boundary
otherwise. Where a pass touched files a leg guards and the MAIN LOOP judges a bar necessary, the
plain bar with no flag is the scoped form, never in a child. A pass whose check
is red is not followed by one that depends on it: fix it, or defer its unit against an ask. A pass that produced no
change commits nothing and says so.

**Parking, at any point.** Write the *question*, the *reason* and the *pick*, or the class that withholds it, into the
build's authored record, and go on. A unit an open row still holds is deferred against an ask the run files, and the
rest lands. M9 is where the owner reads every pick.

**`parallel-when-disjoint`: two DELEGATED passes MUST run concurrently (an inline author may
sequence its own and says so in the unit's brief) when the two facts `--plan`'s `start:` line reads hold: (1)
their WRITE sets, actual paths, do not intersect; (2) no `consumes-from` edge either way, owed where one
reads the other's file as a contract (conf, template, interface, generator input) or an acceptance input,
or needs its output. (3) Neither touches a
shared mutable record — `{{MEMORY_ROOT}}/DECISIONS.md`, an authored backlog shard, the run-state file, or a generated index
TOGETHER WITH its generator. If you cannot write both path lists down, the work is not known
to be disjoint: sequence it. Both lists are RECORDED, not merely written: the unattended kit's `--dispatch`.

The fan-out and concurrency CEILINGS are the review protocol's; this is about WHICH work is parallel, never HOW
MUCH. Why clause 3 is worded as it is, and the vacuous form it replaced, is in the memory-tree README.

**`passes-harnessed` — the route, and what it does NOT buy.** A build may be driven as ONE program
rather than as an agent's recollection across a context that compacts:
`{{TOOL_ROOT}}workflows/unattended-build.js` runs SPEC, then AUDIT and DISPOSAL where `specAudit` is
declared, and hands out the ordered roster only on a terminal verdict or NOT-OWED, and
`{{TOOL_ROOT}}workflows/unattended-unit.js` builds ONE unit from its brief and its spec. **What that
buys is ORDER and not ENFORCEMENT.** Control flow is what makes the audit precede the first line of
code; nothing in either script refuses a pass. What refuses is `--dispatch` at the moment of the act,
on a MISSING, THIN, FORKED, DEFERRED, UNCARRIED or unaudited unit, as the verbs guide lists, and the
pass-order history leg afterwards, which refuses spec-after-code for CLOSED units. The route is the harness's; the refusals are not.

## M7 — Regrounding

You cannot observe your own compaction — do not try. **Reground at every pass boundary, unconditionally.** A commit
is something you perform; regrounding always is cheaper than the one rebuild caused by a boundary crossed blind.

Self-probe, two questions you must answer without scrolling back: *the current unit's id and what its §6 Acceptance
says*, and *the phase and its witness*. If either is not already in your head, you are regrounding whether or not
anything was compacted. Read in this order, and nothing else:

1. `git log --oneline -5` — under a mandate, `bash {{TOOL_ROOT}}unattended/unattended.sh --status <slug>`.
2. The build's authored record whole (under a mandate `{{MEMORY_ROOT}}/builds/<slug>/RUN.md`, which survived compaction and
   process death where your context did not) — mandate, phase, witness, parked entries.
3. **This file, whole.** It is capped so this stays cheap.
4. The CURRENT sub-spec, whole — that one, not the set, which was read in M2 and is on disk.
5. Re-run the recall probe with the terms recorded in that spec's §10.

Then continue, and `playbook-followed` is discharged by doing so rather than by asserting it.
**Regrounding never re-opens a resolved fork and never re-reviews a clean spec** — the §8 marks and
the review records outrank your recollection. Keep passes small: a compaction landing mid-pass is not caught until the next boundary.

## M8 — Closing the build

Bug classes FIRST — `python {{KIT_DIR}}/gotchas.py --for-diff <BASE>..HEAD`, ALWAYS that full range, on EVERY round:
a class a fold REINTRODUCES stays selected where its own files would not select it.
Its output is a lens brief, not a report filed after. Then ONE adversarial review, which is `diff-reviewed` — round 1 from the run's pinned
BASE (an immutable sha, never a moving ref) to the tip; round N>1 from round N-1's RECORDED TIP, so it reads the
FOLD that round introduced instead of re-reading fixes, and passes the blockers that fold fixed as `priorFindings`.
The harness refuses a base that is not a sha once the round is above 1. Per-pass reviews do not substitute: they
never see the seam between two passes.

```
Workflow { scriptPath: '{{TOOL_ROOT}}workflows/tier2-review.js',
           args: { repo: '<abs repo path>', base: '<sha: BASE at round 1, round N-1's tip after>',
                   head: 'HEAD', round: <n>, priorFindings: [<round N-1's fixed blockers>],
                   reviewDir: '{{MEMORY_ROOT}}/builds/<slug>/reviews' } }
```

**Pass `reviewDir` explicitly** — its default is repo-root-relative and writes the report outside the memory tree,
where nothing indexes it. The harness names the file it wrote: **rename it to `{{MEMORY_ROOT}}/HYGIENE.md` check 5's
recording grammar before the next gate run**, or check 5 reds on a free-named file. A closing review is a
`diff-review`, not a `spec-audit`: give it `**Serves:** diff-review <every id in the diff>` and do not let it stand
in for the per-spec pass M4 owns — the two answer different questions and only one of them is about a design.

Below a blocker, fix in one pass, then record the round; a blocker is a unit, built where M4 promotes them. Then re-review the FIX, not the diff again. A blocker unfixable inside the mandate's scope defers
its unit against an ask, never a waiver, and the unit does not close. Left-shift every confirmed finding — a regression gate, or a
`{{MEMORY_ROOT}}/gotchas/` class when the class cannot be gated; a finding fixed and not left-shifted returns.

**Re-read the build README against the code before closing** — every owner ruling and every sentence naming a shipped mechanism. `readme_mechanism_drift` reports only the pairs that spell it identically; the fold owns the rest.

**Observe the owed arms before the bar.** The main loop sees each `New arm:` arm RED on its staged
break, GREEN restored, and records both as a seen-red line, HYGIENE's grammar, in a `Pass: none`
commit; `seen_red.py --build <slug>` reads it back. A slow suite's arm is observed RED by a direct
check instead, and any slow suite's run is warned owed: only the owner's typed opt-in starts it.

**Landing** — `land-once-done` and `conflicts-reconciled` between them: merge and push
authorization, the lander, the bypass ban, additive reconciliation of a shared record, and when a
build may land at all, a partial landing that carries its deferred units forward included. Both are the charter's `[land]` practice and
{{UNATTENDED_PROTOCOL}}; neither is restated here.

## M9 — The wrap-up — a derivation, not a recollection

Composed last, read first, after every fact is on disk. `wrap-up-derived` is this section, and
`pieces-recorded` is its recipe-mode sibling — a run whose vocabulary is pieces records them the way
a unit run records units. **Derive each row. If you cannot name the file a line came
from, the line does not go in.**

| item | derived from |
|---|---|
| build log and slug | `{{MEMORY_ROOT}}/builds/<slug>/` + generated `{{MEMORY_ROOT}}/LIVE.md` and `{{MEMORY_ROOT}}/ledger/<month>.md` |
| decisions taken | every §8 `RESOLVED` mark across the spec set (M3) + the `{{MEMORY_ROOT}}/DECISIONS.md` rows this build minted + its commits' `Decided:` trailers (M10) |
| asks filed and disposed | the index generator's `--asks --build <slug> --all` |
| problems resolved | each review record's `## Verdict` line and its blockers/highs (M4, M8) + the bug classes the checklist selected |
| picks | every picked `decision` row of the authored record, from `--status` |
| open / parked | every `surfaced`-class parked entry in the authored record (M6) with question, options and reason, plus any recorded DoD override or directive waiver. `history`-class entries — a review round, say — are append-only sequence, carry no question, and are not the owner's to adjudicate |
| repo state | branch · shas · gate verdict · under a mandate the phase claim and its witness |

**Completeness test, the only one that matters:** every row has a source on disk. A field you cannot cite a source
for is not "unknown" — it is work that did not happen, and *that* is the line the wrap-up leads with. **Format is
the charter's `[state]` rule** — payload first, ONE state block at the bottom — and no routine-completion brevity
applies: this is the only turn the owner gets for the entire build.

## M10 — If the run is unattended

Three deltas, and no others. The contract — mandate, run state, phases, witnesses, DoD, keepalive, landing — is
{{UNATTENDED_PROTOCOL}}, deliberately not paraphrased here.

- **Nobody reads the transcript**, which is `minimal-prose`. Speak only when it changes what happens
  next: a refusal, an abort, a pick, the
  wrap-up. Anything you would have said goes to a file — a park to the run-state file, a decision to the spec, a
  finding to a review record, any other choice to a `Decided: <the choice> — <why>` line, one per choice, in the
  commit's FINAL trailer block beside `Co-Authored-By:`, since git reads trailers nowhere else:
  `Decided: ran two legs, not the bar — the push boundary runs it`. **Never ask:** there is nobody to answer,
  so a question is a stall. The substitutes are derive, ADOPT — `discoveries-adopted`, §11 — pick and abort;
  the protocol's §13 says which one per exit.
- **The keepalive is yours on both ends** — the store is in-memory and session-scoped, so no script can reach it.
  Create it FIRST, reap it before the wrap-up. Both halves: protocol §5.
- **A directive recorded as waived at preflight is relaxed for that run only.** The vocabulary, the waiver act,
  its record and what it cannot reach are protocol §10.

## M11 — Where everything else lives — read these, do not restate them

The carriers, what each owns, and when to load it: **`{{KIT_DIR}}/README.md`, section "The method's
pointer table"**. The six are {{KICKOFF_SKILL}}, `{{MEMORY_ROOT}}/TEMPLATE-SPEC.md`,
{{REVIEW_PROTOCOL}}, `{{MEMORY_ROOT}}/HYGIENE.md`, the governance template with its companion, and
{{UNATTENDED_PROTOCOL}}. Names here, scopes there — one hop, and this file stays re-readable.

## M12 — Research, test, choose — when the solution is not given

Reached from M5's "no existing seam fits", and only there. A build whose specs already name a solution passes
through unchanged; one started from an owner's prose does not, because nobody has chosen yet.

**This adds no PASS kind.** M6's set is closed and neither research nor testing is in it. The work happens INSIDE
the passes that set does name — it is what "a spec authored" costs when the spec must decide between candidates
first — and under a mandate the run occupies the `RESEARCHING` and `TESTING` positions while doing it. Commit
boundaries and reground points stay exactly where M6 and M7 put them.

**`researched` means find CANDIDATES, plural.** One candidate is not a choice, it is the first idea with a record attached. Two or
three differing in MECHANISM is the shape; stop where a further candidate would differ only in detail. "Only one
mechanism exists here" is a legitimate answer to RECORD, never a quota to fill — and it is a claim, so it owes the
same evidence a pick does.

**`solution-tested`: test before choosing, and test what DISCRIMINATES.** A candidate is tested by the smallest artifact that could
refute it — a probe, a fixture, a measurement against the real tree — never by argument, and never by a test every
candidate passes. Write down what would make each candidate LOSE before running anything: a test whose result
cannot change the pick is not a test, it is a rehearsal. A test that cannot fail is the same defect the merge bar
is full of gates against, one level up.

**Choose by M3's rule**, which already governs picking among options: the most feature-rich survivor after
M3's vetoes, tie-broken by fewer open questions and then by reuse of a seam M5 found. M3's limit on your
authority holds here too, and M3 is the one place it is stated.

**Record the LOSS, not just the win.** §10 already names the seam and the recall terms; this section adds one thing
to it — for each candidate tested and rejected, the test that rejected it. A rejected candidate with no recorded
test is indistinguishable from one nobody tried, and the next build pays to re-run it.
[/{{MEMORY_ROOT}}/guides/BUILD-METHOD.md]
