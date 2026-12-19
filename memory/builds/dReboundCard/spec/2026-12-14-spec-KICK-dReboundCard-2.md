# KICK-dReboundCard-2 — `--card --rebind` re-points a stored card's tree cell and READY line to the tree the verb runs in

**Status:** CLOSED · rev-2 · 2026-12-19 · node d · Tier-2 · base 8eb20618 · streams kickoff · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-KICK-dReboundCard-2-1-acceptance-ledger.md](../build/2026-12-14-build-KICK-dReboundCard-2-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-KICK-dReboundCard-2-deviation-2.md](../build/2026-12-14-build-KICK-dReboundCard-2-deviation-2.md) | deviation | — |
| [2026-12-14-build-KICK-dReboundCard-2-deviation-3.md](../build/2026-12-14-build-KICK-dReboundCard-2-deviation-3.md) | deviation | — |
| [2026-12-14-build-KICK-dReboundCard-2-deviation-4.md](../build/2026-12-14-build-KICK-dReboundCard-2-deviation-4.md) | deviation | — |
| [2026-12-14-build-KICK-dReboundCard-2-red-fix-1.md](../build/2026-12-14-build-KICK-dReboundCard-2-red-fix-1.md) | red-fix | — |
| [2026-12-14-build-KICK-dReboundCard-2-red-fix-2.md](../build/2026-12-14-build-KICK-dReboundCard-2-red-fix-2.md) | red-fix | — |
| [2026-12-14-build-KICK-dReboundCard-2-widen-1.md](../build/2026-12-14-build-KICK-dReboundCard-2-widen-1.md) | widen | — |
| [2026-12-19-build-KICK-dReboundCard-1-runlog-325e112e.md](../build/2026-12-19-build-KICK-dReboundCard-1-runlog-325e112e.md) | log | KICK-dReboundCard-1 KICK-dReboundCard-3 KICK-dReboundCard-4 KICK-dReboundCard-5 |
| [2026-12-19-build-KICK-dReboundCard-2-reuse-scout.md](../build/2026-12-19-build-KICK-dReboundCard-2-reuse-scout.md) | research | — |
| [2026-12-14-prompt-KICK-dReboundCard-1-brief.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-1-brief.md) | research | KICK-dReboundCard-1 KICK-dReboundCard-3 KICK-dReboundCard-4 |
| [2026-12-14-prompt-KICK-dReboundCard-1-spec-brief.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-1-spec-brief.md) | research | KICK-dReboundCard-1 KICK-dReboundCard-3 KICK-dReboundCard-4 |
| [2026-12-14-prompt-KICK-dReboundCard-2-1-prompt-writer.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-2-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-KICK-dReboundCard-2-2-builder.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-2-2-builder.md) | log | — |
| [2026-12-19-prompt-KICK-dReboundCard-2-1-spec-writer.md](../prompts/2026-12-19-prompt-KICK-dReboundCard-2-1-spec-writer.md) | log | — |
| [2026-12-19-prompt-KICK-dReboundCard-2-2-prompt-writer.md](../prompts/2026-12-19-prompt-KICK-dReboundCard-2-2-prompt-writer.md) | log | — |
| [2026-12-19-prompt-KICK-dReboundCard-2-3-reuse-scout.md](../prompts/2026-12-19-prompt-KICK-dReboundCard-2-3-reuse-scout.md) | log | — |
| [2026-12-19-prompt-KICK-dReboundCard-2-fold.md](../prompts/2026-12-19-prompt-KICK-dReboundCard-2-fold.md) | research | — |
| [2026-12-14-review-KICK-dReboundCard-1-closing-diff-review-round1.md](../reviews/2026-12-14-review-KICK-dReboundCard-1-closing-diff-review-round1.md) | diff-review | KICK-dReboundCard-1 KICK-dReboundCard-3 KICK-dReboundCard-4 |

<!-- /gen:spec-records -->

## 1. Goal

A session that resumes, or moves, into another tree re-points its card there with one command,
`manifest-check.sh --card --rebind --session <sid>`, instead of cutting card lines by hand and
re-appending them. The scratch guard then admits the session's commits in that tree. This is item 1
of the brief, its re-home half, and acceptance A2.

## 2. Scope (IN)

- **S1** — The verb `--rebind` among the card verbs of `skills/session-kickoff/manifest-check.sh`:
  consumed with its siblings, named in the refusal that lists them, refused with `--build`, and
  dispatched with a scratch directory, as §4 "The verb" states. Observed by AC1 and AC4.
- **S2** — `write_card_rebind`, its pre-checks and its refusals: a missing card exits 2; a card
  whose tail holds other than one READY line exits 2; a card still reading `READY — none yet` exits
  1 naming `/session-kickoff`; a READY line with no `<branch> · base <sha>` pair exits 2; an unborn
  HEAD exits 2. Each leaves the card byte-identical. Observed by AC3 and AC4.
- **S3** — The door's `rebind` mode in `write_session_card`, which under the card lock replaces the
  startup's `tree —` line and sets the READY line's branch and `base` fields, as §4 "The door's
  rebind mode" states. Observed by AC1 and AC2.
- **S4** — One `rebound — <card file> · tree <old> → <new>` line, then the card file's lines the
  door rendered. Observed by AC1.
- **S5** — The docs: a `## Re-pointing a card to this tree` section in
  `skills/session-kickoff/RESUME.md`, and in `help/orientation-card.md` a paragraph naming the verb
  as the one-command re-point, with "What a rewrite of your card keeps" saying the verb is the one
  writer besides the append that changes the READY line. Observed by AC5.
- **S6** — No ask is filed, and `memory/builds/dReboundCard/BACKLOG.md` stays as it is: its row
  TOOL-dReboundCard-4, filed 2026-12-14 in commit `6b78c627`, is already the ask on the owner of
  `tools/hooks/scratch-guard.js`. It names `renderOrientationDeny`, that deny's
  `cd <tree> && /session-kickoff` remedy and `manifest-check.sh --card --rebind --session <sid>`,
  and has its `SEV` row. Observed by AC6.
- **S7** — Two new arms in `skills/session-kickoff/manifest-check.test.sh`, the `New arm:` lines of
  §7. NOT OBSERVED by a criterion of §6: they are suite arms, observed red and then green by the main
  loop at the close.

## 3. Non-goals (OUT)

- No edit of `tools/hooks/scratch-guard.js` or what it refuses: its remedy text is the standing ask
  S6 names.
- No rebind run by a hook. The resume hook keeps replaying; the verb is the session's own command.
- No change to the card's sections, its byte budget or the READY grammar. The verb rewrites two
  fields of a READY line already in that grammar and refuses one that is not.
- No change to the slug, node, Tier or gates fields of the READY line, or to the `## task` and
  `## route` sections.
- No re-render of any startup cell other than `tree —`: the `now —` line, `drift —`, `claims —` and
  the rest keep their bytes until the next startup write.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

none

## 4. Design

### What re-points a card today

The only writer that re-renders the `tree —` cell after session start is the door's `body` arm,
and only for a body carrying a real READY line: it replaces the startup's `tree —` line with
`render_tree_cell`'s and the whole tail with the body
(`skills/session-kickoff/manifest-check.sh@3863d647:1901-1905`). `add_card_body` reaches it only
after a full kickoff body passes the citation check, the `## task` fields and the stale-BASE check
(`skills/session-kickoff/manifest-check.sh#add_card_body`). So re-pointing a card costs a whole
kickoff body, which is the hand edit dFreeFlow's run made each time.

The scratch guard's tree precondition reads the stored card's first `tree — ` line, cuts its first
` · ` field and compares it with the commit's toplevel through `buildComparablePath`
(`tools/hooks/scratch-guard.js#readCardPreconditions`). It does not read the READY line's branch.

### The verb

- **Parsing.** `1--rebind` joins the verb list of the card-flag loop
  (`skills/session-kickoff/manifest-check.sh@3863d647:220`), and `--rebind` joins the list the
  "`--card` needs one of" refusal names. `rebind:b` joins the `--build is the build card's flag`
  refusal (`skills/session-kickoff/manifest-check.sh@3863d647:242`).
- **The session and the tree.** `read_session_id` serves it unchanged. With `--session` it reads no
  stdin, so `CARD_TREE` is `ROOT`, the tree the verb runs in, and the cell names that tree with or
  without KICK-dReboundCard-1. With a payload on stdin instead, `CARD_TREE` is the payload's tree,
  which the cell names once KICK-dReboundCard-1 has landed.
- **Dispatch.** `rebind` joins the first `case` of the dispatcher that makes `CARD_TMP` and its
  `EXIT` trap (`skills/session-kickoff/manifest-check.sh@3863d647:3567`), and its arm is
  `rebind) write_card_rebind; print_card_said ;;`.

### `write_card_rebind`

Its pre-checks read the stored card outside the lock, as `add_card_body` reads it before its door
call, and every refusal is one line and leaves the card byte-identical:

1. No card file: `MANIFEST env ERROR — no card for session <sid> at <card>, so there is no card to
   rebind`, exit 2.
2. `extract_card_parts`, then the tail's READY count. Other than one: the append's words for the
   same shape, `<card> holds <n> READY lines after its startup lines, not one; rewrite it with --card
   --write --session <sid>`, exit 2.
3. The one READY line reads `READY — none yet`: `MANIFEST card REFUSED — <card> still reads READY —
   none yet: no kickoff has appended to it, so there is nothing to re-point; run /session-kickoff in
   this tree`, exit 1.
4. `derive_head_state`, then `render_tree_cell` into `$CARD_TMP/rebind.tree`. Its `BASE` field
   reads `unborn`: `MANIFEST env ERROR — <tree> has no commit, so the READY line has no base to
   re-point to`, exit 2.
5. The READY line carries no pair, by the rule below: `MANIFEST env ERROR — the READY line carries
   no '<branch> · base <sha>' pair, so nothing was rebound`, exit 2.

Then it keeps the stored `tree —` line's first ` · ` field as the old tree and calls
`write_session_card - rebind "$CARD_TMP/rebind.tree"`.
A door refusal prints the append's words for its `CARD_DOOR_WHY`, `appended` read as `rebound`, and
exits 2. On success it prints `rebound — <card file> · tree <old> → <new>`, the new tree the
rendered line's first field. A card already naming this tree is rewritten all the same and prints
the same tree on both sides.

### The door's rebind mode

`write_session_card` gains the mode `rebind <tree line file>`, which needs a stored card, as
`pointers`, `item-at` and `body` do, so a missing one is `CARD_DOOR_WHY=absent`. Under the lock it
reads the stored card afresh and:

- refuses with `CARD_DOOR_WHY="shape <n>"` unless the tail holds exactly one READY line and it is
  real, so a writer that reset the card since the pre-check is not overwritten;
- writes the startup lines with the `tree —` line replaced by the file's line, the loop the `body`
  arm runs;
- writes the tail with its READY line passed through the pair rule below, and every other tail line
  as read. A READY line the rule cannot rewrite sets `CARD_DOOR_WHY="shape ready"`.

**The pair rule.** The READY line, without its optional `- ` prefix, is split on ` · `. Its pair
is the first field, from the fourth on, that reads `base ` and a hex run, and the field before it.
The grammar `READY — <slug> · node <tag> · <branch> · base <sha> · Tier-<n> · gates <list>` puts the
pair at fields three and four. The branch field becomes the rendered tree line's third field less
its `branch ` prefix, and the base field becomes `base ` and its fourth field less its `BASE `
prefix. The fields are joined with ` · ` again, the `- ` prefix kept. So the READY line and the
tree cell carry one read of branch and HEAD, from one source.

The door then joins the startup lines and the tail through `derive_pockets_block`, as every door
write does, so the `## pockets` section is re-derived in the tree the verb runs in. It writes the
card and renders the card file into `CARD_TREE`, as every door write does.

### What this does not check

- That the session will commit in the tree it rebinds to: the verb trusts where it runs.
- A card in another clone: the card lives in the git common dir, so only a tree sharing it, a
  worktree of the same repository, finds the session's card.
- That the `## task`, `## read` or `## route` sections still hold in the new tree. A route the new
  tree cannot resolve is the write gate's question at write time.
- The `## pockets` section, which every door write re-derives: in a tree whose instruction units
  differ, its bytes change with them.
- A concurrent kickoff: the door's lock orders the two, and the later one wins.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `write_card_rebind` | shell function | `lexicon naming predicates` |
| `--rebind` | card verb of `skills/session-kickoff/manifest-check.sh` | ungraded: verbs are no lexicon cell |
| `rebind` | mode of `write_session_card` | ungraded: a `case` label |

`python tools/lexicon/lexicon.py --suggest write_card_rebind --as sh.function` printed `OK`.

### Files touched (estimate)

- `skills/session-kickoff/manifest-check.sh`
- `skills/session-kickoff/manifest-check.test.sh`
- `skills/session-kickoff/RESUME.md`
- `help/orientation-card.md`
- `memory/map/generated/symbols.json`, re-rendered by the codebase map's generator with
  `write_card_rebind` added: the freshness assertion of `codebase-map coverage + freshness` reds a
  stale one
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp alone, since its `watch:` line names
  `skills/session-kickoff/manifest-check.sh`
- what `gen_build_index.py --write` re-renders, owed in the pass commit because the pre-commit
  hygiene leg's check 9 refuses a stale render: `memory/LIVE.md`, this build's Landed-unclosed cell;
  `memory/builds/dReboundCard/README.md`, its record count and records table; this spec's generated
  records block; and the deviation-record count of
  `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-as-built.md`

### Alternatives rejected

- The resume hook rebinding on every resume, the prompt's other option. A resumed session in the
  primary tree that later moves to a worktree would still need the verb, and a hook rewriting the
  READY line on every resume moves a field the session's kickoff pinned without the session asking.
- Re-running `--card --append` with the stored tail as its body. The append's citation check, task
  fields and stale-BASE refusal all run again, and a body whose citations no longer resolve in the
  new tree is refused for a reason the re-point does not care about.
- Rewriting the READY line's branch and base from a second `git rev-parse`. The tree cell already
  carries both, so a second read is a second source that can disagree with it (`[one-fact]`).

## 5. Production-readiness checklist

- security — a new write path to the stored card, through the one door every card writer uses, under
  its lock, cap check and rename. It writes git's own output and fields of the card's own READY line;
  no input from outside the repository is stored.
- perf / scale — one `render_tree_cell` read, three git calls in the tree, and the door's pockets
  read under `CARD_POCKETS_BOUND`, as every door write spends.
- error / empty / loading states — the five refusals of §4, each one line with its exit, the card
  unchanged; a door refusal by its `CARD_DOOR_WHY`.
- observability — the `rebound —` line names the card and both trees; the card file is re-rendered
  in the new tree.
- risks — the READY line's base moves to the new tree's HEAD. A later `--card --append` compares
  its body's base with HEAD, so a kickoff after the rebind pins the new tree, which is the intent.
- testing — two new suite arms in `skills/session-kickoff/manifest-check.test.sh`; the criteria of §6
  run the unit's own checker over a scratch clone and its worktree.
- migration — none. Cards stored before the verb are rebound as they are.
- user docs — `help/orientation-card.md` and `skills/session-kickoff/RESUME.md`.

## 6. Acceptance criteria

The fixture `F` is a scratch clone of this repository at the unit's commit, `A`, on the branch
`rb-main`, and one linked worktree of it, `B`, made by `git -C A worktree add -b rb-wt B`, then
moved one commit on by `git -C B commit -q --allow-empty -m rb`. `MC` is `bash
skills/session-kickoff/manifest-check.sh`, run in the tree each criterion names. `top(X)` is what
`git -C X rev-parse --show-toplevel` prints. `CARD` is `A/.git/orientation/rb2.md`. The card is
written by `MC --card --write --session rb2 </dev/null` in `A`, then its `READY — none yet` line is
replaced by `sed -i` with `READY — dReboundCard · node d · rb-main · base <A's HEAD> · Tier-2 ·
gates run-gates`, the real READY line a kickoff appends, and copied aside as `CARD.before`. `G` is a
`node -e` that requires `A/tools/hooks/scratch-guard.js`, calls `readCardPreconditions({ sessionId:
'rb2', toplevel: top(B), common: <A's git dir>, keys: ['tree'] })` and prints each row's `key` and
`state`.

- **AC1** — When `MC --card --rebind --session rb2` runs in `B`, it exits 0 and prints one line
  opening `rebound — ` and ending ` · tree top(A) → top(B)`; the card's first `tree — ` line opens with
  `tree — top(B) · worktree · branch rb-wt · BASE ` and `B`'s HEAD; and its READY line reads
  `READY — dReboundCard · node d · rb-wt · base <B's HEAD> · Tier-2 · gates run-gates`.
  Red when: the verb is not consumed, so the run prints `--card needs one of` and exits 2, as the
  same fixture at `8eb20618` does.
  fixture: `F`, which the tree does not hold; the run builds it.
  cost: one local clone and two card writes, about a minute on node d.
- **AC2** — When `diff CARD.before CARD` runs after AC1, every changed line is the `tree —` line,
  the READY line or a line of the `## pockets` section, and nothing else; with the `## pockets` lines
  and those two removed from both, `cmp` reads the two files equal.
  Red when: the rebind re-renders another startup cell, drops a tail section, or reorders lines.
  fixture: `F`.
- **AC3** — When `G` runs before AC1's rebind it prints `tree unmet`, and after it `tree met`.
  Red when: the rebind leaves the first field of the `tree —` cell naming `A`, so the guard's
  comparison with `B` still fails.
  fixture: `F`.
- **AC4** — When, in `B`, `MC --card --rebind --session nosuch` runs, it exits 2 printing `so there
  is no card to rebind`. When a second card is written in `B` by `MC --card --write --session rb5
  </dev/null` and `MC --card --rebind --session rb5` runs, it exits 1 printing `still reads READY —
  none yet` and `/session-kickoff`, and the stored rb5 card is byte-identical by `cmp` with its copy
  taken before. When `MC --card --rebind --build x --session rb2` runs, it exits 2 printing `--build
  is the build card's flag`.
  Red when: a refusal writes the card, or the none-yet card is rebound.
  fixture: `F`.
- **AC5** — When `git grep -n -- '--card --rebind' -- skills/session-kickoff/RESUME.md
  help/orientation-card.md` runs, each file prints at least one line; and, with the section staged,
  `git grep --cached -n '^## Re-pointing a card to this tree$' -- skills/session-kickoff/RESUME.md`
  prints one line over the staged LF blob, as does
  `git grep -n '^## Re-pointing a card to this tree' -- skills/session-kickoff/RESUME.md` over the
  working tree. The second carries no end anchor, since under `core.autocrlf` `true` the working copy
  holds CRLF and a `$` there matches no heading.
  Red when: a page does not name the verb as the re-point.
- **AC6** — When `git grep -n -- '--card --rebind' -- memory/builds/dReboundCard/BACKLOG.md` runs,
  it prints a row that also names `renderOrientationDeny`.
  Red when: the scratch guard's remedy is left unasked, so its deny keeps naming a fresh kickoff.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `manifest-check self-test` · `scratch-guard self-test` · `kickoff-manifest ratchet` · `docs` · `recall floor` · `recall floor arms` · `codebase-map coverage + freshness` · `chain-packet self-test`

`manifest-check self-test` holds the new arms. It is a slow suite, run only on the owner's typed
`slow suites:` opt-in, and warned owed without it; each new arm is observed red and green by the
direct check its line names. `scratch-guard self-test` is the other suite whose guard names
`skills/session-kickoff/`, held alike. `kickoff-manifest ratchet` grades the re-stamped manifest.
`docs` grades the pages. `codebase-map coverage + freshness` grades the re-rendered
`memory/map/generated/symbols.json`, and `recall floor` and `recall floor arms` are the legs whose
guards name `memory/`. `chain-packet self-test` is named because its guard reaches the re-rendered
dClosedLoop as-built view.

New arm: skills/session-kickoff/manifest-check.test.sh · covers AC1 AC2 · a card written in the clone's first worktree and given a kickoff body there, rebound from its second worktree with `--card --rebind --session`: the tree cell names the second worktree, the READY line its branch `card-wt2` and HEAD, and every other line but the pockets section byte-identical; red at `8eb20618`, which refuses `--rebind` as no verb · none
New arm: skills/session-kickoff/manifest-check.test.sh · covers AC4 · `--card --rebind` over a missing card exits 2, over a `READY — none yet` card exits 1 naming `/session-kickoff` with the card byte-identical; red at `8eb20618`, whose refusal is the unknown-verb line · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the spec brief
  `2026-12-14-prompt-KICK-dReboundCard-1-spec-brief`, unit 2, and the prompt record
  `2026-12-14-prompt-KICK-dReboundCard-1-brief`, acceptance A2, grounded at `8eb20618`.
- rev-2 · 2026-12-19 · S6 · §3 · §4 Files touched · AC5 · §7 · folded the deviation records of pass
  `3575e164`: `2026-12-14-build-KICK-dReboundCard-2-deviation-2`, S6's ask already standing as
  TOOL-dReboundCard-4; `2026-12-14-build-KICK-dReboundCard-2-deviation-3`, AC5's heading grep read
  at the staged blob; and `2026-12-14-build-KICK-dReboundCard-2-deviation-4`, the generated index
  renders the pass commit carries, with the leg their paths select named in §7.

## 10. Reuse audit

The seams this unit extends: `skills/session-kickoff/manifest-check.sh#write_session_card`, the
door every card writer goes through, which gains a mode beside `body`, `pointers` and `item-at`;
`skills/session-kickoff/manifest-check.sh#render_tree_cell`, the one spelling of the tree cell,
whose fields the READY line takes; `extract_card_parts` and `CARD_READY_RE` for the pre-checks; and
the append's refusal words for the door's `CARD_DOOR_WHY`. `python
tools/codebase-map/reuse_lookup.py "rewrite the stored session card tree cell and READY line to the
current worktree"` ranked generic `tree`, `line` and `worktree` names in other kits, none of them a
card writer; no existing seam fits the verb itself beyond the door it extends.
Recall terms used: rewrite the stored session card tree cell and READY line to the current worktree.
