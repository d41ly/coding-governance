<!-- gov:kit unattended@1.170 -->
[memory/guides/UNATTENDED-PROTOCOL.md · Level 3 · Binding for a run that merges and pushes with no owner turn; yields to levels 0 to 2]
# Unattended runs — the protocol

*Two legs byte-compare this file against the template it ships from. **They compare the two copies to
each other, so a claim FALSE IN BOTH is green.** A parity leg is a copy check, not a truth check;
only a reader grades a sentence against the code.*

**Binding.** A session running with no human in the loop follows this document. It is
project-agnostic: every value that differs per repo is a DECLARATION in the repo-root
`.unattended.conf`, never a constant in this text. The driver and the gate leg both read the
declarations rather than restating them, so a phase token or a DoD item written into a script is
itself a defect.

An unattended run is a session that will merge and push without an owner turn between start and
finish. That is the only thing that makes it different, and it is the whole reason this document
exists: the checkpoint the explicit-ask rule provides has to be replaced by something a machine can
check, not merely removed.

## 1. The authorization

The run is authorized by the **build folder itself** — a `<MEMORY_ROOT>/builds/<slug>/README.md`
resolving at the anchor the project declares. On the default-branch anchor that means committed
before the run's branch existed. The owner's act is `/unattended <slug>`, or — where the second
anchor is admitted — an invocation carrying `AUTH_PARAM` (§8) and the prose the build is scoped by
or a path to it, or a request the kickoff's Step 5 sends on. They author nothing per
run except a directive waiver's reason text, which `--preflight` records for them (§10), and on the prompt path the prose plus whatever the agent asks at its single opening turn. Four
properties, all mechanical:

- **It is asserted, never written by the run — on the DEFAULT-BRANCH anchor.** `--preflight` refuses
    if it is absent, and at that anchor a run that could write its own authorization has none. **On
    the second anchor this is weaker, deliberately**: the run may author its own build folder and
    push it, which is cost 1 made USABLE rather than merely conceded. Which anchor authorized a run
    is recorded, and so is the discipline it claimed; neither is a verdict and §9 applies to both.
    **Bounded by MODE**: admissible only for `prompt` and `recipe`, the driver's
    `SECOND_ANCHOR_MODES`. A `slug` README — what an absent `authorized-by:` means — is refused there
    by preflight and by the bar. What this removes is self-authorization by DEFAULT.
- **It is reachable from the pinned BASE.** A build folder introduced on the run's own branch grants
  nothing. Reachability is the machine-checkable form of "somebody with push rights put this here
  before this run branched" — and the run holds push rights by construction, so it is a cost, not a
  proof. The pin comes from the ref name and tip the REMOTE advertises for its own HEAD, never from a
  local ref or the environment. What that removes and leaves is §9.
- **Only its SHAPE is checked.** It resolves at BASE, parses as front matter, and its `slug:` names
  the build. No gate can tell whether the owner meant it.
- **It may declare an authorization MODE, and that declaration is a RECORD rather than a verdict.**
  An `authorized-by:` key in the front matter, over the closed set `prompt` / `slug`; absent is
  `slug`, which is every build folder written before the key existed. `--preflight` reads it from the
  blob at BASE and records it, and the merge bar re-derives it from that same blob independently - so
  a run cannot record a discipline its own authorization did not carry. What this does NOT buy is
  stated here rather than discovered: the key is a byte in a file, and §9's reduction applies to it
  exactly as it applies to every other local input. It says which discipline the run declared it was
  under, not that the declaration was true.
- **Its UNIT SET may not SHRINK under the run — on the DEFAULT-BRANCH anchor only.** The ids in the
  GENERATED `gen:build-units` region are compared across the BASE and the BASE set must be a SUBSET of
  the one at HEAD: additions admitted, removals and renames refused. IDS, never row bytes — a row
  carries the unit's status, rev and date, so a byte comparison would refuse every run that BUILT
  anything, which is the run this exists to permit. A BASE carrying no such region is a refusal from
  `UNITS_REGION_CUTOFF` onward and inherits the old presence-based opt-in before it, because a run's
  BASE is pinned before its own work and the BASE of the run that landed the region cannot carry it.
  INTEGRITY, not a narrowing of the grant. **It does not hold on the second anchor**: there the BASE is
  a tip the run itself pushed, so it can re-satisfy the comparison against its own new bytes.

**A declared landing branch stands for the default branch throughout.** Where
`.governance/landing-branch` at the tip the remote advertises for its own HEAD names a branch, the
anchor is that branch and its advertised tip. The file is read on the default branch alone, one hop,
so a branch that names itself gains nothing. The limit: where the remote does not protect its default
branch, a run holding the push credential can change the file there, and only the local hook refuses it.

**A SECOND ANCHOR, when the project declares one.** `ANCHOR_SCOPE="published"` admits the tip the
remote advertises for the run's OWN branch — used only when the README does not resolve at the
merge-base, and only when that tip is an ancestor of HEAD. Absent, blank or misspelled keeps the
strict anchor. Both anchors observe the endpoint the landing push goes to.

**It spends THREE things, all put to the owner and accepted:**

1. **Self-authorization gets cheaper.** A branch push is not gated by the pre-push hook, so a run can
   authorize ITSELF in two commands, where before it could only authorize its successor (cost 4).

   **It reaches one step further, measured rather than reasoned.** A `recipe` run names a playbook
   resolved at BASE, so one the run wrote does not normally resolve. But a run authoring its own
   build folder is the run this anchor moves onto the branch tip, and that tip carries the playbook.
   So a run authoring BOTH halves authors the instructions it is judged by as well as its own
   authorization, unrefused. A run whose build folder predates it keeps the strict anchor and that
   refusal, which is why this is narrow rather than a general hole.
2. **The BAR weakens for adopters who never opt in.** The key gates the DRIVER and cannot gate the
   leg: the conf is a working-tree file the run can commit, so a leg reading it reads its subject's
   answer. The leg's BASE check therefore asks "published on the remote" unless the remote's
   default branch declares `local`.
3. **Roster integrity becomes satisfiable by construction** on the branch anchor, as qualified above.

None of the three is closed. What the design adds is VISIBILITY: the record names the anchor used.

**A THIRD ANCHOR, `local`** (`TOOL-aHomedAnchor-1`). Under `ANCHOR_SCOPE="local"`, where the
first anchor misses, a README committed at HEAD authorizes in any mode, unpushed; later verbs
read the RECORDED base, an ancestor of HEAD, not HEAD at `--close`. Nothing off this node pins
it. The leg admits it only where the remote's default-branch conf says `local`. `may:`,
`asks:` and a `slug` or `recipe` `spec-audit:` are refused.

**What the build-folder authorization costs**, against the byte-compared block it replaced:

1. **Integrity becomes existence.** A README's generated region legitimately moves, so no whole-file
   equality is assertable.
2. **The grant is class-wide.** Every build folder satisfies the predicate; the narrowing is the
   slug the owner types, and chat is not machine-checkable.
3. **It names no ACTIONS** and **cannot be revoked**: a build authorizes both, permanently.
4. **It is self-propagating.** A run whose diff creates a new build README authorizes the NEXT run.
   Unrefused: §9 names the only thing that would.
5. **It approves the SCOPE of every spec inside it.** A unit whose spec is reachable at BASE carries
   the owner act that authorized the run, so a build folder committed with a spec the owner left
   unapproved has approved it. Ratified 2026-08-17. The alternative — only a spec past
   awaiting-approval counts — deadlocks: the method REQUIRES a run to author a missing spec at
   exactly that status, so a run would author a unit it could never build.

All were put to the owner and accepted.

**A unit AWAITING SCOPE APPROVAL has three dispositions, not interchangeable.** Reachable
at the pinned BASE: cost 5 already approved it, proceed. Authored by the run: the method's
authoring rule governs. Present at BASE under a status naming an EXTERNAL
PREREQUISITE: halt with the external-prerequisite code, NOT the scope-approval one — different owner
turns: conflating them asks the owner to approve a scope when the blocker is outside the repo.

A may: grant is honoured only from an owner-committed `slug` README at the default-branch anchor,
and lifts the build method's veto 2 only; an ask-row or `SCOPE`-row `may` clause honours nothing.
Preflight pins it as `may:`, absent reading `none`, and refuses it under any other mode; the bar reds
a run commit writing one into any build README.

The spec-audit opt-in is the OWNER's on the same reading (`TOOL-aWardedAudit-4`): a `spec-audit:`
line counts only from a `slug` README or a `prompt` one whose BASE prompt record asks for it, and
preflight refuses it elsewhere (check 89);
`SPEC_AUDIT_DEFAULT` is read at the default-branch side of BASE; the bar reds a run commit writing
either. The owner's placed `spec audit` at BASE, source `placement`, only adds an owed audit. The fan-out hook admits an audit in a live run only on the pinned `spec-audit` fact.

**The build method is a RUN-TIME dependency of this kit.** Every directive (§10) points into a
section of it, so `--preflight` refuses a tree where `<MEMORY_ROOT>/guides/BUILD-METHOD.md` is absent
rather than starting a run bound by a set that resolves to nothing.

Absent or unreachable authorization → the run does not start, with no override: an override on the
authorization check IS the authorization check.

**A SECOND item joined that set.** `pieces-complete` is not overridable either: it is the item that says a `recipe`-mode run
produced what the owner asked for, over content nothing else on the merge bar can grade, so an
override on it is the run certifying its own output. `--abort` is the honest exit when it cannot be
met.

## 2. The run-state file

`<MEMORY_ROOT>/builds/<slug>/RUN.md`, split mechanically rather than by discipline.

**Generated** — and the marker pair is now EMPTY by contract. The unit list and per-unit status are
DERIVED from the build README on every read, never copied here, and the gate asserts the region holds
no copy.

### A build gets more than one run by ROTATING the finished one

A record that has reached a terminal phase is not something to move, re-open or re-pin, and every
phase writer refuses one. That is right about the RECORD and was wrong as a policy about the BUILD:
a build whose first run aborted could never be carried unattended again.

So `--preflight`, and only `--preflight`, RETIRES a finished record instead of refusing it. The
retired file is renamed to `RUN.<phase>.<blob8>.md` beside the live one — the terminal phase, then
the first 8 hex of that record's own blob hash — and a fresh `RUN.md` is created at `RUNNING`. The
name is DERIVED, never chosen, and it is derived from the BYTES rather than the witness because two
runs can honestly share a witness, and a name that collided would block every later run with no way
out. Two records with the same content are the same record twice.

What rotation does NOT do: it does not re-open, re-pin, or edit the retired record. Its bytes are
preserved exactly (a derived-LANDED one first written `LANDED`), `git mv` puts both sides in the index
in one operation, staged first since it carries the STAGED blob, and the gate leg reads
every archived record as part of its population — an archived record carrying a non-terminal phase
reds. The collision test runs with the other preconditions, so a name that already exists carrying
DIFFERENT bytes refuses over an untouched tree; the rename itself runs after every precondition has
passed, because the rename is what makes the tree dirty.

**Authored**, carrying these facts and nothing else. NO COUNT IS WRITTEN HERE: it was re-derived
once and was still wrong, because the list below omits `mode` and the two keys `--attest` writes. The
set is the driver's `set_fact` keys plus those; count it there. CREATED by `--preflight` and staged;
the owner authors none of it. Nothing in the tree derives any of them, which is the test for
belonging here:

1. **The phase**, from the vocabulary in §3, each claim carrying a witness.
2. **The keepalive id**, recorded by `--preflight` from the value the agent hands it (§5).
3. **Parked entries**, whose kinds `park()`'s own kind argument discriminates: a parked DECISION —
   the question, its reason, and the run's own pick or the class that withholds it (§14) — an ABORT
   reason, a DoD OVERRIDE, an owner directive WAIVER (§10), a PROPOSAL, a RESCOPE amendment, a DISPATCH write-set declaration, a REVIEW round, a
   BRIEF and a HANDOFF recipe. Each names its writer: `--park`, `--abort`, `--close --override`,
   `--preflight --waive`, `--propose`, `--rescope`, `--dispatch`, `--review`, `--brief` and
   `--handoff`. A kind with no writer is an instruction no run can obey.

   **Every kind belongs to one of two CLASSES, and the classes are not the kinds.** A `surfaced` kind
   the owner must be shown; a `history` kind they need not adjudicate. DECISION, ABORT, OVERRIDE,
   HANDOFF and WAIVER are `surfaced`, the waiver included, since §10's waiver entry reaches the owner
   through the same wrap-up, and the hand-off because its recipe is what the owner runs.
   Membership is declared on TWO AXES, both the driver's. The KIND axis is `PARK_KINDS_OWED`. The ACT
   axis is `PARK_ACTS_OWED`, naming the `rescope` acts the owner is owed — `retire`, `supersede`, `defer`,
   because M3 delegates a build's scope RESOLUTION and not its ABANDONMENT, while `add` stays history
   as the declaration it is. `history` is the COMPLEMENT on both axes, so there is no third list to
   keep in step and no row is counted twice. A SECOND constant rather than a `kind:act` grammar inside
   the first: the leg greps this driver for a `park` call site per owed member, and no
   `park "$rel" rescope:retire` site can exist, because the act is a field of the reason. The split
   exists because a count of decisions the owner must adjudicate is worthless once append-only round
   history shares the region. The first `history` kind is `review`: a round carries a verdict and a
   count, not a question. Its shrink-only floor is NOT armed — the sets beside it pin from the project
   conf, and a new key there is a public surface nobody asked for. Said plainly: an unpinned set can
   quietly shrink.

   The PROPOSAL is the only kind owed no ANSWER, and the only one with a further field: the playbook
   STEP it amends, written between item and reason because the reason is line-final and both readers
   match up to it. A run FOLLOWING a playbook may not edit it — one that rewrites the checklist it is
   graded by has no rules left — so what it noticed goes here and the amendment is a separate run.
   Nothing blocks on a proposal, and `--status` counts them apart from the questions.
4. **The run's BASE sha**, pinned once at run start. It is a runtime observation with no
   re-derivable source: a build with N sub-specs has N per-unit bases, none of which is the run's.
5. **The anchor ref name**, as the remote advertised it at pin time for its own HEAD, or for the
   declared landing branch.
6. **The anchor tip sha**, from that same advertisement.
7. **The endpoint URL** it was observed from.
8. **The roster AT LANDING**, frozen by `--landed` alone (`--close` in-place).

9. **The anchor KIND**, `default-branch` or `run-branch`, recorded by `--preflight`.
10. **The branch ref name**, as the remote advertised it — present only when the second anchor fired.
11. **The branch tip sha**, from that same advertisement, and present under the same condition.
12. **The HALT CODE**, written by `--abort` alone and validated against the effective vocabulary
    before recording. A single `ABORTED` terminal says a run stopped and never why; the parked reason
    is prose for the owner, and this is the field the status line, the resume path and the gate leg
    join on. Present only on an aborted record, under facts 10 and 11's reading.
13. **The run's local branch ref**, the value of `git symbolic-ref HEAD` at preflight, recorded by
    `--preflight` on BOTH anchors and pinned once. Fact 10 is not this: it is the ref the REMOTE
    advertised and is absent on a default-branch run, so a reader keying on it alone sees no branch
    for the protocol's primary anchor. This is the fact the `gate-guard` hook keys a live run to the
    branch a tool call is made on; a record written before it existed is keyed by fact 10 instead.
14. **The session id** holding the run, from `CLAUDE_CODE_SESSION_ID` at `--preflight`, re-recorded
    by `--resume --keepalive-id`, the literal `absent` where the harness exposes none. With fact 2
    and fact 15 it is the LEASE: what an out-of-session actor binds to.
15. **The pid** of the process holding the run, from `CLAUDE_PID`, on the same terms as fact 14.
16. **The host**, **the pid's image** and **the lease UTC**, derived beside fact 15, each `absent`
    where underivable: which node holds the run, which image held the pid, and since when — so a
    foreign tick stands off, a recycled pid reads dead, and `--landed` grades no stop line older
    than the lease.
17. **The refresh**, `refreshed-at`: the tip a verdict verb last saw past BASE, or `unobserved`.
18. **The landing node**, `landing: lander` or `handoff`, resolved by `--preflight` from
    `LANDING_NODES` (§8) at BASE and at R, and written afresh like the lease; absent when undeclared.

Facts 10, 11 and 12 are ABSENT on a run that never reached the condition each records; the
"nothing else" clause bounds what may appear, not what must. Fact 9 is always written, fact 13
whenever `HEAD` names a branch at preflight. Facts 14 to 16 are always WRITTEN: `absent` is a value,
not a missing line — no line was never asked, `absent` was asked and answered no.

**A `<key>-source:` line is ADMITTED beside a fact no verb could write**, and its value states why
none could plus what independently verifies the value. A hand-reconstructed fact carrying no such
line sits outside the "nothing else" clause; a labelled one is inside it. Repairs happen — a key
that predates its verb, a verb that refuses a terminal record — and an UNLABELLED hand edit reads as
a value the run earned. Nothing reads these lines and no verb writes one: the label is an
owner-authorized repair, never something a run does to its own history.

Facts 5-7 and 9-11 are EVIDENCE and are never read back as inputs — fact 9 emphatically so.

The authored half never restates a derivable fact — not a unit status, not a per-unit spec base.
Restating the run's own BASE is not possible, because nothing else holds it.

**The anchor ban.** A dash or pipe row leading with an id ANCHORS that id under this build folder,
which makes the build a claimant of it. A run wants cross-build rows — a parked dependency, a
blocked unit elsewhere — and that shape collides. So every tracked file under the run's build folder
cites a foreign id **inline in prose**, or pastes the link-wrapped `--asks --ready` table, and never
leads a row with one. A sha and a workflow id are safe on both counts. A planned unit is
minted as an ask in the run's own build before the run-state file names it, and is NAMED rather
than LINKED until its record exists. Every ask, disposition and header verb a run writes
sits in its own folder under the folder slug, and a sequential pass may declare that folder's
`BACKLOG.md`; the ask contract and the dispositions live in `UNATTENDED-ASKS.md`.

**The size budget and the spill rule.** The file is in the index set, carries the tree's index caps,
and is designed to GROW. The authored region is budgeted at 8 KB; at the budget the oldest parked
entries spill into the build's `build/` folder as a dated recording — a name the recording grammar
admits — and the region keeps a one-line pointer. **Waiver entries are not spillable.** Written at
preflight they are permanently the oldest, so the rule would evict them first, after which the leg
check grading them passes by finding nothing. Crossing the cap mid-flight reds the gates, which
blocks `--close`, which leaves the override as the only exit: the spill exists so that never
happens.

**The run log is not this file, and nothing reads it back.** Every driver call but `--version` and
`--plan` appends a START line and an END line to `runlog/driver.log` in the git
COMMON dir: the driver's exit code, `exit=clean` or `exit=unclean`, the refused checks and the
phase after the verb. It is machine-local EVIDENCE as facts 5-7 are: no verb or gate branches on
it, and a failed append prints one stderr line. `GOV_RUNLOG=0` turns it off, and
`RUNLOG_SESSION_VARS` (§8) names the session. `--close` and `--abort` render a run's committed
record after their END; the Skill, after `--landed`.

## 3. The phase vocabulary

Kit-owned core, in run order:

`PREFLIGHT` · `RESEARCHING` · `TESTING` · `SPECCING` · `REVIEWING` · `FOLDING` · `BUILDING` ·
`RUNNING` · `HELD` · `VERIFYING` · `LANDING` · `LANDED` · `ABORTED`

Named for the build method's PASS kinds:

`SPECCING` · `REVIEWING` · `FOLDING` · `BUILDING`

— so a run's phase and the pass it is performing are one vocabulary rather than two. The list is a
DECLARATION in the driver and this paragraph is joined to it in both directions, because a phase
added and casually called a pass kind is a claim no row join can see.

**`RESEARCHING` and `TESTING` are POSITIONS, not pass kinds.** The build method closes its pass set
and neither is a member, so a prompt-started run OCCUPIES them while performing the passes that set
does name — the commit boundary and the regrounding points stay exactly where the method puts them. `RUNNING` survives with a stated meaning — a run
between named passes — because the core set is shrink-only and deleting a member lowers the floor.

`HELD` is the non-terminal stop; `UNATTENDED-STOPS.md` is its contract.
`LANDED` and `ABORTED` are terminal; from `HANDOFF_CUTOFF`, `ABORTED` means DISCARD, and done work
an owner must land ends `HELD` by `--handoff`. `LANDING` is the state a slot-status vocabulary cannot express
— built and reviewed, not yet merged — and it is why the run-state file is deliberately outside the
status-vocabulary check.

A project MAY append members via `PHASES_EXTRA` in `.unattended.conf`. It may NOT delete a core
member: the gate pins a shrink-only COUNT of the core set (`CORE_FLOOR`), because a
deletable core member is a silent, reason-free override of everything keyed on it — and a
membership assertion cannot work here, since the checker composes the effective set FROM core.
An adopter phase, a member of PHASES_EXTRA, has no row in the loop kit's phase map: it reads state none and
step none, a move into it crosses no step exit, and a move out of it counts from the first step, as a move
out of PREFLIGHT does.

**Every phase claim carries a witness** — a sha, a tag, or a workflow id — and the witness must be
PRESENT. Presence is its own refusal, checked separately from whether the witness resolves. The
drift oracle counts a claim with no sha of its own as unjudgeable and skips it, so naming no witness
is otherwise the cheapest way for a run that cannot substantiate a phase to say nothing at all — and
the run is the sole author of that field.

**A claim of a TERMINAL phase carries a sha specifically**, narrowing the three shapes above. At
`LANDED` the ancestry of the witness IS the claim: the gate asserts it lies on the history an anchor
blesses. **There are TWO anchors and the record says which answered.** The remote's advertised tip is
the strong one and is tried first; the local default branch is the fallback, for a build merged
locally that cannot push. `landed-anchor` carries `remote` or `local`, and §9 states what the weaker
one does not buy. A tag or workflow id there is unjudgeable, and a terminal claim is where that costs
most — it is the last thing written and nothing re-examines it.

**Terminal is reached by a verb that evaluates what the phase claims, or DERIVED (§6), and never by a phase move.**
`--phase` writes the positions between; `--landed`, `--abort` and `--settle` write the two ends.
`LANDING` is close-only for the same reason: it is the record that the Definition-of-Done set was
evaluated, so a phase move into it would be that claim without the evaluation, and `--landed`
accepts a record only at `LANDING`. A run that is already terminal cannot be moved at all, save
`--settle` adding `work-landed-at` to a legacy `ABORTED` record.

**Concurrent runs are PERMITTED; a run is never refused because another build is live.** The driver
ANNOUNCES them at `--preflight`; the leg persists its report to its `gate-logs/` entry, which a GREEN
bar does not echo. Neither fails on the count: every verb is slug-addressed.

**A build folder still carries at most one live record** — one `RUN.md`, and the leg refuses an
ARCHIVED record in a non-terminal phase. That is now the only check grading a phase for it.

## 4. The Definition of Done

Thirteen kit-owned core items. Each names its checker, because an override budget must not be spent on
something no machine could have checked:

| Item | Checked by | Asserts |
|---|---|---|
| `gates-green` | machine | the project's full merge bar ran on the tip being landed — under a declared post-merge bar (§6), the bar the push boundary decides for it, which a recorded green covering that tip meets — and its verdict is one the inherited-red policy of `UNATTENDED-STOPS.md` §13 lands; a held leg a red fix names, with no green run since, lands OWED and is named in the record as the run's own pick |
| `records-current` | machine | the run-state file's GENERATED region is EMPTY — the unit list is derived from the build README on every read, so "current" is the absence of a second copy rather than a comparison between two — AND both marker pairs are well-formed, the run-state file's own and the build README's. Well-formedness is read from the region reader's EXIT STATUS, not from empty output: a malformed pair prints nothing and exits non-zero |
| `authorization-reachable` | machine | the build README is reachable from the pinned BASE, parses as build front matter, and names this build |
| `landed-via-lander` | machine, PRE-LANDING | a lander is DECLARED, and that is the whole predicate. It runs inside `--close`, BEFORE the landing it names, so it cannot observe the push nor fail for anything the run did. The observation lives in `--landed`, the only verb after it |
| `build-complete` | machine | the build's authored roster names no unit that is unspecced or unfinished. SEVEN terms, all required; the generated region must be NON-empty, as "no unit row is non-terminal" is vacuous over no rows. A unit the stop contract's close-decision table carries forward is not unfinished. Past `PROMPT_BRIEF_CUTOFF`, a prompt run's `planned` brief item is built by CLOSED units or parked as `brief item <n>:`, a `parked` one is parked so, and `stale` and `duplicate` ones are met at BASE |
| `closing-review-recorded` | machine | a TRACKED review record under this build carries a `diff-review` binding line AND names a commit between the pinned BASE and HEAD, by git ancestry, not a substring. The RANGE is what admits a fold-scoped round, whose base is a descendant of BASE; the KIND is what stops a spec audit standing in for a closing review. It measures TWO things, neither a judgement of content: that a review of what shipped exists and is bound to THIS run, and that the run's own `--review` loop for the build slug reached a declared exit, with `CONVERGED` implying zero blockers. A review record is a document; a loop that never ended is a run that stopped reviewing, and only the second is readable |
| `pieces-complete` | machine | this run produced the number of pieces its build README asked for at the pinned BASE, each joined to a record by content hash and each recording a PASS for every declared per-piece leg. SCOPED to recipe-mode runs: term zero meets it and announces the skip for any other mode, because `--close` evaluates this set for every run and an item only one mode can satisfy would block the rest of the fleet |
| `set-checks-recorded` | machine | every set-scoped check the playbook declares recorded a PASS for THIS run's set. It reads the VERDICT and not merely its existence — a set check is a declared leg with a binary anchored verdict, unlike the prose review `closing-review-recorded` can only assert the existence of. Same mode scoping |
| `specs-audited` | machine | `review.design` at the default-branch side of BASE decides first (`TOOL-dDeclaredLoop-19`): `owed`, or `owed-above-tier` over a Tier-2 spec, owes it at BASE's date, and `off`, or `owed-above-tier` with none, owes nothing, source `policy`. Under `opt-in`, its default, OWED ONLY WHEN the build README at BASE declares `spec-audit: <date>` under `slug`, or the project conf at the default-branch side of BASE declares `SPEC_AUDIT_DEFAULT` and the README declares no key, which `--preflight` pins as the `spec-audit` fact; absent on both, MET with an announced `not owed` — the pre-code audit is opt-in per build (owner, 2026-09-20). When owed: every CLOSED unit in the generated region is named by a TRACKED record under this build whose first twelve unfenced lines carry a `**Serves:**` line of kind `spec-audit`, the id joined WHOLE-TOKEN with the `N..M` range form expanded. A LOWER bound: that evidence exists, not what it found, at which rev, or whether a WONTDO unit was audited — safe as a refusal, useless as a certificate |
| `reuse-probed` | machine | a reuse scout read the house index for a unit of THIS build and left its record — the liveness half of `reuse-first`, whose tracked half is whatever the memory kit demands of a spec's reuse section. It reads the build's reuse scout records as `house_index.py --graded-scouts <slug>` grades them, the grade the slot renders, never a query log: a record counts where it is graded `matched`, `searched` or `stale`, and one with no `## Matches` section, no `**Index:**` line, or an index naming no commit here does not count. Three MET outcomes: WAIVED, reported with its reason so no waiver is silent; `MAP_CLI` blank or naming no file, an announced skip, since a core item no adopter without the map could meet would block every close; or at least one counted record naming a unit of the build, printed `<n> reuse scout record(s) name <k> of <m> unit(s)`. UNMET names the build: no counted record names any of its units, adding `<j> record(s) name one and read no house index` where records went uncounted, or the house index refused to grade them. It does not observe that a record's matches are right or were read |
| `keepalive-reaped` | agent-attested | the idle-wake was deleted — written by `--attest <slug> --item keepalive-reaped`, and READ BACK: checked at --landed against the stop-guard's newest listing, refused while the id is still listed, announced `unchecked` where no record exists |
| `parked-decisions-surfaced` | agent-attested | every parked entry reached the wrap-up — written by `--attest <slug> --item parked-decisions-surfaced`, which DERIVES the record key (`parked-surfaced:`) so no operator spells one. **The value MAY carry a count** via `--value`, and then `--close` refuses unless it equals the number of `surfaced`-class parked lines — "I surfaced them" becomes "I surfaced N, and the record holds N". Still agent-attested: no machine observes a wrap-up. Omitting the count keeps the old behaviour, so an older record is not retroactively red. The overrides this same `--close` is about to write are excluded, because the DoD is evaluated before they land |
| `asks-disposed` | machine | every mandated ask, and every ask this build filed itself, reached an end the owner can accept: derived terminal, held by this build's own `BLOCKED`/`DEFERRED` row, or `KEEP` after a CLOSED unit that `advances` it. Status is the `ASKS_CMD` witness's and never a second fold here. Term zero meets it and ANNOUNCES the skip |

A project MAY append items via `DOD_EXTRA`. It may NOT delete a core item; the gate pins the core set's
COUNT against the same shrink-only floor, for the reason §3 gives.

`--close` BLOCKS on any unmet item. The override is named (it cites the item), recorded (it writes a
parked entry), and surfaced in the wrap-up. The two agent-attested items do **not** spend the
override budget: attestation is not a machine verdict, and pretending otherwise makes an override
look like a check that failed.

Both attested items are written by `--attest`, whose entry in `UNATTENDED-VERBS.md` carries the rest.

**`authorization-reachable` has NO override**, for §1's reason. `gates-green` does take an override,
and check 83 refuses one except on the terms `UNATTENDED-STOPS.md` §13 states.

## 5. The idle-wake and the keepalive — three actors

A mechanism counts as a keepalive only where it does not share the stalled session's process, event
loop or account: a guard that shares a variable with the thing it guards is not a guard. The
scheduled job shares all three, so it is demoted, not fixed.

**The IDLE-WAKE** is that job. The AGENT schedules it as the run's first act, before orienting, on
every start path, and reaps it last — a run that never starts still owns it. It is recorded under
the `keepalive` fact and attested as `keepalive-reaped`; that fact, that DoD item, `--keepalive-id`
and the `KEEPALIVE_*` keys keep their names: each has readers. It fires only while the session
is idle (documented); nine jobs never fired in 30 h of pending background work (2026-10-10). Its
prompt is `--wake --keepalive-id` with its own id, and `--resume --keepalive-id` then `--audit` on `FULL`.
A background task's starter registers it (`--register-task`); `--audit` grades its heartbeat until
`--release-task`.
Presume a job you did not schedule ALIVE until a delete says so (`TOOL-aPromptedMandate-11`: two
asserted dead fired). A hold may owe a DURABLE restart too; `UNATTENDED-STOPS.md` carries that
contract.

**The KEEPALIVE** is what wakes a run from outside its own turn: the stop-guard,
reading the run's own worktree, refuses a turn end while the run is non-terminal and not `HELD`,
writing `stop`; the stall-recorder writes an API-error end to `stall`; the resume-tick, an
OS-scheduled task, resumes from another process a run `--liveness` reads `STALE`, or
`FINISHED-UNSTAMPED` with `stale: yes`, writing `resume` — three sidecar kinds under
`<git-dir>/unattended/`. The tick acts only on a lease the INDEX holds, on the node that took it,
in the worktree on the run's branch, and kills only what it launched.

**The actors.** The AGENT schedules and reaps the idle-wake and, on resume, runs
`--resume <slug> --keepalive-id <id>`, re-recording the lease. The DRIVER records the lease (§2,
facts 14 to 16), grades liveness (`--liveness`, the one predicate every reader takes), and checks
the reap at `--landed` against the harness's own listing. The HOOKS and the TICK refuse, record
and resume.

**The absent-owner default.** A session bound to a non-terminal run never ends its turn by asking:
it runs `--plan` and builds the next READY unit, aborts with a code, or holds with `--hold`. A
question outside §14's list is picked, recorded and passed, never left for the owner. The tick's
CONTINUE payload is this rule and nothing more; its text lives there.

**RESUME.** A take-over reaps the recorded id first, reads the result back, schedules the
replacement and records it with `--resume --keepalive-id`; the reverse order leaves two jobs and a
record naming neither. A holder replacing its own job records it with `--replaces`, so `keepalive`
names the live job the close attests.

## 6. Landing

The run lands through the project's declared lander (`LANDER`) and **never** with a hook-bypass
flag: the lander reconciles the remote BEFORE the gate, so the gate never runs on an already-stale
tree, and a run meeting that refusal with nobody to interpret it either stalls or learns to bypass —
which discards the entire bar the mandate leaned on.

**`LANDER_MODE` says which SHAPE the landing has.** `primary` grades the BRANCH and lands through
the node's own default branch. `in-place` is ORDERED and the full-green stamp forces it: `--prepare`
onto the advertised tip, `--close` grading THAT merge under `GATE_FULL=1` and committing on it, or
under the boundary's decision where a post-merge bar is declared, `--land`, `--landed`; a reconcile
never routes through the local default branch.
`LANDED` is also DERIVED (D12-i2) from a pushed `LANDING` commit.
`UNATTENDED-STOPS.md` carries the rest.
**A node `LANDING_NODES` does not declare lands nothing**: its `--close` refuses an override, writes
a met bar's facts and names `--handoff --code owner-landing`. The close's own node decides. That
hand-off's bar tie excludes only paths the close staged, each while HEAD holds the blob staged.

**A declared post-merge bar lets a landing take the scoped bar.** `GATE_POST_MERGE` is declared
at R in the pre-push hook's gate-env file: `local` has the lander start the post-merge bar on
this node, and `ci` leaves it to remote CI. Under either, `--close` asks the pre-push hook's
`--decide` for the prepared merge and runs that bar: full, scoped to the base it names, or none
where a recorded green already covers the tree. Its green is recorded, so the landing push scopes
over the close's own record commit alone. The full bar then runs on the landed sha, and its red
is BINDING: published as `refs/gov/bar-red`, it forces FULL on every later landing that descends
from it until a full green descends from it too. A project whose own rules demand a full bar per
landing relaxes them itself.

`landed-via-lander` is the machine-checked DoD item for this, and the gate greps the close path for
a bypass flag in both directions: the lander must be present, the flag must be absent.

**`LANDED` is reachable on either of two anchors, and the ORDER is the rule.** The remote's own
advertised tip is attempted FIRST: that is an observation of an external party and is the only thing
here a run cannot construct for itself. Only when it fails does the local default branch answer, and
then the arm asserts that the run's OWN BRANCH TIP is an ancestor of it — never that HEAD is, which
on the default branch is a commit compared with itself. The run-state file records which anchor
answered, because a record that cannot tell an observation from an assertion has thrown away the
distinction that matters most.

## 7. The verbs

The verb entries live in `UNATTENDED-VERBS.md`, installed beside this file from the kit's
`VERBS.template.md` and byte-compared against it by the same leg that compares this pair. Read them
there. The stop contract is `UNATTENDED-STOPS.md`, installed and compared the
same way.

## 8. What a project declares

In the repo-root `.unattended.conf`. Blank or absent turns the corresponding assertion off only where this document says it may:

| Key | Meaning |
|---|---|
| `MEMORY_ROOT` | the memory tree's root, matching the memory-tree kit's conf |
| `LANDER` | the mandated landing command |
| `LANDER_MODE` | the landing SHAPE, closed set `primary` / `in-place`; blank reads `primary`, announced. §6 |
| `SELFTESTS_OWED_PATHS` | path prefixes whose touch in the run's range from its pinned BASE makes the move into `VERIFYING` ANNOUNCE the flagged bar is owed, paid only on the owner's typed opt-in, by `GATE_FULL=1 GATE_SELFTESTS=1` into its `--close`. Blank means never, announced |
| `BYPASS_BAN` | the flag the close path must never emit |
| `GATE_CMD` · `GATE_WALL` · `GATE_PROFILE_CMD` | the full merge bar, for `gates-green`; the whole-run wall in seconds on it, and the command printing its resolved profile. The last two OPTIONAL |
| `GATE_BOUND` | the wall-clock bound, in seconds, on `GATE_CMD` and `WIRING_CHECK`. OPTIONAL: absent takes the kit default and says so on stderr; non-numeric or zero is a refusal |
| `UNIT_STALL_BOUND` | the idle bound, in seconds, `--audit` measures a dispatched-and-open unit against: STALLED when both the newest write in the tree and the newest commit are older than it. OPTIONAL, on `GATE_BOUND`'s terms |
| `TASK_STALL_BOUND` | the bound, in seconds, `--audit` grades a registered task's heartbeat mtime against, kit default 5400. OPTIONAL, on `GATE_BOUND`'s terms |
| `RESUME_STALE_BOUND` | the bound, in seconds, `--liveness` reads a RUN as STALE past: when no signal `--liveness` reads has moved within it. OPTIONAL, on `GATE_BOUND`'s terms: absent takes the DERIVED default `GATE_BOUND + UNIT_STALL_BOUND` and says so on stderr; non-numeric or zero is a refusal; a value below that sum is accepted with a NOTE, because under it a full bar's silence reads STALE |
| `STOP_GUARD_BLOCKS` | the cap on stop-guard blocks between two commits, kit default 6. OPTIONAL, on `GATE_BOUND`'s terms for absence: the hook says so on stderr; a malformed value ALLOWS the stop with `knob-malformed` on the sidecar line, because for a Stop hook a refusal is a block |
| `RESUME_ATTEMPTS` | the cap on CONSECUTIVE fruitless launches per run the resume tick makes — the sidecar lines newer than the run's last move — kit default 6, then it prints `ATTEMPTS EXHAUSTED` and launches nothing. Read from the ROOT conf by the tick, so one repo has one cap. OPTIONAL, on `UNIT_STALL_BOUND`'s terms: absent takes the kit default and says so on stderr; non-numeric or zero is a refusal |
| `RESUME_TURNS` | the `--max-turns` a resumed session gets from the resume tick, kit default 40; a run that needs more is resumed again by the next tick. Read from the ROOT conf by the tick. OPTIONAL, on `UNIT_STALL_BOUND`'s terms: absent takes the kit default and says so on stderr; non-numeric or zero is a refusal |
| `WIRING_CHECK` | the non-repairing wiring check `--preflight` delegates to |
| `KEEPALIVE_CREATE` · `KEEPALIVE_DELETE` | the agent-facing scheduler tool calls, named for the agent to use |
| `KEEPALIVE_INTERVAL` | the cadence the agent schedules the keepalive at, rendered into the Skill as prose |
| `ANCHOR_SCOPE` | which anchors may authorize a run: the CLOSED set `default-branch`, `published` and `local`. Absent, blank or outside the set keeps `default-branch`, so a typo grants nothing. Gates the DRIVER only — §1 cost 2 |
| `AUTH_PARAM` | the token a typed invocation carries to start a prompt-mode run, rendered into the Skill at its routing row and its opening fence. BLANK or absent is the kit default, stated verbatim by that render. Its ARGUMENT is a prompt file path or the prompt itself. A value that is not a hyphen-led flag, or carries whitespace, a pipe or a backtick, is refused at render time: it lands in a table row and a code span, and each of those ends one early. Gates NOTHING at run time: no script sees the invocation, so this is the gesture and never the authorization, which stays the pushed build folder (§1) |
| `CORE_FLOOR` | `<phases>:<dod>`, the shrink-only SIZE of the kit's core sets. MANDATORY: undeclared or malformed leaves both pins unenforced, so both are refusals |
| `DIRECTIVES_EXTRA` | project directive members, appended to the core set |
| `DIRECTIVES_FLOOR` | the shrink-only SIZE of the kit's core directive set. MANDATORY, for the reason `CORE_FLOOR` is |
| `PHASES_EXTRA` | project phase members, appended to the core set |
| `DOD_EXTRA` | project DoD items, appended to the core set |
| `KICKOFF_ENGINE` | the kickoff engine whose hand-back the gate reads; BLANK turns that check off |
| `KICKOFF_EXITS` | a shrink-only floor on the interactive exits section 13 of THIS contract enumerates |
| `HALT_CODES_EXTRA` | project halt codes, appended to the core set |
| `HALT_FLOOR` | the shrink-only SIZE of the kit's core halt-code set. MANDATORY, for the reason `CORE_FLOOR` is |
| `HOLD_CODES_EXTRA` | project hold codes, appended to the core set |
| `HOLD_FLOOR` | the shrink-only SIZE of the kit's core hold-code set. MANDATORY, for the reason `CORE_FLOOR` is |
| `UNDECLARED_WRITE_BUDGET` | the per-build BUDGET on COUNTED writes: a dispatched pass's, outside the set it declared, to a path held as it landed: check 23 fails the run this branch drives over it. MANDATORY: undeclared or malformed is a refusal, for the reason `CORE_FLOOR` is. A pass whose commit is on the advertised tip, while the run has commits that tip lacks, is not graded again. Other runs, and the fleet total on a `check 23 fleet` line, are printed and fail nothing |
| `UNDECLARED_WRITE_CEILING` | RETIRED (`TOOL-aWindowedPass-5`), replaced by `UNDECLARED_WRITE_BUDGET`: check 22 reports a conf that still sets it, check 23 needs the new key, and `--emit-ceiling` exits 2 |
| `LANDER_MARKER` | a bare NAME, resolved by the lander and by `--landed` against `git rev-parse --git-common-dir` — never a tree-relative path, which names a different file in each half and is unwritable in a linked worktree. BLANK asks for no observation |
| `DIRECTIVES_EXTRA_TABLE` | a repo-relative file carrying Skill-shaped rows for whatever `DIRECTIVES_EXTRA` declares. Undeclared is the empty set |
| `PASS_ORDER_CUTOFF` | the date from which a CLOSED unit whose BUILD COMMIT predates a conforming spec reds the `pass-order history` leg. Graded on the README's `opened:` date. BLANK turns the term OFF and the leg announces it |
| `PASS_ORDER_WAIVER` | where that leg's waiver registry lives, repo-relative. BLANK keeps `<MEMORY_ROOT>/project/pass-order-waiver.txt`; a DECLARED path must be tracked at HEAD or the leg refuses |
| `BRIEF_RECORDED_CUTOFF` | the date from which a CLOSED unit whose BUILD COMMIT carries no usable `brief · item <id>` row reds the `brief-recorded` leg — usable meaning the LAST such row's twelve-hex hash still joins to a tracked file at that same commit. Graded on the README's `opened:` date. Anchored at the build commit, NOT its first parent. Only a unit built while its run was LIVE is graded: one whose build commit carries a terminal-phase run-state record was built outside a run and is announced by id, ungraded, provided HEAD still carries that record's base, phase and witness and no later commit naming the unit and touching a path outside the record surface was made while a run was live, where the unit is graded instead. BLANK turns the term OFF and the leg announces it |
| `SPEC_THIN_CUTOFF` | the date from which a CLOSED unit whose spec grades THIN — an empty scope, acceptance or gates section — blocks `build-complete`. Graded on the spec's FILENAME date, so no landed spec goes retroactively red. BLANK or absent turns the term OFF and `--close` announces that it did |
| `SPEC_AUDIT_DEFAULT` | OPTIONAL: a YYYY-MM-DD date recording the owner's ruling; compared to nothing. Any dated value opts in EVERY build whose README declares no key. Read by `check_authorization` at the default-branch side of BASE (§1); the README key wins whatever it says; pinned as the `spec-audit` fact. Blank or absent keeps the per-build opt-in; a non-date is fail 54, and a BASE conf that does not evaluate to the end fail 55. The fan-out hook reads the WORKTREE conf only in an attended session (§1); a `review.design` other than `opt-in` outranks it |
| `UNITS_REGION_CUTOFF` | the date at which an absent units-region marker pair becomes a REFUSAL rather than an opt-out |
| `RECALL_CLI` | the repo-relative path to the memory-recall kit's why-search CLI. OPTIONAL: blank or absent means the recall kit is not adopted. No Definition-of-Done item reads this key. |
| `MAP_CLI` | the repo-relative path to the codebase-map kit's house index, `<prefix>/codebase-map/house_index.py`, and the declaration that the map is adopted. OPTIONAL: blank or absent means it is not, and `reuse-probed` reports an ANNOUNCED SKIP rather than an unmeetable UNMET; declared, the item reads the build's reuse scout records and no log. The stale-dossier list reads `map_diff.py` beside it. |
| `SPEC_TOKENS_CLI` | the repo-relative path to the spec-token checker `--dispatch` runs over the live tree BEFORE it admits a build pass, refusing on any red but another build's. OPTIONAL, on `RECALL_CLI`'s terms: blank or absent means none is carried, and the verb announces the skip. |
| `GATE_POLICY_FILE` | where the inherited-red age bound is read at R, unsourced; `GATE_POST_MERGE` only from `.githooks/gate-env.sh`. OPTIONAL: blank reads that, else no bound, announced. `UNATTENDED-STOPS.md` |
| `ASKS_CMD` | the ask generator the driver calls, in the shapes `UNATTENDED-ASKS.md` lists. OPTIONAL: blank or absent means not adopted, and the skip is announced |
| `PROCMON_CMD` | the reaper, called `<cmd> --kill-msys <pid>` once per recorded orphan. OPTIONAL: blank turns reaping off, announced. `UNATTENDED-STOPS.md` |
| (no key) | a hold's restart is the node tick's, which launches it at its fire instant. `UNATTENDED-STOPS.md` |
| `RUN_CLAIMS` | `on` or `off`: whether every run claims its slug on the remote as `refs/gov/leases/<slug>/build`, so a second node is refused at `--preflight`, not met at the merge. OPTIONAL: blank or absent is `off`, announced on stderr; any other is refused. `UNATTENDED-STOPS.md` §7 |
| `HELD_CI_WORKFLOW` | the workflow file whose daily held job's red suites each file one HIGH ask. OPTIONAL: blank is DARK, announced. `UNATTENDED-STOPS.md` §13 |
| `SHARED_RECORDS` | the records a concurrently dispatched pass may never declare a write under. Blank is the empty set. No path may sit under both keys |
| `GENERATED_INDEXES` | `index:generator` pairs ADDED to the `[[generated]]` rows the kits declare. An index ALONE is fine; only the index TOGETHER WITH its generator is refused |
| `LANDED_ANCHOR_CUTOFF` | the date from which a `LANDED` record must name its anchor kind. A record whose first commit predates it is read as `remote`; blank or absent grandfathers every record |
| `LANDED_FACTS_CUTOFF` | from this date a landed record carries its verb's facts. Blank is off |
| `HANDOFF_CUTOFF` | from this date `ABORTED` means DISCARD, §3. Blank is off |
| `LANDING_NODES` | `<tag>=<machine>/<user>` pairs that may land, read at BASE and at R; any other node hands off; `%20` spells a space. Blank: every node, announced. §6 |
| `DISPOSITION_CUTOFF` | the date from which a review exit's RECORDED disposition is read instead of inferred from new unit ids. Graded on the run-state record's own first-commit date; a record before it keeps the id-delta proxy, EXCEPT one with no first-commit date at all — a staged, in-flight record is graded whatever the cutoff says. Blank or absent grandfathers every record, announced |
| `SPEC_FOLD_CUTOFF` | the date from which a run takes the rules the three `review.spec-audit.` policy keys answer. It dates the run's preflight, never the README's `opened:`, and a run preflighted before it finishes under the old rule. Blank is the old rule, announced. `UNATTENDED-VERBS.md` |
| `PROMPT_BRIEF_CUTOFF` | from this `opened:` date preflight refuses a prompt record with no brief. Blank is off. `UNATTENDED-VERBS.md` |
| `PROMPT_BRIEF_SKELETON_CUTOFF` | from this `opened:` date the brief's sub-heads are the kickoff kit's `--brief-skeleton` at BASE. Blank keeps five |
| `RUN_RECORD_CUTOFF` | from this `opened:` date a build's work is refused at the commit and the push while it has no live run. Blank is off. `UNATTENDED-VERBS.md` |
| `RUNLOG_SESSION_VARS` | the environment variable NAMES, space-separated and eight at most, whose values each run-log START records as `sess.<NAME>=` (§2); a value outside `[A-Za-z0-9_.:-]{1,128}` is written empty and flagged. OPTIONAL: blank records none |

An empty declaration is a refusal, not a pass: a vocabulary with no members and a DoD set with no
items would both make every check keyed on them vacuously true.

## 9. The boundary this kit claims

**The local landing anchor is a new instance of exactly this, and not a new kind of thing.** A local
ref is inside the run's reach: one `update-ref` moves it, with no network and no push, which is the
same lever this kit already records as a reproduced bypass against a remote-tracking ref. So a
`local`-anchored `LANDED` is a RECORD that a merge happened, never an OBSERVATION that it did. The
remote arm stays first and stays an observation; the recorded anchor kind is what keeps the two from
being read as one claim. This is stated rather than fixed, because refusing the local arm is what
would restore the deadlock it exists to remove — a build merged locally with no reachable terminal.

Nothing a script running under the run's own uid constitutes authorization. Four independent
mechanisms were designed for the anchor and all four were broken by adversarial review; they
converged on one reduction. A check running as the run reads refs, objects, worktree files and
config, and the run writes all four — so if every input is local, the run can construct the passing
state exactly. The escapes are a secret the run lacks, or an observation of an external party, and
both leak here for the same reason: what an external party returns is a NAME, and dereferencing a
name happens in the subject's own object store.

This kit therefore makes an unauthorized landing require a visibly deliberate act, and records which
act was taken. It does not prevent one.

**What it closes.** Two one-command offline forgeries: a
rewritten remote-tracking ref, and a default-branch name supplied through the environment. Both are
now inert rather than detected — neither value is read at all. An untracked run-state file left
under a worktree: the resume tick reads leases from the index alone. Two more are neutralised for
this kit's own reads and named where they sit: an object-substitution ref and a graft file, either
of which rewrites what a sha MEANS at a perfectly honest anchor — and both are ALSO refused by
their mere PRESENCE, because suppressing them makes only THIS kit's reads honest and binds no other
tool reading the same objects. A run fact whose value forges a second line: `--attest --value`
carrying a line end, or a backslash-n `awk` used to expand, wrote a `phase: LANDED` every reader
took as the run's phase. The driver refuses both line ends and stores escapes as written, and the
leg refuses a `## Run facts` key carried twice with two different values; a hand edit that
REPLACES the real line is not detectable from the file and is not claimed.

**What the second anchor changes here.** It opens no new class — §1 cost 4 already granted
successor-authorization — but lowers that price to two commands and widens the leg's BASE check for
every adopter. Neither is closed; what survives is the leg re-run in a clone the run never touched.

**What it does not close, stated so no reader has to discover it.** A run that edits this kit and
commits it: nothing binds the executing code to code an owner approved. A run that shims the
ordinary tools this kit calls, `BASH_ENV` included, which runs inside the hook's own interpreter.
A run that skips the hook layer, by `--no-verify` or by pointing `core.hooksPath` at an empty
directory. The gate command is not a third way: the hook runs only a script the repository tracks
unmodified, and its declared test escape withholds the lander marker. A run that relays through
an endpoint it seeded, which satisfies every URL comparison with one URL and one config source. A
run that simply never creates a run-state file, since every leg check iterates over the tracked ones.
And a run that gets one push past all of that, after which the remote's advertisement is genuine.
And a run that rewrites the harness child's prompt between dispatches: the fan-out guard's re-read
feeds the burst and join rules alone, so a second `agent()` carrying any prompt admits. And a run
that never calls `--dispatch` or `--brief`: both are acts a run performs, not gates it meets, and
the history legs grade only what a CLOSED unit's build commit carries. And a run that stops early
with units unbuilt, since completeness rests on `build-complete` at `--close` alone and its escapes
are a recorded `--override` or a recorded deferral.

**What actually binds.** None of those levers travels with a push. The same leg, re-run in a clone
the run never touched by a party the run cannot execute code as — a required status check, or a
second node — is immune to the whole class, provided the run's own push credential cannot alter the
required-check ruleset. This kit can neither install that nor substitute for it, and no document here
may imply otherwise.

## 10. The default directive set

A run is bound by a set of named DIRECTIVES. Each is a POINTER into a section of the project's build
method at `<MEMORY_ROOT>/guides/BUILD-METHOD.md`, never a copy of the rule it points at — the method's own M1 forbids a rule appearing both
there and in a carrier it points at, and this contract is a carrier.

**Kit-owned, and the project may only EXTEND.** The core set is a constant in the driver, read by the
gate leg through the same parse it uses for the phase and Definition-of-Done sets. `DIRECTIVES_EXTRA`
is where a project adds; the core is not deletable from the project layer, and `DIRECTIVES_FLOOR`
pins its size shrink-only for the reason §3 and §4 give for theirs.

**A directive may be SCOPED.** A registry entry is `<handle>:<section>[:<scope>]`, and the scope is
`all` or an authorization mode. An absent third field is `all`, so every entry written before scopes
existed keeps its meaning exactly. `all` binds every unattended run; a mode binds only a run whose
build README declared that `authorized-by:` value. Which handle carries which scope is the Skill's
table.

The scope is KIT-OWNED for the reason the set itself is: a project-selectable scope is a narrowing of
the core wearing another name. A waiver of a mode-scoped handle on a run of another mode is REFUSED
rather than recorded, since a waiver relaxes a rule that never bound that run. That refusal is
evaluated where the mode EXISTS — after the authorization read, not beside the other waiver checks —
and an underivable mode refuses rather than grants.

**This section names no handle.** The list an agent reads is the table in the rendered Skill, and
naming it twice is the drift the pointer design exists to avoid. The leg joins the two in both
directions, so a handle in one and not the other is a refusal rather than a discrepancy nobody sees.

**A waiver is the owner's, taken once, at preflight.** `--waive <handle> --reason <text>` is accepted
by `--preflight` and by no other verb, and only while no run-state file exists or the requested set
equals the recorded one. That single refusal is what makes the owner turn provably the LAST one: no
later verb can take an answer, and a re-preflight after a compaction re-issues the recorded set
rather than opening a new turn. A waiver with no reason is refused, because one that records no
reason is indistinguishable from one nobody meant.

**What a waiver reaches, and what it does not.** It is recorded as a parked entry of the `waiver`
kind, so the wrap-up derivation surfaces it with the other parked kinds. It relaxes the DIRECTIVE for
that run only. It is **never a Definition-of-Done override** — the two are separate acts with
separate records, and `--override` remains the only route to a DoD item. And it **never removes a
GATE**: a directive relaxed here does not relax any check the merge bar performs, so a waiver whose
directive has a machine-enforced consequence still meets that consequence at the bar.

## 11. The adoption rule — a discovery joins the running build

Under a mandate **a strictly beneficial discovery is ADOPTED into the running build at the moment it
is found**, because one filed as a question for an absent reader is discarded.

**A DISCOVERY is anything the run learns that it was not looking for.** A defect in a path it read, a
measurement that contradicts a record, a cheaper mechanism for something the tree already does — and
a BLOCKER standing between the run and its own landing, which is the case a run is most likely to
mistake for an owner's question. Most discoveries happen in ORIENTATION, before the spec set exists,
which is why this rule binds from the run's first act rather than from its first pass.

**STRICTLY BENEFICIAL is a TEST, not an adjective.** A discovery qualifies when all three hold:

1. it makes an observable this repo ALREADY measures strictly better — a gate that reds where it
   should, a leg that costs less wall clock, a record that stops being false — and the improvement is
   MEASURED rather than argued;
2. nothing this repo measures gets worse: no acceptance criterion, no gate leg, no declared budget or
   shrink-only pin, no security, data or write surface;
3. it survives the build method's M3 vetoes unchanged.

**Three dispositions, and choosing between them is not a judgement call.** Passes all three → ADOPT,
now, by the run that found it. Fails 1 or 2 → an ask filed in the run's own build, carrying what
was seen and why it was declined, which is a decision the run TOOK. Trips a veto → an ask filed
the same way, the veto named in it, and the run goes on.

**Adoption is the M2 ADD act and introduces no authority.** M3 already delegates a build's own scope
to a standing mandate through M2's amendment acts; what was missing was the instruction to use it.
Record it with `--rescope <slug> --act add --item <unit-id> --reason "<what the run found>"`, spec the
unit at its tier, and build it like any other. The build README's GOAL statement is NOT amended — a
unit is added beside the goal, never in place of it — and on a project whose `ANCHOR_SCOPE` is
`published` a grown roster is committed AND PUSHED before the next authorization read.

**Decide AT ONCE**, for the reason `UNATTENDED-ASKS.md` §5 gives.

**What this does NOT license.** It is not permission to widen a build with work that is merely good.
A refactor nobody measured is taste and not a discovery, and a run that cannot state the measurement
files an ask.

**THERE IS NO MACHINE HALF**: nothing in this kit observes a discovery a run did not record. An
adopted one leaves a `--rescope` row, a spec and a unit in the roster, a declined one a filed ask.

## 12. The pass sequence is DRIVEN, not remembered

Nothing carried a build's pass order but the agent performing it, and across a compaction that agent
is a different reader. The failure is what you would predict: a unit built before it was specced, the
spec written afterwards, and no record of what the builder was handed.

**The route is the kit's build harness**, taken in `prompt` and `slug` mode. It drives SPEC, AUDIT
and DISPOSAL as stages of ONE program, and hands out the ordered roster only on a TERMINAL
`--review` verdict. What the program holds is that the ROSTER IS NOT HANDED OUT EARLY — not that the
build is unreachable early, which it never was: a run that ignores the roster can still build, and
nothing inside a Workflow script can stop it. Recipe mode does not take it: its pieces are not specs.

**TWO LIMITS, as rules rather than caveats: assume them away and you trust the harness for what it
cannot do.** It buys ORDER and never ENFORCEMENT — a Workflow script has no filesystem,
so every observation it makes is a claim its own agent returned, and what refuses is `--dispatch` at
the moment of the act — on a MISSING or a THIN unit, and on the further states the verbs guide lists — and
the pass-order leg over the commit graph afterwards, which refuses spec-after-code for CLOSED units.
Enforced TWICE: the first is bypassed by not calling the verb, and only the graph remembers order. It
accepts a second declaration for a unit it has already seen, so nothing there backstops the loop.
And it does not cover
orientation, preflight, the owner turn, closing, landing or the keepalive: those are main-loop acts,
and the run-state file joins the two halves.

**A build pass owes a recorded BRIEF** (`--brief`), so "which instructions produced this diff" has an
answer on disk, **and is DECLARED through `--dispatch`**, so a sequential pass can be refused too.

**Two policy keys act BETWEEN passes, both on by default.** Under `pass.fast-legs` the
unit harness's return carries a `nextAction`: the MAIN LOOP starts the pass legs over the pass commit
in the background in the run's own tree and goes on. While a pass is built in that tree, a red is fixed
after it returns. A pass worktree is merged back unwaited. A unit that consumes from the checked one, or
shares a declared file, waits for the verdict and a red's fix: an instruction, no refusal, lest a killed
check wedge a run. One with no verdict restarts; all return before the closing bar. A role agent's pass stays gate-free. Under
`bar.inline-red-fixes` a leg the gate ledger records red, the bar's or a pass leg's, may be fixed
with NO spec: the commit names the leg in a `Red-fix:` trailer beside `Pass: none`, the fix's typed
record is the next commit, as it names the fix's sha, and the commit grader holds the fix to its
limits. Every other product write keeps the route above;
either key `off` restores it for that mechanism.

## 13. The kickoff engine's interactive exits

Moved from the engine's Step 5b (`TOOL-aHonedRuleset-3`); the engine keeps a pointer.
**A run that still stops at any of these is not unattended, it is stuck:**

1. **Step 0 · ambiguous worktree parent** → the checkout holding the default branch; still
   ambiguous → ABORT and record why.
2. **Step 0 · no git anywhere** → ABORT: there is nothing to land into.
3. **Step 1 · the STOP conditions** (foreign `MERGE_HEAD`/`UU`, a failed ff-merge, a branch violating
   conventions) → ABORT and record the condition verbatim; continuing is how a run destroys work.
4. **Step 2 · no manifest, offer to scaffold** → do NOT scaffold; proceed generically, recorded
   as the run's pick.
5. **Step 3 · a field that cannot be derived** → pick the most conservative reading, record it
   with its reason and proceed; ACCEPTANCE or GATES unfillable → ABORT: not Ready, and an unattended
   run cannot split it.
6. **Step 5 · the READY stop** → replaced by the hand-back, the ONLY replacement the mandate buys.

## 14. What still waits for the owner

**Under a mandate a run never asks, and stops for nothing this list does not name.** Every other fork
is the run's: it picks the most beneficial resolution, records it with `--park --pick` and its reason,
goes on to land, and lists every pick in the wrap-up. The list is CLOSED: a decision waits only where
resolving it needs one of these acts, its row naming the class with `--withheld <class>`.

| Class | What waits |
|---|---|
| `owner-refusal` | an act the owner typed a refusal of; the refusal outranks any pick |
| `safety` | weakening a check, hook or gate that grades this run, bypassing one, or widening a security surface |
| `permission` | an access, a credential or an approval only the owner can give |
| `spending` | money, or a paid resource |
| `others-work` | deleting or overwriting work this run did not make |

A sixth class, `policy`, is written by the driver alone, where the owner's own key
`run.on-owner-question` or `flow.on-exhausted` says the owner decides.

An open row that holds a unit never ends the build in a hand-off: the run defers that unit against an
ask it files, by `--rescope --act defer`, and lands the rest. It hands off under `owner-decision` only
where the landing itself needs the withheld act, or a `policy` row holds the whole build. No pick
admits a bypass of the pre-push hook. The owner overrules a pick with a disposition record of its tag.
[/memory/guides/UNATTENDED-PROTOCOL.md]
