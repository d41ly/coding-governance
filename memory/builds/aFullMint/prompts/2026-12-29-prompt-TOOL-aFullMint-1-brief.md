# Brief — aFullMint: a landing's version step owes nothing when it ends

**Serves:** research TOOL-aFullMint-1 KICK-aFullMint-2
**Caused-by:** TOOL-aFullMint-1

## The prompt

> Background (from the session that started this one):
> Found on 2026-12-28 while pushing local main of coding-governance to origin. The first lander run minted nine kits in commit 1c1da64da2 and its bar was red on 2 of 133 legs, both caused by that commit. They were repaired by hand in 1c1054c04e (review-harness 1.87 to 1.88) and f6e05f66b2 (manifest re-stamped, after checking that only version markers had changed). The next run was green and landed f6e05f66b2. The cost was one extra bar of about 35 minutes. Those commits are on origin/main and reproduce the case: run the mint at 3d96e5444d with base f995d2c6ff.
>
> Task:
> Fix two defects in the version step of `tools/push-main.sh` / `python3 tools/govkit/govkit.py mint` that can make a landing fail its own merge bar. Open it as an unattended build through `/unattended`, per this repository's charter; load `AGENTS.md` first.
>
> Defect 1, one mint pass is not enough. `govkit.py mint` raises a kit's version and rewrites that kit's marker in its `marker_carriers`. `tools/workflows/spec-audit-optin.js` carries the hooks kit's marker (`gov:kit agent-cap@`) but also ships in `review-harness`. So raising `agent-cap` changes `review-harness` bytes, `review-harness` is not raised in the same pass, and the `kit epoch (shipped bytes move, the version moves)` leg goes red. A second mint pass raised it and a third found nothing. The step should end only when nothing more is owed.
>
> Defect 2, the manifest stamp. A `memory-tree` raise moves the marker in `memory/guides/BUILD-METHOD.md` and `tools/memory-tree/check-memory-hygiene.sh`, both on the `watch:` line of `memory/guides/SESSION-KICKOFF.md`. The `kickoff-manifest ratchet` leg (check 5) then goes red. The lander's header says the mint does not re-stamp the manifest, so this is a documented gap: read why in the decision records before choosing a design. A safe re-stamp must happen only when the watched files changed in nothing but their version markers; a real content change must still go red.
>
> Check both landing paths: the attended one and `--prepare`/`--land`.
>
> Done means: a test for each defect, seen red on the old code first; a watched file with a real content change still reds; the lander's header and docs match the new behaviour. Slow self-test suites run only on the owner's typed `slow suites:` opt-in.
>
> Shared notes folder for this group of sessions (outside the repo; read siblings' notes there, leave hand-over notes or large findings there instead of pasting them into messages): C:\Users\daily-agent\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_b8301628-89db-43eb-9738-442984ad9aaf

The opening message of this session, written by another session, `local_b8301628-89db-43eb-9738-442984ad9aaf`, on 2026-12-29
and recorded with `--request` as e3f6effb81fd.

## Placement

request: e3f6effb81fd
placed-utc: 2026-12-28T23:10:57Z
disposition: new
build: aFullMint
playbook: none
reason: No live build owns this: aMendedFleet and aSmoothedDispatch, whose open asks name the two defects, are CLOSED, and live dShippedRelease edits cmd_mint but fixes neither. The request orders a build of its own: a feature, no patch.
evidence: memory/builds/aFullMint/prompts/2026-12-29-prompt-TOOL-aFullMint-1-brief.md:8-20; TOOL-aSmoothedDispatch-23; TOOL-aMendedFleet-108; tools/govkit/govkit.py@28bc87f7:15067-15130; skills/session-kickoff/manifest-check.sh@664af1fc:4596-4605
observations: 2
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
A landing's version step leaves nothing owed: no kit its own writes moved is left unraised, and no version marker it moved makes the kickoff manifest check fail.

### Items
1. Fix defect 1: the version step ends only when no kit is owed a version [planned TOOL-aFullMint-1]
2. Fix defect 2: a version marker moved in a watched file does not fail the kickoff manifest check, by a design chosen after reading the decision records [planned KICK-aFullMint-2]
3. Check both landing paths, the attended one and `--prepare`/`--land` [planned TOOL-aFullMint-1 KICK-aFullMint-2]
4. A test for each defect, seen red on the old code first [planned TOOL-aFullMint-1 KICK-aFullMint-2]
5. A watched file with a real content change still fails the check [planned KICK-aFullMint-2]
6. The lander's header and the docs match the new behaviour [planned TOOL-aFullMint-1 KICK-aFullMint-2]

### Acceptance
- A1 `govkit.py mint --base f995d2c6ff` over a clean checkout of 3d96e5444d raises `review-harness` in the same run as `agent-cap`; its result committed, a second run raises nothing and `GATE_PUSH_BASE=f995d2c6ff govkit.py epoch` prints no FAILED line.
- A2 No kit is raised twice by one run, and the run ends whatever the kits' markers name.
- A3 Over that same commit the kickoff manifest check prints no check 5 failure, with no stamp moved.
- A4 A commit that moves a marker and one other line of a watched file, or a value beside the marker on its line, fails check 5.
- A5 The same holds where the raised versions sit in the merge `--prepare` writes, not in a commit of their own.
- A6 Each new test arm fails on the code at BASE and passes on the build's.
- A7 The header of `tools/push-main.sh`, the texts of `mint` and the manifest check's own texts state what now holds.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, green at the push boundary through `bash tools/push-main.sh`. The legs nearest the change are `kit epoch (shipped bytes move, the version moves)`, `kickoff-manifest ratchet`, `kit version markers` and `govkit selfcheck`. The held self-test suites need the owner's typed `slow suites:` line, which this prompt does not carry, so any owed is named and not run; an arm is observed by a direct run of the arm.

### Non-goals
- Choosing how large a version step is, or raising a kit that declares no version.
- A version step that audits the manifest's claims, or writes its `last-audit` stamp.
- Moving any marker to another file, or changing which kit ships `spec-audit-optin.js`.
- Check 9 of the manifest check, which counts commits to watched files.

### Limitations
- Nobody answers during the run, so forks are decided by the build method and listed at the end.
- `mint --head` may name a commit that does not hold the raised versions, as `--prepare` passes it, so repeating the whole verb until it is quiet never ends: observed on 2026-12-29, three passes over one head raised `check-wiring`, `playbook-render` and `policy` three times.
- The epoch check does not see a move made inside a merge, so under `--prepare` a kit left unraised lands with no red at all.
- The manifest check ships to adopters and must stay a shell script with no new dependency.
- dShippedRelease, a live build, edits `cmd_mint` and `tools/push-main.sh` on an unlanded branch, so the change there stays small.
- `skills/session-kickoff/manifest-check.sh` is itself a watched file, so the pass that edits it carries the manifest's re-stamp.

### Reuse
- `cmd_mint`, `derive_epoch_state`, `write_version_carriers` and `derive_regenerate_argvs` in `tools/govkit/govkit.py`; `check_mint_verb` in `tools/govkit/selftest.py`.
- Check 5, its staged form and `blockstamp` in `skills/session-kickoff/manifest-check.sh`, and the watch-drift arms of its test file.
- TOOL-aMendedFleet-108, the open ask that names defect 2 and offers two remedies; its first is that a watched change that moves only marker lines owes no audit.
- TOOL-aSmoothedDispatch-23, the open ask that names defect 1: accept one lander run that raises every kit whose bytes its own mint moved.
- TOOL-aMendedFleet-65 §3, which left the stamp out because the lander cannot audit what the stamp claims.
- Recall terms used: `mint lander kickoff manifest watch last-audit re-stamp ratchet C5 marker version prepared-merge`

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt
