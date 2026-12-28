**Serves:** diff-review TOOL-aFittedClock-1 PLAY-aFittedClock-2 DEPL-aFittedClock-3
**Caused-by:** DEPL-aFittedClock-3

# aFittedClock — Tier-2 closing diff review, round 1

*2026-12-27. Subject: the three units of build aFittedClock, `tools/settings-merge.py`, `tools/govkit/`,
`tools/playbook/render_playbook.py`, `.claude/settings.json` and two help pages. Roles: one gov-reviewer over all of it,
correctness first, and one gov-skeptic over its two findings, each spawned directly. The main loop wrote this record from their
returns: no synthesizer ran, since there were two findings.*

**Range reviewed: `7a43f14791...a8f6d2ac1f`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER or a HIGH. Two MEDIUM findings were confirmed, and e4c2a55daa closes both.

## Findings

**M1 — the join replaces an adopter's own pack of a gov name** (`join-by-name-replaces-adopter-pack`, unit 1). At a8f6d2ac1f an
`update` that landed `settings-merge.py` alone joined each receipt fragment whose name had a pack row, and never read which
fragment that row came from. An adopter's own `stop-guard` pack was replaced by gov's at exit 0. The base left it alone.

- Skeptic: confirmed, medium, new in this diff.
- Fix: a fragment joins only where the row of its name holds no `fragment` key or one equal to the receipt row's path.
- Limit, as at the base: a later `apply` counts every receipt fragment as landed and replaces such a pack.

**M2 — a second `apply` with nothing committed refuses over the first run's own seed** (`second-apply-refuses-own-seed`, unit
3). The first run stages a seed and the next one skips it, so the seed was dirty before that run and no write of it. The base
refused it too, but AC1 promised the run.

- Skeptic: confirmed, medium. `apply --resume` and `update --write` over the uncommitted install refused the same way.
- Fix: at the first read, a path whose receipt row records an `oid` leaves the answer where `dirty_claimed_paths` does not call it
  dirty.
- Limits: a staged edit to a seed refuses once, and a file an adopter program wrote in an earlier run still refuses.

## Read and clean

- An operator's uncommitted work in either verb: the only paths that newly pass were clean before the run, or are
  `.gitattributes` on `apply`, both accepted in the spec.
- The source-mode return, the binding of `_pre_dirty` on every writing path, and the removal of the receipt pair.
- The timeout test: a written value is always the packs' sum plus 10.
- `resolve_kit_paths` over SDR's receipt, which moves only the harness kit, and over gov's own tree, which moves nothing.

The reviewer ran no arm and judged each by reading. The builders ran them, as the acceptance ledgers say.
