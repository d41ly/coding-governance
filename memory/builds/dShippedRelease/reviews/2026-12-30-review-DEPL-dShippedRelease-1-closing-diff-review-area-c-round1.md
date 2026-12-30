**Serves:** diff-review DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145
**Caused-by:** DEPL-dShippedRelease-1

# Closing diff review, round 1, area C (releases, integrations, gates, policy and help): dShippedRelease

Tier-2 · 2026-12-30 · on `branch/angry-blackburn-eca782` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). Round 1 of this build is run as three area reviews over one range. This one covers `tools/integrations`, `tools/run-gates`, `tools/policy`, `tools/memory-tree`, `tools/workflows`, `tools/drift-audit`, `tools/lexicon`, `tools/process-monitor`, `tools/runlog`, `tools/codebase-map`, `tools/gate-lint`, `tools/branch-reconcile`, `tools/gate-legs.json`, `tools/check-spec-tokens.py`, `tools/check-spec-tokens.test.sh`, `help` and `.github`, plus a seam where another path breaks one of these. The range also holds merges of `main`, whose content other builds reviewed. The build's own change alone is `git diff 391f0ab173d9c51f362e10cfe0e000cf2dc64048...277876b47669bf486a396fb5bd89108355e7fb5e` over those paths. Every line reference below is pinned to its blob at the reviewed sha `277876b4`.

**Reviewed range:** `bafb40d45d5be4dfc1e8d1bc1501e3119e468a4f...277876b47669bf486a396fb5bd89108355e7fb5e`. **ROUND 1.**

## Verdict: BLOCKED

One confirmed finding is a blocker. B1 lets the imported-CI leg pass the merge bar on an older commit's green while the pushed commit's own run is still going or never started. The 24 confirmed findings form 20 items: 1 BLOCKER, 7 HIGH, 8 MEDIUM and 4 LOW. B1, H2 and H3 are three ways for one reader, `ci_import.py`, to report a green that nobody observed for the commit. H1 and H4 are two ways for a credential to reach a log. This verdict covers area C alone. The other two area reviews hold their own.

## Review shape

Intensity **full** · raw **26** · confirmed **24** · refuted **0** · merged **2** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 4 | 3 | 0 | 1 | 0 | 0 | 1.00 |
| correctness | yes | 4 | 3 | 0 | 1 | 0 | 0 | 1.00 |
| seams | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 8 | 8 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |

**Tally by item:** 1 BLOCKER, 7 HIGH, 8 MEDIUM, 4 LOW, 20 items. **Tally by raw confirmed finding:** 1 blocker, 9 high, 10 medium, 4 low, 24 findings. The two differ because H2 holds findings 3 and 23, H4 holds findings 4, 7 and 24, and M2 holds findings 12 and 25. Every finding keeps its binding grade, so finding 4 stays medium inside the HIGH item H4. The skeptics regraded three findings: 1 from blocker to high, and 7 and 8 from medium to high.

**Run integrity.** Lenses: 5/5 returned, 0 died. Skeptic batches: 5/5 returned, 0 died. Contradictory verdicts demoted to unverified: 0. Orphaned duplicate refutations demoted to unverified: 0. Duplicate refutations counted as merged confirmations: 2. Spurious verdicts discarded: 0. Duplicates: 0. Unverified findings: 0 answered uncertain, 0 with no usable verdict. The two merged ones are findings 2 and 6, which the appendix marks `refuted` as duplicates of findings 5 and 1. Nothing was lost, so the run is complete over the paths it was given.

**Fixes on confirmed findings.** 13 judged sound, 2 judged unsound, 9 judged instance-only (curing the cited instance and leaving its class standing), 0 with none proposed, 0 not judged. Severity: 0 ungraded by the skeptic, 3 regraded by it.

**Inputs.** 1 spec document was supplied as `specs`. The checklist held 211 items from `--for-diff bafb40d45d5be4dfc1e8d1bc1501e3119e468a4f..277876b47669bf486a396fb5bd89108355e7fb5e`, each given to one lens: security 43, correctness 42, seams 42, verification 42, intent 42. By design: the caller's `byDesign` and 3 invariants from the checklist. Lens notes were supplied for all five lenses. No refuted finding and no same-address pair was shown, so there is no twin to flag.

## Findings

| item | severity | findings | where | in one line |
|---|---|---|---|---|
| B1 | BLOCKER | 5 | `tools/integrations/ci_import.py` | an unfinished run at HEAD is skipped and an older green passes the bar |
| H1 | HIGH | 1 | `tools/integrations/ci_import.py`, `tools/run-gates/remote_verdict.py` | a token in the git remote URL is printed into the leg's log |
| H2 | HIGH | 3, 23 | `tools/integrations/ci_import.py` | another job's success is read as the imported job's |
| H3 | HIGH | 8 | `tools/integrations/ci_import.py` | the first page of runs is read as all of them |
| H4 | HIGH | 4, 7, 24 | `tools/integrations/adapters.py` | a failing adapter probe is printed unredacted |
| H5 | HIGH | 9 | `tools/integrations/ci/gov-bar.template.yml` | the emitted workflow is always red under `strict` |
| H6 | HIGH | 10 | `help/release.md`, `tools/integrations/adapters.py` | registering a verify adapter means editing a kit-owned file |
| H7 | HIGH | 22 | `help/release.md`, `tools/runtime/points.toml` | the promised daily release tick cannot run on the node tick |
| M1 | MEDIUM | 11 | `tools/run-gates/platform_matrix.py` | two readers of one pin need two different values |
| M2 | MEDIUM | 12, 25 | `help/platforms.md` | the page says `bar` refuses every release, which is false |
| M3 | MEDIUM | 14 | `tools/integrations/release.py` | the lease fence on writing a release record has no case |
| M4 | MEDIUM | 15 | `tools/integrations/adapters.py` | the limit on which secret an adapter sees has no case |
| M5 | MEDIUM | 16 | `tools/integrations/adapters.py` | most header refusals and the `new` verb have no case |
| M6 | MEDIUM | 17 | `tools/integrations/kit.toml` | the guard of `emitted ci self-test` misses the files it compares |
| M7 | MEDIUM | 18 | `tools/integrations/kit.toml` | the guard of `integrations release` misses most of what it drives |
| M8 | MEDIUM | 19 | `tools/run-gates/run-held-wsl.sh` | no suite runs any mode of the script |
| L1 | LOW | 13 | `tools/run-gates/kit.toml` | a policy key the kit reads is not declared |
| L2 | LOW | 20 | `tools/run-gates/kit_wiring.py` | the commit-time mode passes on an unknown kit id, with no case |
| L3 | LOW | 21 | `tools/integrations/release_fixture.py` | the documented negative control is never run |
| L4 | LOW | 26 | `help/runtime.md` | the page counts four cadence items where five ship |

### B1 · BLOCKER · The imported-CI leg passes on an older commit's green while HEAD's own run is unfinished or never started

**Findings:** 5 (blocker).
**Where:** `tools/integrations/ci_import.py@395cb586:507`, in `read_job_conclusion`, called by `read_walk`.

**What is wrong.** When a run's job list holds no row with the imported job's name, the function skips that run (`if not ends: continue`). It never reads the run's own `status` or `conclusion`. `read_walk` then goes back to the parent commit and returns what it finds there. GitHub lists no row for a job still waiting on `needs:`, for a run that was just queued, or for a run that ended `startup_failure`.

**Consequence.** The merge bar's leg exits 0 on another commit's verdict. The skeptic reproduced it with a green run at the parent. HEAD in progress with only `build` listed, HEAD queued with no jobs, and HEAD ended `startup_failure` each returned GREEN, 1 behind. Two pushes in a row, or a broken workflow file, reach this in ordinary use. `help/ci-import.md@d8c01841:96` promises NONE until the run of the last push has ended, and spec 19 says the same. The sibling reader `read_remote_verdict` does check the status.

**Fix (judged SOUND by the skeptic).** Look at the run before walking on, wherever no row carries the job's name.

- Where the run's status is not `completed`, return NONE and name the run as not ended.
- Where it completed `startup_failure`, `failure`, `cancelled` or `timed_out` and lists no such job, return RED or NONE.
- Go on to the parent only for a completed run in which the job was really skipped or is no part of the run.

**Left shift.** Add three cases to the leg `ci import fixtures`: in progress with only a sibling job, queued with no jobs, and `startup_failure`. See each red first. The class is new, `partial-listing-read-as-complete`: a list that is cut off or still filling is read as whole, so a missing row is taken for a fact. H3 is its second instance.

### H1 · HIGH · A credential in the git remote URL is printed into the leg's log

**Findings:** 1 (high).
**Where:** `tools/integrations/ci_import.py@395cb586:520`, in `build_host`. The message is built in `read_anchor`, `tools/run-gates/remote_verdict.py@9d777a68:228`.

**What is wrong.** `build_host` passes the raw output of `git remote get-url` to `read_anchor`. That function accepts no user part in the URL, so it raises an error that quotes the whole URL. `run_leg` and `run_probe` print the error through `derive_shown`, which escapes unprintable characters and redacts nothing. `derive_ci_state` in `tools/run-gates/platform_matrix.py@8f96224a:235` prints the same text once a pin is set or trust is `app-only`.

**Consequence.** On a clone whose remote reads `https://x-access-token:<token>@github.com/...`, every bar run writes the live token into the leg's log and the run record. Such remotes are common on CI runners. The skeptic reproduced it for `leg` and `probe`. The grade is high and not blocker because only a clone with a credential in its remote URL is exposed.

**Fix (judged SOUND by the skeptic).**

- In `read_anchor`, never echo the URL. Say only that the remote is no github.com repository address, or that it holds user information, as `receipt_fields.check_release_field` does.
- Pass every such error through `redaction.render_redacted` in `print_said`, in `run_probe`'s stderr line and in `platform_matrix.print_platform`.
- Raise the remote ladder's own refusal separately. Line 520 also sends that reason through `read_anchor`, so removing the URL alone would lose it.

**Left shift.** Add a `secret` case to the leg `ci import fixtures` whose remote URL carries a token. Check that no output of `leg`, `probe` or `platform_matrix verify` holds it. The class is on the checklist: `invariant-held-on-one-admission-path`.

### H2 · HIGH · Another job's success is read as the imported job's

**Findings:** 3 (high), 23 (high).
**Where:** `tools/integrations/ci_import.py@395cb586:505`, in `read_job_conclusion`.

**What is wrong.** The function takes as the imported job's matrix legs every job whose name starts with the imported name and ` (`. It never checks that the job has a matrix. Skipped entries are then dropped.

**Consequence.** Where the job `test` was skipped and a different job named `test (docs only)` succeeded, the leg reads GREEN. The imported job never ran, and the bar passes on a verdict nobody observed for it. The reverse holds too: an unrelated failing job reds the leg. Two skeptics reproduced it. It needs a second job with such a name beside a skipped or absent real job, so the path is narrow. The workflow file is declared untrusted text, and `check` reports nothing.

**Fix.** The finder's fix in finding 3 was judged INSTANCE-ONLY: it compares sibling names as plain text, so it cures the cited instance alone. The fix in finding 23 was judged sound, and the class-level fix from finding 3 contains it:

- Accept the ` (` form only where the job's block at that sha declares `strategy.matrix`.
- Treat a sibling as ambiguous where its display name could equal the imported name or begin with that name and ` (`. Read each `${{ }}` in a sibling's name as a wildcard and not as literal text.
- Answer DEAD PROBE for an ambiguous job in the leg, and have `derive_skip` refuse the import, so `plan` skips it with a reason.

**Left shift.** Add two cases to the leg `ci import fixtures`: the skipped job beside a differently declared `test (docs only)` success, and a sibling whose name is an expression. Neither may read GREEN. The class is `name-search-resolves-a-namesake`.

### H3 · HIGH · The first page of runs is read as the whole list

**Findings:** 8 (high).
**Where:** `tools/integrations/ci_import.py@395cb586:487`, in `read_job_runs`.

**What is wrong.** The function asks for 100 runs, takes the rows and drops the host's `total_count`. The docstring of `read_listing` promises an error where the host holds more than it lists, but only the jobs read compares the two. The request names no event, so pull request and schedule runs fill the page as well.

**Consequence.** Take a commit with more than 100 later runs of the workflow, for example from a frequent schedule that skips the imported job. The push run that judged the commit is off the page. The walk goes to an older commit and can return its GREEN while HEAD's own run was RED. The skeptic confirmed that a host with 101 runs that lists only 100 raises nothing.

**Fix (judged SOUND by the skeptic).** Page until `total_count` rows are read, or raise a DeadProbe where the two numbers differ, as the jobs read does. Filtering the request by event would shorten the list too. Correct the docstring of `read_listing`.

**Left shift.** Add a case with a total above its rows to the leg `ci import fixtures`. The class is `partial-listing-read-as-complete`, named under B1.

### H4 · HIGH · A failing adapter probe is printed unredacted

**Findings:** 4 (medium), 7 (high), 24 (high).
**Where:** `tools/integrations/adapters.py@1bada363:228`, in `check_adapter_probe`, printed through `tools/integrations/release.py@a86e5f7c:603`.

**What is wrong.** `check_adapter_probe` returns the last stderr line of the adapter's probe as it is. `run_release_pick` raises that text and `run_over_environments` prints it. The two sibling paths over the same adapters, `run_engine_verb` (line 432) and `run_verify_adapter` (line 797), both redact.

**Consequence.** The probe runs with the adapter's own `GOV_SECRET_*` value in its environment. A probe that fails and echoes its request header or URL puts the credential in the tick's output, which is kept in `release/slot-<sha>.log`. This repeats on every tick while the service is down. Three skeptic runs returned the planted token whole. The shipped `compose-systemd` engine redacts its own stderr, so the exposure is through a project's own adapter.

**Fix (judged SOUND by the skeptic, in all three findings).** Redact inside `check_adapter_probe`, by passing its text through `redaction.render_redacted`. That covers every caller. `redaction.py` is in the runtime kit, which `adapters.py` already has on its import path.

**Left shift.** Add a case to the leg `integrations release` with a verify adapter whose probe prints a planted token to stderr and exits 1. Assert that the token is absent from the `tick` output. The class is `invariant-held-on-one-admission-path`.

### H5 · HIGH · The emitted workflow is always red where `currency.on-behind` is `red`, as `strict` sets it

**Findings:** 9 (high).
**Where:** `tools/integrations/ci/gov-bar.template.yml@11eab805:42`.

**What is wrong.** The emitted workflow runs the whole bar in a fresh clone and never runs `check_currency.py measure`. The shipped leg `currency (releases behind gov)` reads only a record kept in that clone's own git directory. A fresh clone has none, so with `currency.on-behind = "red"` the leg prints `RED · dead probe` and exits 1.

**Consequence.** The preset `strict` sets both `currency.on-behind = "red"` and `platforms.verify = "ci"`. Every `bar-<platform>` job is then red for a reason unrelated to the commit, and `platform_matrix.py verify` reads every platform as red for good. The project cannot repair it, because the next render replaces any edit to the workflow. The WSL mirror that `run-held-wsl.sh --bar` uses is a separate clone and reaches the same red.

**Fix.** The finder's fix was REJECTED. The skeptic's corrected fix:

- Add a record-only form to `check_currency.py`, for example `measure --record-only`. It writes the record and prints its line, and never raises an owner item.
- Run it before the merge bar in `gov-bar.template.yml`, and in `run_half` for the `bar` kind.
- Skip it where the file is absent, and never let its exit end the job. The currency leg grades the record.

**Left shift.** Prove it in a fresh clone twice, as cases of the leg `emitted ci self-test`. With `on-behind = red` the leg is graded. With `on-behind = owner-item` and the install over the bound, no item is raised and the bar still runs. The class is `procedure-omits-a-step-its-gate-demands`.

### H6 · HIGH · Registering the verify adapter a release needs means editing a kit-owned file

**Findings:** 10 (high).
**Where:** `help/release.md@49dac8f7:34`. The writer is `adapters.py new` in `tools/integrations/adapters.py@1bada363`, and the registry is `tools/runtime/points.toml@9ceb925c`.

**What is wrong.** A release refuses without a verify adapter, and gov ships none. The page tells the project to add one with `adapters.py new`, which appends a row to the runtime kit's installed `points.toml`. That file belongs to the kit. `resolve_environment_adapter` reads that file alone, so there is no project-owned place for the row. Imported CI jobs already have one, `.governance/ci-imports.toml`.

**Consequence.** Every project that follows the page turns its own bar red: the leg `receipt sync` finds that `points.toml` no longer matches the receipt. The integrations README says the file is replaced at every update, and after that every release would refuse with no such adapter registered. The skeptic did not run an update, so that second effect is unproven. The red leg alone establishes the finding. The page warns of neither.

**Fix.** The finder's fix was judged INSTANCE-ONLY: it cures the verify and engine rows alone. The skeptic's class-level fix:

- Give adapter rows one project-owned registry, for example `.governance/adapters.toml`, checked against the kit's `[[point]]` rows as `ci-imports` is.
- Make `adapters.py new` write there by default outside gov.
- Make every reader of adapter rows read both files: `adapters.read_header_rows`, `deploy_items.read_point_adapters` and `read_point_names` in `policy.py`. Refuse a name that both files hold.
- Update `help/release.md` and the integrations README.

**Left shift.** Add a case with an installed target that adds a verify row and a release-runner row, passes `check-receipt.py`, takes an update and still resolves both. The class is new, `project-fact-homed-in-a-kit-owned-file`: a project's own setting has no home but a file that an update replaces and the receipt grades.

### H7 · HIGH · The daily release tick the help page promises cannot run on the node tick

**Findings:** 22 (high).
**Where:** `help/release.md@49dac8f7:68` and S13 of spec DEPL-dShippedRelease-15, against `tools/runtime/points.toml@9ceb925c:717`, `tools/runtime/resume-tick.sh@ff3def02:947` and `tools/unattended/unattended.sh@54f2e99a:5196`.

**What is wrong.** The page says the node tick runs one release tick a day, which meets a commit whose first tick never ran. The `release` cadence row takes its host from `run.host`, which defaults to the scheduled node tick. That tick starts `cadence.py tick` with no session id, and the driver refuses every lease without one. The row prints `not taken` and runs nothing. The other four cadence rows use `kits.host`.

**Consequence.** A landing whose release slot died is not promoted. An approval, a retry or a halt the owner answered is not picked up. Both wait until someone runs `release.py tick` by hand. A session-start tick can still run the row, but only on a machine that also has the scheduled task registered. `help/runtime.md` and `help/currency.md` state this limit for their own items, and the release page promises the opposite.

**Fix.** The finder's fix was judged INSTANCE-ONLY: it cures the mechanism and leaves the page's wording false. The skeptic's class-level fix, in one change:

- Give the release row `host-key = "kits.host"`.
- Correct `help/release.md` and S13. The daily tick runs when a session opens. Under `kits.host = "os-scheduler"` it cannot take its lease and runs nothing.

**Left shift.** Add a case that ticks the release row with a session id set and with none, in the leg `integrations release`. The class is `route-names-an-output-its-actor-never-emits`.

### M1 · MEDIUM · Two readers of one pin need two different values

**Findings:** 11 (medium).
**Where:** `tools/run-gates/platform_matrix.py@8f96224a:235`, in `derive_ci_state`.

**What is wrong.** The platform check compares `verdict.remote.pin` with an id derived from `gov-bar.yml`. The `remote-ci` verdict backend compares the same key with an id derived from `remote-ci.yml`. The id covers the path and the content, so the two can never be equal. The one command that prints a pin, `remote_verdict.py pin`, prints the value for `remote-ci.yml` only. The matrix's own case derives the pin inside the fixture, which hides this.

**Consequence.** A project that follows the message and sets the printed id gets `HELD` on every platform. A project that uses both `verdict = "remote-ci"` and `platforms.verify = "ci"` can never satisfy both. With no `remote-ci.yml`, the verb refuses. The result is held or unverified and never a false green, so the effect is contained.

**Fix (judged SOUND by the skeptic).** Let the pin cover each workflow it is read for.

- Either hold one pin per workflow, or have `read_scope_paths` include every declared workflow that exists, in both readers.
- Add `remote_verdict.py pin --workflow <file>`, or have the verb print a line for `gov-bar.yml` too. Name the command in `help/platforms.md`.

**Left shift.** Add a case to the leg `platform matrix` that sets the pin from the shipped verb's own output. The class is `two-guards-one-question-two-answers`.

### M2 · MEDIUM · The platforms page says `bar` refuses every release, which is false

**Findings:** 12 (medium), 25 (medium).
**Where:** `help/platforms.md@58c5b147:33`.

**What is wrong.** The bullet on `bar` says that the platform your bar runs on gets no record of its own, so it reads `unverified` and a release is refused. The table above it says that this machine's own full bar counts. The code follows the table: `derive_own_state` (`tools/run-gates/platform_matrix.py@8f96224a:222`) reads this host's own full-bar verdict for the commit's tree. The sentence was true of unit 26 and was left standing when unit 78 changed the behaviour.

**Consequence.** One page gives two answers. An owner reads a working setting as unusable, or takes a real refusal for normal behaviour.

**Fix.** The finder's fix in finding 12 was REJECTED, because it added a new false statement. The skeptic's corrected text replaces the sentence: "The platform your bar runs on is read from the verdict its own full bar left in this clone for the commit's tree: a green one reads `verified` and a red one `red`. It reads `unverified` where no full bar left one, or where that verdict does not count, for example because it reused earlier leg results." The fix in finding 25 was judged SOUND, and it adds one useful instruction: run the full bar on that commit before the release.

**Left shift.** No leg reads the meaning of prose. The checklist holds the class, `amendment-leaves-its-other-half-standing`: a unit that changes a behaviour searches `help/` for the old statement before its pass commit.

### M3 · MEDIUM · The lease fence on writing a release record has no case that can fail

**Findings:** 14 (medium).
**Where:** `tools/integrations/release.py@a86e5f7c:925`, in `run_release_record`, with sibling fences at lines 456 and 727.

**What is wrong.** A release record may be written only while the lease still stands at the pass's epoch. That check is the only fence before `write_release`, which checks no lease itself. No case runs `item record` as a holder that was taken over, so deleting the check leaves every case green. The fences on the two read-backs are driven only with the lease held.

**Consequence.** The code is correct today. If the fence is lost, a holder that was taken over writes a permanent `verified` record for an environment that another session holds. That record sets the pick floor and the rollback target.

**Fix.** The finder's fix was judged INSTANCE-ONLY: its cases leave the fence at line 727 undriven. The skeptic's class-level fix is three cases in `release_fixture.py`:

- **Record.** Session A picks, promotes and verifies green. B takes the aged lease over from a second clone. A then runs `item record`. Assert the `dropped · the lease moved past epoch` line, no outcome, no exit ref, B's lease still live at its epoch, and A's pass removed.
- **Promote.** In the same world, A runs `promote` where B already promoted the same sha. This covers line 456.
- **Retry.** A's first promote fails unreachable, so a try is owed. B takes the lease over and promotes the same sha. A's `promote` runs again and must not end `done` or `promoted` on B's work. This covers line 727.

**Left shift.** The leg `integrations release` holds the three cases. See each red with its own `check_lease_held` call removed. The class is `refusal-branch-with-no-arm`.

### M4 · MEDIUM · Nothing checks that an adapter sees only its own secret

**Findings:** 15 (medium).
**Where:** `tools/integrations/adapters.py@1bada363:209`, in `run_adapter_argv`.

**What is wrong.** The function promises three things: the adapter's environment holds no `GOV_SECRET_*` value but its own, a run that is cut off gives exit 124, and one that never starts gives 127. No case drives any of them. Every fixture row uses `secret: anonymous`, and none plants a second secret.

**Consequence.** The code is correct today. If the `env=` argument is dropped, every deploy engine, verify adapter and probe inherits every other service's secret, and every suite stays green.

**Fix (judged SOUND by the skeptic).** Add a case, in a `--fixture` of `adapters.py` or in the `dead-probe` case of `compose_systemd.py`.

- Plant `GOV_SECRET_OWN` and `GOV_SECRET_OTHER`, and run a row that prints its own `GOV_SECRET_*` names. Assert that only OWN is there, and none under `anonymous`.
- Run one adapter past a one-second bound and one program that does not exist. Assert 124 and 127, each a dead probe through `check_adapter_probe`.

**Left shift.** The leg `compose-systemd engine fixtures` already watches `adapters.py`, so it can hold the case. See it red with `env=` removed. The class is `rule-stated-with-no-check-that-fails`.

### M5 · MEDIUM · Most refusals of the adapter header check, and the `new` verb, have no case

**Findings:** 16 (medium).
**Where:** `tools/integrations/adapters.py@1bada363:156`, in `check_adapter_header`.

**What is wrong.** No test plants an empty `witness-source` or `fallback`, a `probe` or `run` that is no argv, or `{tool}` with no kit and anchor. No fixture runs the `new` command line or drives exit 2 for a registry with no header. The leg `integrations adapters` checks gov's own good registry alone. Unit 15's ledger records these as seen once by a scratch probe that was not kept.

**Consequence.** The refusals work today. If one is lost, an adapter with no liveness probe registers and is trusted, with every leg green.

**Fix (judged SOUND by the skeptic).** Commit that probe as cases over a scratch `points.toml`:

- `new` refuses a row that lacks each field and leaves the file's bytes unchanged.
- `new` writes a conforming row and refuses its double.
- `--check` names each planted bad row by field with exit 1, and gives exit 2 over a registry with no `kind`.

**Left shift.** Run the cases from a kit-subject leg guarded on `adapters.py`. The class is `refusal-branch-with-no-arm`.

### M6 · MEDIUM · The guard of `emitted ci self-test` leaves out the files its cases compare

**Findings:** 17 (medium).
**Where:** `tools/integrations/kit.toml@8d95a4c5:206`.

**What is wrong.** The leg watches `{kit}/ci/` and `{kit}/kit.toml` only. Its `platforms` case is the one check that the workflow, job and step names in `platform_matrix.py` equal those in the rendered template. The case also reads the runner rows of `points.toml` and drives the deployer. A held leg skips, even under `GATE_SELFTESTS=1`, when nothing it guards moved.

**Consequence.** Renaming the job or the step in `platform_matrix.py` passes every selected leg, because that file's own cases plant answers from the same constants. Under `platforms.verify = "ci"` every platform then reads `unverified` for each release.

**Fix.** The finder's fix was judged INSTANCE-ONLY: it cures this leg alone. The skeptic's class-level fix, shared with M7, covers all three held legs of this kit whose cases import other kits: `emitted ci self-test`, `integrations release` and `compose-systemd engine fixtures`. Drop their guards, give each an `unguarded_why` as `ci import fixtures` has, and regenerate `gate-legs.json`.

**Left shift.** The class is on the checklist: `held-suite-guard-misses-a-sibling-kit`. A gate for it would compare the kits a held suite's program imports or runs with its leg's guard, and red on a kit the guard does not name.

### M7 · MEDIUM · The guard of `integrations release` leaves out most of what its cases drive

**Findings:** 18 (medium).
**Where:** `tools/integrations/kit.toml@8d95a4c5:155`.

**What is wrong.** The leg watches its own kit, `deploy_items.py`, `points.toml` and `owner_items.py`. Its cases also take their routes from `tools/loop/loop.toml`, their leases and records from `tools/unattended/unattended.sh`, their retries from `tools/loop/budget.py`, their lock from `locks.py` and their world from `tools/loop/deploy_fixture.py`. The comment above the row says as much.

**Consequence.** A commit that breaks a release route or the driver's lease verbs skips the release program's only suite, even under `GATE_SELFTESTS=1`.

**Fix.** The finder's fix was judged INSTANCE-ONLY: it cures this leg alone. The skeptic's class-level fix is the one under M6: declare this leg unguarded with an `unguarded_why`, do the same for the two sibling legs, and regenerate `gate-legs.json`.

**Left shift.** As under M6, with the same class, `held-suite-guard-misses-a-sibling-kit`.

### M8 · MEDIUM · No suite runs any mode of `run-held-wsl.sh`

**Findings:** 19 (medium).
**Where:** `tools/run-gates/run-held-wsl.sh@3c0d67aa:341`, in `run_half`.

**What is wrong.** The new modes `--native` and `--bar`, the `bar` form of `run_half` and the platform records the script files are not tested. The `bar` case of `platform_matrix.py` replaces the launch with a stub, and `held_halves.py` seeds its half directories by hand. Unit 26's ledger lists `--bar` and the two-half record as `Not driven`.

**Consequence.** The `kind` field, the emptied `GATE_FULL` and `GATE_SELFTESTS`, and the relayed exit can each regress unseen. The leg `platform matrix` under `platforms.verify = "bar"` and the release cut's platform verdicts rest on them.

**Fix.** The finder's fix was judged INSTANCE-ONLY: it leaves the outer `--bar` mode and the two-half filing untested, and its `--half` arm would be refused on Git Bash. The skeptic's class-level fix, over a scratch repository with a stub `uname` and a stub runner:

- **`--native`.** Assert exit 0, 1 and 2 for a green runner, a red one and one with no verdict, with a matching `linux` record of `kind held`.
- **`--half <S> <tree> <out> bar`.** Give it a PATH that holds no Windows system directory, so its `tasklist.exe` refusal does not fire. Assert `kind bar`, and an empty `GATE_FULL` and `GATE_SELFTESTS` at the runner.
- **Outer `--bar`.** Put a stub `wsl.exe` on PATH that runs the command after `-e` against a scratch mirror. Assert that the record's exit is relayed and that `kind bar` is filed for `linux`.
- **No argument.** With the same stub, assert one record per platform and the combiner's own exit.

**Left shift.** The arms belong in the leg `run-gates canary`, which already guards the kit. The class is `consumer-armed-against-a-stub-of-its-producer`.

### L1 · LOW · The run-gates kit reads a policy key it does not declare

**Findings:** 13 (low).
**Where:** `tools/run-gates/kit.toml@dbdbf236:19`. The reader is `MAX_AGE_KEY` in `tools/run-gates/check_currency.py@46d0d55e:113`.

**What is wrong.** The descriptor's `policies` list leaves out `currency.max-age-days`, which `check_record_age` reads. No kit declares that key.

**Consequence.** Anything derived from the declarations does not show that this kit reads the key. Nothing changes at run time.

**Fix.** The finder's fix was judged INSTANCE-ONLY: its check on the code was only conditional. The skeptic's class-level fix:

- Add `currency.max-age-days` to the list.
- Give the kit factory's `policies` arm the reverse direction, with no condition. Every catalogue key that appears as a quoted literal in a kit's shipped non-test source must be in that kit's `policies`. State an exemption for generic words such as `verdict` or `floor`.
- Run it over the tree first, and declare the other keys it finds, such as `install.*` in govkit and `design.*` in memory-tree.

**Left shift.** The leg `kit conformance` runs that arm, and it is the gate that should catch this.

### L2 · LOW · The commit-time wiring check passes on an unknown kit id, and no case drives it

**Findings:** 20 (low).
**Where:** `tools/run-gates/kit_wiring.py@59da866c:100`.

**What is wrong.** The `--kits` mode is what the pre-commit check runs. For an id it does not find, a misspelled one included, it prints `not installed here, nothing run` and exits 0. The adopter suite calls the program only with no argument.

**Consequence.** If the kit's id or the word in the descriptor moves, the pre-commit check runs nothing and passes with one line. The id matches today, and the full leg still runs every kit's check at the bar.

**Fix (judged SOUND by the skeptic).** Add arms to section 9 of `adopt-run-gates.test.sh`:

- `--kits fxred`, staged red, exits 1 and names `fxred` alone.
- `--kits fxgood` exits 0 with one line.
- `--kits absent` prints `not installed here, nothing run`.
- In gov's own tree, the id in each `precommit` argv is the id of a tracked descriptor.

**Left shift.** The leg `run-gates adopter e2e` holds the arms. The class is `refusal-branch-with-no-arm`.

### L3 · LOW · The documented negative control of the release cases is never run

**Findings:** 21 (low).
**Where:** `tools/integrations/release_fixture.py@8d6f08e0:1415`.

**What is wrong.** The header says that `--blind` proves the `stale-rollback` case reads the engine's compare-and-swap and not the lease alone. No leg and no case passes `--blind`, and `--all` refuses it. It was seen once by hand.

**Consequence.** If the stub engine or the case drifts so that the blind run passes too, nobody learns that the case stopped proving the fence. The ordinary case still asserts that the engine was called with the old id and refused it.

**Fix (judged SOUND by the skeptic).** Let `run_every_case` also run `stale-rollback --blind` as a child. It must exit 1 with its line `the engine was asked with the old id and refused it` missed. Count anything else as a miss, as `ci_emit.py` does with its `baseline-red` case.

**Left shift.** The leg `integrations release` then runs the control. The class is `comment-claims-a-check-the-case-does-not-run`.

### L4 · LOW · The runtime page counts four cadence items where five ship

**Findings:** 26 (low).
**Where:** `help/runtime.md@f80a73e5:369`.

**What is wrong.** The page says `Four ship` and lists release, kits-cut, kits-currency and kits-adopters. Unit 22 added a fifth row, `tracker-mirror`, at `tools/runtime/points.toml@9ceb925c:780`. The `kits.host` summary at `tools/policy/catalogue.toml@34b44e20:1316`, which the reference page renders, leaves out the ask mirror too.

**Consequence.** A reader who lists what runs on the machine by itself misses the daily copy of the asks. This is documentation only.

**Fix.** The finder's fix was judged INSTANCE-ONLY: it leaves a third copy of the list stale. The skeptic's class-level fix:

- Say in `help/runtime.md` that five ship, and add `tracker-mirror` with a link to `help/tracker-mirror.md`.
- Name the ask mirror in the `kits.host` summary, and render `help/reference/policy.md` again.
- Name it in the purpose of `point.runtime.cadence` at `tools/runtime/points.toml@9ceb925c:157`.

**Left shift.** A check in the leg `help reference pages` could compare the page's list with the rows at `point.cadence-items`. The class is `hand-typed-count-of-an-enumerated-population`.

## What to build together

- **B1, H2 and H3** all change how `ci_import.py` reads a run and its jobs. Their cases share the leg `ci import fixtures`.
- **H4, M4 and M5** all concern `adapters.py`. One `--fixture` of that file can hold the cases of M4 and M5. H4's case needs the release tick.
- **H5 and M8** both touch `run_half` in `run-held-wsl.sh`. Build H5's measure step first, so M8's arms cover it.
- **M6 and M7** are one edit to `tools/integrations/kit.toml` and one regeneration of `gate-legs.json`.
- **H6 and H7** both rewrite parts of `help/release.md`, and **M1 and M2** both rewrite parts of `help/platforms.md`.

review-shape kind=diff-review round=1 intensity=full coverage=skip at=synth raw=26 confirmed=24 refuted=0 merged=2 unverified=0 blocker=1 high=9 medium=10 low=4 agents=11 out-tokens=187733 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=10 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/integrations/ci_import.py@395cb586:520 | blocker | high | confirmed | Re-ran run_leg and run_probe with read_git and resolve_remote stubbed to a tokened https remote. Both printed the full URL with the ghs_ token, from tools/run-gates/remote_verdict.py@9d777a68:228-229 through derive_shown, which only escapes. The ANCHOR regex admits no userinfo, so every such URL takes this path. platform_matrix.derive_ci_state is new in the range and prints got.why, which is the same str(DeadProbe). read_anchor's message is older than the base, but ci_import.py and platform_matrix.py are the new callers that print it into leg output. Graded high because only a clone whose remote URL embeds a credential is exposed. The fix covers the source and the printers. One caution when applying it: tools/integrations/ci_import.py@395cb586:520 also passes the remote ladder's refusal text through read_anchor, so that reason should be raised separately rather than dropped with the URL. | sound | - | class:invariant-held-on-one-admission-path |
| 2 | security | tools/integrations/ci_import.py@395cb586:507 | high | - | refuted | duplicate of id=5. It is the same `if not ends: continue` at tools/integrations/ci_import.py@395cb586:507 that never reads the run's status, and id=5 also covers startup_failure. The behaviour itself reproduced: an in_progress run at HEAD listing only `build` gave GREEN from the parent, 1 behind. The fix tests only status != completed and explicitly walks on where a completed run lacks the job, so a completed startup_failure run still yields the older GREEN. | instance | - | - |
| 3 | security | tools/integrations/ci_import.py@395cb586:505 | high | high | confirmed | Re-ran read_walk with `test` skipped and a separate job displayed as `test (docs only)` at success. It returned GREEN, run 1, at HEAD. Line 505 accepts any name starting with name + ' (' without checking that the job has a matrix, and line 506 drops the skipped row. derive_skip never looks at sibling names, so nothing refuses the import. The verdict is one nobody observed for that job, but it needs a colliding display name plus a skipped or absent real job, hence high. The fix cures the cited case. It compares sibling display names as text, so a sibling whose `name:` is an expression, such as `${{ matrix.suite }}`, can still render to the imported name or its ' (' form and be counted. | instance | - | class:name-search-resolves-a-namesake |
| 4 | security | tools/integrations/release.py@a86e5f7c:603 | medium | medium | confirmed | tools/integrations/adapters.py@1bada363:226-228 returns the last raw stderr line. tools/integrations/release.py@a86e5f7c:601-603 raises it in a ValueError, and run_over_environments prints str(e) through print_step with no redaction. Stubbing run_adapter_argv, check_adapter_probe returned the bearer token whole, while render_redacted on the same text gave <redacted:auth-header>. run_engine_verb (432) and run_verify_adapter (797) both redact. The effect is contained: the adapter must echo its own credential, and the shipped engine redacts its stderr. tools/integrations/release.py@a86e5f7c:601 is the only production caller, so redacting inside check_adapter_probe covers the class. | sound | - | class:invariant-held-on-one-admission-path |
| 5 | correctness | tools/integrations/ci_import.py@395cb586:507 | blocker | blocker | confirmed | Re-ran read_walk over a fake host with a green run at the parent. HEAD in_progress with only `build` listed, HEAD queued with no jobs, and HEAD completed/startup_failure with no jobs each returned GREEN 'run 2', 1 behind. read_job_conclusion never reads run status or conclusion, and line 507 treats a missing row as the job not having run. help/ci-import.md:96 promises NONE until the run of the last push has ended, and spec 19 line 274 says a run that has not ended is NONE and red. The sibling reader read_remote_verdict does check status != completed. An imported job behind `needs:`, or a run just queued, reaches this in ordinary use, and run_leg then exits 0 on another commit's verdict. The fix covers all three states and keeps the specified walk past a really skipped job. | sound | - | new:partial-listing-read-as-complete |
| 6 | correctness | tools/integrations/ci_import.py@395cb586:520 | high | - | refuted | duplicate of id=1. It is the same read_anchor DeadProbe text carrying the remote URL's credential, reached from tools/integrations/ci_import.py@395cb586:520 and printed by leg, probe and platform_matrix verify. The leak itself reproduced. Removing or stripping the userinfo at read_anchor, the one place the message is built, covers every caller. | sound | - | - |
| 7 | correctness | tools/integrations/adapters.py@1bada363:228 | medium | high | confirmed | Re-ran it. A stub probe that wrote 'GET failed: Authorization: Bearer ghp_...' to stderr and exited 1 made check_adapter_probe return the whole token. render_redacted of that same string gave '<redacted:auth-header>'. run_release_pick (tools/integrations/release.py@a86e5f7c:601-603) raises the text raw in a ValueError, and run_over_environments prints str(e). The siblings run_engine_verb (tools/integrations/release.py@a86e5f7c:432) and run_verify_adapter (tools/integrations/release.py@a86e5f7c:797) both redact. The probe's environment holds the row's own GOV_SECRET_* value, and help/release.md says the tick's output is kept in release/slot-<sha>.log. The path is narrow, since the adapter has to echo its credential, but the consequence is a secret in a log. The fix sits at the one place that builds the text. redaction.py is in the runtime kit, which adapters.py already puts on its import path and the integrations kit requires. | sound | - | class:invariant-held-on-one-admission-path |
| 8 | correctness | tools/integrations/ci_import.py@395cb586:487 | medium | high | confirmed | Re-ran it. A host answering total_count 101 with 100 workflow_runs gave 100 accepted runs and no DeadProbe. read_job_runs takes read_listing(...)[0] and drops the total, while read_job_conclusion compares it for jobs. The request carries no event filter, so pull_request runs fill the page too and are dropped only afterwards. When no listed run ran the job, read_job_conclusion returns None and read_walk goes on to the parent commit. An ancestor's GREEN can then stand for a HEAD whose own run was RED. It needs over 100 runs at one sha, so it is narrow, but the result is a false green. Paging, or a DeadProbe on a total mismatch, closes it for this reader, and the jobs read is already covered. | sound | - | new:partial-listing-read-as-complete |
| 9 | seams | tools/integrations/ci/gov-bar.template.yml:42 | high | high | confirmed | Read the code. The template's steps are autocrlf, checkout, set-head, setup-python and the bar, with no measure. read_currency_record reads only <git common dir>/govkit/currency and answers 'no record on this clone' in a fresh clone. check_currency_leg then prints RED dead probe and returns 1 under on-behind = red. The kit descriptor ships that leg unguarded to adopters. The strict preset sets currency.on-behind = red (line 711) and platforms.verify = ci (line 806), so every platform job is permanently red there. run_half in run-held-wsl.sh does not measure either. The proposed fix adds a defect. run_measure also acts on the route: under the default on-behind = owner-item, an install over the bound calls owner_items.py raise, and measure returns 1 when that fails. The CI job has a read-only token and persist-credentials: false, so the mailbox post cannot reach the remote. The new step would then fail the job before the bar for default installs. The fix's only stated tolerance is for a missing file. | unsound | - | class:procedure-omits-a-step-its-gate-demands |
| 10 | seams | help/release.md:34 | high | high | confirmed | Read the code. points.toml carries no `verify` row; its only kinds are release-runner, tracker and deploy-engine. resolve_environment_adapter calls resolve_adapter with no path, so only the runtime kit's points.toml is read. A release refuses without a verify adapter, so each release user must add a row to that file. tools/runtime/kit.toml ships `**` as role engine, and check-receipt.py fails when a graded engine row's bytes no longer match the receipt. Following help/release.md therefore reds the adopter's `receipt sync` leg. The kit README says points.toml is replaced at every update, and help/release.md warns of neither effect. ci_import already uses a project-owned file for this reason. I did not run an update, so whether it replaces or holds back the edited file is unproven, but the red leg alone establishes the finding. The fix cures the verify and engine rows but not every kind. `adapters.py new` also writes release-runner and tracker rows. deploy_items.read_point_adapters and policy.py read_point_names read the kit file alone, so such a row in the new project file would never be found. | instance | - | new:project-fact-homed-in-a-kit-owned-file |
| 11 | seams | tools/run-gates/platform_matrix.py@8f96224a:235 | medium | medium | confirmed | Read the code and ran the verb. platform_matrix.derive_ci_state passes workflow .github/workflows/gov-bar.yml, and check_pin_source derives the id from that path and compares it with the one key verdict.remote.pin. run_pin always uses the remote-ci backend, so `remote_verdict.py pin` printed .github/workflows/remote-ci.yml and 41b3af14.... The derived id covers the path and the blob, so the two can never be equal. The matrix case sets its pin by calling derive_pin with [CI_WORKFLOW], so it hides this. The HELD message sends the user to the verb that prints the wrong id, and help/platforms.md names no other command. An owner could compute the id by hand from the catalogue's description, so app-only is not strictly the only way out when remote-ci is unused. The result is held or unverified, never a false green, so the effect is contained. Either form of the fix makes both readers and the verb agree. | sound | - | class:two-guards-one-question-two-answers |
| 12 | seams | help/platforms.md:33 | medium | medium | confirmed | Read both. help/platforms.md:33 says the platform your bar runs on 'gets no record of its own yet, so verify reads it unverified, and a release under bar is refused'. The table above it says 'For this machine's own platform its own full bar counts'. derive_own_state reads gate-verdict/<tree> through read_local_verdict and answers verified on GREEN, so the bullet is false and contradicts its own page. A grep found that sentence nowhere else in help or the run-gates kit. The proposed replacement would put a new false statement in its place. It says the platform reads unverified 'only where no full bar ran on that tree', but check_local_record also refuses a green full bar that reused verdicts or whose suite selection does not hold, and that reads unverified too. | unsound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 13 | seams | tools/run-gates/kit.toml@dbdbf236:19 | low | low | confirmed | tools/run-gates/kit.toml@dbdbf236:18-23 lists currency.max-behind and currency.on-behind but not currency.max-age-days. tools/run-gates/check_currency.py@46d0d55e:113 defines MAX_AGE_KEY and line 313 reads it through read_policy_value. The key is a catalogue row (tools/policy/catalogue.toml@34b44e20:1248), and git grep finds it in no kit.toml. The kit factory's `policies` arm only reds a declared name that no catalogue row holds, so nothing reports a key that is read but undeclared. There is no runtime effect. Fix: adding the key cures this row, but the code-side check is only conditional. A scan of quoted catalogue keys shows the same omission elsewhere, for example install.from and install.baseline in govkit.py and design.forks in memory-tree's design_lib.py, and those would stand. | instance | - | gate:kit conformance |
| 14 | verification | tools/integrations/release.py@a86e5f7c:925 | medium | medium | confirmed | tools/integrations/release.py@a86e5f7c:925-928 is the only lease fence before write_release, and write_release (349-365) checks no lease itself. The string `nothing is recorded` with the epoch text occurs only at tools/integrations/release.py@a86e5f7c:926. In release_fixture.py the only `the lease moved past epoch` assertion (line 1098) is on the `route` item, which is the rollback branch at 887. In check_stale_rollback the taken-over holder's pass is removed by the stale rollback, and `record` is then run only as the new holder. No case runs `item record` as a holder that was taken over, so removing the fence leaves every case green. The code is correct today, so this is a coverage gap. Fix: the proposed cases cover the record fence and line 456, but the third fence the claim names, the retry read-back at 727, stays undriven. | instance | - | class:refusal-branch-with-no-arm |
| 15 | verification | tools/integrations/adapters.py@1bada363:209 | medium | medium | confirmed | tools/integrations/adapters.py@1bada363:209-220 filters the child environment through secret_scan.derive_child_env and maps a cut-off run to 124 and a failed start to 127. The only test callers of run_adapter_argv and check_adapter_probe are tools/integrations/engines/compose_systemd.py@3c4f8bc1:793-798 and tools/integrations/release_fixture.py@8d6f08e0:413 plus the release program itself. All of their rows use `secret: anonymous`, none plants a GOV_SECRET_* variable, and compose_systemd's run_case strips GOV_* first. EXIT_CUT_OFF is named only in adapters.py. The `dead probe, exit 127` check at tools/integrations/release_fixture.py@8d6f08e0:931 is a stub script that itself exits 127, not a program that never started. Dropping `env=` would therefore pass every suite. The code is correct today. The proposed case drives all three promises; PROBE_BOUND_S is read at call time, so it can be patched to 1 s. | sound | - | class:rule-stated-with-no-check-that-fails |
| 16 | verification | tools/integrations/adapters.py@1bada363:156 | medium | medium | confirmed | The refusals at tools/integrations/adapters.py@1bada363:164-171 (empty witness-source or fallback, probe or run that is no argv, {tool} without kit and anchor) are matched by no test text in tools/. The planted bad rows I found are cas (compose_systemd.py check_cas_rule), target (tracker_mirror.py check_target) and grant (ci_import.py 924-926). The leg `integrations adapters` runs --check over the good registry only. The `new` command line is run by no fixture; ci_import.py calls write_adapter_row directly, so only that function's success path is exercised. The unit 15 ledger AC2 describes the scratch probe and marks the leg OWED. Removing the probe/run test would leave the suites green. The proposed cases cover each field, the `new` verb, the duplicate row and exit 2. | sound | - | class:refusal-branch-with-no-arm |
| 17 | verification | tools/integrations/kit.toml@8d95a4c5:206 | medium | medium | confirmed | tools/integrations/kit.toml@8d95a4c5:206 guards only {kit}/ci/ and {kit}/kit.toml. tools/integrations/ci/ci_emit.py@c12b7465:804-808 loads platform_matrix.py and is the only comparison of CI_WORKFLOW, CI_JOB and CI_STEP with the rendered file, and tools/run-gates/platform_matrix.py@8f96224a:73-75 says that a case of ci_emit.py holds them equal. platform_matrix.py's own cases plant answers from the same constants (lines 392-394), so they stay green on drift. tools/run-gates/README.md:137 confirms that a guarded held leg still skips under GATE_SELFTESTS=1 when nothing it guards moved. The fixtures also drive the deployer's apply, install and update, which is unguarded. Fix: it cures this leg, but the same under-guarding stands on sibling held legs, including `compose-systemd engine fixtures`, whose guard omits deploy_items.py, points.toml and the policy catalogue its cases read. | instance | - | class:held-suite-guard-misses-a-sibling-kit |
| 18 | verification | tools/integrations/kit.toml@8d95a4c5:155 | medium | medium | confirmed | tools/integrations/kit.toml@8d95a4c5:155 guards {kit}/, loop/deploy_items.py, runtime/points.toml and runtime/owner_items.py. release_fixture.py imports deploy_fixture and loop_witness from the loop kit and runs release.py, which takes its routes from the loop definition, its leases and records through the unattended driver, and its lock through locks.py. None of those is guarded, although the comment above the row says that the cases drive the unattended, loop and runtime kits. By tools/run-gates/README.md:137 an edit to only those files skips this leg even under GATE_SELFTESTS=1. This is a different leg from id 17. Fix: it cures this leg, but `compose-systemd engine fixtures` has the same defect: its guard is {kit}/engines/ and adapters.py, while its cases read deploy_items.py, the points registry and the policy catalogue. | instance | - | class:held-suite-guard-misses-a-sibling-kit |
| 19 | verification | tools/run-gates/run-held-wsl.sh@3c0d67aa:341 | medium | medium | confirmed | grep for run-held-wsl over tools finds no suite that runs it: tools/run-gates/run-gates.test.sh@3938a0fc:5332 is a file list, and platform_matrix.py and points.toml only name it as a launch argv. platform_matrix.py's check_bar_case plants its own launches. Unit 26's ledger line 50 lists --bar and a run or --paired that files both halves as 'Not driven', and AC3 as a scratch probe. The kind field, the emptied GATE_FULL and GATE_SELFTESTS, and the relayed exit in run_half, --native and --bar are this build's code and nothing repeats a check on them. The fix covers --native and the inner --half form. It leaves the outer --bar mode and the two-half filing untested. The --half arm also refuses on Git Bash as described: that form strips only /mnt/* from PATH and then refuses where tasklist.exe is reachable. | instance | - | class:consumer-armed-against-a-stub-of-its-producer |
| 20 | verification | tools/run-gates/kit_wiring.py@59da866c:100 | low | low | confirmed | adopt-run-gates.test.sh section 9 calls kit_wiring.py three times (lines 489, 497, 502), always with no argument, and no other test calls it. main() prints '<kit> · not installed here, nothing run' for an unknown id and exits 0. tools/gate-legs.json@97863643:1968 carries `--kits unattended` as the precommit argv. The effect is contained: the id matches today (tools/unattended/kit.toml@1c560f2d:3), and the full leg still runs every kit's check at the bar. The proposed arms cover the mode, and the id assertion covers a moved or misspelled id. | sound | - | class:refusal-branch-with-no-arm |
| 21 | verification | tools/integrations/release_fixture.py@8d6f08e0:1415 | low | low | confirmed | run_case_child starts `--case <case>` with no --blind, main() refuses --all with --blind, and the only other mention of the flag for this program is a README line. So the documented negative control runs in no leg. The effect is contained: the ordinary stale-rollback case still asserts that the engine was called with the old id and answered 3 (tools/integrations/release_fixture.py@8d6f08e0:390). Running the blind child, and requiring exit 1 with that exact line missed, restores the control. | sound | - | class:comment-claims-a-check-the-case-does-not-run |
| 22 | intent | help/release.md:68 | high | high | confirmed | tools/runtime/points.toml@9ceb925c:717 gives the release row host-key run.host, whose catalogue default is requesting-node. The other four cadence rows use kits.host. resume-tick.sh run_cadence starts cadence.py tick without setting a session id, and no line of that script sets one. unattended.sh's lease verb answers acquire with 'lease not written — no session' and returns 2 when CLAUDE_CODE_SESSION_ID is unset. help/runtime.md:460 and help/currency.md:77 state that limit for a node tick. help/release.md:68 says the opposite: 'Once a day, the node tick runs one more. It meets a commit whose first tick never ran.' A session-start tick can still run the row where the scheduled task is registered, so the catch-up is missing on the documented path rather than everywhere. No deviation or backlog row covers it. The host-key change cures the mechanism, but the fix corrects the help and S13 only as an interim step, and their 'node tick' wording stays false after the change. | instance | - | class:route-names-an-output-its-actor-never-emits |
| 23 | intent | tools/integrations/ci_import.py@395cb586:505 | high | high | confirmed | I called read_job_conclusion with stubbed reads. The jobs unit=skipped and 'unit (docs)'=success gave Verdict GREEN, 'run 1'. The jobs unit=success and 'unit (docs)'=failure gave RED. The code takes any job whose name starts with `name + " ("` and drops the skipped ones, and it never reads whether the job's block has a matrix. Deviation 1246 records matching by shown name and says a skipped job is no run, so it does not cover another job's result standing in. The path is narrow: it needs a second job with such a name beside a skipped imported job. There, a leg certifies a job that did not run. The fix checks for a matrix, excludes names that other jobs declare, and has plan skip what cannot be told apart, which also covers two jobs with the same name. | sound | - | class:name-search-resolves-a-namesake |
| 24 | intent | tools/integrations/adapters.py@1bada363:233 | high | high | confirmed | check_adapter_probe joins the last stderr line into its answer as it is, and run_adapter_argv puts the row's resolved secret in that process's environment. tools/integrations/release.py@a86e5f7c:601-603 raises the text as 'the <kind> adapter <name> cannot answer'. I stubbed a failing probe with an Authorization: Bearer line: the token came back whole, while redaction.render_redacted over the same text gave 'Bearer <redacted:auth-header>'. The two sibling paths, tools/integrations/release.py@a86e5f7c:432 and :797, both redact, and the shipped compose engine redacts its own output at line 1042. So the leak needs a project's own adapter that echoes its credential on failure, which is narrow, but the secret then reaches the tick's output. Redacting inside check_adapter_probe covers its callers, and redaction.py sits in the runtime kit already on adapters.py's path and imports only the standard library. | sound | - | class:invariant-held-on-one-admission-path |
| 25 | intent | help/platforms.md:33 | medium | medium | confirmed | help/platforms.md:33-34 says the platform your bar runs on gets no record, reads `unverified`, and a release under `bar` is refused. The code differs. derive_platform_rows (platform_matrix.py) sends the host's own platform under `bar` to derive_own_state. That reads read_local_verdict for the commit's exact tree and returns `verified` on GREEN and `red` on RED. It falls back to a filed `bar` record, and then to `unverified`, only where no local verdict holds. Line 26 of the same page already says this machine's own full bar counts, so the page contradicts itself. The page does not exist at the base, so this diff introduced it. The effect is limited to misleading an owner about a working setting. The proposed sentence matches derive_own_state, and a grep of help/ and tools/ found no other copy of the stale claim. | sound | - | class:amendment-leaves-its-other-half-standing |
| 26 | intent | help/runtime.md:369 | low | low | confirmed | help/runtime.md:369 says `Four ship` and names release, kits-cut, kits-currency and kits-adopters. tools/runtime/points.toml holds five rows at point.cadence-items, the fifth being `tracker-mirror` (line 780, host-key kits.host, daily). The `kits.host` summary at tools/policy/catalogue.toml@34b44e20:1316, rendered at help/reference/policy.md:524, also omits the ask mirror. At the base the page said `none ships today` and there was no tracker-mirror row, so this diff introduced both. It is documentation only. The fix cures the page and the summary, but leaves the same stale enumeration in the purpose of `point.runtime.cadence` at tools/runtime/points.toml@9ceb925c:157, which lists only the kit release, currency probe and adopter reading on kits.host. | instance | - | class:hand-typed-count-of-an-enumerated-population |
