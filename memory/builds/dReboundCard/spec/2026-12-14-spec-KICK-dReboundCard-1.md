# KICK-dReboundCard-1 — the startup card's tree cell names the tree the hook payload's cwd resolves to

**Status:** CLOSED · rev-2 · 2026-12-19 · node d · Tier-2 · base 8eb20618 · streams kickoff · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-KICK-dReboundCard-1-1-acceptance-ledger.md](../build/2026-12-14-build-KICK-dReboundCard-1-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-KICK-dReboundCard-1-deviation-1.md](../build/2026-12-14-build-KICK-dReboundCard-1-deviation-1.md) | deviation | — |
| [2026-12-14-build-KICK-dReboundCard-1-disposition-1.md](../build/2026-12-14-build-KICK-dReboundCard-1-disposition-1.md) | disposition | — |
| [2026-12-15-build-KICK-dReboundCard-1-flake-1.md](../build/2026-12-15-build-KICK-dReboundCard-1-flake-1.md) | flake | — |
| [2026-12-15-build-KICK-dReboundCard-1-leg-tail-1.md](../build/2026-12-15-build-KICK-dReboundCard-1-leg-tail-1.md) | leg-tail | — |
| [2026-12-15-build-KICK-dReboundCard-1-leg-tail-2.md](../build/2026-12-15-build-KICK-dReboundCard-1-leg-tail-2.md) | leg-tail | — |
| [2026-12-15-build-KICK-dReboundCard-1-leg-tail-3.md](../build/2026-12-15-build-KICK-dReboundCard-1-leg-tail-3.md) | leg-tail | — |
| [2026-12-15-build-KICK-dReboundCard-1-leg-tail-4.md](../build/2026-12-15-build-KICK-dReboundCard-1-leg-tail-4.md) | leg-tail | — |
| [2026-12-15-build-KICK-dReboundCard-1-leg-tail-5.md](../build/2026-12-15-build-KICK-dReboundCard-1-leg-tail-5.md) | leg-tail | — |
| [2026-12-15-build-KICK-dReboundCard-1-leg-tail-6.md](../build/2026-12-15-build-KICK-dReboundCard-1-leg-tail-6.md) | leg-tail | — |
| [2026-12-15-build-KICK-dReboundCard-1-leg-tail-7.md](../build/2026-12-15-build-KICK-dReboundCard-1-leg-tail-7.md) | leg-tail | — |
| [2026-12-15-build-KICK-dReboundCard-1-leg-tail-8.md](../build/2026-12-15-build-KICK-dReboundCard-1-leg-tail-8.md) | leg-tail | — |
| [2026-12-19-build-KICK-dReboundCard-1-flake-2.md](../build/2026-12-19-build-KICK-dReboundCard-1-flake-2.md) | flake | — |
| [2026-12-19-build-KICK-dReboundCard-1-runlog-325e112e.md](../build/2026-12-19-build-KICK-dReboundCard-1-runlog-325e112e.md) | log | KICK-dReboundCard-2 KICK-dReboundCard-3 KICK-dReboundCard-4 KICK-dReboundCard-5 |
| [2026-12-20-build-KICK-dReboundCard-1-flake-3.md](../build/2026-12-20-build-KICK-dReboundCard-1-flake-3.md) | flake | — |
| [2026-12-14-prompt-KICK-dReboundCard-1-1-prompt-writer.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-1-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-KICK-dReboundCard-1-2-orienter.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-1-2-orienter.md) | log | — |
| [2026-12-14-prompt-KICK-dReboundCard-1-3-prompt-writer.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-1-3-prompt-writer.md) | log | — |
| [2026-12-14-prompt-KICK-dReboundCard-1-4-spec-writer.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-1-4-spec-writer.md) | log | — |
| [2026-12-14-prompt-KICK-dReboundCard-1-5-prompt-writer.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-1-5-prompt-writer.md) | log | — |
| [2026-12-14-prompt-KICK-dReboundCard-1-6-builder.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-1-6-builder.md) | log | — |
| [2026-12-14-prompt-KICK-dReboundCard-1-brief.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-1-brief.md) | research | KICK-dReboundCard-2 KICK-dReboundCard-3 KICK-dReboundCard-4 |
| [2026-12-14-prompt-KICK-dReboundCard-1-spec-brief.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-1-spec-brief.md) | research | KICK-dReboundCard-2 KICK-dReboundCard-3 KICK-dReboundCard-4 |
| [2026-12-19-prompt-KICK-dReboundCard-1-1-spec-writer.md](../prompts/2026-12-19-prompt-KICK-dReboundCard-1-1-spec-writer.md) | log | — |
| [2026-12-19-prompt-KICK-dReboundCard-1-fold.md](../prompts/2026-12-19-prompt-KICK-dReboundCard-1-fold.md) | research | — |
| [2026-12-14-review-KICK-dReboundCard-1-closing-diff-review-round1.md](../reviews/2026-12-14-review-KICK-dReboundCard-1-closing-diff-review-round1.md) | diff-review | KICK-dReboundCard-2 KICK-dReboundCard-3 KICK-dReboundCard-4 |

<!-- /gen:spec-records -->

## 1. Goal

A session started in a worktree gets a card whose `tree —` cell names that worktree, so the scratch
guard admits its commits without a hand edit of the card. Today the cell names the tree the hook
process runs in, which is the primary tree for a desktop session whose hooks run from
`CLAUDE_PROJECT_DIR`. This is item 1 of the brief, its startup half, and acceptance A1.

## 2. Scope (IN)

- **S1** — `render_tree_cell` in `skills/session-kickoff/manifest-check.sh` renders the tree
  `CARD_TREE` names: its toplevel as git spells it, `worktree` or `primary` by whether
  `CARD_TREE/.git` is a file, and the branch, HEAD and dirt read in that tree, as §4 "The change"
  states. Observed by AC1 and AC3.
- **S2** — With no payload `cwd`, or one that resolves to the tree the verb runs in, the cell is
  byte-identical to BASE's and spends no git spawn beyond BASE's. Observed by AC2.
- **S3** — `derive_head_state` takes one optional argument, the tree its three git reads run in,
  defaulting to the current directory, so a call with no argument reads as it does at BASE.
  Observed by AC1 and AC4.
- **S4** — The comment above `render_tree_cell` and the one above `CARD_TREE`'s resolution say the
  cell names the payload's tree. `help/orientation-card.md` gains one paragraph saying which tree
  the `tree —` cell names at session start. Observed by AC5.
- **S5** — One new arm in `skills/session-kickoff/manifest-check.test.sh`, the `New arm:` line of
  §7. NOT OBSERVED by a criterion of §6: it is a suite arm, observed red and then green by the main
  loop at the close.

## 3. Non-goals (OUT)

- No re-point of a stored card from a later shell: that is `--card --rebind`, KICK-dReboundCard-2.
- No change to the append's re-render. `--card --append` reads no payload, so its `CARD_TREE` is
  the tree it runs in, and its cell stays as BASE renders it.
- The `now —` line of the replay and the `drift —` cell keep reading the tree the hook runs in.
- No edit of `tools/hooks/scratch-guard.js`, which a sibling session owns, and no change to what it
  refuses.
- The card's sections and byte budget and the READY grammar do not change.
- No change to `.claude/settings.json` or the hook fragments: the hooks keep running the checker
  from `CLAUDE_PROJECT_DIR`.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

none

## 4. Design

### The tree cell today

`render_tree_cell` (`skills/session-kickoff/manifest-check.sh#render_tree_cell`) prints
`TOPLEVEL`, `worktree` or `primary` by `[ -f "$ROOT/.git" ]`, and `HEAD_BRANCH`, `HEAD_SHA` and
`HEAD_DIRTY`. Its callers run `derive_head_state`
(`skills/session-kickoff/manifest-check.sh#derive_head_state`) first, whose three git calls read the
current directory. The script enters `ROOT` before any of this
(`skills/session-kickoff/manifest-check.sh@3863d647:272`), and `ROOT` is the toplevel of the
directory the process starts in (`skills/session-kickoff/manifest-check.sh@3863d647:269-271`). The
SessionStart hooks run `bash "${CLAUDE_PROJECT_DIR}/skills/session-kickoff/manifest-check.sh"
--card --write` and `--card --replay` (`.claude/settings.json@990db0b0:47`,
`.claude/settings.json@990db0b0:56`).

The same script already resolves the session's own tree once, as `CARD_TREE`: the payload's `cwd`,
when git places it in a repository, else `ROOT`
(`skills/session-kickoff/manifest-check.sh@3863d647:1059-1063`). The card FILE is written there
(`skills/session-kickoff/manifest-check.sh#write_card_file`). So a session in a worktree gets its
card file in the worktree while that file's `tree —` cell names the primary tree, which this
session's own card showed at BASE.

`render_tree_cell` has two callers. `render_card` calls it inside the `above=$(...)` subshell, before
`derive_drift_line`, which reads `HEAD_SHA` (`skills/session-kickoff/manifest-check.sh@3863d647:1187`).
The door's `body` arm calls it for a real-READY append
(`skills/session-kickoff/manifest-check.sh@3863d647:1903`).

### The change

`derive_head_state` gains one optional argument, a tree. Each of its three git calls runs as
`git -C "${1:-.}"`. With no argument it reads the current directory, as at BASE, so the `now —`
line and the append's stale-BASE check read exactly what they read today.

`render_tree_cell` reads, in this order:

1. It declares `top`, `kind` and the three names `HEAD_BRANCH`, `HEAD_SHA` and `HEAD_DIRTY` as
   locals, each initialised from the caller's value, and `top` from `TOPLEVEL`.
2. Where `CARD_TREE` is set and equals neither `ROOT` nor `TOPLEVEL`, it sets `top` to `CARD_TREE`
   and calls `derive_head_state "$CARD_TREE"`. Bash scopes dynamically, so that call writes the
   locals, and the caller's values are whole again on return.
3. `kind` is `worktree` where `${CARD_TREE:-$ROOT}/.git` is a file, else `primary`.
4. It prints the line in BASE's format, `tree — <top> · <kind> · branch <b> · BASE <sha> · <dirt>`.

`CARD_TREE` from a payload is git's own spelling, `rev-parse --show-toplevel` with its CR stripped,
which is the spelling `TOPLEVEL` holds. A payload `cwd` inside the tree the verb runs in therefore
compares equal to `TOPLEVEL` and takes the BASE path with no extra spawn. With no payload,
`CARD_TREE` is `ROOT` and the same holds.

The locals keep the caller's `HEAD_SHA` for `derive_drift_line`, which runs after the cell in the
same subshell. The drift cell's "not HEAD" compare therefore keeps reading the hook's own tree.

### Which writers this reaches

| Writer | `CARD_TREE` | The cell after this unit |
|---|---|---|
| `--card --write` from a hook with a payload | the payload's tree | the payload's tree |
| `--card --replay` re-key, a moved `keys —` view key | the payload's tree | the payload's tree |
| `--card --append`, which reads no payload | `ROOT` | as at BASE |
| a verb given `--session` and no payload | `ROOT` | as at BASE |

### What this does not check

- That the payload's `cwd` names the tree the session will commit in. A session that later moves to
  another tree needs KICK-dReboundCard-2's verb.
- A payload `cwd` in another repository: `CARD_TREE` already accepts any repository git resolves,
  and the cell names it, as the card file already lands there.
- The `kind` probe reads a `.git` FILE as a worktree, as BASE does; a submodule's `.git` file reads
  as a worktree too.

### Inventory

No identifier is minted. `derive_head_state` gains an optional argument and keeps its name.

### Files touched (estimate)

- `skills/session-kickoff/manifest-check.sh`
- `skills/session-kickoff/manifest-check.test.sh`
- `help/orientation-card.md`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp alone, since its `watch:` line names
  `skills/session-kickoff/manifest-check.sh`
- `memory/LIVE.md`, re-rendered by `gen_build_index.py --write`: dReboundCard's Landed-unclosed cell
  moves from 0 to 1, because the pass stages a product path outside the memory root
- what the same command re-renders for deviation record 1:
  `memory/builds/dReboundCard/README.md`, its record count and records table; this spec's generated
  records block; and the deviation-record count in
  `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-as-built.md`

### Alternatives rejected

- Running the hooks from the payload's `cwd`. It edits `.claude/settings.json` and every adopter's
  hook fragment, and a desktop session's hook has no other spelling of its tree than the payload.
- Re-entering `CARD_TREE` with `cd` before the card renders. Every other startup cell would then
  read the worktree too, the `now —` line and the drift compare included, which this unit does not
  intend.
- A second head-state reader for the tree cell. `derive_head_state` with a tree argument is the one
  reader, and a copy would be a second spelling of the same three reads (`[reuse]`).

## 5. Production-readiness checklist

- security — no new write path or surface. The cell is rendered from git's own output for a tree
  `CARD_TREE` already resolves, and the card file already lands in that tree.
- perf / scale — a payload naming another tree costs three git reads in that tree, `status
  --porcelain` the dearest of them. A payload naming the hook's own tree, and every verb with no
  payload, costs nothing more.
- error / empty / loading states — a payload `cwd` git does not place in a repository leaves
  `CARD_TREE` at `ROOT`, and the cell is BASE's. A tree whose HEAD is unborn reads `BASE unborn`, as
  `derive_head_state` already spells it.
- observability — the cell names the tree, its kind, branch, HEAD and dirt, as it does today.
- risks — a resume whose `keys —` view key moved re-renders the startup cells with the payload's
  tree, so a replayed card can change its tree cell. The scratch guard leaves a replay-written card's
  tree precondition unjudged, so no commit verdict moves.
- testing — one new suite arm in `skills/session-kickoff/manifest-check.test.sh`; the criteria of §6
  run the unit's own checker over a scratch clone.
- migration — none. A card stored at BASE keeps its cell until its next startup write.
- user docs — `help/orientation-card.md`.

## 6. Acceptance criteria

The fixture `F` is a scratch clone of this repository at the unit's commit, `A`, checked out on the
branch `rb-main`, and one linked worktree of it, `B`, made by `git -C A worktree add -b rb-wt B`.
`MC` is `bash skills/session-kickoff/manifest-check.sh`, run from inside `A`. `top(X)` is what
`git -C X rev-parse --show-toplevel` prints. Each criterion reads the stored card,
`A/.git/orientation/<sid>.md`.

- **AC1** — When `printf '{"session_id":"rb1","cwd":"%s"}' top(B)` is piped to `MC --card --write`,
  the stored card's first `tree — ` line, cut by `grep -m1 '^tree — '`, opens with
  `tree — top(B) · worktree · branch rb-wt · BASE ` followed by `git -C B rev-parse HEAD`.
  Red when: the cell names `top(A) · primary · branch rb-main`, which the same fixture at
  `8eb20618` prints.
  fixture: `F`, which the tree does not hold; the run builds it.
  cost: one local clone and one card write, about a minute on node d.
- **AC2** — When `MC --card --write --session rb2 </dev/null` runs, the stored card's first
  `tree — ` line equals `tree — top(A) · primary · branch rb-main · BASE <A's HEAD> · <dirt>`, the
  dirt `clean` or `dirty <n>` as `git -C A status --porcelain | wc -l` counts it.
  Red when: the no-payload path renders another tree, or spells the toplevel as `ROOT`'s shell
  form, `/c/...`, instead of git's.
  fixture: `F`.
- **AC3** — When `printf '{"session_id":"rb3","cwd":"%s"}' top(A)/skills` is piped to
  `MC --card --write`, the stored card's first `tree — ` line equals AC2's line.
  Red when: a payload naming a directory inside the hook's own tree takes the other path and
  renders a second spelling of the same tree.
  fixture: `F`.
- **AC4** — When `B` has moved one commit past `A` and the file drift-history.tsv in `A`'s git
  directory holds one reading naming `A`'s HEAD, piping `printf '{"session_id":"rb4","cwd":"%s"}' top(B)` to `MC --card --write`
  writes a card whose `drift —` line carries ` · HEAD · ` and whose `tree —` line names `B`'s HEAD.
  Red when: `render_tree_cell` leaves `B`'s `HEAD_SHA` behind for `derive_drift_line`, so the line
  reads ` · not HEAD · `.
  fixture: `F`, then `git -C B commit -q --allow-empty -m rb`, then the planted file: a header line
  `#utc`, `sha`, `signal`, `state`, `value`, `of`, tab-separated, and one row
  `2026-12-14T00:00:00Z`, `A`'s HEAD, `x`, `live`, `0`, `1`. Without the plant the line reads
  `drift — skipped:` in both trees and the criterion cannot fail.
- **AC5** — When `git grep -n 'payload' -- help/orientation-card.md` runs, it prints a line of the
  paragraph saying the `tree —` cell names the tree the session-start payload's `cwd` resolves to;
  and `git grep -n 'CARD_TREE' -- skills/session-kickoff/manifest-check.sh` prints a line inside
  `render_tree_cell`.
  Red when: the page or the function does not state which tree the cell names.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `manifest-check self-test` · `scratch-guard self-test` · `kickoff-manifest ratchet` · `docs` · `recall floor` · `recall floor arms` · `chain-packet self-test`

`manifest-check self-test` holds the new arm. It is a slow suite, run only on the owner's typed
`slow suites:` opt-in, and warned owed without it; the new arm is observed red and green by the
direct check its line names. `scratch-guard self-test` is the other suite whose guard names
`skills/session-kickoff/`, held alike. `kickoff-manifest ratchet` grades the re-stamped manifest.
`docs` grades the page. `recall floor` and `recall floor arms` are the legs whose guards name
`memory/`, which the re-stamp and the generated renders touch. `chain-packet self-test` is the leg
whose guard names `memory/builds/dClosedLoop/build/`, where the as-built view is re-rendered.

New arm: skills/session-kickoff/manifest-check.test.sh · covers AC1 · in the card-file block, after `run_card_file write` from the clone's primary tree with the second worktree as the payload's `cwd`, a `check_eq` that the stored card's tree cell names that worktree's toplevel, `worktree` and `branch card-wt2`; red at `8eb20618`, whose cell names the clone's primary tree · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the spec brief
  `2026-12-14-prompt-KICK-dReboundCard-1-spec-brief`, unit 1, and the prompt record
  `2026-12-14-prompt-KICK-dReboundCard-1-brief`, acceptance A1, grounded at `8eb20618`.
- rev-2 · 2026-12-19 · §4 §7 · folds `2026-12-14-build-KICK-dReboundCard-1-deviation-1`: Files
  touched gains the generated renders the pass commit carries, and the leg line names the leg whose
  guard the as-built view's path trips.

## 10. Reuse audit

The seams this unit extends: `skills/session-kickoff/manifest-check.sh#render_tree_cell`, the one
spelling of the tree cell; `skills/session-kickoff/manifest-check.sh#derive_head_state`, the one
reader of branch, HEAD and dirt, which takes a tree instead of being copied; and `CARD_TREE`, the
session's tree the same script already resolves for the card file. `python
tools/codebase-map/reuse_lookup.py "render the card tree cell from the session payload cwd worktree
branch head dirty"` ranked generic `tree`, `render` and `read_head_sha` names in other kits, none
reachable from this copy-installed engine; the seams above are this file's own.
Recall terms used: render the card tree cell from the session payload cwd worktree branch head dirty.
