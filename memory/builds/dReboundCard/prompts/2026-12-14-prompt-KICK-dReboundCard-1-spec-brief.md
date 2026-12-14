# Spec brief — dReboundCard: the design each unit's spec is written against

**Serves:** research KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-3 KICK-dReboundCard-4
**Caused-by:** KICK-dReboundCard-1

Read first: the build README and the prompt record `2026-12-14-prompt-KICK-dReboundCard-1-brief.md`.
Its A1 to A4 are the acceptance and its Non-goals the cut-line; every spec carries the criteria it
owns, and no criterion twice. Every unit edits `skills/session-kickoff/manifest-check.sh`, is Tier-2
(a shipped kit edit), and is ordered 1, 2, 3, 4. New arms go in `skills/session-kickoff/manifest-check.test.sh`
on `New arm:` lines; that suite is slow and held, so each arm's RED and GREEN are observed by a direct
check the spec spells. `tools/hooks/scratch-guard.js` and `tools/unattended/` are not this build's to
edit: a need there is an ask.

## What the orientation measured, at BASE 8eb20618

- The startup write's tree cell comes from `render_tree_cell` (`skills/session-kickoff/manifest-check.sh@3863d647:1956-1962`), which
  prints `$TOPLEVEL` and `derive_head_state`'s branch, HEAD and dirt: all read in the tree the hook
  process runs in. The SessionStart hooks run `bash "${CLAUDE_PROJECT_DIR}/skills/..."`, which is the
  primary tree for a desktop session started in a worktree. The same script resolves `CARD_TREE`
  (`skills/session-kickoff/manifest-check.sh@3863d647:1057-1063`) from the hook payload's `cwd`, and writes the card FILE there.
  Observed on this session: `.claude/orientation-card.md` in the worktree, its `tree —` cell naming
  `C:/projects/coding-governance · primary · branch main`.
- `--card --append` with a READY line re-renders the tree cell through the door's `body` arm
  (`skills/session-kickoff/manifest-check.sh@3863d647:1901-1905`), in the tree the append runs in. That is the only re-point today,
  and it needs a whole kickoff body.
- R5 (`skills/session-kickoff/manifest-check.sh@3863d647:2443`) reads the tracked set `git ls-files` builds (`skills/session-kickoff/manifest-check.sh@3863d647:2318`),
  which is the index: a STAGED brief already appends at BASE, and an untracked one is refused with
  `is not a tracked file` and no remedy. Probe: a scratch clone, a route naming an untracked brief
  exits 1 with R5; after `git add` the same route exits 0.
- `run_item_boundary` (`skills/session-kickoff/manifest-check.sh@3863d647:3055-3076`) runs `position.py <slug> --boundary <pointer>`
  under `CARD_POSITION_BOUND`, default 10. On node d that read took 16.0, 20.0, 20.0 and 24.6 s;
  `position.py --json` took 17.0 s. cProfile: 12.6 s of 16.3 s is `read_handover`, which runs
  `unattended.sh --plan <slug>`; that alone took 14.1 s, against 0.5 s for `--version`. The scratch
  guard starts `--card --boundary` DETACHED (`tools/hooks/scratch-guard.js@e5467b2f:3181`), so no session waits
  on it; the 10 s (DERIVED) bound kills it every time and the next shell call prints the skip line.

## Unit 1 — the startup card names the payload's tree

`render_tree_cell` renders the tree `CARD_TREE` names: its toplevel spelling, `worktree` or `primary`
by whether `CARD_TREE/.git` is a file, and branch, HEAD and dirt read with `git -C "$CARD_TREE"`. With
no payload `cwd`, `CARD_TREE` is `ROOT` and the cell is byte-identical to BASE's. `derive_head_state`
keeps serving the `now —` line as it does. Acceptance A1: a `--card --write` run with its cwd in repo
A and a payload whose `cwd` names worktree B of A writes `tree — <B> · worktree · branch <B's branch>`;
at BASE it writes A's. The append's own re-render is unchanged.

## Unit 2 — `--card --rebind --session <sid>`

A card verb, beside `--append`. Under the card lock, through the door, it rewrites two things and
nothing else: the `tree —` line, rendered by `render_tree_cell` in the tree the verb runs in, and the
READY line's branch field and `base <sha>` field, set to that tree's branch and HEAD. Slug, node,
Tier and gates keep their values, and every other line stays byte-identical. A missing card exits 2;
a card still reading `READY — none yet` exits 1, naming `/session-kickoff`, since there is nothing to
re-point. It prints one `rebound —` line naming the card, the old tree and the new one. Acceptance A2:
a card written and made READY in primary tree A, rebound from worktree B, names B in both places,
every other line unchanged by `diff`; and scratch-guard's tree precondition, run on a `git commit`
PreToolUse payload in B, admits where it refused before the rebind. The SKILL's `RESUME.md` and
`help/orientation-card.md` name the verb as the one-command re-point. File an ask for scratch-guard's
deny remedy (`renderOrientationDeny`, `tools/hooks/scratch-guard.js@e5467b2f:1271`) to name `--card --rebind`
instead of `cd <tree> && /session-kickoff`.

## Unit 3 — R5's remedy for an untracked brief

R5's verdict stays a refusal for a brief outside the index. When the path names a file present in
the tree, the refusal line adds that the brief exists untracked and that `git add -- <path>` admits
it. A path naming no file keeps today's words. An arm pins that a staged brief appends. Acceptance
A3: at BASE the untracked refusal names no remedy, at the tip it names `git add`; the staged arm is
green at both, so it is a pin, not a red-first arm, and the spec says so.

## Unit 4 — the item boundary's own bound

`run_item_boundary` reads a new bound, `CARD_BOUNDARY_BOUND`, defaulting to 60 s (DERIVED): about 2.4 times the
slowest measured read. `CARD_POSITION_BOUND` keeps bounding the replay's `position —` cell at 10 s (DERIVED),
untouched. The skip line names the bound's variable and what the read runs, the unattended driver's
`--plan`. A measurement record under `build/` holds the BASE figures above with their commands, and
the tip's: the boundary verb answering on node d where BASE's was killed. File an ask on the
unattended driver's `--plan` cost. Acceptance A4: the record exists with both figures; a stub
position engine sleeping past an env-lowered bound prints the new skip line; `--card --boundary` on
this node prints a `boundary — ` answer where BASE prints the 10 s (DERIVED) skip.
