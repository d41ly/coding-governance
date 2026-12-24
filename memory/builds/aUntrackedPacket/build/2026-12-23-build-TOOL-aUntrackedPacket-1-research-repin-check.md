**Serves:** research TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aCountedHours-18

kind: research-return

# What the typed yes protected, and the machine check that replaces it

## What the refusal protects

TOOL-dGroundRules-88 (commit `399ec42de3`) and the execution plan's P0.3 (lines 315-366): a pin says which version of
each grading instrument a chain run is graded by, so a running agent cannot swap or loosen its own grader unseen. The
typed `yes` keyed that on who was asking. The machine check keys it on what the grader now answers.

## What was measured, 2026-12-23

Each old blob was written over its instrument in a throwaway worktree, and its graded output compared with HEAD's.

| move | output compared | answer |
|---|---|---|
| a blob against itself | schedule table, carries `--report`, deviations `--report` (254121 bytes, PINNED by the replay) | same |
| schedule 9720474e to 6184e571, comment only | schedule table | same |
| asbuilt fea6291c to 97c8f8fb | `--check` | different |
| bare-ids 50d0385f to ea671312 | roster, 1219 against 1214 units | different |
| carries 0b5fab9c to 2c306f2b, speed only | `--report` and `--build --exit`, both live builds | the old blob passed 2400 s, no answer |
| deviations 30a1f15b to 47182f20, speed only | `--report`, both live builds | the old blob passed 2400 s, no answer |

HEAD's instruments took 6 to 8 s (carries `--report`), 146 s (`--build --exit`) and 192 to 233 s (deviations), PINNED by the replay under the
load of eight other sessions. A worktree took 32 to 92 s to add, PINNED by the same replay.

So byte equality is a sound check, and it has a third answer. A speed fix can replace a version too slow to run, so a
limit of any useful length leaves that pair unmeasured, and unmeasured must never read as the same.

## The design picked

1. **One tracked pins file** in `memory/builds/dClosedLoop/build/`, holding the seven `- instrument:` lines and the
   re-pin records the packets carry today, in the grammar `PIN` and a widened `REPIN` read. Every packet at HEAD holds
   the same seven pins. The existing owner records are kept as they stand. The packet renders both from this file.
2. **The packet is local.** Its path becomes one fixed name, the one all 22 carry today, ignored by the root
   `.gitignore`, and the 22 tracked files are removed. With pins outside it there is no first render, so the first-render
   refusal and the kept `rendered at` go. `--write` writes the local copy. `--check` renders afresh, writes the local copy
   so its reader never holds a stale one, and grades the completeness and pin arms over the fresh text.
3. **`--repin <instrument>` inside a live run, from any shell.** In one throwaway detached worktree of HEAD, run the
   graded commands with HEAD's blob, write the pinned blob over the instrument, run them again, remove the worktree.
   Compare exit code, stdout, stderr and the packet's text, for each live build. One worktree and not two, so any path
   printed is equal. Commands run side by side within a phase, each at most 600 s (PINNED: this design's first limit).
   - SAME: the pin moves, and the record names both blobs, HEAD, the outputs compared and the live runs.
   - DIFFERENT, or UNMEASURED (a timeout, a traceback, a nonzero exit with empty stdout, a worktree that will not add):
     refused, naming what differed first or why it was not measured, and naming `--reason`.
   - The same with `--reason "<why>"`: the pin moves and the record adds the verdict, the outputs that differ, and the
     reason. It never waits for a person, and it is never silent.
   Outside a live run a re-pin moves the pin as it does at base.
4. **Removed:** `derive_caller`, `read_confirmation`, `AGENT_MARKERS`, the three `run-live-*` plants and every text that
   says the re-pin is the owner's.

Graded commands, by instrument, each beside the packet's own render: carries `--report` and `--build --exit`; deviations
`--report`; asbuilt `--check`; schedule its default table; the opening script `--check` and `--summary`; bare-ids and the
packet instrument through the packet's `--check`.

A timed-out command's whole process tree is ended, since the packet starts `carries.py` as a child and an orphan would
hold the worktree open.

## The readers that move with it

- `2026-10-20-build-PLAY-dClosedLoop-1-open.py`: stages packets at :393-398, and calls an absent one a finding at
  :557-569. It stops staging them, and stops asking for them.
- `tools/check-spec-tokens.py#scan_live_packets`: takes its builds from tracked packet paths, so with none tracked it would
  pass having looked at nothing. It takes them from the `slug` rows of `memory/project/chain.toml`. It must still
  print what it examined. Small: the file belongs to a sibling session.
- `tools/chain-packet.py`: `INSTRUMENT_BLOBS["packet"]` moves in the commit that moves the instrument, its reliance points
  read again, and its line on `--repin`'s owner check goes.
- `tools/chain-packet.test.sh`:396-399 lists its chain from tracked packets, and exits 2 below two: `chain.toml` too.
- `tools/check-spec-tokens.test.sh` and `tools/unattended/unattended.test.sh` plant stub packets: only where a changed
  reader breaks them.
- `tools/govkit/registry.toml`, the self-test row's prose naming "the tracked packets", then
  `python tools/run-gates/leg_factory.py --write`.
- Rows that go stale once 22 files leave (DERIVED: `git ls-files` at 2199c446a0): `gen_build_index.py --write` for the rendered links, and the shrinks of
  `positional-refs.txt`, `unpinned-facts.txt` and `record-kinds-legacy.txt` by their own tools. `check-dead-paths.sh`
  meets four test lines that name packet paths.
- No program reads a packet at a git ref. No hook, skill, guide or help page names one.

## Rejected

- Pins in the door's `INSTRUMENT_BLOBS`: three of seven, and a different meaning.
- Pins derived from the run's base: carries and deviations moved lawfully inside runs.
- Pins in the ignored file alone: a fresh clone would pin whatever HEAD holds, which is the swap itself.
- A syntax-tree compare: every speed fix reads as different.
- Comparing packets alone: it misses the departures report and the opening script.
- Editing `deviations.py` so a declared write never hides the pins file: its own pin would move for no ruling's need.

## The one step this leaves

Changing the packet and opening instruments moves their own blobs, so their two pins are stale once this lands and the
packet join is red for the live runs dTotalRecall and dWellOiledMachine. This build may not run a real re-pin. An
agent runs it at the landing with a reason. The pins file is seeded with the pins as the packets hold them, never with
the new blobs.
