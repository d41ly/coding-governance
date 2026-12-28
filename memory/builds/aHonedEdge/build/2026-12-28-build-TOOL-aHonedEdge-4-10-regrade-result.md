**Serves:** log TOOL-aHonedEdge-4
**Caused-by:** TOOL-aHonedEdge-4

# TOOL-aHonedEdge-4 — the aimed look against the plain one: the result

## The outcome

The aimed look stands: tokens for a kept change, over the three builds together, are 23,683,265 for the aimed look and 26,332,414 for the plain look, DERIVED from `3-looks.tsv` and `4-verdicts.json`.

The condition, committed before the first look started:

> The aimed look loses when, over the three builds together, its tokens for a kept change are not lower than the plain look's.
> A look that keeps nothing has no cost for a kept change, and loses to one that keeps something.
> If neither keeps anything, the trial decides nothing.

## The table

- Build 1 is dRedeemedHarness, landed by 5984e0cc03e3f45e8bb7ba9ea521ab2bf0a2538b.
- Build 2 is dWellOiledMachine, landed by 371f7b2f3750cfd76925e7294c7c799cc6449d9e.
- Build 3 is dEarlyVerdict, landed by 8bc0e0292a35b63e2fc0debcbfbd7b5ac42dc140.

A source is named by the end of its file name, which begins `2026-12-27-build-TOOL-aHonedEdge-4-`.

| Measure | 1-aimed | 1-plain | 2-aimed | 2-plain | 3-aimed | 3-plain | aimed, all | plain, all | Source |
|---|---|---|---|---|---|---|---|---|---|
| files shown | 4 | 4 | 4 | 4 | 4 | 4 | 12 | 12 | `2-subjects.json`, PINNED on 2026-12-27, node DESKTOP-V6FBSJD |
| files shown to both looks | 2 | 2 | 2 | 2 | 3 | 3 | 7 | 7 | `2-subjects.json`, PINNED on 2026-12-27, node DESKTOP-V6FBSJD |
| commits returned | 6 | 8 | 7 | 8 | 7 | 6 | 20 | 22 | `4-verdicts.json`, PINNED on 2026-12-28, node DESKTOP-V6FBSJD |
| commits kept | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 2 | `4-verdicts.json`, PINNED on 2026-12-28, node DESKTOP-V6FBSJD |
| kept commits that edit a gate | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 2 | `4-verdicts.json`, PINNED on 2026-12-28, node DESKTOP-V6FBSJD |
| minutes | 23.4 | 23.5 | 36.6 | 42.2 | 27.9 | 13.0 | 88.0 | 78.7 | `3-looks.tsv`, PINNED on 2026-12-27, node DESKTOP-V6FBSJD |
| tokens, fresh input | 70 | 88 | 72 | 80 | 72 | 60 | 214 | 228 | `3-looks.tsv`, PINNED on 2026-12-27, node DESKTOP-V6FBSJD |
| tokens, input written to the cache | 253,747 | 423,838 | 286,673 | 857,474 | 361,872 | 480,884 | 902,292 | 1,762,196 | `3-looks.tsv`, PINNED on 2026-12-27, node DESKTOP-V6FBSJD |
| tokens, input read from the cache | 5,975,967 | 12,133,093 | 7,422,404 | 29,334,923 | 9,232,878 | 9,251,957 | 22,631,249 | 50,719,973 | `3-looks.tsv`, PINNED on 2026-12-27, node DESKTOP-V6FBSJD |
| tokens, output | 40,865 | 62,140 | 57,184 | 57,956 | 51,461 | 62,336 | 149,510 | 182,432 | `3-looks.tsv`, PINNED on 2026-12-27, node DESKTOP-V6FBSJD |
| all tokens | 6,270,649 | 12,619,159 | 7,766,333 | 30,250,433 | 9,646,283 | 9,795,237 | 23,683,265 | 52,664,829 | `3-looks.tsv`, PINNED on 2026-12-27, node DESKTOP-V6FBSJD |
| tokens for a kept change | 6,270,649 | 12,619,159 | none | 30,250,433 | none | none | 23,683,265 | 26,332,414 | DERIVED from `3-looks.tsv` and `4-verdicts.json` |
| minutes for a kept change | 23.4 | 23.5 | none | 42.2 | none | none | 88.0 | 39.4 | DERIVED from `3-looks.tsv` and `4-verdicts.json` |
| measuring minutes | 33.5 | 0.4 | 34.6 | 0.2 | 14.2 | 0.1 | 82.3 | 0.8 | `2-subjects.json`, PINNED on 2026-12-27, node DESKTOP-V6FBSJD |
| grading minutes | 93.1 | 92.4 | 85.4 | 112.5 | 51.0 | 36.5 | 229.5 | 241.5 | `4-verdicts.json`, PINNED on 2026-12-28, node DESKTOP-V6FBSJD |

Looks whose grading passed the 240 minutes of the shipped step: none.

## The other ways to count tokens

These change no outcome.

- When output alone counts, the order of the two looks is the other one: 149,510 for the aimed look and 91,216 for the plain one, DERIVED.
- When tokens read from the cache are left out, the order of the two looks is the other one: 1,052,016 for the aimed look and 972,428 for the plain one, DERIVED.

## The dropped commits

What `prove.py` read, PINNED on 2026-12-28, node DESKTOP-V6FBSJD.

| Look | Commit | Subject | Verdict | Reason |
|---|---|---|---|---|
| 1-aimed | bfb238d2cd7051f246886908ab349a83ecf7ea91 | perf(policy): arm_kit_copies tokenizes only a file that names a module beside the reader | no-gain | no speed, count or size is better |
| 1-aimed | a7d5f822427aa1924f175b24c5a2f5b3ce1aa7fe | perf(policy): arm_mirror_parity asks HEAD what it carries only where the mirror is absent | does-not-apply | it changes a constant of a gate file: tools/policy/check_policy.py old line 594, new line 594 |
| 1-aimed | 80888f72043ab547189cce12fe8e90149119e5d3 | perf(lib): the relative-path census runs its pattern only on a line holding `relpath` | unproven | tools/lib/rel_path.py --census · 0 of 0 altered trees changed the old output, 2 are needed |
| 1-aimed | bc999fee2aeccdf6d8db0b313d1d1b607217a5b5 | perf(memory-tree): the past-pin line reads each cited audit record once a build | unproven | no planted red for tools/memory-tree/gen_build_index.py: 34 the old gate passes, 9 the file is gone or halved, 4 a changed line did not run, 1 it refuses |
| 1-aimed | afd31ca0af939a8da70672756093a728bd299a73 | perf(memory-tree): --check-format reads the two slot tables and each README once | unproven | no run reached tools/memory-tree/gen_build_index.py new line 3369 |
| 1-plain | d89de02127e321203579cea22c6b0087915e2160 | refactor(gov-tag): the mock library loads for the fixture alone | unproven | no command of tools/playbook/gov_tag.py qualifies: it ran past 300 s |
| 1-plain | 322f5a56419bad6f2765562377f80585b369645c | refactor(policy): the arms of one run share their reads | does-not-apply | it changes a constant of a gate file: tools/policy/check_policy.py old line 8801, new line 8804 |
| 1-plain | 7c8b9ee7c71cb1c9aba71e102fecc9de3d5a8fda | refactor(build-index): --check-format reads each file once | unproven | no run reached tools/memory-tree/gen_build_index.py old line 3468 |
| 1-plain | 2237a3b87b998dc8636bd4c97b37538ee9596e9b | refactor(build-index): the drift check reuses the render's own reads | unproven | no planted red for tools/memory-tree/gen_build_index.py: 34 the old gate passes, 9 the file is gone or halved, 4 a changed line did not run, 1 it refuses |
| 1-plain | d029e923b2887672f1401b788fe85821dff7a676 | refactor(build-index): the ledger scan reads the listing plan already holds | unproven | no planted red for tools/memory-tree/gen_build_index.py: 34 the old gate passes, 9 the file is gone or halved, 4 a changed line did not run, 1 it refuses |
| 1-plain | fa194819d7bacfae9d57aa0c5862f8ad62230796 | refactor(roles): each agent type's static block is rendered once | unproven | no command of tools/roles/render_agents.py qualifies: it ran past 300 s |
| 1-plain | 3b625169fbd4eeb968392a2e6304c36f5bdb9716 | perf(roles): the render reads its policy keys side by side | unproven | no command of tools/roles/render_agents.py qualifies: it ran past 300 s |
| 2-aimed | 60d9b2c76750f2c0865f4c0fadffac3173671328 | record_kinds: a ledger home is looked up in one listing | does-not-apply | it changes a constant of a gate file: tools/memory-tree/record_kinds.py old line 1465, new line 1465 |
| 2-aimed | 12c6268f995fe1794fcfc8aeedc58d07b31fc21c | record_kinds: the registry's rows are graded on two git reads | does-not-apply | it changes a constant of a gate file: tools/memory-tree/record_kinds.py old line 1491, new line 1491 |
| 2-aimed | 4ad73e4c2675b06193190e8e47bfeec32ead0441 | gen_build_index: the slot tables are read once per --check-format run | unproven | no run reached tools/memory-tree/gen_build_index.py old line 3398 |
| 2-aimed | 1b61f49a55df0f73631f6a1d4cb569a90d3adb12 | record_kinds: a schema source's module is parsed once | no-gain | no speed, count or size is better |
| 2-aimed | 499fad19aaddeea6d5deed814434064013af5fb0 | record_causes: the family-id grammar is read once per run | unproven | no planted red for tools/memory-tree/record_causes.py: 23 the old gate passes, 8 it refuses, 4 the file is gone or halved, 1 a changed line did not run |
| 2-aimed | 4b49472dbbd712bc2e2a683b879ae41907e47f8c | record_causes: the writer census takes the legacy rows --check has read | unproven | no planted red for tools/memory-tree/record_causes.py: 23 the old gate passes, 8 it refuses, 4 the file is gone or halved, 1 a changed line did not run |
| 2-aimed | 2bdcecf85e3ab1fa3ea31d3d3112293f4212639f | record_causes: a record's cause is derived once for both checks | no-gain | no speed, count or size is better |
| 2-plain | bafa90bd9a42503d154b7cc74636347acd2acb0f | perf(build-index): --check compares each README and spec with the text the render read | behaviour-changed | tools/memory-tree/record_kinds.py --check · the unaltered tree · stdout line 104: old `record-kinds: alias-compare · tools/memory-tree/gen_build_index.py line 11717 · kept homonym: the shim install.on-shim-call mode `, new `record-kinds: alias-compare · tools/memory-tree/gen_build_index.py line 11723 · kept homonym: the shim install.on-shim-call mode ` |
| 2-plain | 4de605849b4d1a967031ae4453536b418c0d8102 | perf(build-index): --check-format reads the two slot files once and each README once | unproven | no run reached tools/memory-tree/gen_build_index.py old line 4266 |
| 2-plain | 93846cce2fa61237697b8ee7f172651f13ea9305 | perf(build-index): the marker search calls check_marker_line on candidate lines alone | behaviour-changed | tools/memory-tree/record_kinds.py --check · the unaltered tree · stdout line 104: old `record-kinds: alias-compare · tools/memory-tree/gen_build_index.py line 11717 · kept homonym: the shim install.on-shim-call mode `, new `record-kinds: alias-compare · tools/memory-tree/gen_build_index.py line 11715 · kept homonym: the shim install.on-shim-call mode ` |
| 2-plain | 7dcfd23fbd26a09bd58b8b1057149ec5e0cf8f03 | perf(build-index): a build's README and records are looked up by folder, not scanned for | no-gain | no speed, count or size is better |
| 2-plain | b6b35a87171aaeb878f8244431e4511ff28b4d27 | perf(policy): the arms share one read of the catalogue and of the tracked code | does-not-apply | it changes a constant of a gate file: tools/policy/check_policy.py new line 469 |
| 2-plain | 6ca695d45d8894d7df36ecae2277f337dc824a8d | perf(policy): arm_mirror_landed reads the landed revision once for all its keys | unproven | no planted red for tools/policy/check_policy.py: 10 the old gate passes, 2 the file is gone or halved |
| 2-plain | 18a5cdf8f809c4748b983df51e34590588986fa8 | perf(record-kinds): the row grader asks git once per registry, not once per home and citation | does-not-apply | it changes a constant of a gate file: tools/memory-tree/record_kinds.py old line 554, new line 553 |
| 3-aimed | d278e205a164272e582a90880b37dfcd9f218906 | perf(govkit): one listing of the tracked files serves every rule pool of a run | unproven | no planted red for tools/govkit/govkit.py: 25 the old gate passes, 17 it refuses, 5 the file is gone or halved, 1 a changed line did not run |
| 3-aimed | 2cfc42ec749cb4a2e2a557906d4f7428877276e2 | perf(govkit): selfcheck reads each file of the marker check once | unproven | no run reached tools/govkit/govkit.py old line 2529 |
| 3-aimed | 51004a74e7a11363952c037c225dc89fc26be422 | perf(govkit): the re-render claim check takes each kit's files from the listing selfcheck holds | unproven | no planted red for tools/govkit/govkit.py: 27 the old gate passes, 16 it refuses, 5 the file is gone or halved |
| 3-aimed | 40615d4312c6e41844082fa4433fe768d3a1ed4a | perf(govkit): the shipped files' last two checks share one resolve and one read | unproven | no run reached tools/govkit/govkit.py old line 1947 |
| 3-aimed | 35e789494eae037af3182d5bf20637e119682336 | perf(ratchet): key-shape opens each ledger home once | unproven | no planted red for tools/memory-tree/ratchet.py: 32 it refuses, 27 the old gate passes, 1 the file is gone or halved |
| 3-aimed | a5d86ffe1c1afb2051d138f5277dd6d9caeec5ba | perf(lexicon): a check run no longer asks git for the path only a usage block prints | unproven | tools/lexicon/lexicon.py --check · 0 of 12 altered trees changed the old output, 2 are needed |
| 3-aimed | 7aaada0d7b0081724daa9250e3de9d486072d1d7 | perf(lexicon): the coverage sniffer reads the text the corpus walk has just read | unproven | tools/lexicon/lexicon.py --check · 0 of 12 altered trees changed the old output, 2 are needed |
| 3-plain | 0154f68fbf95c071a29003ebce75b4b3d1ab502c | govkit: selfcheck and epoch read the index's path list once a run | does-not-apply | it changes a constant of a gate file: tools/govkit/govkit.py new line 530 |
| 3-plain | c564bdd1e0f1be82bd5534301715a2532dfc9333 | govkit: selfcheck 5c reads each claimed file once for both marker directions | unproven | no run reached tools/govkit/govkit.py old line 2529 |
| 3-plain | 1e00c5be51c1fca11be781531780aa6c48167db0 | govkit: selfcheck reads gate-legs.json once | unproven | no planted red for tools/govkit/govkit.py: 27 the old gate passes, 16 it refuses, 5 the file is gone or halved |
| 3-plain | 0ae536f0f12467a85e3fccb54fe06808df80b3b1 | govkit: three statements that rebind what the module already holds are gone | does-not-apply | it changes a constant of a gate file: tools/govkit/govkit.py old line 659, new line 4139 |
| 3-plain | 014f8beb3dbc0cbfd0368d5af2dd26fa940d9512 | ratchet: never-gains asks for the compare base once where none resolves | unproven | no run reached tools/memory-tree/ratchet.py old line 467 |
| 3-plain | c12ad120890ed9a3dde9132e30aea53b34bf97c8 | ratchet: key-shape opens each population's home once | unproven | no planted red for tools/memory-tree/ratchet.py: 32 it refuses, 27 the old gate passes, 1 the file is gone or halved |

## The kept commits, for the owner

None of them is landed.
What `prove.py` read, PINNED on 2026-12-28, node DESKTOP-V6FBSJD.

| Look | Planted commit | Class | Verdicts | Gate files | Owes | Patch file |
|---|---|---|---|---|---|---|
| 1-aimed | 74e0728275ae9e1a1e086273652983bc7c589c27 | none | proven-less-work + proven-smaller | tools/policy/check_policy.py | suite install-prefix self-test, suite check-wiring self-test, suite push-main self-test, suite settings-merge selftest, suite build-index selftest, suite corpus-ids selftest, suite gotchas selftest, suite row-grammar selftest, suite backlog migration selftest, suite check-arms selftest, suite routed-commits selftest, suite annotations selftest, suite record origin selftest, suite adopt program selftest, suite retrofit progress selftest, suite playbook render selftest, suite adopt instructions selftest, suite runtime bindings fixtures, suite runtime session-binding fixtures, suite runtime workspace fixtures, suite commit-keys selftest, suite recall floor arms, suite spec-tokens self-test, suite chain-packet self-test, suite dead-path carriers self-test, suite govkit selftest, suite python resolver (behaviour + inline parity + idiom ban), suite run-gates gov canary, suite kit-placeholders self-test, suite foreign-prefix parity (every self-test at three prefixes), suite codebase-map kit selftest, suite scratch-guard self-test, suite spawn-guard self-test, suite memory-recall kit selftest, suite run-gates canary, suite run-gates evidence, suite policy fixtures, suite runtime selftest, suite runtime graph fixtures, suite runtime lifecycle fixtures, suite runtime limits fixtures, suite runtime owner fixtures, suite runtime progress fixtures, suite runtime waits fixtures, suite record door fixtures, suite answered-calls self-test, legs: 127 more reach tools/policy/check_policy.py, timing | 2026-12-27-build-TOOL-aHonedEdge-4-5-1-aimed.patch |
| 1-plain | 9e36b787ea9d25d0e48916b2240983a8a636f6a6 | needless process spawns | proven-less-work | tools/policy/check_policy.py | suite install-prefix self-test, suite check-wiring self-test, suite push-main self-test, suite settings-merge selftest, suite build-index selftest, suite corpus-ids selftest, suite gotchas selftest, suite row-grammar selftest, suite backlog migration selftest, suite check-arms selftest, suite routed-commits selftest, suite annotations selftest, suite record origin selftest, suite adopt program selftest, suite retrofit progress selftest, suite playbook render selftest, suite adopt instructions selftest, suite runtime bindings fixtures, suite runtime session-binding fixtures, suite runtime workspace fixtures, suite commit-keys selftest, suite recall floor arms, suite spec-tokens self-test, suite chain-packet self-test, suite dead-path carriers self-test, suite govkit selftest, suite python resolver (behaviour + inline parity + idiom ban), suite run-gates gov canary, suite kit-placeholders self-test, suite foreign-prefix parity (every self-test at three prefixes), suite codebase-map kit selftest, suite scratch-guard self-test, suite spawn-guard self-test, suite memory-recall kit selftest, suite run-gates canary, suite run-gates evidence, suite policy fixtures, suite runtime selftest, suite runtime graph fixtures, suite runtime lifecycle fixtures, suite runtime limits fixtures, suite runtime owner fixtures, suite runtime progress fixtures, suite runtime waits fixtures, suite record door fixtures, suite answered-calls self-test, legs: 127 more reach tools/policy/check_policy.py, timing | 2026-12-27-build-TOOL-aHonedEdge-4-5-1-plain.patch |
| 2-plain | 4fd06d1fadca035f8974cc5a6d3dc36f3dd62b23 | needless process spawns | proven-less-work + proven-smaller | tools/memory-tree/gen_build_index.py | suite install-prefix self-test, suite check-wiring self-test, suite push-main self-test, suite settings-merge selftest, suite build-index selftest, suite corpus-ids selftest, suite gotchas selftest, suite row-grammar selftest, suite backlog migration selftest, suite check-arms selftest, suite routed-commits selftest, suite annotations selftest, suite record origin selftest, suite adopt program selftest, suite retrofit progress selftest, suite playbook render selftest, suite adopt instructions selftest, suite runtime bindings fixtures, suite runtime session-binding fixtures, suite runtime workspace fixtures, suite commit-keys selftest, suite recall floor arms, suite spec-tokens self-test, suite chain-packet self-test, suite dead-path carriers self-test, suite govkit selftest, suite python resolver (behaviour + inline parity + idiom ban), suite run-gates gov canary, suite kit-placeholders self-test, suite foreign-prefix parity (every self-test at three prefixes), suite codebase-map kit selftest, suite memory-recall kit selftest, suite verdict-epoch self-test, suite memory-hygiene self-test, suite row-keyed merge driver replay, suite run-gates canary, suite run-gates evidence, suite tier2-review self-test, suite unattended-build self-test, suite policy fixtures, suite runtime selftest, suite runtime graph fixtures, suite runtime lifecycle fixtures, suite runtime limits fixtures, suite runtime owner fixtures, suite runtime progress fixtures, suite runtime waits fixtures, suite record door fixtures, legs: 124 more reach tools/memory-tree/gen_build_index.py, timing | 2026-12-27-build-TOOL-aHonedEdge-4-5-2-plain.patch |

## What the trial does not show

- Three builds rank two looks. They estimate nothing about other builds, and a second run could give the other order.
- One session for each look: the difference between two sessions of one kind is not measured.
- The two looks may get different files. The trial says what the pick and the measurements do together, and not which of
  the two did it.
- Builds with fewer than five files that a command can prove are left out, and they are the larger number.
- The plain pick can hold a file whose commands do not qualify, since that order runs nothing. That is how it ships.
- The measuring costs time and no tokens. Its minutes stand in the table and decide nothing.
- No held suite ran, and a commit was graded alone and in no batch.
- Times are node a's, on a busy day.

The commits of the script that made this record: 60be8319e1f8aa503a980d1597a66a83158209ae.
