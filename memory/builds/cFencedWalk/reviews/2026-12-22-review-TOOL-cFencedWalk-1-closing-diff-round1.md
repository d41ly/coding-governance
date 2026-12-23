**Serves:** diff-review TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8
**Caused-by:** TOOL-cFencedWalk-1

# cFencedWalk port: Tier-2 closing diff review, round 1

*2026-12-22. Adversarial pass over the port of build cFencedWalk onto current main: five finder lenses (gov-reviewer), skeptic batches told to refute each finding (gov-skeptic), and one synthesis (gov-synthesizer). The units under review: the ENVIRONMENT attribution control in run-gates.sh and the landable-set readers (TOOL-cFencedWalk-1, -8), the default bar read from `.unattended.conf` by `read_declared_gate_cmd` in the pre-push hook and in post-merge (TOOL-cFencedWalk-2, -7), the scaffold's nested-checkout cut (TOOL-cFencedWalk-3), and the root-walk survey record (TOOL-cFencedWalk-4).*

Reviewed range: dcfa9270975ba9024882c83fb845c5c2a2e6a9e0...a4fa01467866d15618c1261dda9326809c768374. ROUND: 1.

## Verdict: CLEAN WITH FIXES

No blocker and no high. Three medium items and three low items, covering 8 confirmed findings.

The main defect is that the new `.unattended.conf` parser admits files that sourcing reads differently. The hook and post-merge can therefore choose a different default bar from the one the unattended driver runs. Three findings describe it, and it is contained: no payload runs, and the bar must still be tracked, unmodified and declared.

The other two mediums are a spec body that contradicts the built control, and an untested equality branch that every default push in this repo takes.

The six slow suites holding the new arms have not been run. The units' behaviour was checked with scratch probes only, so a green bar has not yet been observed for this range.

## Review shape

Intensity full, raw 10, confirmed 8, refuted 0, merged 2, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 1 | 0 | 0 | 1 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 3 | 0 | 1 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 0 blocker, 0 high, 3 medium, 3 low (6 items).

Tally by raw confirmed finding: 0 blocker, 0 high, 5 medium (ids 1, 3, 5, 8, 9), 3 low (ids 6, 7, 10), 8 in total.

Ids 2 and 4 are duplicate refutations counted as merged confirmations. Id 2 duplicates id 1 and id 4 duplicates id 3, so both fold into item 1 and neither is counted again.

## Run integrity

- Lenses: 5 of 5 returned, 0 died. Skeptic batches: 5 of 5 returned, 0 died.
- 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 2 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 8 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 with no proposal, 0 not judged.
- Severity on confirmed findings: 0 ungraded by the skeptic, 1 re-graded by the skeptic (id 6, medium to low).
- Unverified findings: none. 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: 7 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 92 items, acquired by the harness from `--for-diff dcfa9270975ba9024882c83fb845c5c2a2e6a9e0..HEAD`, each assigned to exactly one of 5 lenses: security 19, correctness 19, seams 18, verification 18, intent 18.
- By design: the caller's byDesign, plus 2 invariants from the checklist's by-design block.
- Refuted findings shown: 0. Same-address pairs shown: 0. No twin is flagged.
- Dispositions: unclassed `refuse`. 92 class slugs were handed, and 258 leg names were read from tools/gate-legs.json.
- Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.

## Items

### 1. MEDIUM: `read_declared_gate_cmd` admits confs that sourcing reads differently (ids 1, 3, 9)

**Where:** `.githooks/pre-push@21500953:1303`, with the header claim at `.githooks/pre-push@21500953:1302`. The byte-identical copy is at `tools/run-gates/post-merge.sh@edabeef3:192`.

**What is wrong:** the parser scans one line at a time. It refuses only lines that source another file at column 0, and lines that name the literal token `GATE_CMD` in a shape it does not admit. It passes every other line over. It cannot see shell control flow, heredocs, line continuations or indirection, while the unattended driver sources the file (`tools/unattended/unattended.sh@9eaba2e7:812`, `. "$CONF"`). These confs, probed by the finders and the skeptics, parse with rc 0 to one value and source to another:

- `if false; then` / `GATE_CMD="bash tools/x.sh"` / `fi`: the parse gives `bash tools/x.sh`, and sourcing leaves it unset (id 1).
- A heredoc body, `: <<'X'` / `GATE_CMD=...` / `X`: the same split (id 1).
- A trailing `GATE_CMD=` inside `if [ -n "${CI:-}" ]; then ... fi`: the parse gives the CI bar, and sourcing gives the plain one (id 3).
- `_k=GATE_; eval "${_k}CMD=..."` and `eval "GATE""_CMD='bash evil.sh'"`: the parse keeps the earlier plain value, and sourcing gives the eval'd one (ids 3, 9).
- `builtin source f`, `command . f` and `eval "$(cat f)"` get past the source-line refusal (id 1).
- The merged duplicates add a backslash continuation (`echo \` / `GATE_CMD=...`) and a multi-line string, both splitting the same way.

This breaks the header's rule that any shape where the two readers could read different bars must refuse. It also breaks spec TOOL-cFencedWalk-7 S1, which says an admitted line reads the same value sourcing would give it. The base read the conf with `eval` in a subshell, which agreed with sourcing, so this diff introduced the defect.

**Consequence:** with GOV_GATE_CMD unset, the pre-push hook and post-merge grade with a default bar the unattended driver never runs. The driver's `--decide` comparison (`_gbar != GATE_CMD`) then reads a mismatch on every close. No refusal fires, so the "cannot disagree silently" property that TOOL-cFencedWalk-2 S3 and -7 were built to give fails.

Containment: the value still goes through check_bar_command (tracked, unmodified, declared). No payload runs, and a pushed tip gains no power it lacked under the old eval. The security model holds.

**Fix (judged SOUND by the skeptic on all three findings):** make the parser deny by default. Refuse with DG_WHY any non-comment, non-blank line that is not a plain column-0 `NAME=value` assignment in one of the three admitted value shapes. This catches compound-command keywords (`if`/`then`/`fi`/`case`/`while`/`for`/`{`/`(`/`function`), heredocs (`<<`), `eval`, `builtin`, `command`, `declare`, `printf -v`, `read`, indirect expansions and trailing-backslash continuations.

Apply the change to both byte-identical copies. Add as `refuse` rows to the FW7CORPUS in `.githooks/pre-push.test.sh` and to post-merge's suite: the `if false; then` conf, the heredoc conf, the CI-conditional conf, the two eval confs and a `printf -v` row. Observe each one red against the current parser before the fix lands. Id 9's skeptic also accepts a narrower alternative: shrink the stated guarantee in the comment and in spec-7 S1 to lines that name the token, and record the residue.

**Left-shift gate:** the AC2 corpus compares the parser with sourcing one line at a time, so it cannot see a divergence that spans lines. Add a whole-file differential arm to the `pre-push self-test` leg. For every corpus file, the parser's DG_CMD must equal a sourcing subshell's GATE_CMD, or the parser must refuse.

### 2. MEDIUM: spec TOOL-cFencedWalk-1 S1 and AC1 describe an R==HEAD shortcut that was not built (id 8)

**Where:** `memory/builds/cFencedWalk/spec/2026-10-13-spec-TOOL-cFencedWalk-1.md@a9329771:35` (S1, lines 34-36), plus AC1 at line 125 of the same blob.

**What is wrong:** S1 says that when HEAD is R, "the R run is the control, nothing runs twice", and that the reason reads `green at R, which is its own commit`. AC1 asserts `ENVIRONMENT · green at R, which is its own commit`. The built derive_control_verdict (`tools/run-gates/run-gates.sh@302ab067`, around lines 5449-5489) has no R==HEAD branch. It always moves the R worktree to L's branch, or to the detached lsha, runs the leg there, and writes `green at R and at its own commit <sha8> in a clean checkout`. The canary asserts that with R at HEAD the control still runs. `which is its own commit` appears nowhere under tools/. Only the spec's rev-2 log line records the change, and the body still contradicts it.

**Consequence:** AC1 as written cannot pass against the shipped code. A builder or reviewer working from S1/AC1 could "fix" the code back to skipping the control at R==HEAD. That would reopen the hole rev-2 closed: a leg green on any detached HEAD would clear its own red (the TOOL-dEarlyRed-9 AC7 fixture). The effect is contained to a misleading spec. The October acceptance ledger also quotes the old string, but it is a dated record of what was observed, not intent.

**Fix (judged SOUND by the skeptic):** rewrite S1's R==HEAD sentence and AC1's second clause to match the build. The control always runs on L's own branch when it has one, including when R is HEAD. The reason reads `green at R and at its own commit <sha8> in a clean checkout`. Add the arm "a leg green on any detached HEAD stays OWN" to AC1's Red-when.

**Left-shift gate:** extend `spec tokens (a spec's own names resolve)` so that a back-quoted reason string in an AC must resolve to a literal in the unit's shipped code.

### 3. MEDIUM: no arm covers a conf that declares the kit runner itself (id 5)

**Where:** `.githooks/pre-push@21500953:1532` (`[ "$DG_CMD" != "bash $GATE_RUNNER" ]`) and `tools/run-gates/post-merge.sh@edabeef3:280` (`[ "$_v" != "$PM_DEFAULT_BAR" ]`).

**What is wrong:** these new branches keep the runner as the default bar when `.unattended.conf` declares the runner and GOV_GATE_CMD is unset. Every `.unattended.conf` fixture in pre-push.test.sh, pre_push_bar_selftest.py, pre-push.runlog.test.sh and run-gates.evidence.test.sh declares some other script. The diff deleted build_bg_tree's fixture-wide declaration and added none that names the runner.

**Consequence:** this repo's own `.unattended.conf:47` and the shipped `.unattended.conf.example:61` both take this branch on every default push. If the spelling of GATE_RUNNER drifted from the declaration, the runner would be treated as a set GOV_GATE_CMD. Its per-tree GREEN verdict would no longer be a candidate, every push would run FULL, and the run log's `bar=default` would change. No suite would turn red. Nothing breaks today, so the gap is contained.

**Fix (judged SOUND by the skeptic):** add a BG arm that commits `GATE_CMD="bash $KIT_REL/$RUN_GATES/run-gates.sh"` and pushes with GOV_GATE_CMD unset. Assert that the "GOV_GATE_CMD is unset, so the bar is the GATE_CMD" line is absent and that the run log reads `bar=default`. Add a matching post-merge evidence arm asserting that "post-merge: bar — no GOV_GATE_CMD" is absent and the default runner runs. Show each arm red against a staged hook whose comparison is negated.

**Left-shift gate:** `pre-push bar self-test` should carry one fixture whose conf equals the repo's own declared shape, so the dogfood path is always armed.

### 4. LOW: the ENVIRONMENT route-fixture row cannot fail when ENVIRONMENT leaves CLASSES (id 6)

**Where:** `tools/run-gates/verdict_flow.py@ba5c05a5:1317` (the fixture row), with CLASSES at `tools/run-gates/verdict_flow.py@ba5c05a5:225`.

**What is wrong:** run_fixture_route compares only the route column (`f[3]`). If ENVIRONMENT were dropped from CLASSES, read_attribution would read the class as `-`. derive_route still returns `ask` for blocks=pass, and `probe-repair` for block, which is the same answer ENVIRONMENT gets, so the new row stays green.

**Consequence:** the regression would show only as `-` in the routing record's class column and in the printed `route  <leg>  <class> · …` line. The finder graded this medium. The skeptic re-graded it low because no route changes, and that grade is taken here.

**Fix (judged SOUND by the skeptic):** in run_fixture_route, also assert each leg's class column, e.g. `{f[0]: f[1] for f in read_routing(run)}['e'] == 'ENVIRONMENT'`. Or add `hit "$out" "route  x leg  ENVIRONMENT · pass · ask"` to the unattended AC5 arm. Confirm it goes red against a copy of verdict_flow.py with ENVIRONMENT removed from CLASSES.

**Left-shift gate:** fixture rows in the route fixture should compare the whole routing tuple, not one column. Add this to the project's bug-class checklist.

### 5. LOW: the outrun-the-wall threshold change has no arm (id 7)

**Where:** `tools/run-gates/run-gates.sh@302ab067:5899`, which reads `[ $((2 * sum)) -gt "$rem" ]` (base: `[ "$sum" -gt "$rem" ]`).

**What is wrong:** TOOL-cFencedWalk-8 S6 doubled the comparison to account for the control's second run. No test sets GATE_WALL between sum and 2*sum, and no test greps for `can outrun`. Spec 8 AC4 checks only the fixed prologue line.

**Consequence:** reverting to `sum` would silently drop the warning in exactly the case the control adds. The only effect is a missing warning line.

**Fix (judged SOUND by the skeptic):** add a run-gates.test.sh arm with GATE_WALL between sum and 2*sum of one red leg's R ceiling, and assert that the prologue prints `it can outrun the`. Show it red against `[ "$sum" -gt "$rem" ]`.

**Left-shift gate:** the `run-gates canary` leg should carry a boundary arm for each prologue warning.

### 6. LOW: a survey row pairs one blob's pin with another blob's line (id 10)

**Where:** `memory/gotchas/a-gate-that-walks-the-repo-root-reads-other-worktrees.md@fc8458d5:82`.

**What is wrong:** the row pins `tools/memory-tree/adopt-memory-tree.sh@8e76db98:846`, `:848`. In blob 8e76db98, line 848 is `read_tree_files() {`, and the `find .` walk is at :849. The :848 comes from blob ed10a2e1 at e5a3c791, the commit the table header names as the survey point. Commit a4fa0146 added the blob pins after 31a5a0f74 had inserted a comment line.

**Consequence:** spec-4 AC1 ("every hit it prints is a row of the record's table") fails when the predicate is re-run at the tip, and a later survey diff would report a phantom moved hit. The effect stays inside the record.

**Fix (judged SOUND by the skeptic):** pin the row as `@8e76db98:846`, `:849`, or pin both to ed10a2e1 with `:846`/`:848`. Make the header and every pinned blob name the same commit.

**Left-shift gate:** extend `positional (the citation check alone)` so that a `path@blob:line` pin must resolve to a line in that blob that matches the survey predicate.

review-shape kind=diff-review round=1 intensity=full at=synth raw=10 confirmed=8 refuted=0 merged=2 unverified=0 blocker=0 high=0 medium=5 low=3 agents=11 out-tokens=123843 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | .githooks/pre-push:1303 | medium | medium | confirmed | Confirmed by probe. I extracted read_declared_gate_cmd from .githooks/pre-push (lines 1303-1330) and ran it against two confs. With `if false; then` / GATE_CMD="bash tools/x.sh" / fi it returned rc=0 and p=[bash tools/x.sh], and eval of the same text left GATE_CMD empty. The heredoc conf (`: <<'X'` ... X) split the same way: p=[bash tools/a.sh], sourced empty. The parser reads one line at a time and has no view of shell context. Its only line-level refusals are a leading `.`/`source`, plus GATE_CMD in any shape other than the three it admits. That contradicts the header at 1295-1302, which says any shape where the parser and the sourcing driver (tools/unattended/unattended.sh@9eaba2e7:812 `. "$CONF"`) could read different bars must refuse. This diff introduced it: the base read the bar with `eval` (base pre-push:1340), which agreed with sourcing. tools/run-gates/post-merge.sh@edabeef3:192 carries the same text. Contained: the value still goes through check_bar_command, and a pushed-tip author could already declare any GATE_CMD under the old eval, so no new execution path opens. The effect is a hook/post-merge bar that disagrees with the driver's bar. | sound | two-answers-to-one-question | class:two-answers-to-one-question |
| 2 | correctness | .githooks/pre-push:1303 | medium | - | refuted | duplicate of id=1. It is the same defect in the same function (.githooks/pre-push:1303 and the byte-identical tools/run-gates/post-merge.sh@edabeef3:192): a line-by-line parse accepts a GATE_CMD= line that sourcing never applies. I reproduced its backslash-continuation case as well: `echo \` / GATE_CMD=tools/x.sh gave rc=0 p=[tools/x.sh] and sourced=[]. | instance | - | - |
| 3 | seams | .githooks/pre-push:1303 | medium | medium | confirmed | read_declared_gate_cmd (.githooks/pre-push:1303, byte-identical at tools/run-gates/post-merge.sh@edabeef3:192) is new in this diff; the base hook has no such function. It reads one line at a time and only checks lines that contain GATE_CMD, so `if`/`fi` lines and `eval` lines go through unexamined. I ran the extracted region myself. The conf `GATE_CMD="bash a.sh"` / `if [ -n "${CI:-}" ]; then` / `GATE_CMD="bash b.sh"` / `fi` gave rc=0 DG=[bash b.sh], but sourcing it gave [bash a.sh]. The conf `_k=GATE_; eval "${_k}CMD=\"bash evil.sh\""` gave rc=0 DG=[], but sourcing it gave [bash evil.sh]. That breaks spec -7 lines 33 and 40 (an admitted conf must read what sourcing reads). The AC2 corpus at .githooks/pre-push.test.sh@a6ae82ec:2851-2877 compares the parser with sourcing one line at a time only. The damage is contained: the hook still has to vet a tracked, clean bar, and a pushed tip could already declare any vetted bar plainly. So this is a mismatch between the hook's bar and the driver's bar, with no payload and no new power for an attacker. Medium. | sound | two-readers-of-one-config-one-re-derived | class:two-readers-of-one-config-one-re-derived |
| 4 | verification | .githooks/pre-push:1298 | high | - | refuted | duplicate of id=3. It has the same root cause: the line-by-line parser ignores multi-line shell context, and the AC2 corpus compares single lines only. Finding 3 already names that AC2 gap and asks for a whole-file test. My probe reproduces the multi-line string case: `X="\nGATE_CMD=green.sh\n"` gives parser rc=0 DG=[green.sh] while sourcing gives []. That is one more instance of the same defect, not a separate one. | instance | second-implementation-is-not-a-second-opinion | - |
| 5 | verification | .githooks/pre-push:1532 | medium | medium | confirmed | The branch is new in this diff. At .githooks/pre-push:1532 the hook runs `[ -n "$DG_CMD" ] && [ "$DG_CMD" != "bash $GATE_RUNNER" ]`, and at tools/run-gates/post-merge.sh@edabeef3:280 post-merge runs `[ "$_v" != "$PM_DEFAULT_BAR" ]`. I searched pre-push.test.sh, pre_push_bar_selftest.py, pre-push.runlog.test.sh and run-gates.evidence.test.sh. Every `.unattended.conf` fixture declares some other script: tracked-bar.sh, other-bar.sh, red-bar.sh, wrap-bar.sh, scripts/unattended-bar.sh or bar.sh. In pre_push_bar_selftest, arm 0 removes the declaration altogether. The diff deleted the fixture-wide `GATE_CMD="bash wrap-bar.sh"` from build_bg_tree and added none naming the runner. This repo's own .unattended.conf:47 declares `bash tools/run-gates/run-gates.sh`, so every default push here takes this untested equality branch. If the comparison broke, the runner would be treated as a set GOV_GATE_CMD and no arm would turn red. This is a real but contained verification gap. | sound | - | new:dogfood-shape-branch-with-no-arm |
| 6 | verification | tools/run-gates/verdict_flow.py@ba5c05a5:1317 | medium | low | confirmed | In verdict_flow.py, CLASSES is read in one place only: read_attribution at line 361, which maps a class outside CLASSES to `-`. derive_route (lines 392-399) returns `ask` for any class when blocks=pass, and its dict has no ENVIRONMENT key, so ENVIRONMENT and `-` both fall to probe-repair when blocks=block. run_fixture_route compares only `f[3]`, the route, through `got = {f[0]: f[3] ...}`, and never the class column. I grepped the tests: none asserts a `route  … ENVIRONMENT · …` line or the class field of the routing record, and the run-gates.test.sh hits check run-gates' own attribution lines. So dropping ENVIRONMENT from CLASSES would leave the new row green. The only effect of that regression would be a `-` in the routing record's class column and in the printed route line (lines 497 and 675), so I grade it low. | sound | - | new:fixture-compares-a-column-the-change-does-not-move |
| 7 | verification | tools/run-gates/run-gates.sh@302ab067:5899 | low | low | confirmed | At the base, run-gates.sh line 5845 reads `[ "$sum" -gt "$rem" ]`. At the tip, line 5899 reads `[ $((2 * sum)) -gt "$rem" ]`, so this diff introduced the change. A grep for 'outrun' across tools/run-gates/*.test.sh finds nothing. The canary at tools/run-gates/run-gates.test.sh@abfe72d1:3110 checks only the fixed line 'a red leg green at R runs once more at its own commit…' (tip line 5903). No test sets GATE_WALL between sum and 2*sum, so reverting the comparison would leave every suite green. The only consequence is a warning line in the prologue that would not print, which makes this low. | sound | - | new:changed-threshold-with-no-boundary-arm |
| 8 | intent | memory/builds/cFencedWalk/spec/2026-10-13-spec-TOOL-cFencedWalk-1.md:35 | medium | medium | confirmed | Spec 1 lines 34-36 (S1) say that when HEAD is R, 'the R run is the control, nothing runs twice', and that the reason reads `green at R, which is its own commit`. AC1 at line 125 asserts the same string. The shipped derive_control_verdict (run-gates.sh 5449-5489) has no R==HEAD branch: it always moves the R worktree to L's branch (or to the detached lsha), runs the leg there, and writes 'green at R and at its own commit <sha8> in a clean checkout'. Its header comment says 'So it runs even with R at HEAD'. Grepping tools/ for 'which is its own commit' finds nothing. The canary at tools/run-gates/run-gates.test.sh@abfe72d1:3116 asserts 'with R at HEAD the control still runs, on the branch'. So the spec body contradicts the code, and only the rev-2 log line records the change. The effect is contained to a misleading spec that could steer a later change, so medium. Outside the spec, the October acceptance ledger (build/2026-10-14-…-acceptance-ledger.md:14) also quotes the old string, but it is a dated record of what was observed, not a statement of intent. | sound | - | class:amendment-leaves-its-other-half-standing |
| 9 | intent | .githooks/pre-push:1302 | medium | medium | confirmed | I read read_declared_gate_cmd at .githooks/pre-push:1294-1325. Only two kinds of line are refused. One is a line that sources another file (`.`/`source`). The other is a line that names the token GATE_CMD, either as `GATE_CMD=*` with a value of the wrong shape or as a word-bounded match elsewhere. A line like `eval "GATE""_CMD='bash evil.sh'"` does not contain the literal token, so it falls into the `*)` arm and is passed over. DG_CMD keeps the earlier plain value. The unattended driver sources the file, so for that line it gets a different GATE_CMD. That breaks spec-7 S1 ('An admitted line reads the same value sourcing would give it', with the driver named as a by-value reader that must agree), and it breaks the header comment's claim that such shapes refuse. The gap is new in this diff: at base dcfa9270, pre-push:1340 eval'd the conf in a subshell, so it read the same value as sourcing. No payload runs in the hook, so the effect is two readers disagreeing about the bar, not a security hole. Medium fits. | sound | - | class:two-readers-of-one-config-one-re-derived |
| 10 | intent | memory/gotchas/a-gate-that-walks-the-repo-root-reads-other-worktrees.md:82 | low | low | confirmed | I re-ran the probe. `git rev-parse` gives 8e76db98 for the blob at a4fa0146 and ed10a2e1 for the blob at e5a3c791. In blob 8e76db98 the `find .` walks are on lines 846 and 849, and line 848 is `read_tree_files() {`. The gotcha row at line 82 pins `@8e76db98:846`, `:848`, so its second line number belongs to the other blob. The effect stays inside the record: the survey row is wrong and a re-run of the predicate would not match it. Low. | sound | - | new:blob-pin-paired-with-another-blobs-line |
