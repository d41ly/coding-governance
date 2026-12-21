# TOOL-dWellOiledMachine-1016 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-1016

Each criterion was observed on 2026-12-20 on node a, first at the base `959250673` and then with the change applied. No
suite ran whole: each block a criterion names was cut into a scratch script with its set-up and run alone.

**Evidences:** TOOL-dWellOiledMachine-1016
**Caused-by:** TOOL-dWellOiledMachine-1016
- AC1 — through `checkSuiteLeg` the six commands answer as the table says, and none of the
  59 legs (PINNED 2026-12-20) over the bound is missed. The base hook misses 7 (PINNED 2026-12-20); a match at any word hits `cat`.
- AC2 — `unmatched` is empty, with 59 legs graded, 61 skipped and 120 in the manifest (PINNED 2026-12-20). At the base it
  named 8 legs, `runtime hook-cap fixtures` among them (PINNED 2026-12-20).
- AC3 — `unmatched` names `planted_bare.js` and no other leg. Over the base hook it names `planted_bare.py` too.
- AC4 — the first line the grep lists sets `ASK_HOOK`, the next defines `run_planted`, and both calls are below. The cut
  block prints four `ok` lines; at the base it prints `command not found`.
- AC5 — the cut arm 43 prints `nokit 1`, `drawn 1` and `exhausted 1`. At the base the last two print 0.
- AC6 — the five checks of the cut arm 50 print `ok`. The last prints `FAIL` with `messages.json` taken out, and again
  with both files in the pack and the old grep for `fact: record:`.
- AC7 — `toolchain_notes` is 150 bytes, 265 at the base (PINNED 2026-12-20), and the check prints no line naming it.
- AC8 — `grep -c 'node 22 or newer, per' AGENTS.md .claude/agents/*.md` counts 1 in each of the thirteen files, and none
  at the base. The cut arm 32 prints `ac3a 1` and `ac3b 1`; at the base both print 0.
- AC9 — `python tools/runtime/conformance.py --check-toolchain` exits 0 and its one line ends `0 refused`. At the base it
  exits 1 and names `tools/runtime/kit.toml` with its node-run fragments.
- AC10 — the first two planted roots exit 0, and the last two exit 1 on one refusal naming the descriptor of `fx`. The
  base check refuses the first root, and a check that counts any kit's table passes the last.
- AC11 — the cut parity arm prints three `arm ok` lines, with 52 legs graded and 68 exempt of 120 (PINNED 2026-12-20),
  and each leg the base arm names, 8 of them (PINNED 2026-12-20), is on a `skip:` line. Over the planted manifest it
  names `planted_bare.py` and `planted_fixture.py one-case` alone; without the suffix or the length test it hides one.

The new arms were seen red by the same cut blocks. The bare-script deny fails over the base hook, the `cat` allow fails
over a match at any word, and the new `36 AC9` arm of the runtime suite fails over the base check.

The two writers ran with the clone's `origin/HEAD` pointed at `main`, at `4ee3c0113`, and then put back. The clone
names the run branch there, and the first render wrote that name into the charter. The lock's renderer stamp moved from
1.61 to 1.62 (PINNED 2026-12-20), the version the renderer already held at the base.

Owed to the main loop: every leg of the spec's section 7, and the two suites run whole.
