**Serves:** diff-review TOOL-aNarrowedTick-1 TOOL-aNarrowedTick-2
**Caused-by:** TOOL-aNarrowedTick-1

# Closing diff review, round 1: aNarrowedTick units 1 and 2, a start that ticks one build and a node tick that reports a login or usage-limit stop

Node `a` · 2026-12-23 · Tier-2 · on `branch/fix-runtime-aa6af9` · adversarial fan through `tier2-review.js` (5 finder lenses, then 4 skeptic batches, then this synthesis). Unit 1 makes `run.py <slug>` run the node tick as `resume-tick.sh --build <slug>`, which starts at most that build's supervisor and exits before every other step. Unit 2 makes the node tick call `owner_items.py stopped <slug> <transcript>` for each run it reads LIVE or STALE, and a transcript that ends in a login or usage-limit error raises one owner item `session-stopped`.

**Reviewed range:** `2199c446a025c1c1743a60dfb45e5780cb695556...7b196776b575d1e43ca2ef2934b66b7d5f8e1582`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

There is no blocker. One finding is HIGH: a failed mailbox fetch can copy a credential held in the remote URL into the persistent health log, so it is fixed before this build closes. Five are MEDIUM: an owner item that repeats during a long stop, a posted item logged as unreported with its push lost, a refusal `run.py` hides, and two checks that can pass without testing what they name. Five are LOW: two help sentences and three gaps in checks.

## Review shape

Intensity **full** · raw **12** · confirmed **11** · refuted **1** · merged **0** · unverified **0** (0 uncertain) · precision **0.92**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated, by item: **0 BLOCKER · 1 HIGH · 5 MEDIUM · 5 LOW** (11 items).

Adjudicated, by raw confirmed finding: **0 BLOCKER · 1 HIGH · 5 MEDIUM · 5 LOW** (11 findings).

Each confirmed finding describes its own defect, so each is one item. Every finding keeps its binding grade.

One refuted finding is flagged as a twin: id 3 describes the same defect as confirmed id 11, by a path that cannot be reached. It is noted under M4 and counted nowhere.

Citations are blob-pinned: the eight characters after `@` are the file's blob at the reviewed commit.

## Run integrity

- Lenses **5/5** returned, **0 DIED**. Skeptic batches **4/4** returned, **0 DIED**.
- **0** contradictory verdicts demoted to unverified, **0** orphaned duplicate refutations demoted to unverified.
- **0** duplicate refutations counted as merged confirmations, **0** spurious verdicts discarded, **0** duplicates.
- Fixes on confirmed findings: **6** judged sound (ids 1, 2, 7, 8, 11, 12), **3** judged UNSOUND (ids 4, 5, 9), **2** judged INSTANCE-ONLY (ids 6, 10), **0** none proposed, **0** NOT JUDGED.
- Severity on confirmed findings: **0** UNGRADED by the skeptic, **1** RE-GRADED by the skeptic (id 6, medium to low).
- Unverified findings: **0** answered UNCERTAIN by a skeptic, **0** with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 2 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 36 items, acquired by the harness from `--for-diff 2199c446a025c1c1743a60dfb45e5780cb695556..7b196776b575d1e43ca2ef2934b66b7d5f8e1582`, each assigned to exactly one of 5 lenses: security 8, correctness 7, seams 7, verification 7, intent 7.
- By design: the caller's byDesign.
- Refuted findings shown: 1. Same-address pairs shown: 1.

No lens or batch died and nothing is outstanding.

## HIGH

### H1. A failed mailbox fetch writes the remote's URL, credential included, to the health log (id 1)

- **Where:** `tools/runtime/resume-tick.sh@b9cea359:914`, in `run_session_stop`.
- **What is wrong:** When `owner_items.py stopped` fails, the tick copies the verb's last output line into the health event `session-stop-unreported`. When the remote does not answer, that line is the driver's `mail — not written · the remote did not answer, git fetch exited <rc>: <push URL>`. The driver takes the URL from `git remote get-url --push` and strips nothing. `add_health_event` cleans whitespace and backslashes and cuts the length, but redacts nothing.
- **Consequence:** On a clone whose remote is `https://user:token@host/...`, a session stop seen while the remote is down or the token is rejected writes the token in clear text to a persistent file, again on each tick until the post succeeds. This breaks the rule that only a closed set of error words and shape-checked stamps may reach the log. It needs a credential in the remote URL and a failed fetch, which keeps it from being a blocker.
- **Evidence:** The skeptic ran the real verb in a scratch repository with a marker password, and its last line held the password. The finder passed a copy of that line through the real `add_health_event`, and the password was in the log line. Nobody ran the whole tick.
- **Fix (judged sound):** Log a fixed detail, `$1 · exited $rc`, and no text of the verb. The tick already prints the verb's output, so the reason is still visible there. Amend step 4 of unit 2's design, which asks for the verb's last line. Stripping the userinfo where the driver prints `CR_URL` is the alternative, and it would also clean the tick's standard output.
- **Left-shift gate:** Extend `stopped-refused` in the `runtime owner fixtures` leg with a world whose origin is an unreachable URL holding a marker password, and assert that the marker is not in `health.log`. The case today covers only `RUN_CLAIMS` off, whose last line is harmless.

## MEDIUM

### M1. A stop longer than the 1 MiB window raises a new item at each later error (id 2)

- **Where:** `tools/runtime/owner_items.py@331c083c:408`, in `read_session_stop`. The docstring at line 67 and `help/runtime.md@db940486:1844` understate the limit.
- **What is wrong:** The item's dedupe key is the time of the oldest error in the last 1 MiB of the transcript. That window moves with the end of the file. Once the stop's records outgrow it, each new error record pushes an older one out and the key changes.
- **Consequence:** Each new key a tick sees is a new item, a new push that ignores the owner's presence, and a new health event. Under `remind-then-park` or `wait`, each unanswered item can also park the build. S2 promises one item per unbroken run of errors, and the docstring and the help page admit only "a second item". The printed `since` is wrong too.
- **Evidence:** The skeptic grew one synthetic stop of 20 errors with about 300 KB (PINNED 2026-12-23) of records after each, and got 18 different keys. The finder's own run of 39 errors gave 37. Real transcripts on this node hold single stops of up to 911 KB, so the limit is close.
- **Fix (judged sound):** When the walk reaches the start of a cut window without meeting a normal reply, keep reading back in chunks until it finds a normal assistant record or the start of the file, and take the key from there. Only such windows pay for the extra read. Then correct the docstring, the help page and the spec's limit.
- **Left-shift gate:** A `stopped-cleared` arm that grows one stop past `STOP_TAIL_BYTES` over several errors, runs the verb after each, and asserts one item.

### M2. A posted item is logged as unreported, and its only push is lost, when the second scan times out (id 4)

- **Where:** `tools/runtime/resume-tick.sh@b9cea359:913`, reached from `tools/runtime/owner_items.py@331c083c:372` through `check_push_text` at line 252.
- **What is wrong:** `raise_owner_item` scans the text, posts the item, then calls `push_owner_item`, which scans the same text again under a timeout. Nothing catches that timeout, so the verb dies with a traceback after the post. `run_session_stop` tests the exit before it looks for the `mail — posted` line, so it logs `session-stop-unreported`.
- **Consequence:** The item is in the mailbox but its push is never sent, because the next tick finds the item already open and stops there. The health log names the wrong outcome, and a traceback goes to standard error where S7 promises one line. It needs a slow second scan after a fast first one, on a node where one whole tick has already outlasted 600 s (PINNED 2026-12-23).
- **Fix (the skeptic's correction; the finder's fix was rejected):**
  1. In `check_push_text`, catch `subprocess.TimeoutExpired` and return `scan — refused · adapter · no answer within <READ_TIMEOUT_S> s`.
  2. In `raise_owner_item`, make the refusal carry the scan's own line, for example `the item is neither pushed nor posted · <why>`, in place of the fixed token-shape sentence.
  3. Do not scan the same text a second time after the post: let `raise_owner_item` tell `push_owner_item` the text is already scanned, and keep the scan for its other callers.
  4. In `run_session_stop`, test for the `mail — posted` line first and write `session-stopped` whatever the exit. Write `session-stop-unreported` only on a non-zero exit with nothing posted.
- **With H1:** both fixes edit the same lines of `run_session_stop`, so make them together.
- **Left-shift gate:** Two owner-fixture arms. One makes the pre-post scan time out and expects no item and a refusal that names the timeout, not a token shape. The other makes the verb exit non-zero after a `mail — posted` line and expects the health event `session-stopped`.

### M3. The check for a push past a present owner can pass with the owner absent (id 7)

- **Where:** `tools/runtime/owner_fixture.py@05485af9:668`, in `run_case_stopped_tick`.
- **What is wrong:** The case writes the owner's transcript once, before the tick starts. An owner reads as present only for 600 s (PINNED 2026-12-23) after that file last moved. When the tick takes longer to reach `fxOwn`, the last of its four builds, the owner reads as absent and the push goes out anyway. Nothing asserts that the owner was still present.
- **Consequence:** On a loaded machine the check stays green even with `PUSHED_WHILE_PRESENT` emptied, so it certifies an exemption it did not test. The build's ledger records a whole tick longer than 600 s (PINNED 2026-12-23). `stopped-turn-end` still covers the rule at the verb.
- **Fix (judged sound):** After writing the binding, set the file's time ahead by more than `TICK_TIMEOUT_S`, for example `os.utime(own, (time.time() + 3600,) * 2)`. After the first tick, and before the second `write_transcript` resets the time, assert `owner_items.check_owner_present(w.clone) == "yes"`. Confirm that the emptied tuple still turns AC1 red with a delay over 600 s (PINNED 2026-12-23).
- **Left-shift gate:** That presence assertion, in the `runtime owner fixtures` leg, turns a run that lost its precondition red.

### M4. `run.py` hides a tick refusal that opens with another prefix (id 11)

- **Where:** `tools/runtime/run.py@261cfd36:183`, with `run_tick` at line 163.
- **What is wrong:** `run_build` prints only the tick's lines that open `supervisor — <slug> ·` or `resume-tick:`, and `run_tick` drops the tick's exit code. The tick also refuses, with exit 2, through `read_bound_key` for `RESUME_ATTEMPTS` and `RESUME_TURNS`. That line opens `unattended: REFUSING`.
- **Consequence:** With `RESUME_ATTEMPTS="six"` in `.unattended.conf` the tick starts nothing. `run.py <slug>` still prints only the `run — <slug> · supervisor · epoch <n>` line and its tail, and exits 0. The new help text sends the reader to the line above for the reason, and there is none. S6 says a refusal is printed, and AC5 covers only the missing-conf refusal.
- **Fix (judged sound):** In `run_tick`, when the exit is not 0, append `resume-tick: exited <rc> · <last non-empty stderr line>`. The existing filter prints that line whatever prefix the refusal used.
- **Refuted twin:** id 3 describes the same hidden refusal by way of `resolve_python`. A skeptic refuted that path, because the lease step fails first and prints its own reason.
- **Left-shift gate:** A check in the `one-build` plant of the `runtime selftest` leg, with `RESUME_ATTEMPTS="six"` in the scratch conf, that expects the reason in the output. It must be red on today's filter.

### M5. The check that a non-slug `--build` is refused never tries one (id 8)

- **Where:** `tools/runtime/run.py@261cfd36:569`, in `run_plant_one_build`.
- **What is wrong:** The arm `an empty, absent or non-slug --build is refused` tries an empty value, a missing value and `--dry-run`. It tries no value with a slash, a leading dot or a space.
- **Consequence:** Spec 1 section 5 names that pattern as the security boundary, since the slug names files under the git common dir. The weaker pattern `^[^-]` refuses the same three values and admits `a/b`, `../x`, `a b` and `.x`, so that regression would stay green. Later filters in `run_supervisors` limit the damage today.
- **Fix (judged sound):** Add `("--build", "../x")`, `("--build", "a/b")`, `("--build", ".x")` and `("--build", "a b")` to `refused`. Stage the pattern as `^[^-]` and see the arm go red.
- **Left-shift gate:** Those four values in the `runtime selftest` leg are the gate.

## LOW

### L1. The help page lists only some of the lines a start can print (id 5)

- **Where:** `help/runtime.md@db940486:982`.
- **What is wrong:** The paragraph on reading `run.py` output names five outcomes. The tick can also print `stopped: <n> restart(s) in an hour`, `start failed: ...`, `starting elsewhere`, `liveness unknown · not started`, `not started · claim ... not created` and `supervisor — not checked · --claims did not answer`, and `run.py` passes them all through.
- **Consequence:** An owner who sees one of these cannot tell from this paragraph whether anything drives the build. Behaviour is unaffected.
- **Fix (the skeptic's correction; the finder's rule was rejected as false for two lines):** State the rule over all the printed lines. If any reads `· started` or `· live`, the supervisor runs, whatever else is printed. If none does, `· starting elsewhere` means another tick is starting it, `· liveness unknown` means the tick could not tell and started none, and otherwise the remaining `supervisor —` and `resume-tick:` lines say why none was started.
- **Left-shift gate:** A runtime self-test check that reads the outcome words the `--build` path of `resume-tick.sh` can print and fails on one the help paragraph's rule does not place.

### L2. The help page says a timed-out tick did not run (id 12)

- **Where:** `help/runtime.md@db940486:983`, with `run_tick` at `tools/runtime/run.py@261cfd36:161`.
- **What is wrong:** The page says `resume-tick: not run` means the tick itself did not run. `run_tick` prints that same line after the tick has run for its 600 s (PINNED 2026-12-23) bound, and drops everything the tick printed.
- **Consequence:** The supervisor may already be up, or its `.starting` claim may be left behind, while the owner reads that nothing ran. The line does carry the word `TimeoutExpired`, and running the verb again is safe.
- **Fix (judged sound):** Have `run_tick` catch `TimeoutExpired` on its own and return `resume-tick: timed out after <n> s` with the partial output. Failing that, state the timeout case separately in the help: the tick was stopped at its bound and may have started the supervisor, so run the verb again to see `live`. Rewrite the paragraph once, together with L1.
- **Left-shift gate:** A runtime self-test check that runs `run_tick` over a stub tick that outlasts a shortened bound, and asserts a line that does not say `not run`.

### L3. The tick's own `not read` branch has no check (id 6)

- **Where:** `tools/runtime/resume-tick.sh@b9cea359:900`, to line 903.
- **What is wrong:** When a run has no transcript, or no runtime kit resolves, `run_session_stop` prints one line on standard error and returns 0. No case reaches that branch and asserts it, because every whole-tick case plants a transcript.
- **Consequence:** The branch works as design step 1 says, but a later change could break it with every check green. The finder graded this medium. The skeptic graded it low, since no present behaviour is wrong and a broken transcript read would turn three other cases red.
- **Fix (the skeptic's class-level fix):** Add two ticks. In the first the run has no planted transcript, and in the second `owner_items.py` does not resolve. Each asserts exactly one standard-error line `resume-tick: <slug> · session stop — not read · <why>`, no `session stop —` line on standard output, the ordinary row, and exit 0. The reasons are `the driver names no transcript` and `no runtime kit holding owner_items.py in this install`. The finder's proposal, the first tick alone, cures the cited instance only.
- **Left-shift gate:** Those two ticks in the `runtime owner fixtures` leg. Stage the first red by removing `absent` from the case pattern.

### L4. Nothing checks that an unread fleet tag gives one reason, not two (id 9)

- **Where:** `tools/runtime/resume-tick.sh@b9cea359:1021`.
- **What is wrong:** This diff added `seen=1` on the unread-tag path so that `--build` prints one reason. No test or plant asserts it.
- **Consequence:** Without the assignment, the tick would add `this node holds no live or held build lease of it`, which is false because the lease was never compared. Nothing is started either way.
- **Fix (the skeptic's correction; the finder's fix was rejected because the scratch install's stub always answers tag `a`):** In the `one-build` plant, before any supervisor of FX is started, overwrite the scratch install's `render_playbook.py` stub with one that prints `REFUSED — fx` and exits 1. Run `--build fx` and assert exit 0 and exactly one standard-output line, opening `supervisor — fx · not started: this node's fleet tag is unread`. Then restore the `print('a')` stub.
- **Left-shift gate:** That check in the `runtime selftest` leg. Stage it red by removing `seen=1`.

### L5. A failed mailbox read passes as an empty mailbox in the dry-run check (id 10)

- **Where:** `tools/runtime/owner_fixture.py@05485af9:743`, resting on `read_rows` at line 256.
- **What is wrong:** `read_rows` ignores the exit code of `--mail read`, so a failed read returns no rows. The AC8 check `no item, no push, no health event` then passes its no-item half. The case has no twin that raises an item, although the spec says each such case has one.
- **Consequence:** The no-item half can pass on an error. The effect is contained, since the same check reads the push record and the health log from local files.
- **Fix (the skeptic's class-level fix):** In `World.read_rows`, raise when `rc` is not 0, for example `raise OSError(f"--mail read {who} exited {rc} · {owner_items.read_last_line(out)}")`. `run_fixture` already turns a case that raised into a named FAIL, so every caller's empty result then means an empty mailbox. The finder's proposal, a check inside this one case, cures the cited instance only.
- **Left-shift gate:** The raise is the gate for every caller of `read_rows`. Prove it once by making `--mail read` fail and seeing the case go red.

review-shape kind=diff-review round=1 intensity=full at=synth raw=12 confirmed=11 refuted=1 merged=0 unverified=0 blocker=0 high=1 medium=5 low=5 agents=10 out-tokens=86463 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=1 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/runtime/resume-tick.sh@b9cea359:914 | high | high | confirmed | Reproduced at the verb. In a scratch world whose remote was https://bot:FAKEPASS@example.invalid/o/r.git, with session id `absent` as the tick sets it, the real `owner_items.py stopped` exited 2. Its last stdout line was `mail — not written · the remote did not answer, git fetch exited 128: https://bot:FAKEPASS@example.invalid/o/r.git`. I did not run the whole tick; the rest is read from source. tools/runtime/resume-tick.sh@b9cea359:914 passes `${said##*$'\n'}` to add_health_event, which only replaces tabs, CRs and newlines, truncates to 240 characters and escapes backslashes, so nothing is redacted. CR_URL is the raw `git remote get-url --push` (tools/unattended/unattended.sh@ad830ba9:2490). The call site and the event are both new in this diff. It breaks the stated rule that only closed error words and shape-checked stamps reach the log. The path is narrow, since it needs a credential in the remote URL and a failed fetch, so high. The fix is sound: a fixed `$1 · exited $rc` detail removes the only free-text health write this diff adds, because the `session-stopped` event at :918 carries only the closed word and the stamps. The existing AC10 case asserts only the event class, so it keeps passing. Step 4 of the unit 2 spec asks for the verb's last line and must be amended with it. | sound | - | new:delegate-text-copied-into-a-persistent-log |
| 2 | correctness | tools/runtime/owner_items.py@331c083c:408 | medium | medium | confirmed | Reproduced with my own transcript: 20 rate_limit errors, each followed by about 300 KB (PINNED 2026-12-23) of user records, with read_session_stop called after each. It returned 18 distinct `since` keys, and from the fourth error on the key moved with every new error. The cause is that `oldest` is the oldest error in a 1 MiB window anchored at the end of the file, and that stamp is the item's dedupe key, so each new key a tick sees is a new subject, a new message id and another push. The docstring and the spec admit only that the key changes and `a second item` is raised, so they understate an unbounded series and S2's one item per unbroken run does not hold. The known-and-tracked list does not cover it. It needs a stop whose records outgrow 1 MiB with several errors in it, and the effect is repeated items and pushes, so medium. The fix is sound: reading back past the window until a normal assistant record or the start of the file gives a stable key and a correct `since`, and only a window that shows no normal reply pays for the extra read. | sound | - | new:dedupe-key-read-from-a-moving-window |
| 3 | correctness | tools/runtime/run.py@261cfd36:183 | low | - | refuted | The claimed path is not reachable. The probe itself reproduces: with no launcher on PATH the forwarder prints only `resolve_python:` lines and exits 2. But run_build reaches the tick only after `unattended.sh --lease acquire build <slug>` exits 0 with an epoch, and that driver runs under the same bash resolver and the same environment. Its acquire calls resolve_fleet_tag before any claim read or write, and that function returns 1 with `no python resolves, so fleet.toml cannot be read` when resolve_python finds nothing (tools/unattended/lib-unattended.sh@185f0c6d:770-771). The verb then prints `lease not written — this node has no row in fleet.toml ...` and returns 2, so run.py prints that line, exits 1 and never runs the tick. No lease is taken and no `supervisor · epoch` line prints, contrary to the finding. The refuse_wrong_shell case fails the same way, because tools/unattended/unattended.sh@ad830ba9:617 carries the same guard and exits 2 first. The behaviour is also not new: at the base, run_tick already dropped the exit code and the filter already hid any `resolve_python:` line. The fix is harmless and would print a reason for any non-zero tick exit. | sound | - | - |
| 4 | seams | tools/runtime/resume-tick.sh@b9cea359:913 | medium | medium | confirmed | Judged by reading; I did not re-run the finder's probe. In owner_items.py raise_owner_item prints `mail — posted` and the item line, then, where a push is due, calls push_owner_item, whose first act is a second check_push_text. That subprocess.run has a timeout (READ_TIMEOUT_S) and only a `finally`, and main() catches only Refused, so a TimeoutExpired there escapes as a traceback with a non-zero exit after the post. run_session_stop tests `rc != 0` first and looks for `mail — posted` only in the else arm, so a posted item is logged as `session-stop-unreported`. The next tick gets `mail — duplicate`, prints `already open` and returns before any push. check_push_text's gap is older than the diff, but the new caller and the wrong health event come from this diff. Contained: it needs a slow second scan after a fast first one, and the item is still in the mailbox. Fix: testing for the posted line first is right. But the proposed catch makes the pre-post path raise `the item's text holds a token shape`, and as that is the verb's last line, the health event would record a token refusal for a timeout, again a wrong cause. The due push is also still lost after a second-scan timeout, although that scan re-reads the text the first one just passed. | unsound | - | new:posted-effect-judged-by-a-later-exit |
| 5 | seams | help/runtime.md:982 | low | low | confirmed | The new paragraph at help/runtime.md:979-984 names only `started`, `live`, `not started:`, `resume-tick: REFUSED` and `resume-tick: not run`. Under --build, resume-tick.sh can also print `· stopped: <n> restart(s) in an hour`, `· start failed: ...`, `· starting elsewhere`, `· liveness unknown · not started`, `· not started · claim ... not created` and `resume-tick: supervisor — not checked · --claims did not answer`, and the new filter in run_build passes every line that opens `supervisor — <slug> ·` or `resume-tick:`. The restart-cap line is explained elsewhere on the page (line 1972), but not here. Documentation only. The proposed rule is false for two lines: `· claim reaped · ...` and `· runtime.restarts unread, so its catalogue default 3 holds` both print before a start that can go on to succeed, so neither gives a reason that none was started. `liveness unknown` also does not mean that no supervisor runs. | unsound | - | class:two-answers-to-one-question |
| 6 | verification | tools/runtime/resume-tick.sh@b9cea359:900 | medium | low | confirmed | The branch at tools/runtime/resume-tick.sh@b9cea359:900-903 has no check. Searching tools, help and the build folder for `names no transcript` and `session stop — not read` finds the source line and no assertion. Every fixture case that runs the whole tick plants a transcript for each run it walks, and the `not read` checks in stopped-cleared grade the verb's own line, not the tick's. resume-tick.test.sh asserts nothing about the report, and spec 2 section 7 says only that its runs gain a stderr line. One sub-claim is wrong: if the RL_TRANSCRIPT sed stopped matching, stopped-tick, stopped-dry and stopped-refused would all go red, since each requires a stop to be reported from a planted transcript. The branch as shipped does what design step 1 says, and dropping `absent` would only move a `not read` line from the verb to stdout, so this is a coverage gap with no present wrong behaviour. The proposed arm goes red under its named staging, but it reaches only the no-transcript reason; the no-runtime-kit reason named in the same claim stays unchecked. | instance | - | class:rule-stated-with-no-check-that-fails |
| 7 | verification | tools/runtime/owner_fixture.py@05485af9:668 | medium | medium | confirmed | run_case_stopped_tick writes `own` once, then write_binding, then run_tick, which itself first runs --claims and copies the kits before the tick starts. check_owner_present reads yes only while now - st_mtime <= OWNER_PRESENT_SECONDS (600), and check_push_due falls back to `check_owner_present(repo) == "no"` when the kind is not in PUSHED_WHILE_PRESENT. Past 600 s (PINNED 2026-12-23) the push therefore goes out with the exemption removed, and no check in the case asserts presence. FX is `fxOwn`, the last of the four builds by name. The ledger records one whole tick outlasting 600 s and a bound raised to 900 s, so the window is reachable. The effect is contained: the emptied tuple was seen red once on AC1, and stopped-turn-end checks the same rule beside a fork that must not be pushed. The fix holds: derive_last_move and the LIVE/STALE test only compare TC_NOW - newest against the bound, so a future mtime reads LIVE, and check_owner_present reads it as present. The presence check must sit before the second write_transcript, which resets the mtime. In the other present-owner cases an expired presence reddens a check instead of passing it. | sound | - | class:fixture-passes-by-finding-nothing |
| 8 | verification | tools/runtime/run.py@261cfd36:569 | medium | medium | confirmed | run_plant_one_build builds `refused` from ("--build", ""), ("--build",) and ("--build", "--dry-run") only. I evaluated both patterns in bash: the shipped one and `^[^-]` both refuse the empty value and `--dry-run`, while `a/b`, `../x`, `a b` and `.x` are refused by the shipped pattern and admitted by the weak one. So the arm named `non-slug` stays green if the character class is lost, although spec 1 section 5 states the no-slash, no-leading-dot property as the security boundary. The effect is contained today: run_supervisors skips claim names holding a slash, colon or space and only acts on a name equal to ONLY_BUILD in the --claims list. With the added values, the weak pattern would reach the no-lease line and exit 0, so the arm would go red as the fix says. | sound | - | class:fixture-passes-by-finding-nothing |
| 9 | verification | tools/runtime/resume-tick.sh@b9cea359:1021 | low | low | confirmed | tools/runtime/resume-tick.sh@b9cea359:1021 sets seen=1 on the unread-tag path. The base has the same line without it, so the assignment is this diff's. My grep for `fleet tag is unread` over the .py and .sh files under tools finds only that line and an unrelated print in tools/runtime/supervise.py@5f609ef5:419, so no test asserts it. Without the assignment, the test after the loop would also print the `holds no live or held build lease of it` line. That is a misleading second message only; nothing is started either way. The proposed fix does not work: the scratch install the plant uses replaces render_playbook.py with a stub whose whole text is `print('a')`, so resolve_fleet_tag answers `a` whatever USERNAME and USER hold. The proposed assertion would fail on correct code. run_build_tick also takes no environment argument. | unsound | - | class:rule-stated-with-no-check-that-fails |
| 10 | verification | tools/runtime/owner_fixture.py@05485af9:743 | low | low | confirmed | Read from source, no fixture run. read_rows (tools/runtime/owner_fixture.py@05485af9:256-259) binds rc and never tests it. run_kit_verb turns a timeout into (124, '', ...), so a failed `--mail read` yields {}. In run_case_stopped_dry both `stops[0] == []` and `not w.read_rows()` then hold vacuously. The case has no raising twin, although the spec (line 359) says each case that must raise none has one. The new check is in this diff; read_rows itself is unchanged from the base. The effect is contained: in the same check, the push recorder and health.log are read from local files, and a tick that dropped --dry-run would normally show there and would lose the asserted `would raise ... (dry-run)` line. The proposed fix cures only this case. It also proves a separate, earlier read, not the read being graded, and it leaves the other emptiness checks on read_rows (for example `bad_rows` at line 613) with the same hole. | instance | - | class:fixture-passes-by-finding-nothing |
| 11 | intent | tools/runtime/run.py@261cfd36:183 | medium | medium | confirmed | Reproduced the message. I ran read_bound_key, extracted from lib-unattended.sh, over a conf with RESUME_ATTEMPTS="six". It printed `unattended: REFUSING - RESUME_ATTEMPTS is declared as 'six' ...`, and 0 lines matched the filter's two prefixes. The path is reachable: tools/runtime/resume-tick.sh@b9cea359:364-365 calls it before the --build branch at 1257 and exits 2. The earlier lease acquire does not catch the bad value, because unattended.sh only initialises RESUME_ATTEMPTS and RESUME_TURNS and never passes them to read_bound_key. run_tick returns stdout+stderr without the exit code, so run_build prints only the `run — <slug> · supervisor · epoch <n>` line and the tail, and returns 0. S6 requires every line explaining why no supervisor started, a refusal included. The base filter also hid this line, but this diff rewrote the filter to meet S6 and added help text sending the reader to the line above. It needs a malformed conf, so the effect is contained. The fix keys on the exit code rather than a prefix, so it covers read_bound_key, resolve_python and any other non-zero refusal. For a `resume-tick: REFUSED` exit it only repeats the reason. | sound | - | class:observed-by-claim-no-arm-discharges |
| 12 | intent | help/runtime.md:983 | low | low | confirmed | run_tick (tools/runtime/run.py@261cfd36:154-163) catches subprocess.TimeoutExpired together with LookupError and OSError and returns `resume-tick: not run · TimeoutExpired: ...`. That exception is raised only after the tick has run for TICK_BOUND, 600 s (PINNED 2026-12-23), and the captured output is dropped. run_supervisor_start launches the supervisor detached through run_detached, so one may already be up, or the `.starting` claim may be left behind. The sentence this diff added at help/runtime.md:982-984, that `resume-tick: not run` means the tick itself did not run, is therefore false for a timeout. The label in the code predates the diff, but the help claim is new. The impact is a misleading sentence on a rare path: the printed line still carries the TimeoutExpired text, and running the verb again is safe. Either form of the fix corrects it: the help states the timeout case separately, or the code gives a timeout its own `resume-tick:` line, which the filter still prints. | sound | - | class:two-answers-to-one-question |
