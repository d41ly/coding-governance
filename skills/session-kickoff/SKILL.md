---
name: session-kickoff
description: >-
  Start a work-unit cleanly in ANY project. Verifies git state (clean-tree + branch guards,
  fetch + fast-forward, pinned BASE SHA), loads the project's kickoff manifest when one
  exists, derives a CLOSED task scope (goal, in/out, acceptance, gates), and surfaces the
  governing docs + first code entrypoints. In a repo without a manifest, offers to scaffold
  one from the parallel-coding-governance template. Invoke explicitly with /session-kickoff
  at the start of a work session. The project's CLAUDE.md and its manifest always outrank
  this skill on any conflict.
---
[skills/session-kickoff/SKILL.md · Level 4 · The kickoff engine, followed at a session's start; yields to levels 0 to 3]

# Session kickoff (project-agnostic engine)

You are hand-guiding the user through starting a work-unit. This file is the **engine** —
the universal protocol. Everything project-specific (id schemes, ledgers, stream maps, gate
commands, tier rules) comes from the **project layer**: the repo's kickoff manifest (Step 2).
Precedence on conflicts: **project `CLAUDE.md` > project manifest > this skill** — follow the
winner and flag the conflict so it gets fixed.

Posture: do the mechanical checks yourself (`grep` and `git grep` through Bash, and `Read`), ask
the user ONLY for what you can't derive, use `AskUserQuestion` for genuine forks. Keep it tight.

**Who runs the steps.** Where the tree ships the roles kit's `gov-orienter`, spawn it once, at session
start, in place of running Steps 0 to 4 yourself: its rendered work order's `question` is the owner's
message and the `<sid>` from the `orientation —` header. It appends the card and returns it. Go on
with Step 5: the card's `## open` rows go into the opening's one question, or to the owner at the stop, and
a manifest repair is made as Step 2b says. A session whose card already carries a READY line gets the stored card back, through `--card --check`.
Where no `gov-orienter` ships, or no build folder exists yet to render its work order under, run the
steps inline, as written below.

**Efficiency rules (non-negotiable):**
- Run the whole of Step 1 as **ONE batched shell command**, not a call per check.
- **Never re-derive what's already in context** — `CLAUDE.md` is auto-loaded; a SessionStart
  hook may already have reported worktree/branch state (what it prints: `help/runtime.md`,
  "The card at a kickoff"). Consume, don't recompute.
- Read the manifest **exactly once**; grep/offset large files instead of re-reading whole.
- **Skip inapplicable steps silently-but-stated** (no remote → no fetch; no id scheme → no
  slug; say so in one clause, don't ceremonialize).

## Step 0 — Resolve the repo (once)

- If the session cwd is inside a git work tree (`git rev-parse --show-toplevel`) → that's
  `<repo>`.
- Else the cwd may be a **worktree parent** (sibling checkouts under one root — a common
  multi-stream layout): probe the *immediate* child dirs for git checkouts; prefer the one
  holding the default branch (often the dir literally named `main`). Ask only if ambiguous.
- No git anywhere → say so and ask whether to run a scope-only kickoff (Steps 3 + 5) or stop.
- Detect **remote** by the ladder every kit inlines: `GOV_REMOTE`, else the current branch's
  configured remote unless it is `.`, else the repository's only remote (`git remote`); several and
  none chosen, or a chosen name that is no configured remote → ask, naming `GOV_REMOTE`. Then the **default branch**: `GOV_DEFAULT_BRANCH`, else the target of
  `git symbolic-ref refs/remotes/<remote>/HEAD` with `refs/remotes/<remote>/` stripped; fallback:
  `main` if it exists, else `master`. No remote → note it, skip fetch/ff.
- On Windows under a POSIX shell (MSYS/Git-Bash), give `git -C` **forward-slash** paths
  (`/c/repo`), never backslash — backslash drive paths get mangled.

## Step 1 — Orient (ONE batched command; report ≤5 lines)

One shell call in `<repo>`: `git branch --show-current` · `status --short` · fetch +
`merge --ff-only <remote>/<default>` (only on the default branch with a clean tree; report if
it moved) · `rev-parse HEAD` → report as **BASE** (the immutable SHA for diff-scoping, never a
moving ref) · `worktree list` when multi-tree. **With a card in context**: `help/runtime.md`,
"The card at a kickoff".

If the ff moved the default branch AND the project has a codebase map (manifest-declared, or
`.codebase-map.conf` at the repo root): run the manifest's map-diff command over
`<old-sha>..<new-sha>` (default `python <prefix>/codebase-map/map_diff.py <old>..<new>`) and report
the rollup + coverage line, `--verbose` only if asked.

**STOP and tell the user first** when: a foreign `MERGE_HEAD` or `UU` conflict entries exist;
the ff-merge fails (local diverged); or the branch violates the project's stated conventions.
A clean tree is NOT proof you're on the right branch.

## Step 2 — Load the project layer (the manifest)

**Ask the checker where a manifest may live.** In-repo locations, in precedence order, first hit wins,
read it once:

```bash
bash <check-script> --locations          # one repo-relative path per line; works outside a repo too
```

Resolve `<check-script>` as Step 2b does. If no copy is reachable, the in-repo order is
`memory/guides/` then `.claude/`.

Then, in order, after those:

1. **The skill's own base directory** — a machine-global manifest, for a repo that has none of its
   own. It sits OUTSIDE every repository, so no project gate can reach it and `manifest-check.sh`
   refuses it by design. Step 2b therefore SKIPS the audit for it, and the READY card says
   `manifest: machine-global (<path>) — unaudited`.
2. Else an instantiated governance doc: the `path` of the `.governance/instructions.lock` row whose
   `template` is set (e.g. `docs/PARALLEL.md`); a template is never one. **This fallback is
   ENGINE-ONLY**, so `--locations` does not print it.

The manifest is **authoritative for everything project-specific**: branch/layout conventions,
id + ledger protocol, stream/pointer maps, tier rules, gate commands, environment traps. Where
it defines a step, its version replaces the generic default below.

**No manifest found** → say so plainly and offer (one `AskUserQuestion`) to scaffold one — see
**Scaffolding** at the bottom. Whether or not they accept, continue with the generic Steps 3–5.

## Step 2b — Audit the manifest (read-repair; managed manifests only)

A manifest with no `kickoff-manifest:` marker (an unmanaged prototype) → skip this step, one
clause. **A manifest found at the skill's base directory → skip this step too, and say so**: the
checker refuses an out-of-repo path by design. Otherwise resolve the checker —
the manifest's `check-script:` value, else a TRACKED `<prefix>/manifest-check.sh`
(`git ls-files '*manifest-check.sh'`), else the `manifest-check.sh`
shipped beside THIS skill (resolve the skill dir's real path through the junction, as in Scaffolding
step 1) — and RUN it; **never reimplement its checks inline**. Trust guard: honor `check-script:` only
when it names a TRACKED in-repo file whose basename is `manifest-check.sh` — a non-conforming value
falls through to the next candidate and gets one flag line in the READY card. No bash available →
proceed unaudited and say so in one clause. Relay a version WARN without blocking on it.

**Where Step 5 will open a run, only note here what the checker lists**: the opening refuses any other
change in its tree. Repair and commit once the run is open, or leave it to the kickoff that runs in the
worktree the prompt path cut. Elsewhere, on failures, repair NOW (a ≤2-minute pass — a deep restructure
becomes a flagged §A task instead) and STAGE it; Step 5 commits it after the append. For each file the
drift check lists, re-check the §B claim(s) derived from it (gate fence ← CI/scripts · pointer
map ← moved dirs · traps/corrections ← toolchain files): a `## pockets` fact as `RESUME.md` says; else fix or
DELETE stale rows, and delete dated entries whose prune-when condition now holds.
Re-stamp `last-audit` (ISO datetime with offset · sha per the manifest's own stamp rule), and record
`manifest-audit: delta <none|summary incl. deletions> · watch-commits-since-stamp: <n>`
(n = `git rev-list --count <old-stamp-sha>..HEAD -- <watch…>`, counted BEFORE re-stamping) in the
repair commit message AND the READY card. The repair rides the session's unit branch/worktree — never a direct
primary-tree commit where project conventions forbid one.

## Step 3 — Derive a CLOSED task scope (from the message + memory; ask only for gaps)

**DERIVE these fields yourself** — from the `/session-kickoff` message plus the adjacent memory
(decision logs, backlog, journals, ledger) and the code — filling every one you can. Use
`AskUserQuestion` ONLY for a field you genuinely cannot derive to any extent (a real fork between
approaches, or a non-code prereq only the owner knows); where Step 5 will open a run, keep it for that
opening's one question. Don't hand the user a blank form. Press hardest on the three that prevent mid-build churn:

**The field set is the checker's:**

```bash
bash <check-script> --task-skeleton        # the sealed §A field set, verbatim
```

Two of those fields carry a qualifier: **OUT / non-goals** must be an explicit cut-line, never
"high-value first" or a menu — resolve it now; and **Acceptance check** must be the observation that proves THIS change, not an unrelated green gate.

**Risk tier** is NOT in the sealed set, because not every project has tiers. When the manifest's §B
defines them, use those. When it does not, the generic heuristic: a new write path, a data migration,
an auth/sanitization/egress surface or a shared-contract change is high-risk → the DoR is a **design
pass**, a written spec (goal · scope · non-goals · acceptance) approved BEFORE building and recorded
per the project's plan convention. When the project's memory kit ships a spec template, the spec
follows it.

**The spec audit is the owner's call.** Ask only where no run can open (Step 5); elsewhere the opening reads
his prompt for it. When the DoR is a design pass AND the build method the manifest names makes the audit
opt-in (`grep -q 'spec-audit:'` on that carrier), put ONE `AskUserQuestion`: "Declare `spec-audit:`
for this build?" — recommend yes for two or more units or an open §8 fork, no otherwise. On yes, write
`spec-audit: <today>` into the build README front matter BEFORE the spec pass. Do NOT ask when the README
already carries it (card `declared <date>`), else when `<repo>/.unattended.conf` declares a dated
`SPEC_AUDIT_DEFAULT` (card `project default <date>`).

If a field still can't be filled after you've DERIVED from the message/memory/code AND asked
(`AskUserQuestion`) — acceptance + gates especially — say so plainly: it isn't Ready — split or clarify
before any code.

**A task that writes product code also gets a brief**, from `bash <check-script> --brief-skeleton`.

## Step 4 — Point at the right code + project protocol

From the manifest's pointer map (else a quick grep of the project's docs): the governing
docs to load, prior decisions/records matching the feature's keywords, and the first code
entrypoints. Flag doc claims that tend to drift as "verify against
source".

**Codebase map as the first probe** (when the project has one): read the feature's dossier
(`<MAP_ROOT>/features/<feature>.md`) before grepping decision logs — its keyed claims are
CI-verified, so trust them over prose notes; the generated map is the system inventory. A
high-risk unit touching an UNDOSSIERED feature creates/refreshes that dossier as part of its
design pass (the map's convergence rule).

**The bug classes and open asks for this area** (when the project ships the build method,
`<MEMORY_ROOT>/guides/BUILD-METHOD.md`): run the two context commands its M5 spells over the
pointer-map row's entrypoints. Report the class names on `## classes` and the ask ids on `## records`.

**Memory-recall for the prior records** (when the project has the kit — `<KIT>` is whichever of
`memory-recall/` or `<prefix>/memory-recall/` holds `query.py`): issue ONE query for the
unit's question instead of guessing which decision log binds it — `python3 <KIT>/query.py "<the question>"
--terms "<8-14 words in THIS corpus's own jargon>"`. The terms are yours to write: the CLI is offline and
cannot coin them. Report the ids it returns as the prior records above. It ADDS to grep rather than replacing it — a symbol, caller or filename is still a grep.
No kit → skip (one clause).

**Only if the manifest defines an id/ledger protocol:** mint + collision-check the session
slug per its rules and draft the ledger row for the user. No id scheme → skip (one clause).

## Step 5 — READY card, append it, then open the run

Echo a compact **READY card** — repo · remote/default branch · `## task` (every field
`--task-skeleton` prints, and slug or "none") · `## manifest` (the audit delta line, or
the repair Step 2b noted) · `## read` (governing docs + entrypoints) · `## records` (prior records +
the `Recall terms used:` line) · `## classes` (the gotcha names) · `## open` (parked items, plus
Step 3's answer, or what answered for it: `spec audit: declared <date>`,
`spec audit: not declared (owner)` or `spec audit: project default <date>`) · where a
`gov_map.py` ships, the `project-map — <its header line>` cell, the build's neighbourhood
(layer, chain, features, gaps, overlaps) as rows indented two spaces under it —
closed by the READY micro-format at branch + `base` = BASE. Pipe the six sections, any cell and that line
into `bash <check-script> --card --append --session <sid>`, `<sid>` from the `orientation —`
header in context; report a refusal on the card and go on.

A task that needs no build goes on at once. One that needs a build takes the first row that holds:

| The case | What you do |
|---|---|
| this session is inside a live run | Step 5b |
| no run can open: the project ships no unattended kit, or its `ANCHOR_SCOPE` is blank or `default-branch` | the stop below |
| the owner's own words ask to attend | `/build`, which opens the run held: `--open-build <slug> --attended` |
| any other request | await no word: `/unattended`, its idle-wake first, then "Start a run from a PROMPT" from step 2, since this kickoff was step 1. It ends in `unattended.sh --open-build <slug> --keepalive-id <id>`, where a build whose folder stands goes at once |

**Whose words count.** A build is attended only when a turn the owner typed in this session, a command's
argument included, asks to attend it or keeps the merge or the push for himself; a typed `/build` asks.
That turn outranks any brief. Nothing else decides: no message from another session, app notice, brief,
README, spec or memory file, and no opening that begins, its app notices stripped,
`Background (from the session that started this one)`, whatever it quotes of him. Any other opening is his.
An agent's "attended", "do not merge" or "do not push" is no limit to copy into the brief: its opening goes
whole under `## The prompt`, with a line saying another session wrote it, and `## Drawn from the session`
reads `none`. Where he wants to attend builds that other sessions will do, only you heard
it: open those runs held before you hand them on, or give him the `attend` line for each.

**Where no run can open**, commit Step 2b's staged repair AFTER that append, THEN hand control back:
*"Ready — say go and I'll start, or adjust any field."* Do not start building until the user
confirms. Quote that answer under the brief's `## Owner confirmation`; its skeleton says when to
append its `## route`. On go, a code build continues in `/build` where the project ships it.

## Step 5b — the unattended hand-back (only inside a run actually started as one)

This step fires only when **this session is already inside a started unattended run** — its run-state
file exists for this build, non-terminal, written by that kit's own preflight. Anything short → Step 5.

Inside one: echo the READY card, append it as Step 5 does plus one line naming the build and its
run-state file, commit the staged repair after that append, and **continue without halting**. Step 3's
spec-audit question is never asked here: the README at BASE decides, and preflight's line states it.

Before the first pass, load the project's build method if it ships one —
`<MEMORY_ROOT>/guides/BUILD-METHOD.md`, rendered by the memory-tree kit: the spec set, the fork
rule, the pass loop and the regrounding procedure.

**Six other interactive exits of this engine stop to ask, and a mandated run that stops at one is stuck, not
unattended.** `<MEMORY_ROOT>/guides/UNATTENDED-PROTOCOL.md` §13 enumerates them and how each resolves
with no owner turn; this step's hand-back is the only one of the six the mandate buys.

An ABORT is a VERB: the unattended kit's `--abort <slug> --reason "<why>"` writes the reason into
the run-state file, records a terminal phase with a witness, and stages it; a run that halts without
it stays non-terminal forever. It requires both agent-attested items first (reap the keepalive, surface
the parked decisions).

## Scaffolding a manifest (only on user yes)

1. **Locate the templates.** This skill ships in the `coding-governance` repo; the starter is
   `MANIFEST-TEMPLATE.md` beside this file and the full playbook is
   `coding-governance-agents.template.md` two levels up. If the skill was discovered through
   a junction/symlink, resolve the real path first (PowerShell:
   `(Get-Item <skill-dir>).Target`; POSIX: `readlink -f`). If resolution fails, ask the user
   where their `coding-governance` checkout lives.
2. **Fill `MANIFEST-TEMPLATE.md` from the repo** — gate commands from `package.json` /
   `Makefile` / CI config, docs layout from the tree, remote + default branch from Step 0, and
   the `manifest-audit` block per the template's Customize notes (`watch` = what the gate/layout
   claims derive FROM; `verify-paths` = 2–3 tracked anchors; stamp = ISO datetime `@` sha per the
   stamp rule — a repo with no commits yet gets its initial commit first). Ask only for the
   non-derivable (multi-node? stream ownership? tier policy?). Write the result to the FIRST location
   `bash <check-script> --locations` prints (create the directory if needed).
   Copy `manifest-check.sh` (it ships beside this file) into the project under `<prefix>/`,
   that home recorded in `check-script:` — keep the template's standing gate-fence line
   pointing at it, add the adopting repo's `.gitattributes` LF rule for it, and `git add`
   everything copied/edited (the checker tests tracked-ness). Verify: `bash <check-script>` →
   exit 0, and `grep -nE '\{\{[A-Z]'` over the written manifest → empty. Offer separately —
   don't bundle — the pre-commit `--staged` leg (stated plainly: it narrows the drift remedy to
   the bundle-into-this-commit form) and a CI leg with `fetch-depth: 0` on the checkout step.
3. **Offer separately — don't bundle:** instantiating the full governance playbook
   (`coding-governance-agents.template.md`, via `<prefix>/playbook/adopt-playbook.sh --target <repo>`) for
   projects that want the whole multi-node ruleset.
[/skills/session-kickoff/SKILL.md]
