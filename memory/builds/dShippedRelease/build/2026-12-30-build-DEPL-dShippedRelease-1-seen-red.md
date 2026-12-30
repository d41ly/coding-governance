# DEPL-dShippedRelease-1 — the gates this build saw red, then green

**Serves:** journal DEPL-dShippedRelease-1 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-31 DEPL-dShippedRelease-66 DEPL-dShippedRelease-69 DEPL-dShippedRelease-102 DEPL-dShippedRelease-122 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-128 DEPL-dShippedRelease-143 DEPL-dShippedRelease-179
**Caused-by:** DEPL-dShippedRelease-1

The main loop took each reading itself on node d, in a scratch clone at the commit its line names. A break was staged there,
uncommitted; the arm read green before it, red with it and green once it was taken out. The breaks were designed by two agents of the
role gov-tester. No merge bar and no whole suite ran: a line that names a suite shows one arm of it, and the suite is still owed.
The legs `playbook set check` and `improve selftest` have no arm of this build, so nothing was staged for them.

**Evidences:** DEPL-dShippedRelease-1
- seen-red — `deploy items` — red `fb72e8b705` — green `fb72e8b705` — A landing record is read as true for a commit that the default branch does not hold

**Evidences:** DEPL-dShippedRelease-3
- seen-red — `runtime selftest` — red `fb72e8b705` — green `fb72e8b705` — the tick a session start runs reads as ready where no session start ran it

**Evidences:** DEPL-dShippedRelease-4
- seen-red — `runtime waits fixtures` — red `fb72e8b705` — green `fb72e8b705` — The second wake of one wait runs under the lease of its first, which has landed
- seen-red — `record door fixtures` — red `fb72e8b705` — green `fb72e8b705` — giving up the lease of a build that landed no longer stops at its tombstone

**Evidences:** DEPL-dShippedRelease-6
- seen-red — `integrations adapters` — red `fb72e8b705` — green `fb72e8b705` — The deploy engine's row in the registry says a compare-and-swap word that is none of the declared ones
- seen-red — `compose-systemd engine fixtures` — red `fb72e8b705` — green `fb72e8b705` — The host's swap drops its compare of the running image with the expected one

**Evidences:** DEPL-dShippedRelease-7
- seen-red — `currency (releases behind gov)` — red `fb72e8b705` — green `fb72e8b705` — A kits' repository that lists no release reads as an install that is level

**Evidences:** DEPL-dShippedRelease-8
- seen-red — `emitted ci pins` — red `fb72e8b705` — green `fb72e8b705` — One step of the repository's own workflow pins its action by a tag and not by a commit
- seen-red — `emitted ci self-test` — red `fb72e8b705` — green `fb72e8b705` — The check no longer names a pinned action that no workflow uses
- seen-red — `playbook parity` — red `fb72e8b705` — green `fb72e8b705` — the runbook no longer names a kit by its path, with no waiver to excuse it

**Evidences:** DEPL-dShippedRelease-9
- seen-red — `instruction render (one renderer of record)` — red `fb72e8b705` — green `fb72e8b705` — the purpose of a kit changes in its descriptor and the runbook's table is not rendered again
- seen-red — `instruction units selftest` — red `fb72e8b705` — green `fb72e8b705` — a hand edit inside the runbook's rendered table passes the check

**Evidences:** DEPL-dShippedRelease-10
- seen-red — `kit conformance` — red `fb72e8b705` — green `fb72e8b705` — A kit's descriptor spells its purpose key wrong, so it holds a key the schema does not name
- seen-red — `kit version (one check)` — red `fb72e8b705` — green `fb72e8b705` — A kit's page says an older version than the kit's own constant
- seen-red — `loop definition fixtures` — red `fb72e8b705` — green `fb72e8b705` — The loop's definition lets a kits row that stands in a step of the loop end the program, which only a row of no step may
- seen-red — `kit wiring (every descriptor's check)` — red `fb72e8b705` — green `fb72e8b705` — An installed page that a kit renders no longer matches what the kit renders
- seen-red — `run-gates adopter e2e` — red `fb72e8b705` — green `fb72e8b705` — The wiring verdict takes a kit's failing check for a passing one
- seen-red — `playbook render selftest` — red `fb72e8b705` — green `fb72e8b705` — A kit that looks for another kit without declaring it is no longer a finding
- seen-red — `loop definition` — red `fb72e8b705` — green `fb72e8b705` — The kits' version item names a step that the loop does not have
- seen-red — `instruction grammar (statement types, provenance lock)` — red `fb72e8b705` — green `fb72e8b705` — the rule on drive rows no longer opens with the word that says how binding it is

**Evidences:** DEPL-dShippedRelease-11
- seen-red — `deploy items selftest` — red `fb72e8b705` — green `fb72e8b705` — A parent build is read at this clone's own commit and not at the remote's, so a landing nobody pushed counts

**Evidences:** DEPL-dShippedRelease-15
- seen-red — `integrations release` — red `fb72e8b705` — green `fb72e8b705` — A move hands the engine the deployment it finds now in place of the one the holder read, so a stale holder's rollback stands

**Evidences:** DEPL-dShippedRelease-16
- seen-red — `offer selftest` — red `fb72e8b705` — green `fb72e8b705` — An update that ended at an exit nobody declared is offered to the adopter as an update

**Evidences:** DEPL-dShippedRelease-17
- seen-red — `kit walk selftest` — red `fb72e8b705` — green `fb72e8b705` — A walk that failed with nothing said closes on the word for a clean one

**Evidences:** DEPL-dShippedRelease-19
- seen-red — `ci import registration` — red `fb72e8b705` — green `fb72e8b705` — The overlay holds an imported leg that no adapter row of the imports file names

**Evidences:** DEPL-dShippedRelease-20
- seen-red — `receipt sync (installed files match the receipt)` — red `fb72e8b705` — green `fb72e8b705` — a tree that holds no outbox is said to have an outbox with nothing in it

**Evidences:** DEPL-dShippedRelease-21
- seen-red — `python resolver (behaviour + inline parity + idiom ban)` — red `fb72e8b705` — green `fb72e8b705` — one word of a comment moves in the inlined copy of the remote reader that the currency check carries
- seen-red — `kit-placeholders self-test` — red `fb72e8b705` — green `fb72e8b705` — a kit marked as not installable is graded as one that ships
- seen-red — `hook destinations self-test` — red `fb72e8b705` — green `fb72e8b705` — the home of a kit no target receives counts as a place a fragment ships from
- seen-red — `help reference pages` — red `fb72e8b705` — green `fb72e8b705` — the command that makes a kit loses an argument in the kinds register, and its help page still shows it

**Evidences:** DEPL-dShippedRelease-22
- seen-red — `tracker mirror selftest` — red `fb72e8b705` — green `fb72e8b705` — The mirror no longer refuses a backlog kept in the shards layout, which it cannot read
- seen-red — `loop guard fixtures` — red `fb72e8b705` — green `fb72e8b705` — a value whose filling kit is not installed is returned as chosen and not refused

**Evidences:** DEPL-dShippedRelease-23
- seen-red — `loop item kind` — red `fb72e8b705` — green `fb72e8b705` — a role of an expansion is admitted on a core step's item, and not on its own program alone
- seen-red — `roles adopter self-test` — red `fb72e8b705` — green `fb72e8b705` — the core roster lists the role of an expansion beside the core ones
- seen-red — `instruction ladder (level is the one term)` — red `fb72e8b705` — green `fb72e8b705` — the deployer's role file calls its place on the ladder a priority
- seen-red — `instruction envelopes` — red `fb72e8b705` — green `fb72e8b705` — the deployer's rendered role file says another level than the document registry gives it
- seen-red — `instruction units (schema, one fact)` — red `fb72e8b705` — green `fb72e8b705` — the rule for a cold verifier names the deployer's role by a word that is no tag

**Evidences:** DEPL-dShippedRelease-24
- seen-red — `settings-merge selftest` — red `fb72e8b705` — green `fb72e8b705` — a managed entry that runs another repository's command is a note and no fault
- seen-red — `check-wiring self-test` — red `fb72e8b705` — green `fb72e8b705` — a managed guard that is not wired is printed and does not fail the check

**Evidences:** DEPL-dShippedRelease-26
- seen-red — `held-halves selftest` — red `fb72e8b705` — green `fb72e8b705` — the bar that runs on another platform takes the leg that starts another platform's bar

**Evidences:** DEPL-dShippedRelease-27
- seen-red — `push-main self-test` — red `fb72e8b705` — green `fb72e8b705` — Under the value that refuses a squash, a landing whose squash check gave no answer lands

**Evidences:** DEPL-dShippedRelease-31
- seen-red — `drift-audit selftest` — red `fb72e8b705` — green `fb72e8b705` — a bar record written under the retired head is counted as a live reading

**Evidences:** DEPL-dShippedRelease-66
- seen-red — `spec-tokens self-test` — red `fb72e8b705` — green `fb72e8b705` — A spec dated after a leg ended is held by the ended leg's row as an earlier one is

**Evidences:** DEPL-dShippedRelease-69
- seen-red — `loop budget fixtures` — red `fb72e8b705` — green `fb72e8b705` — a patch of a patch draws on the build in the middle and not on the root
- seen-red — `loop placement fixtures` — red `fb72e8b705` — green `fb72e8b705` — the patch of a landing's own red is refused because the build it repairs is still live

**Evidences:** DEPL-dShippedRelease-102
- seen-red — `install-from census` — red `fb72e8b705` — green `fb72e8b705` — One harness that has the deployer install no longer says it may install from any commit

**Evidences:** DEPL-dShippedRelease-122
- seen-red — `govkit selftest` — red `fb72e8b705` — green `fb72e8b705` — The version mint takes every exit of a kit's render as accepted

**Evidences:** DEPL-dShippedRelease-125
- seen-red — `policy check` — red `fb72e8b705` — green `fb72e8b705` — the default a kit keeps for an install with no policy kit is not the catalogue's any more
- seen-red — `policy fixtures` — red `fb72e8b705` — green `fb72e8b705` — a kit's stale copy of a catalogue default is not compared

**Evidences:** DEPL-dShippedRelease-126
- seen-red — `govkit acceptance matrix` — red `fb72e8b705` — green `fb72e8b705` — a landing that raises a kit reads the answers a target gave, and is refused by one of them

**Evidences:** DEPL-dShippedRelease-128
- seen-red — `mint descriptors` — red `fb72e8b705` — green `fb72e8b705` — A kit's render command names a token that gov's own landing has no answer for

**Evidences:** DEPL-dShippedRelease-143
- seen-red — `review-replay selftest` — red `fb72e8b705` — green `fb72e8b705` — a findings table with no separator line is read, and its first finding is lost

**Evidences:** DEPL-dShippedRelease-179
- seen-red — `ci import fixtures` — red `598c1a667a` — green `598c1a667a` — the status of an unfinished run left unread, read by the case leg; ten more breaks of the same unit were staged one at a time over the cases leg, plan and secret, and each was red
- seen-red — `platform matrix` — red `598c1a667a` — green `598c1a667a` — the ladder's own refusal lost, so two remotes and none chosen no longer said so, read by the case ci
