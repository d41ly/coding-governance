**Serves:** diff-review TOOL-aKindredCheckout-1
**Caused-by:** TOOL-aKindredCheckout-1

# Closing diff review, round 1: aKindredCheckout, the policy mirror's reader across worktrees

Tier-2 · 2026-12-23 · on `branch/vigorous-rosalind-a5fd20` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 3 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The subject is the cumulative diff landing on main: the spec commit `cbdab87c` and the fix commit `ea90c633`. Line refs in the item below are pinned to their blobs at the reviewed sha `ea90c633`.

**Reviewed range:** `ff414327d9a1f3fa69676b11b53b919a11747b63...ea90c633dd5b9c922b47bc26d205ed463bc224c5`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or a high.
Both confirmed findings describe one MEDIUM defect: the reader crashes when it is pointed at a link to a subdirectory of a repository.
This diff introduced it, and the fix is one expression on one line.
I recommend folding the fix before the landing, with its fixture read seen red first.

## Review shape

Intensity **full** · raw **3** · confirmed **2** · refuted **1** · merged **0** · unverified **0** (0 uncertain) · precision **0.67**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| intent | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |

Adjudicated tally by item: 1 item, 0 BLOCKER, 0 HIGH, 1 MEDIUM, 0 LOW.
Adjudicated tally by raw confirmed finding: 2 findings, 0 blocker, 0 high, 2 medium (ids 1, 2), 0 low.
The tallies differ because ids 1 and 2 are one defect, found by two lenses. Both keep their binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 3/3 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 2 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: NEITHER `specs` nor `context` was supplied, so the lenses had only the range's commit messages.
- Checklist: 35 items acquired by the harness from `--for-diff ff414327d9a1f3fa69676b11b53b919a11747b63..ea90c633dd5b9c922b47bc26d205ed463bc224c5`, each assigned to exactly one of 5 lenses: security 7, correctness 7, seams 7, verification 7, intent 7.
- By design: none supplied (no caller byDesign and a block of 0).
- Refuted findings shown: 1. Same-address pairs shown: 0.
- Dispositions: unclassed `refuse`, 35 class slugs handed, 258 leg names read from `tools/gate-legs.json`.

No lens or skeptic batch died and no finding is outstanding, so this run is complete.

## MEDIUM

### M1 · The mirror reader crashes when `repo` is a link to a subdirectory of a repository (ids 1, 2)

**Where:** `tools/policy/policy-mirror.js@f90746a2:219`, in `readCheckout`, reached from `readPolicy` at `tools/policy/policy-mirror.js@f90746a2:223`.

**What is wrong:** `readCheckout` asks git for `--git-common-dir` and resolves the answer with `path.resolve(dir, common)`. In a primary checkout git prints that path relative to the real directory, for example `../../.git`. `path.resolve` works on the spelling of `dir` instead. Where `dir` is a symlink or junction to a subdirectory, the climb therefore starts at the link's own location and ends in the wrong place. `fs.realpathSync.native` then throws a raw `ENOENT`.

Two skeptics reproduced it. With `--repo ~/.claude/skills/session-kickoff`, a junction into this repository, `policy-mirror.js get runtime.agents-in-flight` exits 1 with an uncaught stack trace. The base reader at `ff414327` answers 6 for the same input, so this is a regression. These inputs still work:

- the same subdirectory passed by its real path;
- a link to the top of a checkout;
- a link into a linked worktree, where git prints an absolute path.

**Consequence:** `readPolicy` promises a value or a `PolicyRefusal`, and this throw is neither. The command line prints a stack trace and exits 1, where its refusal is exit 2.

The effect is contained, which is why both findings bind at medium. It needs a linked subdirectory, and the hook callers `spawn-guard.js` and `scratch-guard.js` pass a resolved checkout top. Two callers pass `process.cwd()`: `check-verifier-fanout.js`, which would report the agent limit as unreadable, and the forwarder written by `shims.py`, which would stay at `warn`. No one established that `process.cwd()` keeps the link's spelling there.

If the wrong climb lands on some other existing `.git`, no error is raised. The common dirs then compare unequal, and the false `mirror stale at` this unit removes could come back. That follows from the code and was not reproduced.

**Fix (judged SOUND by the skeptic on both findings):** resolve the real directory before applying git's relative answer.

```js
return { top, common: fs.realpathSync.native(path.resolve(fs.realpathSync.native(dir), common)) };
```

The skeptics ran this change in memory, and the linked paths then read the right value, fresh. An absolute answer is unaffected, and a missing directory still returns null first. This line is the only place in the file that resolves the common dir, and both calls to `readCheckout` pass through it.

**Left-shift gate:** add one read to the `mirror-linked-worktree` case in `tools/policy/check_policy.py`, run by the `policy fixtures` leg. Its `--repo` is a link (a junction on Windows, a symlink on POSIX), placed outside the scratch repository, to a subdirectory of the scratch primary checkout. It expects exit 0, the value `2`, and no `mirror stale at`. See it red on `ea90c633` before the fix. No one has run this arm yet. Disposition `gate:policy fixtures` for both ids.

## Refuted findings beside a confirmed one

Id 3 was refuted. It concerns the wording of a paragraph in `tools/policy/README.md`, a different defect from M1, so it is no twin and no flag is raised.

review-shape kind=diff-review round=1 intensity=full at=synth raw=3 confirmed=2 refuted=1 merged=0 unverified=0 blocker=0 high=0 medium=2 low=0 agents=9 out-tokens=33548 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/policy/policy-mirror.js@f90746a2:219 | medium | medium | confirmed | Reproduced. At tools/policy/policy-mirror.js@f90746a2:219 `path.resolve(dir, common)` is lexical. With --repo set to the existing link ~/.claude/skills/session-kickoff, git prints `C:/projects/coding-governance` and `../../.git`, and the CLI exits 1 with an uncaught ENOENT on realpath 'C:\Users\daily-agent\.claude\.git'. main() rethrows it because it is not a PolicyRefusal. It is a regression: the base source ff414327, compiled in memory at the same kit path, returned value 6 for the same input, and head threw. Callers read: script-views.js readWriterBound catches the throw and reports the agent limit as unreadable, and the shims.py JS forwarder catches it and stays at `warn`. Both pass process.cwd(). I did not establish that process.cwd() keeps the link spelling in those callers, but the --repo path is reachable regardless. The effect is contained: it fails loudly or falls back, with no wrong value, and needs a linked subdirectory. Fix: I applied the proposed expression in memory. The linked path then read 6 fresh, and the worktree top and its tools/ subdirectory still read 6 fresh. readCheckout is the only place in this file that resolves the common dir, and both of its calls go through that line, so the class is cured. An absolute common dir is unaffected by the change, and a missing dir still returns null before the realpath. | sound | - | gate:policy fixtures |
| 2 | seams | tools/policy/policy-mirror.js@f90746a2:219 | medium | medium | confirmed | Reproduced at HEAD. With a scratch junction to a subdirectory of a primary checkout (one to a fresh scratch repo's a/b, one to C:/projects/coding-governance/skills/session-kickoff), `git rev-parse --git-common-dir` printed `../../.git`. `policy-mirror.js get prompts.author --repo <junction> --explain` then died with an uncaught `ENOENT ... realpath 'C:\Temp\claude\s\096923006743\.git'` at readCheckout:219 via readPolicy:223, exit 1. The path was climbed from the link's location, not the physical directory. The same subdirectory passed directly got past readCheckout, as did a junction to the checkout top; both reached the shim's ordinary refusal. The base blob, compiled at the same kit path, returned `prompt-writer` from `default` over the same junction, so this diff introduced the defect. The throw is a plain Error, which breaks readPolicy's documented contract at line 5 and misses main's exit 2 branch. The effect is contained: it needs a linked subdirectory, and it fails loudly in the reproduced case. The finder's silent-stale variant (the climb landing on another .git) follows from the code but I did not reproduce it. On the fix: I compiled HEAD with line 219 changed to `path.resolve(fs.realpathSync.native(dir), common)`; the same junction read `prompt-writer` with no `mirror stale at`. An absolute answer from a linked worktree is unaffected by path.resolve's base, and the realpath runs only after git succeeded in dir. readCheckout is the only place in this file that resolves a relative common dir, and both of its calls go through that line, so the class is covered. I did not run the proposed fixture arm. | sound | - | gate:policy fixtures |
| 3 | intent | tools/policy/README.md:438 | low | - | refuted | Pre-existing in its substance, and what the diff added is accurate. At base ff414327d9 the paragraph already read 'the two blob ids there, and takes a key from the mirror only while both ids match', although base readMirrorAt already compared presets.toml and the MIRROR_LEGACY_INPUTS. The 'two ids / both match' omission is therefore unchanged by this diff. The diff adds only the clause defining the kit's place (reader's own checkout where the git common dir is shared, else relative to repo's top). That matches readPolicy's own/base/kitRel code, and it is true of the catalogue. It does not say that only the catalogue uses the place. The same README section, just above (from line 398), says the preset store is keyed 'by the kit's prefix in its repository as the catalogue is', that the helper compares every MIRROR_KIT_INPUTS name by the kit's prefix and then every MIRROR_LEGACY_INPUTS path, and that a differing id reads STALE. So the store-only landing is documented there. Fix: unsound, because 'every input the mirror records' contradicts the code and that earlier paragraph: readMirrorAt compares its own expected list, 'never the keys the mirror records', and an expected input the mirror lacks is itself stale. | unsound | amendment-leaves-its-other-half-standing | - |
