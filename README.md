# coding-governance

Project-agnostic governance + tooling for running Claude Code (or any agent) across several
machines/sessions on the same repo.

**Wiring the whole chain into a new project?** Follow the agent runbook
[WIRE-INTO-PROJECT.md](WIRE-INTO-PROJECT.md) (skill → playbook → memory-tree → manifest → verify).

## Contents

- **`coding-governance-agents.template.md`** — the governance playbook template (the operating
  ruleset; **≤48 KiB, gated** by `tools/check-template-size.sh`). Historical `…-v-N-N.md`
  snapshots live under `memory/archive/`. **ONE file as of v3.0** — the activity-scoped checklists
  converged into the charter and the deploy-time placeholder catalog became a program. Install it
  with `bash tools/playbook/adopt-playbook.sh --target <repo>`, which fills every placeholder from
  the target's `deploy.toml` and drops the conditional blocks that target has no kit for.
- **`tools/playbook/render_playbook.py --render-scope entry-files`** — the renderer wires every AI
  tool's file to the canonical `AGENTS.md` (`CLAUDE.md` `@AGENTS.md` import, Gemini config,
  symlink/copy), and `--check` is its drift gate. It absorbed the retired agent-instructions kit,
  whose `[[retired]]` row carries an adopter to `playbook-render`.
- **`skills/session-kickoff/`** — the generic `/session-kickoff` skill: the project-agnostic
  *engine* (git-state guards, closed-scope collection, READY card). Project specifics come
  from a per-repo **kickoff manifest** the skill discovers (see its Step 2 search list);
  `MANIFEST-TEMPLATE.md` (v1.1) is the starter it scaffolds into manifest-less projects. The
  **manifest ratchet** keeps instantiated manifests alive: a machine-readable `manifest-audit`
  block (`last-audit` stamp · `watch` pathspecs · `verify-paths` anchors), the
  `manifest-check.sh` gate (placeholders · block parse · anchor sha · tracked anchors ·
  topological drift-vs-stamp · watch liveness; self-test `manifest-check.test.sh`), a kickoff
  read-repair step in the engine, and the `kickoff-manifest ratchet` leg, whose refusals name the
  write-back a unit owes. Spec + design
  history: `memory/builds/aRatchetForge/`.
- **`tools/memory-tree/`** — an opt-in kit for a structured, machine-linted `memory/` tree: a FLAT
  `builds/<slug>/` per unit of work, one append-only `DECISIONS.md`, per-family backlog shards, index
  budgets + rotation, status vocabulary, a GENERATED work-state index (`LIVE.md` + `ledger/<month>.md`,
  rendered from build front matter — nothing about status is authored), and a 21-check hygiene gate.
  The discipline is a `streams`
  value in each spec's status header, not a directory, so a build spanning two disciplines is one
  build. Every check that has a population asserts that population is NON-EMPTY, because a
  mis-segmented path selector prints nothing and nothing is what a passing check prints. Project specifics live in one repo-root `.memory-tree.conf`; the scripts are identical
  across repos. Scaffold a fresh tree with `adopt-memory-tree.sh --scaffold`, or migrate an existing
  one in a single landing. See `tools/memory-tree/README.md`. Operationalizes the charter's `[memory]`, `[derive]` and `[records]` practices.
- **`tools/pytest-parallel-guardrails/`** — bounded, attributable pytest-xdist runs: the four-knob
  ini recipe (`timeout` / `session_timeout` / `--max-worker-restart=0` / `faulthandler_timeout`,
  each documented by what it mechanically does), the `crashprobe.py` worker-death attribution
  plugin (a dead worker names its victim test and death mode — timeout-kill vs native crash),
  and the aiosqlite closed-loop seam patch + deterministic forced-race regression gate. See
  `tools/pytest-parallel-guardrails/README.md`.
- **`tools/drift-audit/`** — does this repo's RECORD of its state still match reality: stale claims,
  closed specs with no product commit, hand-kept inventories disagreeing with their source. Stdlib +
  git, seconds, no agents; every signal carries a liveness assertion, so a probe that cannot move
  prints DEAD PROBE rather than a reassuring 0. See `tools/drift-audit/README.md`.
- **`tools/integrations/`** — adapters to outside services under one header, and the release program: a landed
  commit promoted through a project's environments, each promotion a compare-and-swap on what the environment
  runs. Off until a project lists an environment. See `tools/integrations/README.md`.
- **`tools/branch-reconcile/`** — which worktrees, branches and stash entries landed, and which still
  hold work: one read-only, byte-stable report giving each a verdict with its evidence. See
  `tools/branch-reconcile/README.md`.
- **`tools/memory-recall/`** — offline, conf-driven retrieval over the memory tree, plus the rendered
  recall Skill and its opt-in hook. Asks the decision corpus a question and ranks the records that
  answer it. See `tools/memory-recall/README.md`.
- **`tools/unattended/`** — the unattended-run kit: the binding protocol, the four-verb driver, and
  the gate leg that reads a project's `.unattended.conf` rather than restating it. A run that merges
  and pushes with no owner turn replaces the explicit-ask checkpoint with a committed standing
  mandate, the charter's `[land]` substitute. See `tools/unattended/README.md`.
- **`tools/govkit/`** — the deployer. The installable population is a DECLARATION (a registry plus a
  descriptor per entry), asserted against the tracked surface in both directions, so a new moving
  part reds until something claims it. Runs on the deployer machine; never installed into a target.
- **`tools/lib/`** — gov-internal, ships nothing: the one python-launcher resolver, carried INLINE and
  byte-identical by every copy-installed kit (a gate holds the copies together).
- **`tools/gate-lint/`** — drop-in source-hygiene scans, not gate-logic linting. `ps-hygiene.py`
  reads every tracked `.ps1` under a root at BYTE level for two silent-failure classes: case-only
  identifier collisions, and BOM-less scripts containing non-ASCII that PowerShell 5.1 decodes as
  CP1252. Two lines to adopt, on no gate leg of the kit's own, `--selftest` included. See
  `tools/gate-lint/README.md`.
- **`tools/roles/spawn-guard.js`** — the roles kit's `PreToolUse` guard on `Workflow|Agent` (TOOL-dBoundRoles-25,
  which retired the hooks kit's agent limit hook into it): every agent prompt a rendered handoff, every declared
  harness run at its blob at the landed revision, the effort level, and the settings in force. How many agents run at
  once is the policy key `runtime.agents-in-flight`, which `tools/policy/policy.py settings --write`
  renders into the harness's own two concurrency settings in `.claude/settings.json`; the harness
  enforces them, and the guard refuses any call whose checkout's settings are absent or above the
  landed limit. It enforces the second rule itself: a review's verify stage spawns at most
  `MAX_VERIFIERS` agents TOTAL, a FILE CONSTANT inside the review kit's `tools/workflows/script-views.js`,
  which ships deployed verbatim and which the merge bar's fan-out gate reads over every committed harness,
  so a wide verify fan can't trip the server rate limiter. Since TOOL-dGroundRules-10 it counts no direct spawns and bans no raw `parallel(`, and an
  environment variable sets neither number (`help/agent-limit.md`).
  Wire per WIRE-INTO-PROJECT §5; sanity-check with `tools/roles/spawn-guard.test.sh`.
  Operationalizes the charter's `[bound]` practice; the binding text is
  `memory/guides/REVIEW-PROTOCOL.md`.
- **`tools/codebase-map/`** — an opt-in kit for a **self-verifying codebase map**: per-feature dossiers
  whose machine claims are CI-verified against live code inventories (a both-directions ratchet —
  new moving parts fail until claimed; claims naming dead keys fail too), a shrink-only baseline,
  freshness-gated generated artifacts, and a `map_diff` git-range digest. Project specifics live in
  `.codebase-map.conf` + `tools/codebase-map/map_extractors.py`; the engine (`map_lib.py`, stdlib-only,
  at the interpreter floor `tools/lib/python-floor.txt` declares) is identical across repos. Adopt with `adopt-codebase-map.sh --scaffold`; see
  `tools/codebase-map/README.md` + `tools/codebase-map/INVENTORY-DERIVATION.md`. Operationalizes the charter's
  documentation-currency goals with machine enforcement.
- **`tools/workflows/tier2-review.js`** — a ready, consolidated Tier-2 review harness (find → BATCHED
  verify → synth): five finder lenses, at most five batched verifiers, one synthesis pass — 7–11
  agents over the run, all of them within the verify-stage and concurrency bounds, per the BINDING
  `memory/guides/REVIEW-PROTOCOL.md`. Run via `Workflow({scriptPath})`, parameterized
  by `args` (base SHA, repo, context). Passes the `agent-cap` guard by construction. Findings join to
  their verdicts on an INTEGER the orchestrator assigns before the skeptic sees them — a `file:line`
  string cannot survive an echo, and two findings at one location cannot share a verdict. A finding
  with no usable verdict is UNVERIFIED, never refuted, and rides into the report as outstanding.
  Two gates guard it: `check-review-join.sh` (no ref-keyed join anywhere under `tools/`) and
  `check-workflow-syntax.js` (every workflow script still parses in the dialect its runtime uses).

## Install the skill (once per machine)

Link the skill into the **user-level** skills dir so it fires in any project:

```powershell
# Windows (junction, no admin needed)
New-Item -ItemType Junction -Path "$env:USERPROFILE\.claude\skills\session-kickoff" `
  -Target "<this-repo>\skills\session-kickoff"
```

```bash
# POSIX
ln -s <this-repo>/skills/session-kickoff ~/.claude/skills/session-kickoff
```

Restart Claude Code and confirm `/session-kickoff` is listed. A project may deliberately keep
its own project-tuned variant alongside this one (both then appear in that project's skill
list — pick by description); the generic engine still serves every other project.
