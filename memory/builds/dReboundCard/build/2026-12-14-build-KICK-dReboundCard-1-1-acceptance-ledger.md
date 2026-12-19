# KICK-dReboundCard-1 — acceptance ledger

**Serves:** log KICK-dReboundCard-1
**Made-by:** lease-dReboundCard
**Caused-by:** KICK-dReboundCard-1

No merge bar, self-test suite or gate leg ran in this pass but the naming lexicon. Every observation below is
the builder's pass-time probe of this unit's own checker over a scratch fixture, a clone A on a branch with
the unit's checker committed and a worktree B of it, on 2026-12-14 at the pass commit `0acd72e2`. One new arm
is owed its RED-first observation at the close, the spec's `New arm:` line: `dReboundCard AC1: the tree cell
names the payload's worktree` in the manifest-check self-test, a slow suite held without the owner's opt-in.

**Evidences:** KICK-dReboundCard-1
- AC1 — `--card --write` — a payload whose `cwd` names worktree B, run from A, stored `tree — <B> · worktree · branch <B's branch> · BASE <B's HEAD> · clean`; the same fixture under the `8eb20618` checker stored A's tree, `primary`, A's branch (DERIVED: the builder's scratch fixture).
- AC2 — `--card --write --session` — with no payload the tree line named A in git's spelling, `primary`, A's HEAD and `clean`, as at BASE; green only.
- AC3 — `cwd` — a payload naming a directory inside A printed the line AC2 printed; green only, its red unobservable through this command, since the two paths share git's spelling.
- AC4 — `drift —` — after an empty commit in B and a drift history naming A's HEAD, the card read `drift — … · HEAD ·` and its tree line named B's HEAD; a mutant without the cell's locals printed `· not HEAD ·`.
- AC5 — `git grep -n payload -- help/orientation-card.md` — printed the new paragraph; `git grep CARD_TREE` on the checker printed lines inside `render_tree_cell`.
