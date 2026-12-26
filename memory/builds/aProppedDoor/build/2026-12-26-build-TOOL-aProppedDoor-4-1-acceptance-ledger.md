**Serves:** log TOOL-aProppedDoor-4
**Caused-by:** TOOL-aProppedDoor-4

# Acceptance ledger — TOOL-aProppedDoor-4, the kickoff opens the build as a run

Node `a`, 2026-12-26. The unit's builder made each observation by a direct run. No suite, gate or bar ran. "Before" names the files at
`515edc50`, or at `bafb40d4` where a line says so. "The clone" is a clone of this repository under `%TEMP%` whose remote is a bare
repository, with this pass's files on `main`, `WIRING_CHECK="true"` and `RUN_CLAIMS="off"`. "The block" is the text of check 12 alone, cut out of
`tools/unattended/check-unattended.sh` and run with a `fail` that prints and with the conf keys given to it.

**Evidences:** TOOL-aProppedDoor-4

- AC1 — `awk '/^## Step 5 /,/^## Step 5b/' skills/session-kickoff/SKILL.md` — `--open-build` stands in the table, on two rows; `Where no run can open`
  comes after it, and `Ready — say go` last. The file is 19435 bytes (PINNED) against its row of 19456. Before, at `bafb40d4`, the same command
  printed no `--open-build`.
- AC2 — the block — over the engine as built it printed nothing. With its `--open-build` text taken out it printed `the kickoff engine never
  names --open-build`, and over the engine of `bafb40d4` the same. With the READY prompt string taken out it refused with the reworded message.
  Before, the block of `515edc50` printed nothing over the engine without `--open-build`. Broken so that the arm reads the path with the verb's name
  beside it, and not the text, it printed nothing either.
- AC3 — `--open-build tTick --keepalive-id k1` — in the clone, exit 0 after 171 s (PINNED), `phase: RUNNING`, and no `hold-until` in `RUN.md`. The
  prompt record was the brief of `81f4a60f45` with its build's name changed, and a search found "as one attended build" and "No merge and no push" in it. The
  `AskUserQuestion` payload of its session then made `gate-guard.js` exit 2, naming `tTick`, `RUNNING` and `LIVE`. Before the opening, with the same
  folder and no run record, the same payload exited 0. The folder of `aNarrowedTick` at `81f4a60f45` holds no `RUN.md`.
- AC5 — `grep -c -- '--open-build <slug> --attended' .claude/skills/build/SKILL.md` — 1, and 0 before. `grep -c 'so this run is ATTENDED'` gives 0, and 1
  before. `grep -n 'explicit ask'` prints two places, and each names a build with no run. Before it printed one, which named every build.
- AC6 — `grep -c 'No token, no prompt path' memory/guides/UNATTENDED-VERBS.md` — 0, and 1 before. `grep -c "Step 5"` gives 7 there and 4 in the Skill
  (DERIVED), and 0 in both before. `grep -c 'narrow exception'` over the Skill gives 0, and 1 before. The Skill is 11628 bytes against its
  row of 11629, and the protocol 68348 against 68374 (PINNED).
- AC7 — `git grep -nw "owner's go\|kickoff's go\|after go"` — each place it prints speaks of a build with no run. Before, it printed the
  runbook, the help page, the roles README, the brief skeleton and the `/build` template, and none of them did. `grep -c 'the session that started this
  one' help/open-build.md` gives 1, and 0 before.

Owed to the close: AC4, whose reader only the main loop may start, with the text and the two questions in
`memory/builds/aProppedDoor/build/2026-12-26-build-TOOL-aProppedDoor-4-reader-trial.md`; and the `--check` half of AC5, `bash tools/roles/adopt-roles.sh --check`, which is a
gate, so here `--scaffold` was run again over its own output and changed nothing. The new arm of `tools/unattended/check-unattended.test.sh`, beside the
arms of check 12, was observed by hand: over the fixture it writes the block printed nothing, and with the `--open-build` text of the fixture
deleted, as the arm deletes it, it printed the message the arm quotes.

The main loop ran what the builder could not, after the merge, 2026-12-26 on node a.

**Evidences:** TOOL-aProppedDoor-4

- AC4 — `handoff.py render --role gov-researcher` — two readers, one for each engine. Over the new one the first answered `--open-build <slug>
  --keepalive-id <id>` for the opening of `aNarrowedTick` and `/build` with `--attended` for the typed words. Over the engine of `bafb40d4` the second
  stopped for a go. The answers and what the trial cannot show are in `2026-12-26-build-TOOL-aProppedDoor-4-reader-trial.md`.
- AC5 — `bash tools/roles/adopt-roles.sh --check` — exit 0 over the merged tree.

## The opening's front matter

A rehearsal found that the prompt path's step 3 in `tools/unattended/VERBS.template.md` ordered front matter that its own opening refuses. The fix
pass of 2026-12-27 on node a corrected it and ran `tools/memory-tree/gen_build_index.py --write` in a scratch clone at `886d5d28`, since
removed, over a new build folder `aFreshHinge`. No opening, suite, gate or bar ran.

- As the old text orders, with `slug`, `node`, `opened`, `streams`, `roster`, `ids` and `authorized-by: prompt`: refused, "'node' is a derived
  front-matter key", and it asks for the `node`, `roster` and `streams` lines to be deleted.
- The same folder without those three: refused again, "no spec under this build carries a parseable **Status:** header, so the build status cannot be
  derived".
- As the new text orders, with `slug`, `opened`, `ids`, `authorized-by: prompt` and `status: OPEN`: written, and `--check` over the staged result was clean.
- With a first spec added to that folder: `--write` took `status: OPEN` out by itself and refused nothing. With `status: CLOSED` typed there instead, it refused.
  So the guide says that the generator removes the line, and not that it refuses it.
