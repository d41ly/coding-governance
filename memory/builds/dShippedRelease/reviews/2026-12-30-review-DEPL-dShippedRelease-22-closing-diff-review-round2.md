**Serves:** diff-review DEPL-dShippedRelease-22 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-78 DEPL-dShippedRelease-125 DEPL-dShippedRelease-144 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179
**Caused-by:** DEPL-dShippedRelease-22

# Closing diff review, round 2, over the fold of round 1: dShippedRelease

Tier-2 · 2026-12-30 · on `branch/angry-blackburn-eca782` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). Round 2 reads what the repairs of round 1 changed, and nothing older. It asks two questions of each repaired item: does the repair close the class the report names, and did the repair break something. The units bound above are the eight whose commits make the fold. The range also holds one merge of `main`, `2fbf7925d6`, whose content another build wrote and reviewed; only its conflict resolution belongs here. Every line reference in the body is pinned to its blob at the reviewed sha `e81a45ea`.

**Reviewed range:** `277876b47669bf486a396fb5bd89108355e7fb5e...e81a45eaf1e4ad66e05cc8b3437fe7cc6200328d`. **ROUND 2.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker. The 13 confirmed findings form 11 items: 3 HIGH, 4 MEDIUM and 4 LOW. Each one is a repair of round 1 that is half applied, that broke something beside it, or that no check holds. The three HIGH items should be fixed before the build lands: H1 can leave a landing or a release waiting for ever, H2 lets an adopter read files of gov's machine, and H3 lets a second update certify an install whose guard does not run.

## Review shape

Intensity **full** · raw **16** · confirmed **13** · refuted **2** · merged **1** · unverified **0** (0 uncertain) · precision **0.88**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 3 | 2 | 0 | 1 | 0 | 0 | 1.00 |
| seams | yes | 3 | 2 | 1 | 0 | 0 | 0 | 0.67 |
| verification | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |

**Tally by item:** 0 BLOCKER, 3 HIGH, 4 MEDIUM, 4 LOW, 11 items. **Tally by raw confirmed finding:** 0 blocker, 5 high, 4 medium, 4 low, 13 findings. The two differ because H1 holds findings 2, 7 and 15. Every finding keeps its binding grade.

**Run integrity.** Lenses: 5/5 returned, 0 died. Skeptic batches: 4/4 returned, 0 died. Contradictory verdicts demoted to unverified: 0. Orphaned duplicate refutations demoted to unverified: 0. Duplicate refutations counted as merged confirmations: 1. Spurious verdicts discarded: 0. Duplicates: 0. Unverified findings: 0 answered uncertain, 0 with no usable verdict. One figure is not zero, so this report does not call the run complete. That figure is finding 4, which the appendix marks `refuted` as a duplicate of finding 2; its defect is item H1.

**Fixes on confirmed findings.** 8 judged sound, 3 judged unsound, 2 judged instance-only (curing the cited instance and leaving its class standing), 0 with none proposed, 0 not judged. Severity: 0 ungraded by the skeptic, 3 regraded by it (findings 8, 11 and 12, each from medium to low).

**Inputs.** 2 spec documents were supplied as `specs`. The checklist held 130 items from `--for-diff 277876b47669bf486a396fb5bd89108355e7fb5e..e81a45eaf1e4ad66e05cc8b3437fe7cc6200328d`, each given to one lens: 26 to each of the five. By design: the caller's `byDesign` and 2 invariants from the checklist. Lens notes were supplied for all five lenses.

**Twins.** Two refuted findings were shown, 9 and 16, and no same-address pair. Neither describes the same defect as a confirmed finding. Finding 9 is about the advisory guards line of a narrower `apply`, and H3 is about a hook that stays unwired. Finding 16 is about a clause of a spec, and L1 is about the summary of a policy key.

## Findings

| item | severity | findings | where | in one line |
|---|---|---|---|---|
| H1 | HIGH | 2, 7, 15 | `tools/runtime/owner_items.py`, `tools/unattended/unattended.sh` | one stray reply closes an owner item to the owner and to silence |
| H2 | HIGH | 1 | `tools/govkit/codex_targets.py` | an adopter's receipt chooses a file that an offer then publishes |
| H3 | HIGH | 6 | `tools/govkit/govkit.py` | a second update ends clean over a hook that is still not wired |
| M1 | MEDIUM | 3 | `tools/runtime/intake.py` | `-h` in place of a finding id reads as a confirmed finding |
| M2 | MEDIUM | 5 | `tools/loop/deploy_items.py` | one failed `git log` passes over a sound head of the landing queue |
| M3 | MEDIUM | 10 | `tools/run-gates/run-gates.test.sh` | no arm sees `--record-only` leave the plain WSL bar |
| M4 | MEDIUM | 13 | `tools/push-main.test.sh` | the floor stayed at 262 when two rows were added |
| L1 | LOW | 8 | `tools/policy/catalogue.toml` | the summary of `kits.host` leaves out the daily release tick it now decides |
| L2 | LOW | 11 | `tools/run-gates/adopt-run-gates.test.sh` | the kit-id check runs in a leg that the ids do not select |
| L3 | LOW | 12 | `tools/runtime/selftest.py` | the check of the cadence page runs in a leg that the page does not select |
| L4 | LOW | 14 | `tools/govkit/govkit.py` | the rollback's new finding on an unwired hook has no arm |

### H1 · HIGH · One stray reply closes an owner item to the owner and to the silence rule

**Findings:** 2 (high), 7 (high), 15 (high).
**Where:** `tools/runtime/owner_items.py@20ae90d7:603`, in `print_item_rows`, and `decide_owner_items` in the same file. The other half is `write_mail_answer` at `tools/unattended/unattended.sh@59a4aee6:4295` and `tools/unattended/unattended.sh@59a4aee6:4302`, over the state that `read_mailbox` gives at `tools/unattended/unattended.sh@59a4aee6:4192`.

**What is wrong.** This is the repair of area A's H3, half applied. `owner_items.py read` now asks `derive_item_answer` whether a reply is a decision, and prints an item whose reply is none as open, `-`. Nothing else asks that test. The mailbox still marks the item `answered` on any message of kind `answer` that names it, whoever sent it and whatever it says. The driver's new refusal stops only a body with a line that opens `owner ` or `decided `.

**Consequence.** Any session can post `ok, go ahead` with the plain `--mail answer project <id> <file>`. A reply pushed straight to a mail ref does the same, and so does an `owner <option>` answer with no proof that was posted before this change. From then on:

- The owner's own `owner_items.py answer <id> <option>`, with a true terminal proof, prints `answer — <id> · answered` and exits 1.
- `decide` reads only rows in the state `expired`, so silence never decides the item.
- `read` prints the item as open, so its readers wait on it and raise no new one.

A build under `landing.order = owner-orders` then reads `not yet` at every later `admit`. A release approval and a release hold stop the same way. At the base a stray reply already blocked an item, but loudly, and the README admitted it. Now it reads as merely open, and the README and `help/runtime.md` say that it is. The two `answer-unproven` cases assert the state `answered` beside no option, and `check_answer_unproven` at `tools/loop/deploy_fixture.py@3fc80051:5406` deletes each bad reply before it posts the good one, so neither shows the block. The grade is high and not blocker because somebody must first post a reply that is no answer.

**Fix (the skeptics' corrected fix).** The proposals of findings 2 and 7 were REJECTED, and that of finding 15 was judged INSTANCE-ONLY: it cures the cited instance alone. All three let the owner's answer past the state `answered` and stop there. `derive_message_id` hashes no part of the body, so a proven answer has the same id as a stray reply posted through the plain verb, and `check_mail_duplicate` refuses it. The three corrected fixes agree on this:

- In `write_mail_answer`, for a question whose subject opens `owner item`, refuse every body unless `GOV_OWNER_ANSWER` names its id.
- Where it does name the id, let the post go on over a row that reads `answered`. `run_answer` and `decide` set that mark only when no accepted reply stands.
- Give a marked answer a message id of its own. Findings 2 and 15 take a content key from what the answer says, such as a hash of its body, or the option with its proof or deadline. Finding 7 takes a fixed item word such as `owner.answer`. Prefer the first: every other field of the id is public, so a planted message could already hold the id that a fixed word gives.
- In `owner_items.py`, one function reads every reply to an item and returns the first that `derive_item_answer` accepts. It has to judge each reply record, not the earliest per id, because a planted reply may carry any id and `read_mailbox` keeps one row per id. `print_item_rows`, `run_answer` and `decide_owner_items` all use it.
- An item with no accepted reply counts as open, or as expired once its deadline has passed.
- Red first, in both `answer-unproven` cases, with the bad replies left in place: one posted under the id the plain verb derives, one planted on a ref under another id, and one old `owner <option>` with no proof. Then the owner's proven `answer` exits 0, `read` prints the option and `admit` lets the build land. Do the same for `decide` past the deadline.

**Left shift.** The arms run in the legs `runtime owner fixtures` and `deploy items selftest`. The class is `two-answers-to-one-question`: the mailbox and the reader each decide what answers an item.

### H2 · HIGH · An adopter's receipt chooses a file that an offer then publishes

**Findings:** 1 (high).
**Where:** `tools/govkit/codex_targets.py@8ca78b34:142`, in `write_early_order`. `write_final_order` in the same file writes the bytes back.

**What is wrong.** The repair of area B's M3 writes the Codex trust order early and keeps what the order file held before. It finds that file by joining the target with the `path` of an `orders` row in the adopter's receipt, and checks nothing. An absolute path or a `..` leaves the clone. The file is read whole, and `write_final_order` writes those bytes into the outbox order file.

**Consequence.** An unattended offer runs this code over a clone of the adopter's repository, and an adopter's tree may be hostile. The offer collects every changed outbox file (`read_order_files`, `tools/govkit/offer.py@23e35bda:364`), commits it and pushes it to the adopter's remote. So an adopter can read a file of gov's machine, for example an ssh key. The steps:

1. The adopter commits a receipt row whose id is the hash of the gov hook names, which anybody can compute, and whose `path` names the file to steal.
2. The adopter wires in `.codex/hooks.json` a command that names the order file the early step will write. That name is predictable too.
3. A release moves the hook. The order file, once written, counts as a wired hook, so the final set differs from the early one and the held bytes are written into the outbox.

The skeptic reproduced it with the two real functions over a scratch target: the planted canary ended in the outbox order file. The full offer was not run end to end. The grade is high and not blocker because it needs a registered hostile adopter, a guessed path and a release that moves a Codex hook.

**Fix (judged SOUND by the skeptic).** Never read by the receipt's `path`.

- Derive the file from the id, as `write_row_order` does: `target / OUTBOX / (govkit.render_row_order_key(ORDER_KIND, key) + ".md")`.
- Take the old row back only where its `path` equals that relative path, and refuse a link that resolves outside the target.
- Leave files under the outbox out of `resolve_hook_file`.
- Red first: a case in `codex_targets.py` and one in `offer.py`, whose receipt row points at a canary file outside the clone and whose hooks file names the order file. Require that no pushed or written file holds the canary.

**Left shift.** The cases run in the legs `govkit selftest` and `offer selftest`. The checklist holds the write side of this class, `write-path-from-an-unvalidated-input`, and not the read side. Add `read-path-from-an-unvalidated-input`: a path taken from a record that another party writes is opened with no containment check.

### H3 · HIGH · A second update ends clean over a hook that is still not wired

**Findings:** 6 (high).
**Where:** `tools/govkit/govkit.py@302ccc5f:14234`, where `_cmd_update` raises the finding, over the set `_fr_landed` built at `tools/govkit/govkit.py@302ccc5f:14203`.

**What is wrong.** The repair of area B's H6 turns a hook that could not be wired into a finding, but only for the fragments this run landed. The failing run still saves the rows it moved. When the same command is run again those fragments are already gov's bytes, so the run lands none of them, asks about none and finds nothing.

**Consequence.** Take a target whose `.claude/settings.json` or `.codex/hooks.json` does not parse, and an update that lands a new or changed hook fragment. The first `update --write` reports the hook as not wired and exits 1. The second, with the file still broken, exits 0, moves the receipt to the new commit and ends `outcome: applied`. The guard does not run for that harness, and nothing in the receipt says so. Running a failed command again is the ordinary reaction, and an unattended updater does the same. The skeptic reproduced both runs over the kit's own scratch gov and target. The first run's message does say to run `apply`, which narrows the path.

**Fix (judged SOUND by the skeptic).** Persist what could not be wired.

- For each `UnwiredHook` that is not `chosen`, write an open `orders` row, or a field on the fragment's receipt row. `apply` must write it as well as `update`.
- On the next `update`, add those fragments to `_fr_landed`, so that they are tried again, and clear the row once the hook is wired. Only a failed merge leaves a row, so a hook the owner unwired on purpose stays out.
- Extend `check_unwired` at `tools/govkit/codex_targets.py@8ca78b34:437`. A second `update --write` over the still broken file must exit 1 with the same finding. A third, after the file is repaired, must wire the hook.

**Left shift.** The arm runs in the leg `govkit selftest`, which runs each case of `codex_targets.py`. The class is `second-step-guarded-by-what-the-first-changed`, which round 1 added to the checklist.

### M1 · MEDIUM · `-h` in place of a finding id reads as a confirmed finding

**Findings:** 3 (medium).
**Where:** `tools/runtime/intake.py@e416c5f8:367`, in `check_landing_ratifies`, over `parse_landing_text` at `tools/runtime/intake.py@e416c5f8:190`.

**What is wrong.** The repair of area A's H2 lets a landing file a build request only where its text names a confirmed finding of its disposed review. `parse_landing_text` takes any word as the finding id. `check_landing_ratifies` hands that word bare to an argparse program and reads its exit alone. For the text `landing-review <sha> -h`, the program `deploy_items.py confirmed-finding <sha> -h` prints its help and exits 0, and that is taken as `confirmed`.

**Consequence.** A session can file that text under a past landing whose review confirmed nothing, and get a ratified key. The skeptic ran the program on a sha with no landing record and it exited 0. The effect is contained. The landing record, the match of its build and the mandate are still asked. The text can carry nothing but the option, and `default-branch-red <sha>` already ratifies under the same remaining checks.

**Fix (judged SOUND by the skeptic).**

- Hold the finding id to a closed grammar in `parse_landing_text` that cannot open with `-`, for example `[a-z0-9][a-z0-9._-]*`, at the filing and at the read.
- Put `--` ahead of the positionals in `run_landing_read`.
- Take the answer from the printed line `finding — <sha8> · <id> · confirmed` as well as from the exit.
- Red first: add `landing-review <sha> -h` and `--help` to the refused texts of `run_case_landing_text`, and one case that runs the real verb and not `run_planted_read`.

**Left shift.** The cases run in the leg `runtime selftest`. No class names this one. The nearest, `path-list-input-read-as-options`, is about file names on a list input. Add `untrusted-word-passed-as-an-option`: a word from a text or a record goes bare into a program's arguments, and the program reads it as an option.

### M2 · MEDIUM · One failed `git log` passes over a sound head of the landing queue

**Findings:** 5 (medium).
**Where:** `tools/loop/deploy_items.py@6c6ef193:1336`, the catch in `derive_skip`. The error loses its kind in `read_parent_move`, at `tools/loop/loop_parents.py@25f344dd:139`.

**What is wrong.** Two repairs of area A disagree. M5 made an entry nobody can judge `idle`, so that one broken build stops no other. M4 made a git that did not answer a refusal for all, because it says nothing about an entry. `derive_skip` tells the two apart by class: it raises `RemoteUnanswered` and `GitUnread` again and turns every other `ValueError` into `idle`. `read_parent_move` turns a failed `git log` into a plain `ValueError`, so that failure is laid on the entry.

**Consequence.** One transient git failure passes over the build at the head, and the build behind it is admitted out of order. That log is read for every live entry, and transient git failures are recorded on this node. The skeptic showed it with a read-only probe over two live builds. Before the fold the same input refused the ask. The function's docstring and `tools/loop/README.md` still promise that refusal. The case `check_queue_unreadable` fails only `ls-tree`, the one call that raises the right class.

**Fix (judged SOUND by the skeptic).** Keep the kind of the failure through the call. Either form is enough:

- Turn the `OSError` of the transition read into `GitUnread`. `GitUnread` lives in `deploy_items.py`, which imports `loop_parents.py`, so do that in `derive_parent_state` or move the class.
- Better, invert the catch. The parsers of a build's own text raise a class of their own, for a README that does not parse and for two replacing builds, and `derive_skip` catches that class alone. An unknown `ValueError` then stays a refusal.

Add a case to `check_queue_unreadable` that fails `commit_trailers.read_commits` for the head. Require exit 2 with nobody passed over.

**Left shift.** The case runs in the leg `deploy items selftest`. No class names this one. Add `failed-read-blamed-on-the-item-it-reads`: a broad catch meant for a malformed item also takes a read that never happened, and marks the item.

### M3 · MEDIUM · No arm sees `--record-only` leave the plain WSL bar

**Findings:** 10 (medium).
**Where:** `tools/run-gates/run-gates.test.sh@e4dd3a04:6001`, over `run_half` at `tools/run-gates/run-held-wsl.sh@2a6f60f4:348`.

**What is wrong.** The repair of area C's H5 has two halves for the plain bar of the WSL mirror: record how far the install is behind, and raise nothing. The arm prints only the first two words of the logged call, so it reads `currency measure` whether or not `--record-only` follows. The other driver, `run_half_plant` at `tools/integrations/ci/ci_emit.py@4a77a450:1282`, runs only for a project whose policy is `red` and which is one release behind. No item could be raised there, and none is looked for.

**Consequence.** The code is right today. If a later edit drops the flag, each `--bar` run raises a `currency-behind` owner item from a throwaway clone under `currency.on-behind = owner-item`, and every suite stays green. The fix record of unit 22 shows a red for the missing flag on the workflow step alone.

**Fix (judged SOUND by the skeptic).** Print the whole currency line in the awk (`$1 == "currency" ? $0 : $1`) and expect `currency measure --record-only runner `. Or also run `run_half_plant` over the project with `owner-item` that is five releases behind, and assert that `posted.txt` is absent. See it red with the flag taken out of `run-held-wsl.sh`.

**Left shift.** The arm runs in the leg `run-gates canary`. The class is `normaliser-hides-a-changed-figure`: the arm cuts away the part of the line that must not change.

### M4 · MEDIUM · The lander suite's floor stayed at 262 when two rows were added

**Findings:** 13 (medium).
**Where:** `tools/push-main.test.sh@fa0467a1:326`, over the two rows added at `tools/push-main.test.sh@fa0467a1:3498`.

**What is wrong.** The fold adds the rows `126 M2 attended-held` and `127 M7 landed-again` to the landing-queue loop, each one assertion, and leaves `FLOOR_ASSERTIONS=262`. The rule above that line says that every unit which adds a row raises the floor. The same fold raised the floors of three other suites, so this one is an omission.

**Consequence.** The two rows hold area A's M2 and M7, the repairs that keep a build from being dropped out of the landing queue. Both rows can be deleted, or any two others can stop running, and the suite still ends green. It is the class of area A's M12, in another suite.

**Fix (judged SOUND by the skeptic).** Set `FLOOR_ASSERTIONS=264`, with the ledger line `264 = 262 + the two rows of the fix pass of DEPL-dShippedRelease-125, 126 and 127`.

**Left shift.** The leg is `push-main self-test`. The class is `floor-left-below-the-arms-it-guards`. It came back one round after it was named, so a check is worth more than a reminder: a diff that adds an `ok` row to a suite with a floor also moves that floor.

### L1 · LOW · The summary of `kits.host` leaves out the daily release tick it now decides

**Findings:** 8 (low). The finder graded it medium. The skeptic's low is binding, because it is descriptive text with no effect on behaviour.
**Where:** `tools/policy/catalogue.toml@1598b51e:1316`. The purpose of `point.runtime.cadence`, at `tools/runtime/points.toml@4af209c9:157`, and the generated `help/reference/policy.md` have the same gap.

**What is wrong.** The repair of area C's H7 moved the `release` cadence row to `host-key = "kits.host"`, at `tools/runtime/points.toml@4af209c9:718`. The same fold rewrote the summary of `kits.host` to list the release cut, currency, the adopter reading and the ask mirror. It does not list the daily release of the project's own commits.

**Consequence.** Somebody who sets `kits.host = "os-scheduler"` is not told, where the key is chosen, that this also stops the daily release tick of their own project. The presets `strict` and `guarded` set that value. `help/release.md` does state the effect, and the tick prints `not taken`.

**Fix (judged SOUND by the skeptic).** Name the daily release tick in the summary, and say that under `os-scheduler` it takes no lease and runs nothing. Say the same in the purpose of `point.runtime.cadence`. Regenerate `help/reference/policy.md` and the `catalogue_blob` of `.governance/policy.json`.

**Left shift.** Add a check, in the leg `runtime points registry`, that the summary of the key a `point.cadence-items` row names in `host-key` mentions that row. The summary is prose, so each row needs a declared phrase for the check to look for. The class is `amendment-leaves-its-other-half-standing`.

### L2 · LOW · The kit-id check runs in a leg that the ids do not select

**Findings:** 11 (low). The finder graded it medium. The skeptic's low is binding: a rename in the descriptor alone is already red in `govkit selfcheck`, and the leg `kit wiring` still runs every kit's check at the bar.
**Where:** `tools/run-gates/adopt-run-gates.test.sh@7c175bd3:522`.

**What is wrong.** The repair of area C's L2 checks that each kit id a commit-time command hands to `--kits` is the id of a kit descriptor. It reads `tools/gate-legs.json` and every `kit.toml`. Its leg, `run-gates adopter e2e`, is guarded by the run-gates and integrations kits alone, and it is a held kit leg that a default bar does not run.

**Consequence.** Where an id is renamed in its descriptor and in the registry together, nothing at the bar tells that the commit-time command still asks for the old one. That command prints `not installed here, nothing run` and exits 0, so the early check goes quiet.

**Fix.** The finder's fix was REJECTED: a wider guard does not make a default bar run a held leg, and `kit wiring` ships to adopters who may rightly ask for a kit they do not have. The skeptic's corrected fix:

- Put the comparison in gov's own unguarded leg `govkit selfcheck`: each id that a `precommit` command in `tools/gate-legs.json` hands to `--kits` is the id of a registry entry with a tracked descriptor.
- Leave `kit_wiring.py`'s pass on an absent kit as it is, for adopters.
- Keep the fixture arms for `--kits` in `adopt-run-gates.test.sh`.

**Left shift.** The gate is `govkit selfcheck`, as above. The class is `held-suite-guard-misses-a-sibling-kit`.

### L3 · LOW · The check of the cadence page runs in a leg that the page does not select

**Findings:** 12 (low). The finder graded it medium. The skeptic's low is binding, because the consequence is a stale list in a help page.
**Where:** `tools/runtime/selftest.py@13d7eb17:629`, in `test_cadence_page`.

**What is wrong.** The repair of area C's L4 compares the cadence items that `help/runtime.md` lists with the rows of `points.toml`. It runs in `runtime selftest`, whose guard names no path under `help/`, and a default bar holds that leg. The unguarded leg `docs` reads the page, but it grades anchors, commands and links and not this list.

**Consequence.** An edit that drops or misspells a cadence item in the page passes. The list is held only from the side of `points.toml`.

**Fix (class level, the skeptic's).** Do the comparison in an unguarded leg over the repository that already reads `help/`: `docs`, or `help reference pages`. Do not rely on the guard of the held `runtime selftest`. The finder's proposal, adding the page to that guard, cures the cited instance alone.

**Left shift.** The gate is the leg `docs`. See it red with one bullet of the page removed. The class is `changed-mode-selection-ignores-doc-reads`.

### L4 · LOW · The rollback's new finding on an unwired hook has no arm

**Findings:** 14 (low).
**Where:** `tools/govkit/govkit.py@302ccc5f:10343`, in `write_kit_restore`.

**What is wrong.** The repair of area B's H6 gave this function a finding: when a rollback cannot wire a withdrawn hook again, it says so. No test reaches it. `check_unwired` covers `apply`, `install` and the main wiring of `update`. `check_rolled_back` withdraws no fragment. None of the six breaks that the fix record of unit 78 lists for H6 is this call.

**Consequence.** If the loop is lost, every suite stays green, and a rollback that leaves a hook off says so only in a passing line. The run already exits 1 for the rollback, so a line is lost and not the verdict.

**Fix (judged SOUND by the skeptic).** Add a case in which release B withdraws the planted fragment and fails its kit's own check, with the settings file made unparsable between the unwire and the restore. Assert that the finding names the fragment and the harness. See it red with the loop at `tools/govkit/govkit.py@302ccc5f:10346` removed.

**Left shift.** The case runs in the leg `govkit selftest`, beside `check_rolled_back`. The class is `refusal-branch-with-no-arm`.

## What to build together

- **H3 with L4.** Both concern a hook that a run could not wire, and one fixture with a broken settings file serves both. If H3's row is written per `UnwiredHook`, the rollback has to write it too.
- **H2 with H3.** Both add cases to `codex_targets.py`, and H3 may add a second kind of `orders` row for the code H2 repairs to read.
- **H1 changes text as well as code.** `tools/loop/README.md` and `help/runtime.md` say that a reply which is no answer leaves the item open. That is false today and true once the fix is in.

review-shape kind=diff-review round=2 intensity=full coverage=skip at=synth raw=16 confirmed=13 refuted=2 merged=1 unverified=0 blocker=0 high=5 medium=4 low=4 agents=10 out-tokens=160599 trigger=owed shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=23 count=5 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/govkit/codex_targets.py@8ca78b34:142 | high | high | confirmed | Reproduced with the real write_early_order and write_final_order, nothing stubbed. Setup: a scratch target whose .codex/hooks.json names the hook and the predictable order file, and a receipt orders row with path '../secret.txt'. `held` came back as the canary, and the outbox order file then contained the canary. tools/govkit/codex_targets.py@8ca78b34:141-142 joins the receipt's `path` with no check. The function is new in this diff. govkit.py calls it (about 13916 and 14978) with no offer-mode test. offer.py read_order_files collects every changed non-dot outbox file, and write_offer_branch commits and pushes them. An adopter's tree counts as hostile in the stated security model. High and not blocker, because it needs a registered hostile adopter, a guessed path and a release that moves a Codex hook. The fix removes the attacker-controlled path, covers links, and keeps the older-row restore, whose fixture row already uses the derived path. | sound | - | new:read-path-from-an-unvalidated-input |
| 2 | security | tools/runtime/owner_items.py@20ae90d7:603 | high | high | confirmed | Read in the code. The read_mailbox awk marks a question `answered` on any cached `answer`, whatever its text. write_mail_answer returns 1 on `answered` before it looks at GOV_OWNER_ANSWER. The new door greps only for lines opening `owner ` or `decided `. decide_owner_items reads only `expired` rows. print_item_rows now prints `-` for a reply that derive_item_answer rejects. So one unproven reply leaves the item closed to the owner and to silence while it reads as open. A free-text reply already locked an item at the base, where `read` refused loudly. The fold widens this: a proofless `owner X` reply, pushed or posted earlier, was a decision before and now locks the item, and the lock reads as merely open. The fixtures assert that state and delete the planted ref before the real answer. The proposed fix does not cure it. derive_message_id hashes build, item, pass, kind, subject, answers, to and content-key, never the body. A proven answer therefore has the same id as an unproven one posted through the driver outside an act, so check_mail_duplicate refuses it with exit 1. If it were posted, read_mailbox would collapse the two rows to the earliest. | unsound | - | class:two-answers-to-one-question |
| 3 | security | tools/runtime/intake.py@e416c5f8:367 | medium | medium | confirmed | Ran `python tools/loop/deploy_items.py confirmed-finding aaaaaaaa -h`: it printed the usage text and exited 0 with no landing record. parse_landing_text (tools/runtime/intake.py@e416c5f8:190-197) accepts any third word. check_landing_ratifies passes that word on as a bare argument and tests only `rc != 0`, so `landing-review <sha> -h` counts as a confirmed finding. The confirmed-finding check is what this fold added. The effect is contained: the landing record, the build match and the mandate are still required, the text carries nothing but the option, and `default-branch-red <sha>` already ratifies under the same remaining checks. A closed grammar, `--` ahead of the positionals and a positive match on the printed line together cure the option-injection class. The ids seen in filed texts, such as `1`, fit the grammar. | sound | - | new:untrusted-word-passed-as-an-option |
| 4 | correctness | tools/unattended/unattended.sh@59a4aee6:4302 | high | - | refuted | duplicate of id=2. Same defect and same consequence: an unproven reply, posted past the narrow grep in write_mail_answer, leaves the owner item `answered`, so neither the owner's proven answer nor `decide` can act on it. The code bears the claim out, and id=2 carries it. The fix has the same gap as id=2's. The proven answer derives the same message id as a `go ahead` posted through plain --mail answer, since the body is not hashed, so check_mail_duplicate refuses it with exit 1. | unsound | - | - |
| 5 | correctness | tools/loop/deploy_items.py@6c6ef193:1336 | medium | medium | confirmed | Read the chain. derive_skip re-raises only RemoteUnanswered and GitUnread, and turns any other ValueError into idle. derive_parent_state calls read_parent_move, which wraps the OSError from commit_trailers.run_git in a plain ValueError. I ran a read-only probe over derive_landing_queue with two live entries, aBatchedLintel first. Unpatched, both skips are None. With the first read_commits call raising OSError, aBatchedLintel read ('idle', 'it does not read: ... git log exited 128: transient') and aDeclaredBound stayed None, so it becomes the head. At the base the same ValueError propagated and refused the ask, so the fold introduced this. It contradicts the function's docstring and tools/loop/README.md, which say a git that did not answer refuses every ask. It needs a transient git failure and costs queue order only, so medium stands. On the fix: either form keeps the failed log a refusal, and the inverted catch also covers other plain ValueErrors such as a truncated log stream. GitUnread lives in deploy_items.py, which imports loop_parents.py, so the conversion belongs in derive_parent_state or the class must move. | sound | - | new:failed-read-blamed-on-the-item-it-reads |
| 6 | correctness | tools/govkit/govkit.py@302ccc5f:14234 | high | high | confirmed | Reproduced with an inline probe over the kit's own scratch gov and target. The target had a .claude/settings.json that does not parse, and the update landed a new late.fragment.json. Run 1 of `update --write` exited 1 with the NOT wired findings for both harnesses. After committing the result, run 2 of the same command, with the file still broken, exited 0. It printed no hooks line, re-stamped the receipt and ended `outcome: applied`. The pack table still held no `late` row, while the receipt listed late.js and late.fragment.json. The cause is as claimed: _fr_landed holds only this run's writes, and the r.problems branch saves the moved rows. The run 1 message does say to run `apply`, which narrows the path, but a repeated update then certifies an install whose guard is not wired. On the fix: a persisted row consulted by the next update cures it and leaves an owner's deliberate unwire alone. `apply` must write the row as well, which the wording 'for each UnwiredHook' covers. | sound | - | class:second-step-guarded-by-what-the-first-changed |
| 7 | seams | tools/runtime/owner_items.py@20ae90d7:592 | high | high | confirmed | Read all three sides. read_mailbox marks a question `answered` on any cached `answer` naming its id, with the earliest as reply. print_item_rows judges only that one reply and prints `-` when derive_item_answer refuses it. write_mail_answer returns 1 on state `answered` before it looks at GOV_OWNER_ANSWER, so the owner's proven answer is refused. decide_owner_items reads `expired` rows only, so silence never decides it. The driver's new refusal matches only lines opening `owner ` or `decided `, so any other body still posts. deploy_fixture's check_answer_unproven asserts state `answered` beside option None, and deletes each bad ref before posting the good one. At the base a stray body already blocked the item, but loudly, and the README admitted it. The fold makes an unproven or pre-update `owner <option>` reply reach the same dead end, prints it as open, and removes the README's warning. The result is a held landing or release that the owner cannot answer. On the fix: it does not cure the main path. derive_message_id hashes build, item, pass, kind, subject, answers, to and content-key, never the body. A proven answer after a stray `--mail answer project` therefore derives the same id, and check_mail_duplicate refuses it as a duplicate even once the `answered` test is lifted. | unsound | - | class:two-answers-to-one-question |
| 8 | seams | tools/policy/catalogue.toml@1598b51e:1316 | medium | low | confirmed | The diff moves the `release` cadence row from run.host to kits.host. In the same fold it rewrites the kits.host summary to list the release cut, currency, the adopter reading and the ask mirror, and rewrites the purpose of point.runtime.cadence the same way. Neither names the daily release tick, and help/reference/policy.md renders the same summary. Two presets do set kits.host = os-scheduler. At the base the omission was correct, since the row read run.host, so the fold introduced it. Graded low: it is descriptive text with no effect on behaviour. help/release.md states the effect in full and links to the key, help/runtime.md says a cadence row that needs a lease runs nothing under os-scheduler, and the tick itself prints `not taken`. On the fix: naming the tick in both texts and regenerating cures it, and a check over the cadence rows covers the class. That check needs a declared phrase per row, since the summary is prose and does not hold names such as `kits-cut`. | sound | - | class:amendment-leaves-its-other-half-standing |
| 9 | seams | tools/govkit/govkit.py@302ccc5f:9758 | low | - | refuted | Pre-existing. At the base 277876b476, `_cmd_apply` already held `_carried_rows` (tools/govkit/govkit.py@302ccc5f:9496) and already called `print_guard_state(target, rows, "apply")` (9690) with `rows` alone. The fold leaves that call unchanged (now 9758), so a narrower apply missed the guards line before this diff in the same way. The fold did not make it reachable. The round 1 item being repaired is about hook fragments that landed unwired while the run closed clean. The advisory guards line is not an instance of that class, so the repair is not half done on it. | sound | - | - |
| 10 | verification | tools/run-gates/run-gates.test.sh@e4dd3a04:6001 | medium | medium | confirmed | I ran the arm's awk over `currency measure` and over `currency measure --record-only`. Both print `currency measure`, so the assertion at tools/run-gates/run-gates.test.sh@e4dd3a04:6001 cannot see the flag. The stub does log the full argv, so the information is there and is dropped. In ci_emit.py, `run_half_plant` is called only for n == 0, which is policy `red`, one release behind, and it never looks at posted.txt. A grep for `record-only` finds no other reader of tools/run-gates/run-held-wsl.sh@2a6f60f4:348. The unit 22 fix record shows a red for the flag on the workflow step only, and for `run_half` only with the whole measure removed. The code is right today, so this is an unheld half of a repair. | sound | - | class:normaliser-hides-a-changed-figure |
| 11 | verification | tools/run-gates/adopt-run-gates.test.sh@7c175bd3:522 | medium | low | confirmed | True in its core. The new arm reads tools/gate-legs.json and every kit.toml, while its leg `run-gates adopter e2e` is guarded by run-gates/ and integrations/ only, so a moved `unattended` id does not select it. The impact is overstated. The `--kits` word is authored in tools/run-gates/kit.toml@39dd3918:253, inside the guard. Renaming the id in tools/unattended/kit.toml alone is redded by the unguarded `govkit selfcheck`, which compares the descriptor id with the registry id (tools/govkit/govkit.py@302ccc5f:2543). What remains is a consistent rename in both places. Even then the unguarded `kit wiring` leg still runs every kit's check at the bar, so only the early commit-time check goes quiet. On the fix: the leg is `subject = kit`, so a default bar holds it whatever its guard says, and a wider guard alone does not make the bar catch the rename. Moving the check into `kit wiring` is wrong for adopters: that program ships, and a target with run-gates but no unattended kit legitimately asks for an absent id. | unsound | - | class:held-suite-guard-misses-a-sibling-kit |
| 12 | verification | tools/runtime/selftest.py@13d7eb17:629 | medium | low | confirmed | `test_cadence_page` is new in this diff and grades help/runtime.md against points.toml. The guard of `runtime selftest` in tools/gate-legs.json lists no path under help/, so an edit to the page alone never selects it. The unguarded `docs` leg does not cover this: its header says it grades anchors, commands and links, and does not check prose. A cadence bullet lost from the page would therefore pass. The consequence is a stale documentation list, as L4 itself was. On the fix: the leg is `subject = kit`, chunk `selftests`, so a default bar holds it before any guard is read. The guard option only helps a run that asked for the held suites. The docs-leg option cures the class. | instance | - | class:changed-mode-selection-ignores-doc-reads |
| 13 | verification | tools/push-main.test.sh@fa0467a1:326 | medium | medium | confirmed | The range's diff of tools/push-main.test.sh adds `126 M2 attended-held` and `127 M7 landed-again` to the landing-queue loop, and each pass of that loop is one `ok`. No floor line changes: line 326 still reads FLOOR_ASSERTIONS=262, and the last ledger line is unit 144's row 24b. Line 3899 compares n with that floor when no block is skipped, so dropping both new rows still ends green. Every earlier unit that added rows here raised the floor. It is the same class as round 1's M12, in another suite. The fix matches the two rows added. | sound | - | class:floor-left-below-the-arms-it-guards |
| 14 | verification | tools/govkit/govkit.py@302ccc5f:10343 | low | low | confirmed | The diff adds the `_unwired` list and the `r.fail(render_unwired(...))` loop at tools/govkit/govkit.py@302ccc5f:10343-10348, inside `if unwired_withdrawn:`. I read the arms. `check_unwired` drives apply, install and the main update wiring over a moved fragment. `check_unwired_exits` calls run_fragment_merges directly. `check_rolled_back` changes demo.js only and withdraws no fragment. A grep for `unwired_withdrawn` and `write_kit_restore` finds no test that reaches the loop, and none of the six H6 breaks in the fix record is this call. The run already exits 1 for the rollback, so only a finding line would be lost. The proposed case is feasible, since the kit's own check runs between the unwire and the restore and can tear the settings file. | sound | - | class:refusal-branch-with-no-arm |
| 15 | intent | tools/runtime/owner_items.py@20ae90d7:605 | high | high | confirmed | I read the whole chain. In `read_mailbox`, any cached reply of kind `answer` naming the id makes the question `answered`, with no test of sender or body. `print_item_rows` prints `-` for a reply that `derive_item_answer` refuses. `write_mail_answer` returns 1 at `case "$st" in answered)`, before it reads GOV_OWNER_ANSWER, so the owner's proven `owner_items.py answer` is turned away. `decide_owner_items` reads only `expired` rows, so silence never decides the item. `check_owner_order` finds an item with option None and raises no new one, so admit stays `not yet`. The new door refuses only bodies with a line opening `owner ` or `decided `, so `ok, go ahead` still posts and uses the item up. At the base a body with no decision word already stalled the loop's reader. The fold adds the unproven, foreign-sender and unoffered-option replies, which the base took as decisions. It also adds README text saying such a reply `leaves the item open`, which is false for the mailbox. `check_answer_unproven` asserts state `answered` with option None, then deletes each bad ref before planting the good one, so the lock is never shown. The grade is high and not blocker because someone must first post a non-answer. The fix is partial: `derive_message_id` hashes build, item, pass, kind, subject, answered id, recipient and content key, and not the body. A standing bad reply posted by the plain verb therefore has the same id as the owner's proven answer. Posting past the `answered` test then meets `check_mail_duplicate`, exit 1, and the mailbox reader would collapse the two into one row. | instance | - | class:two-answers-to-one-question |
| 16 | intent | memory/builds/dShippedRelease/spec/2026-10-30-spec-DEPL-dShippedRelease-15.md:172 | low | - | refuted | Covered by BY DESIGN item 2. The gap between S13's `host-key = "run.host"` and the shipped `kits.host` is the departure that deviation record 1444 states, with `Departs from: DEPL-dShippedRelease-15@rev-9 [2 S13]`, the before, the after and the reason. The reason holds: the node tick has no session id, so the lease is refused. Line 172 does still read `run.host`, but the record holds that difference. `Follow-through: usage spec-revised` with the spec not yet folded is also the state of the fold's other deviation records I listed (1404 to 1407, 1424 to 1427, 1445 to 1447, 1464, 1465, 1484 to 1486). The finder itself says nothing changes at run time. | instance | - | - |
