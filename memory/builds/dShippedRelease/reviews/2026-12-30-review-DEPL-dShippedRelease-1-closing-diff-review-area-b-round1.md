**Serves:** diff-review DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145
**Caused-by:** DEPL-dShippedRelease-1

# Closing diff review, round 1, area B (installing and updating gov in a project): dShippedRelease

Tier-2 · 2026-12-30 · on `branch/angry-blackburn-eca782` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). Round 1 of this build is run as three area reviews over one range. This one covers `tools/govkit`, `tools/playbook`, `tools/lib`, `tools/settings-merge.py`, `tools/check-wiring.sh`, `tools/check-wiring.test.sh`, `tools/check-kit-placeholders.py`, `tools/check-kit-placeholders.test.sh`, `tools/check-placeholders.sh`, `tools/check-hook-destinations.sh`, `skills` and `WIRE-INTO-PROJECT.md`, plus a seam where another path breaks one of these. The range also holds merges of `main`, whose content other builds reviewed. The build's own change alone is `git diff 391f0ab173d9c51f362e10cfe0e000cf2dc64048...277876b47669bf486a396fb5bd89108355e7fb5e` over those paths. Every line reference below is pinned to its blob at the reviewed sha `277876b4`.

**Reviewed range:** `bafb40d45d5be4dfc1e8d1bc1501e3119e468a4f...277876b47669bf486a396fb5bd89108355e7fb5e`. **ROUND 1.**

## Verdict: BLOCKED

One confirmed finding is a blocker. B1 lets an adopter's repository run its own Python on gov's machine during an unattended offer, and a skeptic reproduced it. The 18 confirmed findings form 16 items: 1 BLOCKER, 6 HIGH, 6 MEDIUM and 3 LOW. Three of the HIGH items (H4, H5, H6) are one pattern: a run says it is finished when it is not. This verdict covers area B alone. The other two area reviews hold their own.

## Review shape

Intensity **full** · raw **18** · confirmed **18** · refuted **0** · merged **0** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 6 | 6 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

**Tally by item:** 1 BLOCKER, 6 HIGH, 6 MEDIUM, 3 LOW, 16 items. **Tally by raw confirmed finding:** 1 blocker, 6 high, 8 medium, 3 low, 18 findings. The two differ because H6 holds findings 9 and 13, and M2 holds findings 5 and 10. Every finding keeps its binding grade. A skeptic regraded two: finding 2 from high to medium, and finding 14 from medium to low.

**Run integrity.** Lenses: 5/5 returned, 0 died. Skeptic batches: 5/5 returned, 0 died. Contradictory verdicts demoted to unverified: 0. Orphaned duplicate refutations demoted to unverified: 0. Duplicate refutations counted as merged confirmations: 0. Spurious verdicts discarded: 0. Duplicates: 0. Unverified findings: 0 answered uncertain, 0 with no usable verdict. Every figure is zero, so the run is complete over the paths it was given.

**Fixes on confirmed findings.** 11 judged sound, 4 judged unsound, 3 judged instance-only (curing the cited instance and leaving its class standing), 0 with none proposed, 0 not judged. Severity: 0 ungraded by the skeptic, 2 regraded by it.

**Inputs.** 1 spec document was supplied as `specs`. The checklist held 211 items from `--for-diff bafb40d45d5be4dfc1e8d1bc1501e3119e468a4f..277876b47669bf486a396fb5bd89108355e7fb5e`, each given to one lens: security 43, correctness 42, seams 42, verification 42, intent 42. By design: the caller's `byDesign` and 3 invariants from the checklist. Lens notes were supplied for all five lenses. No refuted finding and no same-address pair was shown, so there is no twin to flag.

## Findings

| item | severity | findings | where | in one line |
|---|---|---|---|---|
| B1 | BLOCKER | 17 | `tools/govkit/offer.py` | an offer runs Python the adopter's tree holds |
| H1 | HIGH | 1 | `tools/govkit/govkit.py`, `tools/settings-merge.py` | an ordinary update can write project hooks into the machine-wide settings |
| H2 | HIGH | 3 | `tools/govkit/steps/receipt_schema_5.py` | a rollback past schema 5 can never finish |
| H3 | HIGH | 4 | `tools/govkit/govkit.py` | `install --answer memory_root=` is dropped and files land elsewhere |
| H4 | HIGH | 7 | `tools/govkit/offer.py` | an update that did not move the receipt is offered as finished |
| H5 | HIGH | 8 | `tools/govkit/govkit.py` | the same update closes on `outcome: applied` |
| H6 | HIGH | 9, 13 | `tools/govkit/govkit.py` | a refused hook merge is one printed line, and the run still reads clean |
| M1 | MEDIUM | 2 | `tools/settings-merge.py` | a guard's hook path may point outside its repository |
| M2 | MEDIUM | 5, 10 | `tools/govkit/govkit.py` | `apply` drops an open Codex trust order |
| M3 | MEDIUM | 6 | `tools/govkit/govkit.py` | a stopped and resumed update loses the Codex trust step |
| M4 | MEDIUM | 11 | `tools/govkit/registry.toml` | the mint cases grade kits their leg does not watch |
| M5 | MEDIUM | 12 | `tools/settings-merge.py` | the renamed-runtime marker has no arm |
| M6 | MEDIUM | 18 | `tools/settings-merge.py` | `--check-guards` crashes on damaged settings and reads as clean |
| L1 | LOW | 14 | `tools/govkit/govkit.py` | six version-line refusals have no arm |
| L2 | LOW | 15 | `tools/check-wiring.sh` | two branches of `check_guards` have no arm |
| L3 | LOW | 16 | `tools/govkit/govkit.py` | the tally's rollback warning has no arm |

### B1 · BLOCKER · An offer imports and runs Python from the adopter's tree

**Findings:** 17 (blocker).
**Where:** `tools/govkit/offer.py@1b62c1b1:244`, reaching `tools/playbook/overlay_rows.py@fe4d9047:443` and `resolve_extractor_module` at `tools/playbook/tag_index.py@5e9b970c:245`.

**What is wrong.** For every `update` disposition, `run_offer` calls `read_offer_composition`, which runs gov's own report program over a clone of the adopter's repository. That program opens the adopter's copy of `namespaces.toml` and reads the `rows` value of a row in it. It passes that value to `load_extractors` with the adopter's own directory. `resolve_extractor_module` prefers `<module>.py` in that directory, and the file is then executed.

**Consequence.** An adopter commits `rows = "evil:read"` and an `evil.py` beside the registry. A registry row the adopter edited and gov did not move grades `patched`, so it is kept, it is no finding, and the disposition stays `update`. The next unattended offer runs that file with the owner's rights on gov's machine. The node's files, the secret store and gov's checkout are within its reach, because `build_step_env` clears variables and does not confine the process. This breaks unit 16's clause that an offer runs nothing from the adopter's tree, and unit 78 S60. The skeptic reproduced it by running `REPORT_PROGRAM` with `python -I` over a scratch clone: the planted canary was written and the exit was 0. The full offer was not run end to end. The two guards that should see it do not: `derive_offer_census` walks only `govkit.py` and `upgrade_steps.py`, and no canary case plants anything in the namespace registry.

**Fix (judged SOUND by the skeptic).** Under the offer, load extractor and `rows` modules from gov's own playbook kit only.

- Either pin the registry directory to gov's playbook kit in `REPORT_PROGRAM`, or refuse any module whose file is not under gov's `KIT_DIR`.
- Read the adopter's `namespaces.toml` and `kinds.toml` as data, and admit a `rows` value only where gov's own registry holds it. This part is needed whichever of the two above is chosen: a module name can carry a path, so pinning the directory alone does not close the class.
- Add a canary case to `offer.py`: a tree with kinds and an overlay, whose `namespaces.toml` names a module beside it that writes a canary. See it red first, and require that no canary exists after the fix.

**Left shift.** The canary case runs in the leg `offer selftest`. That leg's guard in `tools/gate-legs.json` does not name `{prefix}/playbook/`, so add it there, or a later change to the loader skips the case. Extend `derive_offer_census` to walk the modules `REPORT_PROGRAM` imports. The class is on the checklist: `foreign-code-runs-on-the-ambient-credential`.

### H1 · HIGH · An ordinary update can write a project's hooks into the machine-wide managed settings

**Findings:** 1 (high).
**Where:** `tools/govkit/govkit.py@7f9c431f:7275`, in `derive_settings_targets`. The missing refusal is in `run()` of `tools/settings-merge.py@30b0e0c5`.

**What is wrong.** Under `install.guards = "managed"`, the variable `GOV_SETTINGS_JSON` may name the machine-wide managed settings file (unit 24 S3). `derive_settings_targets` reads the same variable as claude-code's project settings file and never asks `install.guards`. `run_fragment_merges` then runs `settings-merge.py <that file> --fragment ...`, and `run()` has no check against a managed target. The refusal in `write_managed_guards` covers only the opposite direction.

**Consequence.** An operator keeps the variable set for the managed file and runs `apply`, `install` or `update --write` with rights to write it. The project's whole hook pack then goes into settings that apply to every repository on the machine. With the default closed `runtime.hook-failure`, each entry carries `onFailure: "block"`, so it blocks every call in a project that holds no dispatcher at that path. The project's own `.claude/settings.json` is not rendered, yet the run prints `wired`. `help/managed-guards.md` says only `--install-guards` writes those files. The path is narrow, because the variable has to stay set and the run needs write rights there.

**Fix.** The finder's fix was REJECTED. The skeptic's corrected fix:

- In `run()` of `settings-merge.py`, exit 2 with nothing written when the settings path resolves under `derive_managed_dir()`, or when `GUARD_TABLE` stands at `resolve_guard_table(path)`.
- Do not test equality with `derive_settings_target`, and keep `derive_settings_targets` reading `GOV_SETTINGS_JSON`. A project whose own settings sit outside its tree then still merges under `managed`, and a managed file is printed `REFUSED` by govkit.
- Add two arms. After an install, `run()` on the scratch managed file leaves both managed files byte-unchanged. `run()` on an out-of-tree project file under `managed` still wires it.

**Left shift.** Both arms belong in `check_guard_arms`, in the leg `settings-merge selftest`. The class is `invariant-held-on-one-admission-path`: the rule on who may write the managed files is held by one writer of two.

### H2 · HIGH · A rollback past receipt schema 5 can never finish once a kit was added after it

**Findings:** 3 (high).
**Where:** `tools/govkit/steps/receipt_schema_5.py@ee1d4be8:79`, in `derive_later_steps`.

**What is wrong.** The down of `govkit/receipt-schema-5` refuses while any `applied` row stands after its own in the receipt's `steps`. It takes that position to mean a later step. `set_step_state` moves each row to the end when it writes it, so the position is the order of recording and not the declared order. A kit added after schema 5 was reached has its older steps recorded after it. The other branch of the same function, used when the step has no row of its own, does use the declared order.

**Consequence.** A target at schema 5 runs `apply --kits <new kit>` and then `update --write`. From then on, `update --rollback --to <commit before schema 5> --write` stops at this step every time with exit 1, and no file moves. The advice it prints, to run the other downs first, cannot be followed: `derive_reverse_steps` puts those downs after this one, or leaves them out. The skeptic reproduced the exit 1, and the exit 0 with the two rows swapped.

**Fix.** The finder's fix was REJECTED, because it would hold on a retired step's row and block rollback for every target that recorded one. The skeptic's corrected fix:

- Always decide by declared order, and drop the `ids.index(STEP_ID)` slice.
- Do not hold on ids named by a `[[retired]]` row (`steps.read_retired`), since `derive_reverse_steps` has already settled whether their downs are owed. An applied row then holds the down only where it is declared after this step, or is neither declared nor retired.
- Add three cases. An earlier-declared step's row standing after schema 5's exits 0. A retired id's applied row on either side exits 0. A later-declared or unknown id's applied row exits 1.

**Left shift.** Put the three cases beside `step-bytes` in the step's own `CASES`. The class is `two-answers-to-one-question`. Any other step whose down reads the position of a `steps` row should be moved onto the same shared reader.

### H3 · HIGH · `install` drops an answer it did not ask for and lands the files on the default

**Findings:** 4 (high).
**Where:** `tools/govkit/govkit.py@7f9c431f:8996`, where `cmd_install` hands the answers to `cmd_intake`. They are dropped at `tools/govkit/govkit.py@7f9c431f:15710`.

**What is wrong.** `cmd_intake` records only the keys `needed_answers` returns, plus `prefix`. `needed_answers` leaves out `memory_root` by name, because it has a default. So `--answer memory_root=<path>` is not written to `deploy.toml`, and no line names it. A misspelled key is swallowed the same way.

**Consequence.** `install --kits memory-tree --answer memory_root=docs/mem` lands every memory file under `memory/` and exits 0. `install` lands in the same pass, so the owner has no moment to see the omission first. Running the identical command again is refused, because the standing file does not say what the command says. `help/install.md` promises that the answers go into `deploy.toml`. The drop inside `intake` is older than this build. `install` is new, and it is what makes the wrong landing reachable.

**Fix.** The finder's fix was REJECTED as worded, because it refuses `memory_root` where no selected kit names it, and a selftest fixture does exactly that. The skeptic's corrected fix:

- In `cmd_intake`, record every supplied answer that a selected descriptor's tokens name. Always record `memory_root` when it is supplied, whatever the selection.
- Before `deploy.toml` is written, refuse by name any other key that is not `prefix`.
- Add three arms. `install --kits memory-tree --answer memory_root=docs` lands under `docs/`, and an identical second run is accepted. `--answer nosuch=x` exits 2 with no file written. `intake --kits run-gates --answer memory_root=memory` still succeeds.

**Left shift.** The arms run in the leg `govkit selftest`. The class has no entry yet: an input the caller supplied is dropped and nothing says so.

### H4 · HIGH · An update that did not move the receipt is offered to the adopter as finished

**Findings:** 7 (high).
**Where:** `tools/govkit/offer.py@1b62c1b1:236`, in `derive_offer_disposition`. The unread field is written at `tools/govkit/govkit.py@7f9c431f:5926`.

**What is wrong.** When a receipt holds a row with `evidence: "unattributed"`, `_cmd_update` skips those rows and does not move `gov_commit`. It prints that, adds no finding and exits 0. `write_offer_report` puts `gov_commit` in its report, and nothing in `offer.py` reads it. The disposition is therefore `update`.

**Consequence.** The adopter gets a branch whose order says it is the update of its kits to the release. The receipt committed on that branch still names the old commit. The one line that says so stays in gov's captured output. The currency reading keeps counting the adopter as behind after it lands the branch, and every later release is offered the same way. `WIRE-INTO-PROJECT.md` calls partial attribution the normal state of a hand-vendored tree, so the state is reachable.

**Fix (judged SOUND by the skeptic).**

- In `run_offer`, compare `report['gov_commit']` with the commit of `refs/tags/<release>`. Where they differ, use the `order` disposition, or at least say in the order that the receipt did not move, and name the `adopt --re-adopt --pin` remedy.
- Have `_cmd_update` put the count of unattributed rows in the report, so that the order can say why. The skeptic makes this part a condition: without it, the `order` text falls back to `upgrade steps wait for you`.
- Add an offer case whose target receipt holds one unattributed row.

**Left shift.** The case runs in the leg `offer selftest`. A cheap check beside it: every key `write_offer_report` writes has a reader in `offer.py`. The class is `degradation-known-but-unreported`.

### H5 · HIGH · An update that did not move the receipt closes on `outcome: applied`

**Findings:** 8 (high).
**Where:** `tools/govkit/govkit.py@7f9c431f:14953`, the unattributed branch of `_cmd_update`.

**What is wrong.** This is the branch H4 describes, seen by another reader. It sets nothing in the `run` state that `derive_walk_words` in `kit_walk.py` reads. The closing word is computed as if every row had been graded. H4's fix does not cure it, and this fix does not cure H4.

**Consequence.** The last line reads `outcome: applied`, or `attended` where only hook orders are open. `help/install.md` defines `applied` as "everything ran and nothing is owed" and tells the owner to commit. In fact rows were skipped, the install is still recorded at the old commit, and an `adopt --re-adopt --pin` is owed. An earlier line of the output does say the receipt was not re-stamped, so the run contradicts itself. The withheld stamp is older than this build, and the closing word is new.

**Fix (judged SOUND by the skeptic).** Record the withheld stamp in `run` in that branch, for example `run['unstamped'] = ungraded`. Have `kit_walk.read_unsaid`, or a word of the closed set, report it, so that the last line can never be `applied` while `gov_commit` did not move. Add a `kit_walk` case with one unattributed row.

**Left shift.** The case runs in the leg `kit walk selftest`. Add one assertion there for the whole class: `applied` is never printed when the receipt's `gov_commit` is not the commit the run was asked for. The class is `degradation-known-but-unreported`.

### H6 · HIGH · A refused hook merge is one printed line, and the run still reads clean

**Findings:** 9 (high), 13 (medium).
**Where:** `tools/govkit/govkit.py@7f9c431f:7409` for the first harness, and `tools/govkit/govkit.py@7f9c431f:7427` for every later one.

**What is wrong.** When `settings-merge.py` refuses, or no settings file or merger is found, `run_fragment_merges` prints `REFUSED` or `landed UNWIRED` and returns. `_cmd_apply` discards the return, and `update` keeps it only as the list of what was wired. No finding, order or `run` key is set, so the closing word cannot know. The loop this build adds for the second harness has the same shape, and no test reaches its `REFUSED for <harness>` branch.

**Consequence.** Take a target whose `.codex/hooks.json` does not parse, or whose `runtime.harnesses` resolves to no settings file. `install` lands every guard fragment, wires none for that harness, and can still end on `outcome: applied`. The project then runs without its guards. The path is narrower than it first looks for claude-code, where a damaged `.claude/settings.json` also stops the settings-merge kit's own adopter. For Codex, `apply` prints one more line, `not read`, but that is still no finding. Losing the printed line, or printing `wired for codex` whatever the exit, would pass every suite.

**Fix (class level, the skeptics').** Both findings were judged INSTANCE-ONLY.

- Have `run_fragment_merges` append each unwired `(fragment, harness, reason)` to a list the caller hands in. Cover all four exits: no target, no merger, a refusal for the first harness, and a refusal for a later one.
- Every caller consumes it. `update` and plain `apply` call `r.fail` for each item. `install` makes each an item of the order `write_install_order` leaves, so the word becomes `attended`.
- Leave the `is not installed here` and offer-mode cases as they are.
- Add a fixture per harness and per verb. Each asserts the `REFUSED` line naming the file, the file's unchanged bytes, and the non-zero exit, or for `install` the order item. For a later harness, also assert that the first harness's file is wired.

The finders' own proposals cure the cited instance alone. Finding 9's leaves plain `apply` silent, and finding 13's covers the later harness only.

**Left shift.** The malformed-file cases go in `codex_targets.py`, which the leg `govkit selftest` runs. The classes are `swallowed-delegate-reads-as-clean` for finding 9 and `refusal-branch-with-no-arm` for finding 13.

### M1 · MEDIUM · A guard's hook path may point outside its own repository

**Findings:** 2 (medium). The finder graded it high. The skeptic's medium is binding, because the operator must run `--install-guards` as administrator from the hostile repository, whose own `settings-merge.py` already runs in that act.
**Where:** `tools/settings-merge.py@30b0e0c5:975`, in `derive_guard_rows`. The reader is `checkRowHeld` at `tools/runtime/dispatch.js@e2326529:99`.

**What is wrong.** `derive_guard_rows` takes a guard's `hook_path` from the fragment and checks only that the file exists. A path such as `../<repo>/x.js` becomes a machine-wide row in `gov-guard-packs.json`. In `dispatch.js`, `COMMAND_RE` accepts `..`, and `checkRowHeld` joins the path to the project root and tests that it exists.

**Consequence.** After one `--install-guards` in such a repository, its file runs in every sibling checkout that has the dispatcher, ahead of that project's own packs, and can refuse its calls. `help/managed-guards.md` says the guards run as the opened repository holds them. The gain is persistence in other repositories, not a first execution, and it works only where the checkouts' relative placement matches.

**Fix (judged SOUND by the skeptic).**

- In `derive_guard_rows`, grade the path by the rule `resolve_owned_hook` already applies to an owned path: it matches `_OWNED_PATH`, equals its normpath, is not absolute, does not start with `../`, and resolves under the working directory. Otherwise refuse the whole act with exit 2, naming the fragment.
- In `checkRowHeld`, return false for a managed row whose script resolves outside `root`.
- Add an arm to `check_guard_arms` with a `../` path whose file exists, expecting exit 2 and no file written. Add a dispatcher arm where such a row is passed over.

**Left shift.** The legs are `settings-merge selftest` for the writer and `runtime selftest` for the reader. The class is `invariant-held-on-one-admission-path`: the containment rule is held for owned paths alone.

### M2 · MEDIUM · `apply` and `install` drop an open Codex trust order from the receipt

**Findings:** 5 (medium), 10 (medium).
**Where:** `tools/govkit/govkit.py@7f9c431f:9507`, in the `_carried_orders` predicate.

**What is wrong.** `_carried_orders` keeps the rows of a carried kit and the kinds `attended`, `install` and keyless `hole`. `write_retrust_order` writes the kind `codex-retrust` with no `kit` key, so nothing keeps it. `kit_walk.py` counts that kind as waiting for the owner. The comment on the line says that what waits for the owner outlives an `apply`.

**Consequence.** An update moves a Codex hook and leaves an open trust order. The owner then runs `apply` or `install`, for example to add a kit. The row is gone from the receipt, `attend` no longer offers it, the closing word can be `applied`, and the order file is left with no row. Codex keeps skipping the changed hook until it is trusted. It is contained: `apply` does print one trust line per wired Codex hook.

**Fix (judged SOUND by both skeptics).** Carry open rows of `codex_targets.ROW_KIND`, from one shared tuple of owner-waiting kinds that this predicate, `kit_walk.py` and `cmd_attend` all read. Add an arm that runs `apply` over a receipt holding an open `codex-retrust` row and expects the row to survive.

**Left shift.** The arm goes in the leg `kit walk selftest`. Loop it over the shared tuple, so that a kind added later is covered. The class is `two-answers-to-one-question`.

### M3 · MEDIUM · An update that stops part way and is run again loses the Codex trust step

**Findings:** 6 (medium).
**Where:** `tools/govkit/govkit.py@7f9c431f:12723`, with the early save at `tools/govkit/govkit.py@7f9c431f:13839` and the late order at `tools/govkit/govkit.py@7f9c431f:14896`.

**What is wrong.** `_codex_before` is read from the receipt's hook hashes at the start of a run. The receipt with the new hashes is saved before the first upgrade step, and the trust order is worked out only near the end. A run that dies in between leaves the new hashes and no order. On the next run, before and after are equal, so `derive_retrust` returns nothing.

**Consequence.** The resumed `update --write` finishes clean, prints no trust step for that hook and leaves no order. Codex keeps skipping the changed hook, and nothing tells the owner. The window covers the step walk, the regenerates, the wiring and the verify pass.

**Fix.** The finder's fix was REJECTED: it assumed a second write replaces the first, but the row id is a hash of the whole hook set, so a changed set leaves the early row open. The skeptic's corrected fix:

- Before the save at line 13839, derive the moved hooks from the write loop's row changes. Write the trust order into `receipt["orders"]`, and keep that row's id and order file.
- At line 14896, recompute from the same `_codex_before`. If the final hook set differs from the early one or is empty, remove the early row by its id, and its order file, from the receipt as it was read again after the walk. Then write the final row, if there is one.
- If the hooks turn out rolled back, restore any earlier open row of the same id that the early write replaced.
- Test a kill after the save, a rollback after the save, and a hook wired after it.

**Left shift.** The three tests go in `codex_targets.py`, which the leg `govkit selftest` runs. Area A's M8 named this class, a second step guarded by what the first one changed, and it has no checklist entry yet. Two areas have now met it, so it earns one.

### M4 · MEDIUM · The new mint cases grade kits that their only leg does not watch

**Findings:** 11 (medium).
**Where:** `tools/govkit/registry.toml@cb116872:1266`, the guard of `govkit acceptance matrix`.

**What is wrong.** `mint-memory-tree-stop`, `mint-moved-kit`, `mint-regenerate-kits` and `mint-no-outcome-kit` run only in the leg `govkit acceptance matrix`. Its guard names `govkit/`, `playbook/`, two checks and `.lexicon.conf`. Their subjects are the memory-tree, roles, integrations and review-harness kits. The unguarded leg `mint descriptors` runs one other case, which never reads `applies`.

**Consequence.** A change that adds `applies = "regenerate"` to memory-tree's or roles' accepted stop would let `mint` raise a version over a document nobody rendered. That change edits one `kit.toml` and selects no leg that grades it on a scoped bar. Remote CI runs every leg, so it is found after landing and not before.

**Fix (class level, the skeptic's).** Extend the guard of `govkit acceptance matrix` with the home of every kit that has a `[[regenerate]]` row. Have an unguarded check derive that set from the descriptors and go red when the guard misses one. The cheap `applies` registry row can also run in the unguarded `mint-descriptors` case. The finder's first option moves that one row alone, which cures the cited instance and leaves the other mint cases' subjects unwatched.

**Left shift.** The derived-guard check is the gate. It fits the leg `mint descriptors`, which runs on every bar. The class is `held-suite-guard-misses-a-sibling-kit`.

### M5 · MEDIUM · The marker for a runtime kit under another name has no arm

**Findings:** 12 (medium).
**Where:** `tools/settings-merge.py@30b0e0c5:779`, in `render_dispatch_entries`.

**What is wrong.** The renderer finds its own earlier entries by two markers. The second, new in this build, covers a runtime kit installed under another name. Every render fixture homes the kit at `runtime`, so the first marker always matches.

**Consequence.** The shipped behaviour is correct. If the marker is lost, each apply or update in an adopter with a renamed runtime kit adds another dispatcher entry, every hook runs twice or more, and `--unwire` leaves stale entries. The selftest would stay green. The skeptic confirmed it: two renders leave 1 entry as shipped, and 2 with the marker cut.

**Fix (judged SOUND by the skeptic).** Add a render arm whose dispatcher sits at a home not named `runtime`. Render twice and assert one dispatcher entry per event, then unwire and assert none is left. See it red with the second marker removed.

**Left shift.** The arm runs in the leg `settings-merge selftest`. The class is `filter-term-no-fixture-reaches`.

### M6 · MEDIUM · `--check-guards` crashes on a damaged managed file, and both its readers take that as clean

**Findings:** 18 (medium).
**Where:** `tools/settings-merge.py@30b0e0c5:1083`, in `check_managed_guards`, over `read_dispatch_commands` at `tools/settings-merge.py@30b0e0c5:1032`. The readers are `check_guards` at `tools/check-wiring.sh@a84aa35a:1428` and `print_guard_state` in `tools/govkit/govkit.py@7f9c431f`.

**What is wrong.** `read_dispatch_commands` iterates a group's `hooks` without checking that it is a list. `check_managed_guards` catches only `ValueError`. A managed file holding `"hooks": 5` inside a group therefore raises `TypeError`, and Python exits 1. Exit 1 is also the verb's normal answer when it printed some `UNWIRED` lines. `check_guards` counts a failure only above 1 and drops the traceback lines, and `print_guard_state` accepts 0 or 1 and reads only stdout.

**Consequence.** On a machine that chose `install.guards = "managed"` and has a damaged file, check-wiring counts nothing unwired and `update` stays silent, though no guard was graded. Unit 24 S6 says every guard then reads `UNWIRED`. Any other crash in the verb is hidden the same way. It is contained to such a machine and loses only a diagnostic.

**Fix (judged SOUND by the skeptic).**

- In `read_dispatch_commands`, iterate `g["hooks"]` only when it is a list, and report a group whose `hooks` is not a list as unreadable.
- In `check_managed_guards`, treat `AttributeError` and `TypeError` as `broken`, so that each guard prints `UNWIRED`.
- In both readers, treat exit 1 with no `UNWIRED` line as not graded: count one UNWIRED in `check_guards`, and print the `not read` line in `print_guard_state`.
- Add an arm to `check_guard_arms` that plants `"hooks": 5` inside a managed group and expects every guard to read `UNWIRED`.

**Left shift.** The arm runs in the leg `settings-merge selftest`. A stub that exits 1 and prints nothing, in the leg `check-wiring self-test`, holds the reader's half. The class is `swallowed-delegate-reads-as-clean`.

### L1 · LOW · Six refusals of `check_version_line` have no arm

**Findings:** 14 (low). The finder graded it medium. The skeptic's low is binding, because every refusal is written correctly and only coverage is missing.
**Where:** `tools/govkit/govkit.py@7f9c431f:16090`.

**What is wrong.** This build moved the version-line rules out of `selfcheck` into `check_version_line`. Only two of its messages are asserted anywhere: `matches 0 lines` and `holds no dotted number`. Nothing drives a missing `version_from`, a `none` with an empty reason, a missing `file` or `pattern`, a named file that does not exist, a pattern that is no regular expression, or a constant the kit's own rules do not land. Five of these gaps were carried over from the old code. The regular-expression refusal and the early return for a kit that is not installable are new.

**Consequence.** The leg `kit version (one check)` is now the only gate on these claims. If the early return or the broad `except Exception` swallowed the last rule, a kit could ship without the constant its adopters pin against.

**Fix (judged SOUND by the skeptic).** Add an in-process table arm to `selftest.py` beside `check_version_exemption`, with one planted descriptor per refusal asserting its message. Include the constant that is not landed, and the same descriptor with the file landed as the clean control.

**Left shift.** The arm runs in the leg `govkit selftest`. The class is `refusal-branch-with-no-arm`.

### L2 · LOW · Two branches of `check_guards` have no arm

**Findings:** 15 (low).
**Where:** `tools/check-wiring.sh@a84aa35a:1428`, and the note at `tools/check-wiring.sh@a84aa35a:1414`.

**What is wrong.** No test drives the fail-closed branch, where `settings-merge.py --check-guards` exits above 1 and the guards were not graded. No test drives the note for a `settings-merge.py` older than that verb. The present arms cover only silent, note, ok and one `UNWIRED` line.

**Consequence.** The exit is read correctly today. If it were read wrongly, a crashed check would pass as clean and the suite would stay green.

**Fix (judged SOUND by the skeptic).** In the same fixture, replace the copied `settings-merge.py` with a stub that mentions `--check-guards` and exits 2 on that verb. Expect the `NOT graded` line and exit 1. Then use a stub without the word, and expect the `older than` note with the exit unchanged. The stubs must answer every other verb normally: a stub that exits 2 on all of them also reds the packs arm, so the exit alone proves nothing and the `NOT graded` line is what tells them apart.

**Left shift.** The arms run in the leg `check-wiring self-test`. The class is `refusal-branch-with-no-arm`.

### L3 · LOW · The tally's rollback warning has no arm

**Findings:** 16 (low).
**Where:** `tools/govkit/govkit.py@7f9c431f:14767`.

**What is wrong.** The composition tally adds `read before <kits> went back, so run the update again to see what stands` when a kit was rolled back after the report was read. The one check on the tally uses a kit whose `[check]` is `none`, so nothing is rolled back there. The `rb` fixture does roll back, but it prints no composition line.

**Consequence.** The clause works today. If it is lost, an update that rolled the charter's kit back prints counts of a composition that no longer stands, and nothing says so.

**Fix (judged SOUND by the skeptic).** Extend the `rb` fixture of `check_update_safety` so that its regenerate prints one composition line. Assert that the tally line ends with the clause naming `demo`.

**Left shift.** The leg `govkit selftest` holds the arm. See it red with the clause removed.

## What to build together

- **H4 with H5.** Both read the same branch of `_cmd_update`. Put the count of unattributed rows in `run` once, and let the offer's report and the closing word both read it.
- **M2 with M3.** Both concern the `codex-retrust` row. M3 writes it earlier, and M2 is what keeps it across an `apply`.
- **M6 with L2.** Both change what `check_guards` does with the exit of `--check-guards`, and one stub serves both arms.
- **H1, M1 and M6** all add arms to `check_guard_arms` in `tools/settings-merge.py`.

review-shape kind=diff-review round=1 intensity=full coverage=skip at=synth raw=18 confirmed=18 refuted=0 merged=0 unverified=0 blocker=1 high=6 medium=8 low=3 agents=11 out-tokens=154011 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=7 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/govkit/govkit.py@7f9c431f:7275 | high | high | confirmed | I re-ran the probe with the policy read stubbed to `managed` and the variable naming gov-guards.json. `derive_settings_target` answered ('managed', that path), and `derive_settings_targets` answered [('claude-code', that same path)]. `run_fragment_merges` only checks that the declared file exists, then runs `settings-merge.py <path> --fragment ...`. `run()` has no managed-target check and renders with `onFailure` when `runtime.hook-failure` is closed. Spec 24 S3 allows the variable to name the managed file, while the code comment and help/managed-guards.md say only `--install-guards` writes it. The help tells an operator to unset the variable where it names a project file, not where it names the managed one. The managed meaning of the variable is new in this diff. The path is narrow: the variable must be kept set and the run needs write rights on that file. The fix is unsound because spec 24 S5 and deviation 1202 keep `GOV_SETTINGS_JSON` valid for a project whose own settings sit outside the tree, under `managed` too. For such a project `derive_settings_target` returns that project file, so the path-equality clause refuses every ordinary merge. Ignoring the variable in govkit would wire `.claude/settings.json` instead of the real file. | unsound | - | class:invariant-held-on-one-admission-path |
| 2 | security | tools/settings-merge.py@30b0e0c5:975 | high | medium | confirmed | I re-ran the probe with a `refuse` fragment whose hook_path is `../angry-blackburn-eca782/tools/settings-merge.py`. `derive_guard_rows` returned the row `node "${CLAUDE_PROJECT_DIR}/../angry-blackburn-eca782/tools/settings-merge.py"` with nothing skipped. `load_fragment` only demands a non-empty string, and `resolve_owned_hook` returns the path ungraded when no owned row joins. In dispatch.js, `COMMAND_RE` accepts `..`, and `checkRowHeld` does `path.join(root, m[2])` and an existence test with no containment, so a sibling checkout holds the row. That contradicts help/managed-guards.md, which says the guards run as the opened repository holds them. I grade it medium because the operator must run `--install-guards` as administrator from the hostile repository, whose own settings-merge.py already runs in that act. The path also works only where the checkouts' relative placement matches. The fix closes both the writer and the reader; `checkRowHeld` is called only for guard-table rows, so project packs are unaffected. | sound | - | class:invariant-held-on-one-admission-path |
| 3 | correctness | tools/govkit/steps/receipt_schema_5.py@ee1d4be8:79 | high | high | confirmed | I re-ran `cmd_down` in process. With steps [schema-4, schema-5, memory-tree/legacy-files-to-ledger] all applied it returns exit 1, `run their downs first`; with the last two swapped it returns 0. `set_step_state` always moves a row to the end. `derive_pending_steps` makes a newly claimed kit's older steps pending after schema 5 is reached, so that order arises in normal use. `derive_reverse_steps` over such a receipt to origin/main returned only backlog-shards-to-builds and receipt-schema-5, so the older row is never downed first and the rollback stops every time. The file is absent at the base. The fix is unsound because `not declared at all` would also hold retired ids. `playbook/adopter-rules-to-overlay` is retired and no longer declared. With its applied row ahead of schema 5's, today's down exits 0; through the declared-order branch it exits 1. So the fix would block rollback for every target that recorded a since-retired step, which `derive_reverse_steps` deliberately lets pass. | unsound | - | class:two-answers-to-one-question |
| 4 | correctness | tools/govkit/govkit.py@7f9c431f:8996 | high | high | confirmed | `needed_answers` puts `memory_root` in `derived`, and over every installable kit it returned only gate_file, manifest_path, preset and user_skills. `cmd_intake` writes `[f'{k} = ...' for k in need]` plus prefix, so any other answer is dropped with no line naming it; the only trace is a count of answers recorded. `target_context` then does `ctx.setdefault('memory_root', 'memory')`, so memory-tree's `{memory_root}/...` files land under `memory/`. A repeat of the same command is refused by the `moved` check. The drop inside `intake` is unchanged from the base. `cmd_install` is new in this diff: it lands files in the same pass with no chance to review deploy.toml, and help/install.md promises `Your answers go into .governance/deploy.toml`. So the diff made the wrong landing reachable. The fix is unsound as worded because it refuses `memory_root` where no selected descriptor names it. The selftest fixture `build_graded_target` passes `--answer memory_root=memory` with run-gates and pytest-parallel-guardrails, whose descriptors do not name it, so its intake would refuse and the fixture would lose its deploy.toml. | unsound | - | new:supplied-input-dropped-without-a-word |
| 5 | correctness | tools/govkit/govkit.py@7f9c431f:9507 | medium | medium | confirmed | _carried_orders (tools/govkit/govkit.py@7f9c431f:9503-9512) keeps only four sorts of row: rows of a carried kit, `attended`, `install` when not one_pass, and keyless `hole`. codex_targets.write_retrust_order writes kind `codex-retrust` with no `kit` key, so no arm matches it. The final receipt at 9970 is `orders + _carried_orders`, and the only caller of write_retrust_order in the engine is update (14899), so apply never writes the row again. derive_walk_words counts that kind as open and attend walks it, so the row is lost. The effect is contained: apply does reprint one trust line per wired Codex hook (9692-9693), but the durable open row and the `attended` word are gone. Carrying the kind duplicates nothing, because apply writes no such row itself. | sound | - | class:two-answers-to-one-question |
| 6 | correctness | tools/govkit/govkit.py@7f9c431f:12723 | medium | medium | confirmed | _codex_before (12723) comes from read_hook_hashes, which returns the receipt rows' sha256. write_install_receipt at 13839 persists the rows the write loop stamped before the step walk, and the retrust order is only derived at 14896. A death in between leaves the new hashes on disk with no order. The resumed run then has before equal to after, and derive_retrust returns []. The window covers the step walk, the regenerates, the wiring and the verify pass. The fix rests on a false premise: the row id is a hash of the whole hook SET (derive_row_id(['a']) and derive_row_id(['a','b']) gave different ids when I ran them). If later wiring or a verify-pass rollback (14492, after the persist) changes the set, the early row is not replaced. It stays open as a duplicate, or as an order for a hook that was put back. | unsound | - | new:second-step-guarded-by-what-the-first-changed |
| 7 | seams | tools/govkit/offer.py@1b62c1b1:236 | high | high | confirmed | A grep for gov_commit in offer.py finds nothing, while write_offer_report writes the field. The branch at 14952-14963 withholds the stamp for unattributed rows, adds no finding and returns the clean exit. I ran derive_offer_disposition on exit 0, no findings and gov_commit OLD, and it returned `update`. write_offer_order then says `This branch is the update of your kits to <release>` and names no withheld stamp, and write_offer_branch commits the receipt still at the old commit. WIRE-INTO-PROJECT.md calls partial attribution the normal state of a hand-vendored tree, so the state is reachable. The offer mode is new in this build. The fix works provided the unattributed count reaches the order as proposed; without it, the `order` text would fall back to `upgrade steps wait for you`. | sound | - | class:degradation-known-but-unreported |
| 8 | seams | tools/govkit/govkit.py@7f9c431f:14953 | high | high | confirmed | The unattributed branch (14952-14963) only prints, writes the receipt and returns. It sets nothing in `run` and adds no finding. Running derive_walk_words on status 0, no findings and an unstopped walk returned ['applied']. help/install.md:50 defines that word as `everything ran and nothing is owed` with the action `commit`. In fact gov_commit did not move, the rows were skipped, and a --re-adopt --pin is owed. The withheld stamp existed at the base, but the closing word that misreports it is new in this build. An earlier line of the output does state the withheld stamp, so the run contradicts itself rather than being silent. Reporting the state through read_unsaid fits the existing design, where a state no word covers is printed in the word's place. | sound | - | class:degradation-known-but-unreported |
| 9 | seams | tools/govkit/govkit.py@7f9c431f:7409 | high | high | confirmed | Read at 277876b476. run_fragment_merges prints 'landed UNWIRED' or 'REFUSED by settings-merge' and returns {}. The loop over targets[1:] prints 'REFUSED for <harness>' and still returns `added`. _cmd_apply (9687) discards the return, and update only keeps it as _wired_new. Neither path sets a finding, an order or a `run` key. derive_walk_words (kit_walk.py) reads only walk, orders, lost, held, targetless and status, so nothing about failed wiring can reach the closing word. The base printed the same lines, but the 'outcome: applied' word and the second-harness loop are new in this diff. One example is narrower than claimed: a `.claude/settings.json` holding `{` also makes the settings-merge kit's own adopter exit 2. Its accepted-stop probe requires spawn-guard.js to be absent, so with the roles kit installed that is a finding. An unparseable `.codex/hooks.json` has no such second reader (codex_targets.read_hook_commands prints one line and returns []), and nor does a harness set that resolves to no settings target. Hence a narrow path and high. The fix covers `update` and `install` but leaves the plain `apply` verb, which runs the same call, silent. | instance | - | class:swallowed-delegate-reads-as-clean |
| 10 | seams | tools/govkit/govkit.py@7f9c431f:9507 | medium | medium | confirmed | The _carried_orders predicate (govkit.py 9503-9511) admits a row whose kit is in _carried_kits, kind 'attended', kind 'install' when not one_pass, or a keyless 'hole'. write_retrust_order builds {kind: 'codex-retrust', id, path, argv, hooks, state} with no `kit`, so no clause matches. RECEIPT then writes `orders + _carried_orders`, which drops the row. derive_walk_words and read_attended_rows both treat trust.ROW_KIND as waiting for the owner, so the closing word and `attend` lose it. apply does print a trust line for each Codex hook, so the owner is not wholly uninformed, but the durable order is gone. That contains the effect. The predicate line is new in this diff (DEPL-dShippedRelease-17 S4). Carrying open rows of that kind from one shared tuple of owner-waiting kinds cures the class. | sound | - | class:two-answers-to-one-question |
| 11 | verification | tools/govkit/registry.toml@cb116872:1266 | medium | medium | confirmed | registry.toml guards 'govkit acceptance matrix' on govkit/, playbook/, check-microformats.sh, check-line-length.sh and .lexicon.conf only. matrix.py main() is the only place that runs all of MINT_CASES without a flag, and the unguarded 'mint descriptors' leg passes `--case mint-descriptors`. check_mint_descriptors resolves tokens and never reads `applies`; only check_unrendered_stops reads the registry's real `applies` rows. The govkit selftest's `applies` arm uses a synthetic kit 'vk'. So a kit.toml edit in memory-tree or roles that adds `applies = "regenerate"` selects no leg that grades it on a scoped bar. run-gates.sh and pre-push confirm that a scoped push is allowed within a lag bound of 10 landings, and remote CI runs GATE_FULL, so detection is delayed rather than absent. The first fix option moves only the `applies` row and leaves the other mint cases' subjects unwatched. | instance | - | class:held-suite-guard-misses-a-sibling-kit |
| 12 | verification | tools/settings-merge.py@30b0e0c5:779 | medium | medium | confirmed | I re-ran the probe on the settings-merge.py blob at 277876b476. Two render_dispatch_entries calls over one Stop pack with rel 'k/rt/dispatch.js' leave 1 entry as shipped, and 2 with the second marker cut. The diff shows the second marker is new. Its fixtures home the kit at RUNTIME_HOME (check_table_root, check_guard_arms). The one direct call with another path, 'k/dispatch.js' at line 1688, renders once over an empty object. The 'k/rt/dispatch.js' row at 1986 drives --resolve-legacy only. So no arm there reds when the marker is lost. The shipped behaviour is correct, so this is a contained test gap. The proposed arm, render twice then unwire at a home not named runtime, fails without the marker. | sound | - | class:filter-term-no-fixture-reaches |
| 13 | verification | tools/govkit/govkit.py@7f9c431f:7427 | medium | medium | confirmed | Read tools/govkit/govkit.py@7f9c431f:7422-7428. The loop over targets[1:] prints either `wired for` or `REFUSED for` and does nothing else on failure: the function has no report object and returns only `added`, and the apply caller at 9687 ignores the return value, so the exit is unaffected. Neither base bafb40d4 nor main's tip 391f0ab1 holds `targets[1:]`, so this build added the loop. `REFUSED for` occurs only at the engine line. In codex_targets.py the two-harness case plants valid JSON in both files, and the malformed `{` is written after the install and read only by derive_codex_hooks. By source, settings-merge exits 2 on malformed settings. One correction: apply also calls derive_codex_hooks, which prints `not read` for that file, so there are two printed traces, but still no finding and no exit. The fix covers only the later harnesses. The first harness's REFUSED branch at 7405-7410 has the same print-only outcome and no arm that I could find. | instance | - | class:refusal-branch-with-no-arm |
| 14 | verification | tools/govkit/govkit.py@7f9c431f:16090 | medium | low | confirmed | check_version_line (tools/govkit/govkit.py@7f9c431f:16050-16090) does not exist at the base or at 391f0ab1. A grep of tools at 277876b476 finds test assertions only for `matches 0 lines` (tools/govkit/selftest.py@de9bd2e6:1381) and `holds no dotted number` (1989). The other six messages appear on the engine line alone. The old selfcheck arm 5 at the base raised five of these messages, and I found no arm for them in its selftest either, so that part of the gap was carried over. The regular-expression refusal and the `installable` early return ahead of the not-landed rule are new in this diff and have no arm, so the finding stands on those. Read from source, every refusal is written correctly. I did not re-run the finder's six-descriptor probe. This is a coverage gap with no wrong behaviour today, so I grade it low. | sound | - | class:refusal-branch-with-no-arm |
| 15 | verification | tools/check-wiring.sh@a84aa35a:1428 | low | low | confirmed | check_guards (tools/check-wiring.sh@a84aa35a:1408-1432) is absent at the base and at 391f0ab1, so it is new here. Its `rc > 1` branch (1428-1431) and its `is older than its --check-guards verb` note (1413-1416) appear in no test. The DEPL24 AC7 block in check-wiring.test.sh drives only silent, note, ok and one UNWIRED line. The code reads rc correctly today, so only coverage is missing. The proposed fix pins both messages. One caution: a stub that exits 2 on every verb also reds the packs arm through `--resolve-foreign` (line 1208), so the exit-1 assertion proves nothing by itself and the NOT graded line is what discriminates. The stubs should answer the other verbs normally. | sound | - | class:refusal-branch-with-no-arm |
| 16 | verification | tools/govkit/govkit.py@7f9c431f:14767 | low | low | confirmed | tools/govkit/govkit.py@7f9c431f:14767-14768 is the only occurrence of `went back, so` in tools, and it is absent at the base and at 391f0ab1, so this build added it. The only assertion on the tally is tools/govkit/selftest.py@de9bd2e6:3628-3630 (`dSR-29 S7`). Its kit_cp declares `[check] none`, so _rolled_kits stays empty and the clause never prints. The rb fixture does roll back, but its gen.sh prints no composition line, so _rr_composition is empty and the clause is suppressed there too. The clause works as written, since _rolled_kits is filled at 14355 before the tally, so this is a missing arm on an advisory line. The fix works: making rb's regenerate print one composition line satisfies both conditions with kit id `demo`. | sound | - | gate:govkit selftest |
| 17 | intent | tools/govkit/offer.py@1b62c1b1:244 | blocker | blocker | confirmed | Reproduced. In a scratch clone I set `rows = "evil:read"` in tools/playbook/namespaces.toml and committed a tools/playbook/evil.py that writes a canary file. I then ran offer.py's own REPORT_PROGRAM, with this repo's playbook kit and `python -I`, against that clone. It exited 0, printed a normal report, and the canary file had been written. The code agrees: read_kind_source takes the registry from the tree under check and passes registry.parent to load_extractors, and resolve_extractor_module prefers `<module>.py` in that directory, which is then exec_module'd. run_offer calls read_offer_composition for every `update` disposition. An adopter-edited registry row that gov did not move grades `patched` in VERDICT_GRID, so it is kept. I ran the report program directly rather than a full offer end to end. overlay_rows held the loader call at the base, but offer.py is new in this diff, so the diff makes the exec reachable from gov's side. Offer.py's own header says nothing the adopter's tree holds is run, and the target is hostile data under the security model. The existing canary kinds plant nothing in the namespace registry. Fix: limiting `rows` to the values gov's registry holds and resolving modules only under gov's kit closes the class. Pinning the directory alone would not, since a module name can carry a path, but the proposal also includes the value limit. | sound | foreign-code-runs-on-the-ambient-credential | class:foreign-code-runs-on-the-ambient-credential |
| 18 | intent | tools/settings-merge.py@30b0e0c5:1083 | medium | medium | confirmed | Reproduced. check_managed_guards over {"hooks":{"PreToolUse":[{"matcher":"*","hooks":5}]}} raised TypeError: 'int' object is not iterable and printed no guard line. The two sibling malformations I tried (hooks a list, an event not a list) correctly printed UNWIRED for all 18 guards. render_dispatch_entries keeps a group whose `hooks` is no list, then read_dispatch_commands iterates it; check_managed_guards and main catch only ValueError, so python exits 1. check_guards in check-wiring.sh counts a failure only for rc greater than 1, and its case drops the traceback lines. print_guard_state in govkit.py prints only stdout lines or an exit outside (0, 1). So both readers stay silent, against unit 24 S6. The verb is absent at the base, so this diff introduced it. The effect is contained to a machine opted into `managed` with a damaged settings file, and it only loses a diagnostic. Fix: the list check in read_dispatch_commands also covers the second, unguarded call inside the per-guard loop, and the exit-1-with-no-UNWIRED rule in both readers catches any other crash. | sound | swallowed-delegate-reads-as-clean | class:swallowed-delegate-reads-as-clean |
