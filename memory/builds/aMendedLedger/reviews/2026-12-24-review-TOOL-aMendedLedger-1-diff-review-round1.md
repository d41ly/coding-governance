**Serves:** diff-review TOOL-aMendedLedger-1 TOOL-aMendedLedger-2 TOOL-aMendedLedger-3 TOOL-aMendedLedger-4 TOOL-aMendedLedger-5 TOOL-aMendedLedger-6 TOOL-aMendedLedger-7 TOOL-aMendedLedger-8 TOOL-bConvergentLodestar-1 TOOL-aScoutedSeam-1 TOOL-aScoutedSeam-2 TOOL-aScoutedSeam-3 KICK-aScoutedSeam-1 DEPL-aScoutedSeam-1 DEPL-aDeployScout-1 TOOL-aPortableWarden-1
**Caused-by:** TOOL-aMendedLedger-1

# Seven outdated builds leave the live list: Tier-2 diff review, round 1

*2026-12-24. Subject: one records-only commit. It closes aMendedLedger (8 specs), bConvergentLodestar (1 spec), aDeployScout, aFerriedDossier and aWeighedCanon as delivered. It retires aPortableWarden and aScoutedSeam (5 specs) unbuilt. It closes three asks: DEPL-aFerriedDossier-2, DEPL-aFerriedDossier-3 and TOOL-aScoutedSeam-4. The question put to the review was whether each closure is true against the product at head. Finders `gov-reviewer`, skeptics `gov-skeptic`, synthesis `gov-synthesizer`. Every reference below is pinned to its blob at the reviewed sha, cd2d3d61.*

Reviewed range: 1142b3cb2645352decd1a9bf27e5d00dfee6af5c...cd2d3d61d9d731a5929fb0072f25ce8ff7b19bd8. ROUND: 1.

## Verdict: CLEAN WITH FIXES

There is no blocker. One item is HIGH, three are MEDIUM and two are LOW.

No confirmed finding says that a build closed as delivered is missing its scope from the tree. The defects are in what the closing records say about work that was not delivered:

- The closing row of DEPL-aFerriedDossier-3 names the wrong owner for a live defect, and half of that defect has no owner (H1).
- The aScoutedSeam retirement drops two parts of its scope without listing them as unowned: host-tree resolution (M2) and the attended kickoff opt-in (M3).
- The same retirement meets the accept lines of asks in five other builds, and those asks are still live (M1).

Every fix is an edit to a record. No product behaviour changed in this range.

This was a light run. The security and intent lenses did not run, so this is not a full review.

## Review shape

Intensity light, raw 10, confirmed 10, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| correctness | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 6 items, 0 BLOCKER, 1 HIGH, 3 MEDIUM, 2 LOW.

Adjudicated tally by raw confirmed finding: 10 findings, 0 BLOCKER, 1 HIGH (id 1), 6 MEDIUM (ids 2, 4, 5, 6, 7, 8), 3 LOW (ids 3, 9, 10).

The tallies differ because H1 holds findings 1, 4 and 7, and M1 holds findings 3, 6 and 8. Every finding keeps its binding grade, and an item takes the highest grade it holds.

## Run integrity

- Lenses: 3/3 returned, 0 DIED. Skeptic batches: 5/5 returned, 0 DIED.
- Not run at this intensity: security and intent. Their classes were swept only through the checklist shares of the other lenses.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 8 judged sound, 0 judged UNSOUND, 2 judged INSTANCE-ONLY (ids 3 and 6), 0 with none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (id 7, high to medium).
- Unverified findings: none. 0 answered UNCERTAIN, 0 with no usable verdict.
- Refuted findings shown: 0. Same-address pairs shown: 0. No twin is flagged.
- Lens notes were supplied for correctness, seams and verification.
- Intent sources: 7 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 30 items, each assigned to exactly one lens (correctness 10, seams 10, verification 10).
- By design: the caller's byDesign.

## HIGH

### H1. DEPL-aFerriedDossier-3 is closed against an ask that does not own the absolute `gov_source`

Findings 1 (high), 4 (medium) and 7 (medium).

**Where:** `memory/builds/aFerriedDossier/BACKLOG.md@cd2d3d61:13`

**What is wrong:** The closing row says the absolute `gov_source` is owned by DEPL-dShippedRelease-48. That ask (`memory/builds/dShippedRelease/BACKLOG.md@cd2d3d61:21`) covers a different fact: gov's own source-mode receipt, which writes the relative value `"."` (`tools/govkit/govkit.py@cd2d3d61:10342`).

The defect the dossier measured is one machine's absolute path, written to two files in two separator conventions. Both halves are still live:

| Half | Written at | Real owner |
|---|---|---|
| the receipt, `install.json` | `tools/govkit/govkit.py@cd2d3d61:8697` and `:14402`, as `str(root)` | DEPL-dShippedRelease-25 S5, a DEFERRED spec |
| the adopter's `deploy.toml` | `tools/govkit/govkit.py@cd2d3d61:14534`, as `root.as_posix()` | none; section 3 of the same spec says "No change to `deploy.toml`" |

**Consequence:** Ask 48 can close on its own accept line while every adopter's `deploy.toml` still holds a path that is wrong on every other machine. No open ask tracks that half any more. A reader who follows the pointer finds the wrong defect.

**Fix (judged SOUND by the skeptic on all three findings):**

1. In the row, name DEPL-dShippedRelease-25 (S5, DEFERRED) as the owner of the receipt's `gov_source`.
2. For the `deploy.toml` value, either file a new DEPL ask and cite it, or state in the row that it is accepted as it stands, and why. The non-goal of DEPL-dShippedRelease-25 is the text to cite for that second choice.

The row's other named owner, TOOL-aRepatriatedFork-20, does cover the text reads that name no encoding, so that half of the sentence stands.

**Left-shift:** No gate can tell whether a cited ask covers a defect. Add the class `cited-successor-does-not-hold-the-work` to the checklist, with this line: before a row or header names a successor, read that successor's accept line and its non-goals, and list every part neither one covers.

A narrower check could join `memory hygiene`: a CLOSED row that says a part is owned by another id reds when that id is itself terminal. It would not have caught this instance, because ask 48 is live.

## MEDIUM

### M1. The aScoutedSeam retirement meets the accept lines of asks in five other builds, and leaves them live

Findings 3 (low), 6 (medium) and 8 (medium).

**Where:** `memory/builds/aScoutedSeam/README.md@cd2d3d61:54`

**What is wrong:** Five asks in other builds wait for an aScoutedSeam spec to be re-pointed or to become terminal. This commit made all five aScoutedSeam specs WONTDO and deleted the waiver rows two of the asks name. It closed only aScoutedSeam's own ask, TOOL-aScoutedSeam-4.

| # | Ask | What it accepts on | Shown at `memory/backlog/TOOL.md@cd2d3d61` |
|---|---|---|---|
| 1 | TOOL-dFairHearing-49 | TOOL-aScoutedSeam-1 is terminal and its waiver row leaves | OPEN, line 551 |
| 2 | TOOL-dGroundRules-110 | the five specs are terminal and three waiver rows leave | OPEN, line 600 |
| 3 | TOOL-dLinkedLibrary-28 | TOOL-aScoutedSeam-1 S10 is re-pointed or retired | OPEN, line 628 |
| 4 | TOOL-dIndexedDesign-24 | TOOL-aScoutedSeam-1 S5 is re-pointed or retired | DEFERRED, line 617 |
| 5 | TOOL-dScopedBuild-22 | TOOL-aScoutedSeam-3 is retired as carried by TOOL-dScopedBuild-12 | DEFERRED, line 755 |

**Consequence:** The backlog lists work whose subject no longer exists, so a later session may pick it up. That is the kind of outdated entry this commit set out to clear.

**Fix (the skeptics' class-level fix; findings 3 and 6 were judged INSTANCE-ONLY, finding 8 SOUND):**

1. Add a CLOSED disposition to each ask in its own build's `BACKLOG.md`, citing the retired spec. For TOOL-dFairHearing-49 and TOOL-dGroundRules-110, also cite the waiver rows this commit removed.
2. Check TOOL-dScopedBuild-22 against its accept line before closing it. The skeptics of findings 3 and 6 would close it now. The skeptic of finding 8 says it needs judgment, because TOOL-dScopedBuild-12 is itself DEFERRED and the accept line ends "seen as one diff-check route in the tree".
3. Leave TOOL-dWitnessedBar-104 and TOOL-dWitnessedBar-105 open, because their guard edit in `tools/govkit/registry.toml` is still owed. Record that their aScoutedSeam precondition is now met.
4. Re-render `memory/backlog/TOOL.md`.

Find the set with `git grep -n aScoutedSeam -- 'memory/builds/*/BACKLOG.md'`. The rendered backlog cuts its titles short, so a search there misses two of the five.

The finders' own proposals cure only the instances they cite: finding 3 closes TOOL-dLinkedLibrary-28 alone, and finding 6 closes three of the five.

**Left-shift:** Extend `memory hygiene` with an advisory count: each ask that is not closed, whose accept clause names a spec id next to "retired", "terminal" or "closes", and whose named spec is now terminal. Print the ask and the spec. It should not refuse, because some accept lines ask for more than the retirement, as the two dWitnessedBar asks do.

### M2. Host-tree resolution is retired as superseded, but only its flag exists

Finding 5 (medium).

**Where:** `memory/builds/aScoutedSeam/README.md@cd2d3d61:57`, and the header at `memory/builds/aScoutedSeam/spec/2026-10-11-spec-DEPL-aScoutedSeam-1.md@cd2d3d61:3`

**What is wrong:** The README names the adopter runbook's reuse section as the only part with no owner. S1 to S3 of DEPL-aScoutedSeam-1 are also unbuilt and unowned. They resolve the host tree from the superproject, then from `GOV_REUSE_HOSTS`, then from the `REUSE_HOST_TREES` conf key, and pass it to the scout.

The spec's new header reads as if this were covered: "superseded by TOOL-dLinkedLibrary-2, whose house index takes each host tree by --host". The flag does exist (`tools/codebase-map/house_index.py@cd2d3d61:882`). Nothing resolves a host tree or passes one, and the scout role (`tools/roles/agents/gov-reuse-scout.agent.md@cd2d3d61:24`) never mentions a host.

**Consequence:** Giving the scout the host tree was that spec's main goal. A package repo whose tokens and vocabulary live in its host still gets a lookup with no symbols. The record says the work was superseded, so nobody will know to file it again.

**Fix (judged SOUND by the skeptic):**

1. Add host-tree resolution to the README's list of parts with no owner: the three sources above, and the scout role passing `--host`.
2. Correct the DEPL-aScoutedSeam-1 header tail and its section 9 rev-6 line to say that only the flag exists.
3. If the work is still wanted, file one ask in a live build such as dLinkedLibrary.

**Left-shift:** No gate fits, because the gap is between a spec's scope list and prose. Use the checklist class proposed under H1, with a second line: a retirement goes through the spec's scope items one by one and gives each a successor or the words "no owner".

### M3. The kickoff opt-in is retired for a reason that covers only unattended runs

Finding 2 (medium).

**Where:** `memory/builds/aScoutedSeam/spec/2026-10-11-spec-KICK-aScoutedSeam-1.md@cd2d3d61:3`, repeated in the section 9 rev-5 line at `:251`

**What is wrong:** The header says "TOOL-dLinkedLibrary-3 grades a scout record for every unattended build, so the opt-in has no subject". The opt-in's main subject is an attended kickoff. S1 asks the owner one question at kickoff, and S3 puts a graded `## reuse` section on the READY card. Only S6 concerns unattended runs.

The cited check, `reuse-probed`, is a Definition-of-Done arm of the unattended driver (`tools/unattended/unattended.sh@cd2d3d61:17361`), so an attended session never reaches it. "Every" is also too strong, because the arm announces a skip when the reuse-first directive is waived or `MAP_CLI` is blank.

The product still refers to the opt-in: `tools/roles/README.md@cd2d3d61:1012` gives it as the scout's trigger.

**Consequence:** The kickoff question and the graded card section are dropped as if already covered. The README's list of parts with no successor leaves them out, so an owner-requested behaviour disappears without a record that it did.

**Fix (judged SOUND by the skeptic):**

1. Correct the header reason and the rev-5 line. Say that the unattended half is covered by `reuse-probed` from TOOL-dLinkedLibrary-3, and that the attended kickoff opt-in and the READY card's `## reuse` section are retired with no successor.
2. Add the same sentence to the aScoutedSeam README's Parked decisions note.

**Left-shift:** The same checklist class and the same scope walk as M2. A gate would have to judge whether one behaviour covers another, which no leg does.

## LOW

### L1. A closed spec still says in bold that three settled forks are open

Finding 9 (low).

**Where:** `memory/builds/aMendedLedger/spec/units/2026-08-10-spec-aMendedLedger-8-u9-driver-redesign.md@cd2d3d61:893`

**What is wrong:** The paragraph above F7 to F9 says "These are OPEN and the builder must not decide them alone". The spec is now CLOSED and each of the three reads RESOLVED (build, 2026-08-10). The commit added "They were settled in the build" to the same paragraph and left the bold claim in the present tense.

**Consequence:** One paragraph gives two answers. It also shows the build settling forks the spec kept from the builder, without saying who approved that.

**Fix (judged SOUND by the skeptic):** Put the bold sentence in the past tense, for example "These were OPEN at rev-2 and reserved from the builder". Keep the added sentence, and say whether the owner answered or the builder decided. The skeptic found no owner answer for F7 to F9 in the build's README or build records.

**Left-shift:** Extend `memory hygiene` with an advisory line for a CLOSED spec whose section 8 says forks "are OPEN" outside the dated revision log.

### L2. A closed build's README still asks the owner to decide eight forks

Finding 10 (low).

**Where:** `memory/builds/bConvergentLodestar/README.md@cd2d3d61:14`; the stale heading is at `:34`

**What is wrong:** The added note says building the recommended options "settled the forks below". The heading it points to still reads "Owner scope-approval menu (the §8 forks — decide before build)".

**Consequence:** A reader who lands on that section sees eight owner decisions still requested for a closed build. The note at the top of the file gives the true state, so the effect is cosmetic.

**Fix (judged SOUND by the skeptic):** Retitle the section, for example "The §8 forks, settled at the build of 2026-07-22", and point to the spec's section 8 for each resolution. No file links to the old heading's anchor.

**Left-shift:** Let the advisory line proposed under L1 also read the README of a terminal build, for a heading that still says "decide before build" or "awaiting owner".

## Dispositions

| Finding | Item | Disposition | Reason |
|---|---|---|---|
| 1, 4, 7 | H1 | `new:cited-successor-does-not-hold-the-work` | a closing row names an owner whose own scope leaves the defect out |
| 5 | M2 | `new:cited-successor-does-not-hold-the-work` | the named successor holds a flag, not the resolution that was retired |
| 2 | M3 | `new:cited-successor-does-not-hold-the-work` | the named successor covers unattended runs, not the attended kickoff |
| 3, 6, 8 | M1 | `class:amendment-leaves-its-other-half-standing` | the specs were retired and the asks that waited on them were left live |
| 9 | L1 | `class:amendment-leaves-its-other-half-standing` | the forks were marked resolved and the sentence calling them open stayed |
| 10 | L2 | `class:amendment-leaves-its-other-half-standing` | the build was closed and the heading asking for its decisions stayed |

Finding 6 came in with the class `retirement-inventory-misses-readers-by-value`. That class is about readers that never spell the retired name. All five asks name the aScoutedSeam spec they wait on, so M1 takes one class for its three findings.

review-shape kind=diff-review round=1 intensity=light at=synth raw=10 confirmed=10 refuted=0 merged=0 unverified=0 blocker=0 high=1 medium=6 low=3 agents=9 out-tokens=32095 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=1 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | memory/builds/aFerriedDossier/BACKLOG.md:13 | high | high | confirmed | The diff adds the row at memory/builds/aFerriedDossier/BACKLOG.md:13, which names DEPL-dShippedRelease-48 as owner of the absolute gov_source. Ask 48 (memory/builds/dShippedRelease/BACKLOG.md:21) covers only TOOL-dSafePassage-8's source receipt, whose value is `"."` and already relative (tools/govkit/govkit.py@cd2d3d61:10342). The dossier's defect 5 (build report line 75) is the machine-local path in both `deploy.toml` (intake) and `install.json` (apply). Both are still live: tools/govkit/govkit.py@cd2d3d61:8697 and 14402 write `str(root)`, and 14534 writes `root.as_posix()`. The receipt half is S5 of spec DEPL-dShippedRelease-25, which is DEFERRED. Line 134 of that spec puts the `deploy.toml` value out of scope. A grep of every BACKLOG.md for gov_source finds no other ask, so the `deploy.toml` half has no owner. The false pointer will mislead the next reader, and ask 48 can close with the defect untouched. The fix names the real owner for the receipt half and makes the row either file or openly disown the other half, so it covers both writers. | sound | - | new:cited-successor-does-not-hold-the-work |
| 2 | correctness | memory/builds/aScoutedSeam/spec/2026-10-11-spec-KICK-aScoutedSeam-1.md:3 | medium | medium | confirmed | The diff adds the reason to the spec header and to the section 9 rev-5 line. The spec's S1 asks the owner one Step 3 question at kickoff, S3 appends a graded `## reuse` section to the READY card, and only S6 concerns unattended runs. The cited `reuse-probed` is a Definition-of-Done arm at tools/unattended/unattended.sh@cd2d3d61:17361, so an attended kickoff never reaches it. It also returns met with an announced skip when reuse-first is waived or MAP_CLI is blank, so "every" overstates it. In skills/session-kickoff I found only the `Reuse` task field and the brief's `### Reuse` placeholder, with no scout question and no graded `## reuse` section. The opt-in still has a subject in the product: tools/roles/README.md:1012 gives the scout's trigger as the kickoff opt-in, and .claude/skills/build/SKILL.md:46 describes a card whose scout ran at kickoff. The README's note lists the parts left without a successor and omits this one, and the declared by-design list does not cover it either. The effect is confined to records of a retired unit. The fix corrects both places that state the false reason and declares the dropped attended half in the README. | sound | - | new:cited-successor-does-not-hold-the-work |
| 3 | correctness | memory/builds/aScoutedSeam/README.md:54 | low | low | confirmed | memory/builds/dLinkedLibrary/BACKLOG.md:7 accepts when TOOL-aScoutedSeam-1 S10 is 're-pointed to call house_index.py, or retired'. At base that spec was SPECCED with S10 still specifying gen_map.py --house-index, so the ask was live. This diff sets the spec WONTDO rev-11, which meets the accept. The only dispositions on the ask are SEV (line 42) and DEFERRED until TOOL-dLinkedLibrary-2 (line 54), and that unit is CLOSED, so memory/backlog/TOOL.md:628 prints the ask OPEN. The diff does not touch the dLinkedLibrary build, and no by-design note covers this. Only a stale record results. The fix cures the cited ask only. The same retirement also meets the accept lines of TOOL-dFairHearing-49 and TOOL-dGroundRules-110 (specs terminal, and their waiver rows dropped in this diff; both still render OPEN), and of TOOL-dIndexedDesign-24 and TOOL-dScopedBuild-22 (both still render DEFERRED). | instance | - | class:amendment-leaves-its-other-half-standing |
| 4 | seams | memory/builds/aFerriedDossier/BACKLOG.md:13 | medium | medium | confirmed | The closing row added at memory/builds/aFerriedDossier/BACKLOG.md:13 names DEPL-dShippedRelease-48 as owner of 'the absolute gov_source'. That ask (memory/builds/dShippedRelease/BACKLOG.md:21) covers only gov's own source receipt, which writes gov_source '.', and its accept is a green gov-first run over that receipt. It never touches an absolute path. Defect 5 of the dossier handoff is the absolute path written to both deploy.toml and install.json. Both writes are live: tools/govkit/govkit.py@cd2d3d61:14534 writes root.as_posix() into deploy.toml, and :8697 and :14402 write str(root) into the receipt. The receipt half is owned by DEPL-dShippedRelease-25 S5 (DEFERRED). That spec excludes deploy.toml by name: S5 calls its key 'a different fact and stays', and section 3 says 'No change to deploy.toml'. A search of the build BACKLOG files found no other ask holding the deploy.toml half. So the ownership claim is false and half of a live defect loses its only open ask. The effect is contained to records, since product behaviour is unchanged. The fix re-points the receipt half to its real owner and either files or explicitly accepts the other half. The row's other owner, TOOL-aRepatriatedFork-20, does hold the encoding sites, so no sibling citation is left wrong. | sound | - | new:cited-successor-does-not-hold-the-work |
| 5 | seams | memory/builds/aScoutedSeam/README.md:57 | medium | medium | confirmed | DEPL-aScoutedSeam-1 S1 to S3 specify a host-tree ladder: superproject, then GOV_REUSE_HOSTS, then the REUSE_HOST_TREES conf key. S2 has kickoff pass the result as hostTrees and as one --host each. A grep for those names outside aScoutedSeam's folder returns nothing. house_index.py parses --host (lines 882 to 889), but no caller in tools/ or skills/ passes a host tree to it. gov-reuse-scout.agent.md runs `house_index.py` from the repository root and never mentions a host. The added README sentence names only the adopter runbook's reuse section as unowned, and the new header tail says the scout is superseded by a house index that 'takes each host tree by --host'. The runbook section is S4, so the by-design note does not cover S1 to S3. No backlog row I grepped owns the work. The diff therefore drops the unit's main goal without saying so. The effect is contained to records. The fix states the gap in the README, the header and section 9, and offers an ask to own it. | sound | - | new:cited-successor-does-not-hold-the-work |
| 6 | seams | memory/builds/aScoutedSeam/README.md:54 | medium | medium | confirmed | The three accept clauses read as quoted. dLinkedLibrary-28 accepts TOOL-aScoutedSeam-1 S10 're-pointed ... or retired'. dIndexedDesign-24 accepts S5 're-pointed ... or retired'. dScopedBuild-22 accepts TOOL-aScoutedSeam-3 'retired as carried by TOOL-dScopedBuild-12', and the new header says 'superseded by TOOL-dScopedBuild-12'. The diff makes both specs WONTDO and touches none of the three BACKLOG.md files. memory/backlog/TOOL.md still shows them OPEN (628) and DEFERRED (617, 755). The commit's own retirement met these conditions, so the stale rows are introduced here, and the effect is contained to the backlog. The fix misses siblings of the same class. TOOL-dFairHearing-49 (OPEN) accepts TOOL-aScoutedSeam-1 'is terminal, and the waiver row leaves in that commit', and this diff removes that `hook destinations self-test` row. TOOL-dGroundRules-110 (OPEN) accepts the five aScoutedSeam specs being terminal, and this diff removes the three waiver rows it names. The fix's check command greps the rendered backlog, whose truncated titles hide both. | instance | retirement-inventory-misses-readers-by-value | class:amendment-leaves-its-other-half-standing |
| 7 | verification | memory/builds/aFerriedDossier/BACKLOG.md:13 | high | medium | confirmed | The row this diff adds (aFerriedDossier/BACKLOG.md:13) says DEPL-dShippedRelease-48 owns the absolute gov_source. That ask (dShippedRelease/BACKLOG.md:21) covers only the source-mode receipt, which writes the relative `gov_source: "."` (tools/govkit/govkit.py@cd2d3d61:10342), and its accept line tests only that receipt. The machine-local path is still written by `str(root)` at tools/govkit/govkit.py@cd2d3d61:8697 and :14402, and by `root.as_posix()` in deploy.toml at :14534. The dossier's item 5 names both the receipt and deploy.toml. DEPL-dShippedRelease-25 S5 (DEFERRED) removes the receipt key from both envelope writers. Its S5 and its non-goals leave deploy.toml unchanged, so no owner is recorded for that half. The effect is contained: ask 48 is deferred until unit 25 and names it, so a reader can still reach the real owner of the receipt half. The wrong pointer is in a record, and the product is unchanged. The fix names the real owner for the receipt field and gives the deploy.toml half either an ask or an explicit by-design citation. The row's other cited owner, TOOL-aRepatriatedFork-20, does cover text reads that name no encoding, so no other instance is left in the row. | sound | - | new:cited-successor-does-not-hold-the-work |
| 8 | verification | memory/builds/aScoutedSeam/README.md:54 | medium | medium | confirmed | All five aScoutedSeam specs read WONTDO at head. The diff deletes `hook destinations self-test <- tools/workflows/kit.toml` and the three `policy fixtures <-` rows that TOOL-dGroundRules-110 names (manifest-check.sh, map_lib.py, workflows/kit.toml). None of those rows remains in spec-token-waivers.txt. The accept lines of TOOL-dFairHearing-49 (spec terminal and row gone) and TOOL-dGroundRules-110 (five specs terminal and rows gone) are therefore met by this commit. TOOL-dLinkedLibrary-28 accepts S10 re-pointed 'or retired', and that is met too. memory/backlog/TOOL.md still lists all three as OPEN, at lines 551, 600 and 628. TOOL-dIndexedDesign-24 ('or retired') is also met but stays DEFERRED. TOOL-dScopedBuild-22 needs judgment, because its successor TOOL-dScopedBuild-12 is still DEFERRED. The diff made these asks stale, and no by-design note covers them. The effect is contained to low-severity backlog rows with no remaining work. The fix closes the three met asks and re-judges the other two. TOOL-dWitnessedBar-104 and -105 also name these specs, but their accept lines still require guard edits, so they rightly stay open. | sound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 9 | verification | memory/builds/aMendedLedger/spec/units/2026-08-10-spec-aMendedLedger-8-u9-driver-redesign.md:893 | low | low | confirmed | Read lines 893-896 at head. The bold 'These are OPEN and the builder must not decide them alone' is still in the present tense. It is followed by the diff's added 'They were settled in the build', and F7, F8 and F9 were each changed by the diff from OPEN to 'RESOLVED (build, 2026-08-10)', in a spec now CLOSED. At the base all three forks read OPEN, so the diff introduced the contradiction. The added text names no decider, and a grep for F7-F9 in the build's README and build records found no owner answer. The added sentence lets a reader work out the true state, so the effect is cosmetic. The fix corrects the only live-tense claim of this kind in the spec (line 990 is a dated revision-log entry) and has the decider stated. | sound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 10 | verification | memory/builds/bConvergentLodestar/README.md:14 | low | low | confirmed | README line 14, added by the diff, says building the recommended options 'settled the forks below'. Line 34 still heads that list 'Owner scope-approval menu (the §8 forks — decide before build)', and the build status is now CLOSED. At the base the README said 'awaiting owner scope approval', so the heading was accurate then and the closure made it stale. The note at the top of the same file states the real outcome, so the effect is cosmetic. The fix is accurate: the spec's section 8 marks F1-F8 RESOLVED (build, 2026-07-22), and commit 4b1e782288 is dated that day. No file links to the old heading's anchor, and a grep of the seven builds found no other heading like it. | sound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
