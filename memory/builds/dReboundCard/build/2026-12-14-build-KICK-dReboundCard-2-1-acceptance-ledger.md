# KICK-dReboundCard-2 — acceptance ledger

**Serves:** log KICK-dReboundCard-2
**Made-by:** lease-dReboundCard
**Caused-by:** KICK-dReboundCard-2

No merge bar, self-test suite or gate leg ran in this pass but the naming lexicon. Every observation below is
the builder's pass-time probe of this unit's own checker over a scratch fixture F, a no-hardlinks clone A on
`rb-main` and a worktree B of it on `rb-wt`, one commit ahead, on 2026-12-14 at the pass commit `3575e164`.
The pass legs then read four reds, fixed in `34bc697d` and `b97e0461` with their red-fix records and in the
records commit `db34678d`. The two new arms of the spec's `New arm:` line, in the manifest-check self-test, a
slow suite held without the owner's opt-in, were run by the builder's scratch harness over F: all green with
this pass's checker, five red with the `8eb20618` checker. Their run inside the suite is owed at the close.
The main loop also ran the verb on this session's own card after a compaction reset its tree cell to the
primary tree: `rebound — … · tree C:/projects/coding-governance → …/awesome-goodall-eb8cca`, after which
scratch-guard admitted the next commit from this worktree.

**Evidences:** KICK-dReboundCard-2
- AC1 — `--card --rebind --session rb2` — run in B it exited 0 printing `rebound — … · tree <A> → <B>`; the tree line read `tree — <B> · worktree · branch rb-wt · BASE <B's HEAD> · clean` and the READY line `rb-wt · base <B's HEAD>`; the `8eb20618` checker exited 2 with its `--card needs one of` refusal.
- AC2 — `diff CARD.before CARD` — the changed lines were the tree line, the READY line and the `## pockets` lines, whose room shrank by one fact; with those lines stripped `cmp` read the two cards equal.
- AC3 — `G` — printed `tree unmet` before the rebind and `tree met` after it.
- AC4 — `--card --rebind` refusals — a missing session exited 2 naming `so there is no card to rebind`; a none-yet card exited 1 naming the kickoff and stayed byte-identical; `--build x` exited 2; an unborn HEAD, a READY line with no pair and two READY lines each exited 2 with the card unchanged.
- AC5 — `git grep -n -- '--card --rebind'` — printed lines of `skills/session-kickoff/RESUME.md` and `help/orientation-card.md`; the anchored heading grep printed only over the staged blob, by deviation-3.
- AC6 — `git grep -n -- '--card --rebind' -- memory/builds/dReboundCard/BACKLOG.md` — printed ask TOOL-dReboundCard-4, filed at `6b78c627` before this pass, by deviation-2.
