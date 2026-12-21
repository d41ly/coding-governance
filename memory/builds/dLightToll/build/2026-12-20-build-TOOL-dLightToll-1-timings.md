**Serves:** research TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6
**Caused-by:** TOOL-dLightToll-1

# dLightToll — the timings after the six units, against the base

Node d, 2026-12-20, at the merge of the last unit, 5d48ce2e2a, against the base 5de5f342fe. Other sessions loaded the machine throughout, so each figure is a range of runs taken minutes apart, not a benchmark. The figures before the build are in `2026-12-20-build-TOOL-dLightToll-1-baseline.md`.

## The three targets

| What | Before | After |
|---|---|---|
| `gen_build_index.py --write` after a one-record edit | 47 to 52 s | 11.8, 12.4 and 11.8 s (PINNED, node d, 2026-12-20) |
| `--dispatch` of TOOL-dGradedGrowth-10, replayed at aa78e65014, a miss | 218.3 s | 15.4 s with the stores warm, 39.2 s with them cold |
| the same dispatch, a hit | 100.4 s | 10.8 and 11.3 s |
| `annotations-read.js`, one Bash call | 1271 to 1338 ms | 62 to 93 ms, against 42 to 53 ms for a bare `node -e 0` |

The dispatch's before figures are the base code in the same replay tree; `driver.log` gave a median of 155 s over 121 real dispatches since 2026-12-06. (PINNED, node d, 2026-12-20)

## Where the after figures still go

- The index write is under 15 s only while the tag index holds the leg rows of the current reader versions. After any edit to a module a reader loads, the first runs parse every record: 19.5 to 20.1 s here, until `gov_tag.py where doc.build-method` rebuilt the rows in 194.8 s. That rebuild grew `.git/gov/index-s3.db` by about 600 MB, to 20.6 GB. (PINNED, node d, 2026-12-20)
- A warm dispatch miss is 15.4 s, just over the target.
- The first hit after a cold miss took 19.6 s, because the key replays that run's whole-store `git cat-file --batch` read of every spec revision, about 1.8 MB of object names. 10.3 s of it is that one replay. A warm miss records a short read, and the hits after it are about 11 s. (PINNED, node d, 2026-12-20)
- The hook's first call after a key change took 685 ms, which is the old read plus the write of the kept answer.

## Byte parity over the whole tree

In a scratch clone at 5d48ce2e2a, with no stores and no tag index of its own:

| Run | `check-spec-tokens.py` | `gen_build_index.py --write` |
|---|---|---|
| the base's `tools/` | 111.5 s | 47.0 s, no file moved |
| this build, cold | 33.4 s | 29.1 s, no file moved |
| this build, warm | 19.2 s | 18.7 s, no file moved |

The checker's stdout is the same bytes in all three runs, 3,688 bytes. The index writer's stdout is the same lines in all three, and no tracked file differs after any of them. The clone held no leg rows, so its index figures are the cold path. The parity of `chain-packet.py --check dLinkedLibrary` is unit 4's, in its acceptance ledger: 56,603 bytes each way, 33.4 s before and 10.5 s after. (PINNED, node d, 2026-12-20)
