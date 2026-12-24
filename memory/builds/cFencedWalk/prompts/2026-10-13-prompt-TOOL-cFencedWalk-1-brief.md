# Brief — cFencedWalk: the gov halves of nc bIndexedHarrow's handoff

**Serves:** research TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4
**Caused-by:** TOOL-cFencedWalk-1

## The prompt

> Handoff from NicoCares session bIndexedHarrow (d41ly/nc, node b = agent-0 @ DESKTOP-8BKM8GN; check gov's own node registry for this machine's tag here). nc landed its side at nc origin/main 10a58653 on 2026-10-13. These are the coding-governance halves. Treat each numbered item as its own unit under gov's AGENTS.md/CLAUDE.md: mint your own slug, write records, run gov's bar. Merging to gov main and pushing each need the owner's explicit ask.
>
> ## 1. Land TOOL-cListedCensus-1 — already built, do NOT rebuild it
>
> ## 2. run-gates red attribution calls an untracked-content red OWN
> In tools/run-gates/run-gates.sh's classifier, rule 3 says OWN when the leg "is GREEN at R". L, the failing run, ran in the real working tree; R ran in a fresh detached scratch worktree. Untracked content in the working tree (nested worktrees, generated files) can make L red while R is green, so the red reads OWN, and under INHERITED_RED=land pre-push refuses the landing.
> Proposed fix: before concluding OWN from green-at-R, run a control — the same leg at L's own commit in a scratch worktree. If that is green too, the red belongs to the environment, not the commit. Give that its own verdict and print why, then decide explicitly whether the inherited-red policy lands it or blocks it. Related: the COMPARATOR rule turned nc's standing shell-hygiene red into OWN because the diff touched a sibling scanner in tools/gate-lint/. That is the safe direction; if you keep it, document it.
>
> ## 3. The pre-push hook runs the bare runner even when the repo declares a GATE_CMD
> In .githooks/pre-push (push-main kit), `gate=${GOV_GATE_CMD:-bash $GATE_RUNNER}`. nc declares `GATE_CMD="bash scripts/unattended-bar.sh"` in .unattended.conf. A plain `push-main.sh` therefore grades sh_hygiene with no registry, 38 undeclared sites, a red that lands only as INHERITED. Proposed fix: when the pushed tip declares an admissible GATE_CMD, the hook defaults to it. Otherwise, give the runner a sanctioned adopter argv-append seam.
>
> ## 4. (LOW) the memory-tree scaffold's `find .` fallback reads nested worktrees
> The method-carriers loop is not anchored, so a scaffold run in a primary tree with nested worktrees can seed rows for other checkouts' files. Prune any directory holding a `.git` FILE (a linked worktree), or `.claude/worktrees`. Verify against the live script first; if the path is unreachable, record why and close it.
>
> ## 5. (optional) The root-walk class across gov's own kits
> Survey gov's tools/ for os.walk, .rglob, recursive glob over **, and `find .` starting at the repo root, and record which predicates are about the commit and which are about the disk.

(Abridged to the asks; item 1's evidence and the "not this session" paragraph are in the session.)

## The brief

### Goal
Stop a red that only untracked content causes from reading OWN, make the pre-push and post-merge
bars the one the repository declares, stop the memory-tree scaffold seeding other checkouts' files,
and record which of gov's walks ask about the disk.

### Items
1. `TOOL-cFencedWalk-1` — the attribution's control run and the ENVIRONMENT verdict, landable.
2. `TOOL-cFencedWalk-2` — an unset `GOV_GATE_CMD` defaults to the declared `GATE_CMD`.
3. `TOOL-cFencedWalk-3` — the scaffold listing drops nested checkouts.
4. `TOOL-cFencedWalk-4` — the root-walk survey in the class record.

### Acceptance
Each unit's §6 (§5 on Tier 1); every criterion is observed red first where it names a red.

### Gates
The merge bar, `bash tools/run-gates/run-gates.sh`, once after the last unit, plus the held suites
each unit's §7 names, run on demand.

### Non-goals
No argv-append seam, no gate for the root-walk class, no change to nc, no rebuild of ps-hygiene.

### Limitations
Merge to main and the push each need the owner's explicit ask. Long paths on this node: use
`-c core.longpaths=true` and short scratch paths.

### Reuse
The age probe's worktree move (`-1`), `check_bar_command`'s declared reader and post-merge's
`read_policy_key` (`-2`), the existing scaffold pipeline (`-3`), and the class record
`TOOL-cListedCensus-1` wrote (`-4`).

## Drawn from the session

> Item 2: a red leg that is green at R AND green at L's own commit in a clean scratch checkout gets a new verdict, ENVIRONMENT … Under INHERITED_RED=land, should ENVIRONMENT land? — "Lands (Recommended)"
— owner, kickoff

> Item 3: … Which fix? — "Default to GATE_CMD"
— owner, kickoff

> Declare spec-audit: for this build (two Tier-2 units)? — "No"
— owner, kickoff

## Owner confirmation

Asked: Ready — say go and I'll start, or adjust any field.
Answer: go
