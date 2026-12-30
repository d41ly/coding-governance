# Wire the coding-governance chain into a project — agent runbook

You are wiring the **full coding-governance chain** into a target project. Follow this top to bottom;
verify after every step. This file is agent-facing: imperative steps, exact commands, explicit
derive-vs-ask calls. Where a section's position disagrees with the rendered order of the kits, the
rendered order wins.

**The chain is three composing layers:**

1. **Governance charter** (`coding-governance-agents.template.md`) — one-line governing practices,
   the project's own one-line rules, and a generated block: node registry, tools, protocols, facts and
   micro-formats. Rendered into the project's `AGENTS.md` as one region.
2. **`/session-kickoff` skill** (`skills/session-kickoff/`) — the project-agnostic kickoff *engine*,
   installed ONCE per machine; it reads a per-project **kickoff manifest** to learn project specifics.
3. **memory-tree kit** (`<prefix>/memory-tree/`) — the gated `memory/` structure that operationalizes the
   charter's `[memory]`, `[derive]` and `[records]` practices. Required; §0 says why.

**Precedence (never violate):** project `CLAUDE.md` > kickoff manifest > the skill. The playbook is the
ruleset the manifest points at, not a duplicate of it.

**Posture:** DERIVE everything the repo reveals (gate commands, layout, remote, default branch, id
families); use `AskUserQuestion` ONLY for what it genuinely can't (this repository's own rules, stream
ownership, tier policy, which optional kits to adopt). Keep it tight — this is wiring, not a meeting.

**Definitions:** `<gov>` = the `coding-governance` checkout (the repo this file lives in); `<project>` =
the target repo root. `<prefix>` = the one directory a tree keeps its kits in: under `<project>` it
is the one you choose, once, for every kit (empty for a root install); under `<gov>` it is whatever
gov's checkout uses (`ls <gov>`). The `prefix` key of `govkit`'s `deploy.toml` names it for a prefixed
install. An empty or absent `prefix` there means `tools`, so `deploy.toml` cannot express a root install.
Commands are bash (git-bash on Windows). If `<gov>` is unknown, ask.

---

## The operator order — install and update

Each kit stands after the kits it requires: `govkit apply` orders a selection by the same rule, and
`govkit update` walks the receipt's `kits` in the order `apply` wrote them, then any kit the default
set gained after them; a path spells a kit's folder in gov, and only the review harness moves, from
`<prefix>/workflows/` to `<prefix>/review-harness/`, where `govkit` installs it.

<!-- gov:runbook-order -->
| # | Kit | Purpose | Requires | Install | Update | Verify |
|---|---|---|---|---|---|---|
| 1 | `branch-reconcile` | which branches and worktrees landed, and which still hold work | — | `bash <prefix>/branch-reconcile/adopt-branch-reconcile.sh --scaffold` | `bash <prefix>/branch-reconcile/adopt-branch-reconcile.sh --scaffold` | `bash <prefix>/branch-reconcile/adopt-branch-reconcile.sh --check` |
| 2 | `check-install-prefix` | no shipped file spells a kit path as if every project installed under one directory | — | conditional | — | — |
| 3 | `check-line-length` | a declared maximum line length for agent-instruction prose | — | conditional | — | — |
| 4 | `check-placeholders` | no placeholder survives in a filled charter | — | conditional | — | — |
| 5 | `check-testsuite-counts` | every self-test the bar runs prints the assertion count it executed, against a floor | — | — | — | — |
| 6 | `check-wiring` | detects tools installed but not wired in this repository, and wires the safe ones | — | — | — | — |
| 7 | `gate-lint` | drop-in source-hygiene scans | — | — | — | — |
| 8 | `improve` | whether one commit is a proven improvement, and the step that looks for one before a build closes | — | — | — | — |
| 9 | `kickoff-manifest` | holds a project's kickoff manifest to what the repository shows | — | — | — | — |
| 10 | `lexicon` | a declared naming vocabulary, gated | — | `bash <prefix>/lexicon/adopt-lexicon.sh --scaffold` | `bash <prefix>/lexicon/adopt-lexicon.sh --render` | `bash <prefix>/lexicon/adopt-lexicon.sh --check` |
| 11 | `memory-tree` | structured, machine-linted project memory | — | `bash <prefix>/memory-tree/adopt-memory-tree.sh --scaffold` | `bash <prefix>/memory-tree/adopt-memory-tree.sh --render` ; `bash <prefix>/memory-tree/adopt-memory-tree.sh --render` ; `bash <prefix>/memory-tree/adopt-memory-tree.sh --arm-routing` ; `bash <prefix>/memory-tree/adopt-memory-tree.sh --seed-pins` | — |
| 12 | `playbook` | the charter's placeholder and block declarations, which the renderer reads | — | — | — | — |
| 13 | `process-monitor` | find, report and kill the processes an agent session forgot | — | `bash <prefix>/process-monitor/adopt-process-monitor.sh` | — | `bash <prefix>/process-monitor/adopt-process-monitor.sh --check` |
| 14 | `pytest-parallel-guardrails` | bounded, attributable parallel test runs | — | — | — | — |
| 15 | `run-gates` | the merge-bar runner over a leg manifest, its harnesses, and the adopter that wires it | — | `bash <prefix>/run-gates/adopt-run-gates.sh` | `bash <prefix>/run-gates/run-held-wsl.sh --leg python <prefix>/run-gates/pass_legs.py --apply` | `bash <prefix>/run-gates/adopt-run-gates.sh --check` |
| 16 | `runlog` | one line grammar for run logs, and one reader for them | — | `bash <prefix>/runlog/adopt-runlog.sh --scaffold` | `bash <prefix>/runlog/adopt-runlog.sh --scaffold` | `bash <prefix>/runlog/adopt-runlog.sh --check` |
| 17 | `codebase-map` | a self-verifying feature/inventory map for any repo | `memory-tree` | `bash <prefix>/codebase-map/adopt-codebase-map.sh --scaffold` | — | — |
| 18 | `drift-audit` | a measured report of where a repository's records and code no longer match | `memory-tree` | `bash <prefix>/drift-audit/adopt-drift-audit.sh` | `bash <prefix>/drift-audit/adopt-drift-audit.sh` | `bash <prefix>/drift-audit/adopt-drift-audit.sh --check` |
| 19 | `loop` | the loop's definition: the gov steps, and where each workflow sits in them | `memory-tree`, `run-gates` | `bash <prefix>/loop/adopt-loop.sh --check` | — | `bash <prefix>/loop/adopt-loop.sh --check` |
| 20 | `policy` | one file for a repository's policy, and the catalogue that is its schema | `memory-tree` | `bash <prefix>/policy/adopt-policy.sh --scaffold --preset <preset>` | `bash <prefix>/policy/adopt-policy.sh --scaffold` | `bash <prefix>/policy/adopt-policy.sh --check` |
| 21 | `push-main` | the sanctioned lander for a push to the default branch | `run-gates` | — | — | — |
| 22 | `playbook-render` | the charter renderer | `playbook`, `memory-tree`, `policy` | `bash <prefix>/playbook/adopt-playbook.sh --target .` | `bash <prefix>/playbook/adopt-playbook.sh --target .` | `bash <prefix>/playbook/adopt-playbook.sh --target . --check` |
| 23 | `runtime` | the one act launcher, and the spike that measured what it launches | `policy` | `bash <prefix>/runtime/adopt-runtime.sh --scaffold` | — | `bash <prefix>/runtime/adopt-runtime.sh --check` |
| 24 | `check-microformats` | grades the charter's micro-format definitions against their own grammar | `playbook-render` | — | — | — |
| 25 | `memory-recall` | ask your decision corpus a question, get the records that answer it | `memory-tree`, `playbook-render` | `bash <prefix>/memory-recall/adopt-memory-recall.sh --scaffold` | `bash <prefix>/memory-recall/adopt-memory-recall.sh --scaffold` | `bash <prefix>/memory-recall/adopt-memory-recall.sh --check` |
| 26 | `settings-merge` | wires a hook into a repository's agent settings, once however often it runs | `runtime` | `python <prefix>/settings-merge.py` | — | — |
| 27 | `agent-cap` | the hooks kit: the write gate, the turn-end format guard, and the grammar the guards enforce | `settings-merge`, `kickoff-manifest` | `python <prefix>/settings-merge.py` | — | — |
| 28 | `check-agent-cap-restatement` | no live prose states the fan-out bound as a bare number | `agent-cap` | — | — | — |
| 29 | `review-harness` | the review harness and the gates over it | `agent-cap`, `policy` | — | `bash <prefix>/workflows/check-protocol-parity.test.sh --render --tracked-only` | — |
| 30 | `roles` | the role catalogue: one agent definition per role, the workflow table, and the checker | `kickoff-manifest`, `memory-tree`, `loop`, `agent-cap`, `policy` | `bash <prefix>/roles/adopt-roles.sh --scaffold` | `bash <prefix>/roles/adopt-roles.sh --scaffold` | `bash <prefix>/roles/adopt-roles.sh --check` |
| 31 | `unattended` | the driver and the contract of a run that nobody is watching | `memory-tree`, `review-harness`, `kickoff-manifest`, `loop`, `playbook-render`, `policy` | `bash <prefix>/unattended/adopt-unattended.sh` | `bash <prefix>/unattended/adopt-unattended.sh` | `bash <prefix>/unattended/adopt-unattended.sh --check` |
| 32 | `integrations` | adapters to outside services: the header every adapter carries, and the release of a landed commit through environments | `loop`, `runtime`, `unattended` | `python <prefix>/integrations/ci/ci_emit.py render --target .` | `python <prefix>/integrations/ci/ci_emit.py render --target .` | — |
| — | `govkit` | the deployer that installs, checks and updates the kits in a target | — | not installable: the deployer itself: it runs on the deployer machine and is never installed into a target | — | — |
| — | `lib` | the canonical copy of every primitive a shipped kit carries inline | — | not installable: gov-internal: copy-installed kits carry its primitives inline, so nothing reaches for this directory in a target | — | — |
<!-- /gov:runbook-order -->

## 0 — Preconditions + the decisions to lock first

- Confirm `<project>` is a git repo, on its default branch, clean:
  `git -C <project> status --short` (empty) · `git -C <project> symbolic-ref --short HEAD`.
- **Ask the user** (not derivable):
  - **Fleet** — every machine that works here must hold a tag in gov's fleet registry,
    `<gov>/<prefix>/playbook/fleet.toml`, which renders the charter's node table in EVERY adopter, so
    one machine carries one tag everywhere. A machine with no row claims one in gov's own checkout:
    `python <gov>/<prefix>/playbook/render_playbook.py --claim-node --user <u> --host <h> --projects-root <dir>`,
    then re-renders gov's own charter in the same commit, because `govkit update` never reaches gov.
    A user holds one tag: the table's readers match the user alone, so one user on two machines
    cannot be told apart.
    Ask only for a per-repository override of one node's `primary_tree`, `worktree_root` or
    `variances`, which goes under `[nodes.<tag>]` in this repository's `deploy.toml`.
  - **The adopter's row in gov's register**, the first time gov ships into this project: a neutral
    key, the project's name, its remote URL, the branch gov may read, and the scope it grants, `read`
    or `branch-push`. In gov's own checkout, run
    `python <gov>/<prefix>/govkit/govkit.py register --key <k> --name <brand> --remote <url> --branch <b> --grant <scope>`
    and commit the row it writes to `<gov>/<prefix>/govkit/adopters.toml`. It reads the branch off the
    remote before it writes anything, and refuses a URL that carries a password or a token. From then
    on no file gov ships may spell the name: cite the project by its key.
  - **This repository's own rules** — mobile-first, design in Figma first, a changed workflow: one
    line each, under `[charter] adopter_rules` (§2). Optional; unanswered, the charter says `none`.
  - **Stream ownership** — which node owns which stream (keeps merges disjoint).
  - **Tier policy** — single-tier, or Tier-1/Tier-2 and what forces Tier-2 (new write path · migration ·
    auth/sanitization/egress surface · shared-contract change · cross-stream merge).
  - **memory-tree is REQUIRED** — not a question. The charter's `[derive]`, `[ids]` and `[records]`
    practices and three of its protocol lines assume the tree. There is no drop path and no
    `{{MEMORY_*}}`-deletion branch; §3 is mandatory.
  - **Adopt codebase-map?** yes (recommended for any repo past ~20 modules) / no. If yes, lock:
    MAP_ROOT (under the memory tree when memory-tree is adopted, e.g. `memory/map`; else `docs/map`),
    GATE_FILE (a path the project's EXISTING test suite collects), and which surfaces to inventory
    (walk `<prefix>/codebase-map/INVENTORY-DERIVATION.md` §1 with the user). If no: skip §3b and leave
    `codebase-map` out of `kits`; the render drops its tools line.
  - **Adopt memory-recall?** yes / no — retrieval over the memory tree (ask the decision corpus a
    question in English, get the records that answer it, ranked). **Requires memory-tree**: the kit
    reads `.memory-tree.conf` and refuses without it, so a "no" above forces a "no" here. Also lock
    whether to take the optional `recall-opened` PostToolUse hook (§3c step 4 — declining is a
    supported end state). If no: skip §3c and leave `memory-recall` out of `kits`; the render drops
    its tools line.
- **Derive, don't ask:** gate commands (`package.json` / `Makefile` / CI config), repo layout (the tree),
  remote + default branch, id families.

<!-- govkit:entry kickoff-manifest -->
## 1 — Install the kickoff skill (ONCE per machine — NOT per project)

Link the engine into the user-level skills dir so `/session-kickoff` fires in every project:

```powershell
# Windows — junction, no admin needed
New-Item -ItemType Junction -Path "$env:USERPROFILE\.claude\skills\session-kickoff" -Target "<gov>\skills\session-kickoff"
```

```bash
# POSIX
ln -s <gov>/skills/session-kickoff ~/.claude/skills/session-kickoff
```

**Verify:** restart Claude Code; `/session-kickoff` is listed. (A project MAY keep its own tuned variant
alongside — both then appear; pick by description.) Skip this step on a machine that already has it.

**A gated repository needs this on every machine that works in it.** A default `govkit` install wires
the write gate (§5), and the gate's refusal names `/session-kickoff` as the way to route a unit, so
`<prefix>/check-wiring.sh` reports `UNWIRED  skill` in a repository whose gate is wired on a machine
without the skill. `apply` prints this step as an order and never performs it: the link lives
outside the repository.

<!-- govkit:entry playbook -->
## 2 — Install the governance charter (per project)

The charter is ONE file and it BECOMES the project's `AGENTS.md`. There is no companion to ship
alongside and no placeholder catalogue to read: `<prefix>/playbook/adopt-playbook.sh` fills every
placeholder from the target's own `deploy.toml` and drops the conditional blocks the target has no
kit for. Run it rather than copying by hand.

```bash
python <gov>/<prefix>/govkit/govkit.py intake --target <project> --kits playbook,playbook-render,memory-tree,policy,check-microformats,…
bash  <gov>/<prefix>/playbook/adopt-playbook.sh --target <project>
bash  <gov>/<prefix>/playbook/adopt-playbook.sh --target <project> --check   # wire as a gate leg
```

`playbook-render` requires `memory-tree` and `policy`, since its render reads both, so `govkit`
refuses a selection that names the renderer without them.

**Commit `.governance/instructions.lock` with the charter** — the render writes its provenance there,
never into the charter: the lock's charter row carries the template's `vN.N` in `template`, and the
kickoff engine's Step-2 fallback reads that row.

### What the renderer cannot decide for you

Everything below is a judgement call about YOUR project. The renderer refuses rather than guessing,
so these are the answers `intake` will ask for, and the kits whose blocks the charter carries.

- **The memory tree is not droppable.** The charter's `[derive]` and `[records]` practices and its
  memory-tree protocol lines are written against it, so a charter without it states rules nothing can
  make true. Adopt it at §3 below.
- **A self-verifying codebase map** (`codebase-map/` kit): per-feature dossiers claim EXACT KEYS from
  machine-enumerated inventories, and a ratchet fails on any unclaimed new key AND any claim naming a
  dead key, so its claimed keys cannot rot into fiction; path globs and dossier prose are not gated.
  `map_diff` renders any git range as a feature-level
  changelog. Zero CI changes — the gate rides the existing suite. Keeping it selected keeps its
  tools line in the charter's "Tools to rely on" section.
- **A records-vs-reality audit** (`drift-audit/` kit): asks whether this repo's RECORD of its own
  state still matches the tree — stale claims, closed specs with no product commit, hand-kept
  inventories disagreeing with what they describe. Stdlib and git, seconds, no agents. Drop it if the
  project keeps no in-repo records for an audit to compare reality against.
- **Retrieval over that tree** (`memory-recall/` kit, requires the memory tree and the playbook kit,
  whose tag index holds its rows, so `<prefix>/playbook/` sits beside it): ask the decision
  corpus a question and get the records that answer it, ranked. Offline, stdlib, writes nothing in
  the worktree.
- **One canonical instruction file** (the `playbook-render` kit's `entry-files` scope): agents do not
  all read the same filename, and Claude Code does not read `AGENTS.md` natively. The renderer wires
  each harness's file to `AGENTS.md`, which is what stops a second agent reading a stale copy; the
  agent-instructions kit that did this retired into it, and a `kits` list still naming that kit reads
  as `playbook-render`. Its `--card` switch, off by default, is `render_playbook.py --render-scope
  entry-files --card`: `CLAUDE.md` imports the session's orientation card beside `AGENTS.md`, and
  `--check-render --card` reds a pointer without it. An existing harness file of the project's own, a
  `CLAUDE.md` that is not wiring, is never overwritten: the scope refuses it, and
  `core.py adopt instructions` captures it as a legacy block of the charter and wires it
  ([the adopt program](help/adopt.md)).
- **Parallel-test guardrails** (`pytest-parallel-guardrails/` kit): drop it if the project is not
  Python or does not run `pytest -n auto`. The charter's one line on the bug classes it fixes is
  that kit's tools line, so a selection without the kit carries no line on them.
- **A source-hygiene scan for PowerShell** (`gate-lint/` kit): drop it if the project tracks no
  `.ps1` files. A repo with none gets a refusal, exit 2, because a scan that graded nothing is not a
  pass, and that is why it is adopted only where the language exists.
- **A deployer for your own tooling** (`govkit/` kit): drop it unless this repo DEPLOYS kits into
  other repos. An adopter that only consumes them has no population to declare.
- **A naming lexicon** (`lexicon/` kit): a closed verb table every definition leads with, banned type
  suffixes, and forbidden import directions between layers. Opt-in — with no conf it reports NOT
  ADOPTED and exits 0. Keeping it selected keeps its tools line, which names `{{LEXICON_CONF}}`;
  dropping it removes both.
- **The review protocol** (`review-harness` kit): the fan-out caps, the Tier-2 pattern and its
  harness. Optional. The security checklist and the tier definitions the charter's `[security]` and
  `[risk]` practices point at ship with the memory tree, in its spec template, so every adoption
  that keeps the required memory tree carries them, whatever else it selects.
- **A kickoff manifest** (`kickoff-manifest` kit): the per-project manifest `/session-kickoff` reads.
  Keeping it selected keeps the `/session-kickoff` tools line. The manifest's merge exception left
  the charter at v4.0: the `kickoff-manifest ratchet` leg refuses a merge that moved more of the
  watched files than their version markers without a re-stamp, and its refusal names the re-stamp owed.
- **Unattended runs** (`unattended/` kit): keeping it selected keeps its tools line and its protocol
  line, the pointer to the ONE substitute for the explicit ask that the charter's `[land]` practice
  names. A repo that keeps the pointer without the kit is carrying a rule nothing can make true.

### The one block that is not about a kit

`drop_blocks` in the target's `deploy.toml` names blocks to remove that no kit governs. One exists:

- `when:cross-os` — the toolchain fact. Drop it for a single-OS team; the `[portable]` practice,
  which replaced the cross-OS one, stays active, and the note the member prints asks for no removal,
  since it still cuts the toolchain fact.

v4.0 retired `node-table` and `security-outbound`: the node registry is generated from the fleet,
and the outbound rules moved to the spec template's security checklist. A `drop_blocks` member
naming either is printed as `retired` and ignored; delete it.

The active practices, `[voice]` among them, bind the adopter: `charter.practices` names the set, the
foundation set by default (`help/charter.md`). A project that wants a different persona says so in a
section-2 line; while `[voice]` is active, its facts-over-wit half binds.

### Section 2 — this repository's own rules

`[charter] adopter_rules` in `deploy.toml` is a multi-line string of `- ` bullets, one rule per
physical line. The render grades it: a continuation line, a rule past the renderer's `ONE_LINE_MAX`
or a non-bullet line is a refusal naming the line. Write a rule as a practice, never a procedure; a
procedure belongs in a guide the rule points at.

### Nodes — taking the fleet's tags in an existing adopter

An adopter that kept its own registry above the rendered region still reads its OLD tags, because
readers take the first `## Node registry` in the charter, and the render prints a note saying so. To
take the fleet's: make sure every node working here holds a fleet row — claim one in gov if not,
and this repository receives it at its next `govkit update`, which refreshes the fleet registry
beside the engine — then delete the authored `## Node registry` section, remove `node-table` from
`drop_blocks`, and re-render.
Ids minted under an old tag stay valid: the all-time slug collision grep protects them, and frozen
records keep the letter they were written with.

### Where each value comes from

- **Precedence.** `[charter]`, then `[answers]`, then the probe or the declared default. An answer
  outranks a probe, and the render prints both, so correct a wrong derivation by answering it rather
  than by forking the descriptor.
- **`playbook_path` is no longer an answer any kit needs.** The `playbook` entry stopped seeding a
  copy of the template there; the `playbook-render` kit ships the template beside its engine and
  writes the charter named by `--charter`, default `AGENTS.md`. A copy seeded earlier is kept by
  `update`, read `retired-edited` if you edited it and `withdrawn` if you did not.
- **`[charter]`** holds render-only prose that `[answers]` refuses, such as the commit trailer with
  its angle brackets. govkit never reads it into an argv. A key there must name a declared
  placeholder and no argv token, and a value may not carry a control character other than a
  newline, `{{`, or a `gov:playbook` marker.

**Verify:** the renderer's `--check` is the standing verification and it asserts two separate things
— that the rendered region still matches the template plus the answers, and that no placeholder
survived. Those are two questions, and a conf that declares nothing for a key renders a region that
is perfectly in sync and still tells the agent to invoke a placeholder's name.

**Authoring a kit: a `placeholders` list may only name tokens that kit's OWN adopter substitutes.**
Declaring one the adopter never computes ships an unresolved `{{TOKEN}}` brace into every adopter's
committed tree, and they can only fix it by forking the descriptor. `python
<prefix>/check-kit-placeholders.py` is the join and reds on it; a kit that legitimately has no adopter
says so with `why_no_adopter` in its `[adopt]` block.

**Authoring a kit: every descriptor key is one its table declares, in `DESCRIPTOR_KEYS` in `<prefix>/govkit/govkit.py`, and `govkit selfcheck` refuses any other, and any `[[files]]` rule with no `include`.**
A key nothing reads is silently ignored: a seed rule that named its file with `path =` instead of
`include` claimed nothing, so the kit's `**` rule installed that file as `engine`. `DESCRIPTOR_KEYS`
maps each key of each table to the file that reads it, or to `DOC_ONLY` for a reason or note only a
person reads, and selfcheck also checks each cited reader exists and spells its key. To add a key,
declare it there with its reader in the same change. An `include = []` rule is legal: it declares a
rule that ships no gov bytes, as a merged region does. A reader catalog that `govkit selftest`'s
`CATALOG_JOINS` lists, such as the leg factory's `LEG_KEYS`, is joined to each table its row names, so
a key added to it is declared there in the same change. A new reader catalog is joined
only once its row is added to `CATALOG_JOINS`.

<!-- govkit:entry check-microformats -->
### 2a — The micro-format definition gate

`check-microformats` arrives with the charter and grades the micro-format DEFINITION block inside
it, so a target that renders the charter gets the gate that keeps that block honest. It is in the
default selection; decline it by naming a selection that omits it.

Wire the leg into your gate runner and CI as `micro-format definitions`, running
`bash {prefix}/check-microformats.sh` — the argv the descriptor declares, with `{prefix}` resolved
to your install prefix. With no argument the gate reads the charter template beside the
`playbook-render` kit's engine, found through your install receipt; an argument names another file. The token form is deliberate: a literal `tools/` path
here would be a kit path the `install-prefix` ban reds on, with no waiver to take.

<!-- govkit:entry memory-tree -->
## 3 — Adopt the memory-tree kit (if chosen in §0)

1. Copy the kit in and configure:
   ```bash
   cp -r <gov>/<prefix>/memory-tree <project>/<prefix>/memory-tree
   cp <project>/<prefix>/memory-tree/.memory-tree.conf.example <project>/.memory-tree.conf   # then edit
   ```
   Edit `.memory-tree.conf`. The example ships SIXTEEN keys and this lists the ones you must decide;
   read the file itself for the rest, and note the adopter's own closing output names three more as
   REQUIRED arming steps (`STREAMS_CUTOFF`, `SPEC_WITNESS_CUTOFF`, and MEASURING every pin against
   YOUR corpus rather than inheriting another repo's numbers). `MEMORY_ROOT` · `DISCIPLINES` (your streams) · `FAMILIES`
   (`discipline:FAMILY`, MUST match the playbook's `{{ID_FAMILIES}}`) · `TOMBSTONE_ROOTS` (blank for a
   fresh tree; set to the old root only when migrating an existing docs tree — see `<prefix>/memory-tree/README.md`).
   Arm the spec-format ratchet: `SPEC_FORMAT_CUTOFF=<adoption date>` — specs dated ≥ it must follow
   `memory/TEMPLATE-SPEC.md` (hygiene check 12); older specs stay grandfathered by filename date.
   Two keys you do NOT copy: `ROUTED_PATHS`, the product paths the write gate and the ownership leg
   guard, and `ROUTED_COMMIT_CUTOFF`, the date that leg grades from. `adopt-memory-tree.sh --scaffold`
   appends both to the conf it seeds and names them in its stop message, the candidate being your
   tracked top-level directories less dot-directories and the memory root; on an existing conf,
   `adopt-memory-tree.sh --arm-routing` does the same, and `govkit update` runs it for you. Neither
   rewrites a key already assigned. Confirm or edit the candidate before you commit — a directory
   holding only gov's installed kits stays in it unless you drop it — because blank or absent leaves
   the gate UNARMED and every write refuses, which `<prefix>/check-wiring.sh` reports as
   `UNWIRED  routed`.
2. Scaffold + verify:
   ```bash
   cd <project>
   bash <prefix>/memory-tree/adopt-memory-tree.sh --scaffold
   bash <prefix>/memory-tree/check-memory-hygiene.sh ; echo $?    # expect 0
   ```
   The scaffold writes `memory/` with `builds/`, `backlog/<FAMILY>.md`, the generated `LIVE.md`, and
   `project/` — which holds the gate's own six waiver registries (`*.txt`) **and nothing else**. The
   `backlog/<FAMILY>.md` files are authored shards, the default `shards` mode; per-build asks with a
   generated view are a later, opt-in switch (§3a-asks), never part of a first adoption. Work state
   is not authored anywhere: `gen_build_index.py` renders it. See §3a if you already run a kit older
   than 1.8.
3. Wire the gate in all three places:
   - **CI:** a job running `bash <prefix>/memory-tree/check-memory-hygiene.sh` (no args = full check, incl. TREE drift).
   - **Local gate runner:** add it as a concurrent leg (cheap, parallel with test/typecheck).
   - **pre-commit hook** — guarded so a scripts-less checkout stays green:
     ```sh
     top=$(git rev-parse --show-toplevel 2>/dev/null) || exit 0
     if [ -f "$top/<prefix>/memory-tree/check-memory-hygiene.sh" ] &&
        git diff --cached --name-only --diff-filter=ACMR -- 'memory/**' | grep -q .; then
       bash "$top/<prefix>/memory-tree/check-memory-hygiene.sh" --staged || exit 1
     elif [ -f "$top/<prefix>/memory-tree/build_records.py" ]; then
       # no memory path staged: the red-fix join alone, so a commit on top of an unrecorded fix is refused
       python "$top/<prefix>/memory-tree/build_records.py" join red-fix --staged || exit 1
     fi
     ```
   - **`.gitattributes`** (Windows-determinism for check 9) — add:
     ```
     memory/**/*.md text eol=lf
     memory/**/*.txt text eol=lf
     memory/**/*.toml text eol=lf
     # The broad form on purpose: the scaffolder writes SIX registries under project/, not two
     # (legacy-files, curation-debt, id-orphan-waiver, corpus-path-unresolved, unarmed-branches),
     # and §6 step 6 already asserts all five exist. Naming them individually is how three of them
     # went unpinned.
     ```

4. **Wire the row-keyed merge driver** — `cp -r` delivered `merge-rows.py` and its launcher, but a
   merge driver is a per-node git config and no scaffolder can write it. Without this, two nodes
   appending to `DECISIONS.md`, a backlog shard or a build's `BACKLOG.md` get git's line merge, which
   duplicates or drops rows on an append collision.
   ```bash
   git config merge.rows.driver "bash <prefix>/memory-tree/merge-rows.sh %O %A %B %P"
   ```
   Add the attributes (adjust to your `MEMORY_ROOT`), then let the wiring checker verify it:
   ```
   memory/DECISIONS.md          merge=rows
   memory/backlog/*.md          merge=rows
   memory/builds/*/BACKLOG.md   merge=rows
   ```
   Keep the `backlog/*.md` line after a switch (§3a-asks): the driver is what refuses a pre-switch
   branch's shard merged into a generated view.
   `bash <prefix>/check-wiring.sh --check` RUNS the configured command on a scratch three-way before it
   reports `ok`, because a driver that cannot start never writes `%A`: git prints `CONFLICT` and
   leaves the path holding OURS-ONLY content with zero conflict markers. `--fix` sets the config for
   you and refuses to declare a driver wired when it cannot run.
   The wholly GENERATED views take one side instead of merging, and the freshness checks then red
   the stale render until `--write` re-renders it. Add the attributes, and the one per-node config
   line `ours` needs because git ships it as a strategy, not a driver (`--fix` sets it too):
   ```
   memory/LIVE.md merge=ours
   memory/ledger/*.md merge=ours
   memory/gotchas/INDEX.md merge=ours
   memory/project/routed-debt.txt merge=ours
   ```
   ```bash
   git config merge.ours.driver true
   ```

### 3a-asks — Per-build asks and a generated backlog view (opt-in; memory-tree kit ≥ 2.100)

**An upgrade changes nothing until you switch.** With `BACKLOG_MODE` absent or blank in
`.memory-tree.conf`, the tree runs in `shards` mode: the authored `backlog/<FAMILY>.md` files §3
scaffolds, one status slot per row. In `builds` mode each ask is filed once, as a row of
`<MEMORY_ROOT>/builds/<slug>/BACKLOG.md` in the folder of its own id's slug; its status is derived
from specs and disposition rows; and `backlog/<FAMILY>.md` becomes a GENERATED view nobody edits.
The grammar, the verdicts and the status fold are the memory-tree kit README's "Backlog modes"
section, and are not repeated here. Below, `<kit>` is where you installed the memory-tree kit.

**The switch is its own deployer build in your repo, never a step of a first adoption.** It
migrates your corpus, so it takes a spec, a signed record and one switch-over commit. In order:

1. **Census, read-only.** Run
   `python <kit>/migrate_backlog.py --plan --record <MEMORY_ROOT>/builds/<your-slug>/build --record-as <your-unit-id>`.
   It files the id census, the same-id worksheet and the triage worksheet as records of your build,
   with a status worksheet beside them, and names every row it cannot parse. Without `--record` the
   planner prints and writes nothing. Fix the unparseable rows first: the writer never drops a row.
2. **Stragglers.** `python <kit>/migrate_backlog.py --stragglers` walks every local and
   remote-tracking ref for a branch still editing a shard. It refuses to guess your default branch,
   so set your remote's HEAD first with `git remote set-head <remote> -a`. Merge the branches you know
   before the switch.
3. **Sign both worksheets.** Your owner decides which same-id pairs are one subject and gives every
   open ask on a finished build one disposition, as the two signed records the kit README's "Signed
   records" row describes: header cells `Ask` and `Verdict`, and `Field` too on the triage record.
   Commit the worksheets before signing, because each record names its worksheet by blob sha.
   Preview the result with
   `python <kit>/migrate_backlog.py --plan --signed same-id=<same-id record> --signed triage=<triage record>`;
   the writer applies exactly what is signed. This repo's own signing, under rules its owner
   delegated, is in `memory/builds/dDerivedDocket/`.
4. **Switch in ONE commit.** Install the `memory-recall` kit beside memory-tree first if you have
   not: the transition audit keys every row through its anchor grammar and refuses by name without
   it, and no kit descriptor installs it for you. If the census found legacy holds that name no id,
   mint one ask id under your build's slug to hold them on. Then run
   `python <kit>/migrate_backlog.py --write --as <your-slug> --signed same-id=<same-id record> --signed triage=<triage record> --triage-ask <that id>`.
   It files that ask with a KEEP in your build's `BACKLOG.md` and holds each such row on it (with no
   such hold it files nothing, and `--triage-ask` may be left out), migrates the rows of your rotated
   backlog archives with the live ones, and removes the authored shards once its conservation proof
   passes. It does not remove the archives: delete every tracked backlog archive whose name starts
   with one of your families, because builds mode keeps no backlog archive and
   `python <kit>/gen_build_index.py --check` refuses one, and reword any file outside `<MEMORY_ROOT>`
   that names a deleted archive, which a dead-path gate reads from git history. Then set
   `BACKLOG_MODE="builds"` and the `ASK_CUTOFF` the writer prints, add the `BACKLOG.md` attribute
   from §3 step 4, and run `python <kit>/gen_build_index.py --write`. Delete any
   `curation-debt.txt` row naming a backlog shard in the same commit, because the view leaves the
   size checks and the row then hides nothing, and the hygiene gate reds on it. The shards' live and
   unranked rows are counted as the `live-rows` and `severity-unlabelled` populations, registered
   unseeded, so nothing measured on the shards needs re-deriving. Add a gate leg of your own running `python <kit>/merge-rows.py --check`;
   this repo calls it `row-driver view refusal`, and no kit ships it. Commit when both `--check` runs
   and the hygiene gate exit 0.
5. **Tell stragglers what to do.** The recipe a pre-switch branch follows is what
   `python <kit>/migrate_backlog.py --recipe` prints, the same text the generated views carry. The
   hooks that tell a branch before it lands are yours to wire: this repo's
   `.githooks/straggler-guard.sh`, `.githooks/pre-rebase` and `.githooks/commit-msg` are the
   reference, and no kit ships them.
6. **Land it when your default branch moved.** If your default branch gained backlog rows while
   your switch build ran, the row driver's refusal prints the `--relocate` recipe, which is for a
   pre-switch branch merged into a switched default branch and exits 2 in this direction. Instead,
   first confirm `merge.rows.driver` resolves in the tree you are about to merge: §3 step 4's wiring
   check reports no `UNWIRED` row for `merge`, or its `--fix` sets it. The driver is per-clone git
   config, `merge=rows` in `.gitattributes` does nothing without it, and git then falls back, with a
   warning but no refusal, to a line merge that completes instead of conflicting. Then, on your
   switch branch, run `git merge --no-ff --no-commit <default tip>` and take your branch's side of
   every generated view and deleted archive; run step 1's `--plan` inside a worktree of the tip, its
   `--record` naming the build folder of your switch tree; sign the rows it adds as step 3 did, as a
   new pair of records; then run
   `python <kit>/migrate_backlog.py --ingest <default tip> --as <your-slug> --signed same-id=<landing same-id record> --signed triage=<landing triage record> --triage-ask <that id> --dry-run`.
   It exits 1 while a CONFIRM or NEEDS-HUMAN entry stands: pass `--confirm <id>` only for an id your
   branch never acted on since it forked, and stop the landing on anything else. Re-run without
   `--dry-run` once the dry run exits 0, write the `ASK_CUTOFF` it prints, run
   `python <kit>/gen_build_index.py --write`, and conclude the merge. This repo's own landing, with
   its confirmation rule and its manifest re-stamp, is §4 "The landing reconcile" of
   `memory/builds/dDerivedDocket/spec/2026-09-14-spec-TOOL-dDerivedDocket-34.md`.

A census over a FORKED engine decides more before step 4: a status your tree reads as terminal that
the kit does not, ids from an era with no slug to route by, relative links that change depth. This
repo measured those for its three known adopters in section 10 of
`memory/builds/dDerivedDocket/build/2026-09-14-build-TOOL-dDerivedDocket-1-design.md`.

<!-- govkit:entry drift-audit -->

### 3a-bind — Record bindings, if your tree already holds records (kit ≥ 2.19)

**An untouched tree with records reds on the first run, and that is the design.** Hygiene check 21
requires every file under `<MEMORY_ROOT>/builds/*/{build,prompts,reviews}/` to name, in its own head,
the spec ids it is evidence about. Branch 1 names every record carrying no such line. No row of
`<MEMORY_ROOT>/project/unbound-records.txt` makes that green: the population keys the deliberate
`none` escape, and a record nobody has annotated is a different state from one someone declared
unbindable.

This section applies to an EXISTING adopter as much as a new one — `adopt-memory-tree.sh` exits early
on an already-adopted tree, so a rule added after your adoption reaches you here and nowhere else.

1. **See the work.** `python <kit>/gen_build_index.py --print-bindings` — read-only, writes nothing,
   always exits 0. Every `A` row is a record with no line.
2. **One mechanical pass.** Give each `**Serves:** none — <why>`. This needs no judgement about what
   any document was about, which is what makes it mechanical rather than a retrofit, and it is not a
   cutoff: nothing is exempted by date and every record stays visible and countable.
3. **Then seed.** `python <kit>/legacy_ledger.py seed --population unbound-records` writes one row
   per GRADED record check 21 counts on every run, `grades <g> of N <n>`: the `none` records
   `RECORD_SERVES_CUTOFF` and `legacy-files.txt` leave, which is all `N` when you declare neither.
   Seeded from YOUR corpus — rows copied from another repo are either vacuous or permanently red,
   and a row no graded record matches is stale, which check 21 reds.
4. **Drain it.** As you bind records for real, replace `none` with
   `**Serves:** <kind> <id> [<id>…]`, `<kind>` from the closed list in `<MEMORY_ROOT>/HYGIENE.md`,
   "Record bindings".
   The population is shrink-only, so each record you bind takes its row with it.

Worked example, measured on this repo at kit 2.19: 78 records, of which 72 bound and 6 carry `none`
with a reason — a build that predates the spec-format ratchet and holds no spec at all, two design
passes their READMEs grade as rejected or preceding, two commissioning censuses, and one build's own
design-pass record. Those six were the rows, and each leaves when its build gains a spec it can name.

Renaming records so the FILENAME also names its spec is optional and separate. This repo did it; the
grammar does not change to allow it, because the ordinal is redefined rather than widened. If you do
it, check 21's branch 4 keeps the two carriers in agreement afterwards.

## 3d — Adopt the drift-audit kit (optional, recommended)

Does this repo's own RECORD of its state still match reality? Signals over stdlib + git, seconds,
no agents. It reads `.memory-tree.conf` and **refuses** without it, so §3 comes first.

1. `cp -r <gov>/<prefix>/drift-audit <project>/<prefix>/drift-audit`
2. `bash <prefix>/drift-audit/adopt-drift-audit.sh` — seeds `drift_signals.py` from the template and
   renders `.claude/skills/drift-audit/SKILL.md`.
3. **Fill `<prefix>/drift-audit/drift_signals.py`** — `PRODUCT_GLOBS` at minimum. This is the real work
   and it is NOT mechanical. The adopter seeds the file with empty globs and unmeasured pins, and its
   own `--check` passes on that file because it tests existence only: exit 0 here means "the adopter
   ran", never "the kit works".
4. Run `python <prefix>/drift-audit/drift_report.py`, then seed each PIN at the value you just MEASURED
   — never at zero, and never inherited from another repo.
5. Wire three legs into your gate runner and CI: `python <prefix>/drift-audit/selftest.py`,
   `bash <prefix>/drift-audit/adopt-drift-audit.sh --check`, and
   `python <prefix>/drift-audit/drift_report.py --check`.

## 3e — Adopt the process-monitor kit (optional, recommended)

Every deadline this chain owns bounds a command a CHECKER launched. Nothing bounds a process an
AGENT launched, and that is where the observed failures come from: spin loops hours old holding
core-hours of CPU, suites still running long after the session that started them was stopped, a gate
runner surviving its own harness. This kit identifies those, reports them to the session, and kills
them on request.

1. `cp -r <gov>/<prefix>/process-monitor <project>/<prefix>/process-monitor`
2. **Write `.process-monitor.conf` at the project root.** `PROCMON_ROOTS` is the whole safety fence
   and it is the one value nobody can write for you — it declares which directory trees a process
   must be attributable to before this kit will look at it, let alone signal it. Everything outside
   is invisible BY DESIGN. Do not name a filesystem root, your home directory, or the system temp
   directory; the adopter refuses all three.
3. `bash <prefix>/process-monitor/adopt-process-monitor.sh --check` — it grades the DECLARATION, not
   the result. Exit 0 means the conf is well-formed and the hook is wired, never that your roots
   admit your own work.
4. **Answer the roots question separately**, because step 3 does not:
   `python <prefix>/process-monitor/scope.py --check-conf`, and
   `python <prefix>/process-monitor/scope.py --explain <winpid>` on a process you care about.
5. Wire the reporting hook (the adopter writes the fragment) and two legs into your gate runner:
   `python <prefix>/process-monitor/selftest.py` and
   `bash <prefix>/process-monitor/adopt-process-monitor.test.sh`.
6. `python <prefix>/process-monitor/reap.py --sweep --dry-run` before you ever pass `--kill`. The walk
   root is graded before anything is walked, and a dry run is how you find out that your roots are
   narrower — or wider — than you assumed.

7. **The owner cleanup is off until its keys are declared.** Copy the block "the owner's leftovers"
   of `<prefix>/process-monitor/process-monitor.template.conf` into the conf, which states each key and
   its value set, and re-run step 3: it reads them through their one reader and refuses a value it
   cannot read. Without the block, step 3 prints one line saying the cleanup is undeclared and stays
   green. The kit README's "The owner cleanup" says what it ends, and "Taking it out" how to remove the kit.
   The leak shapes the cleanup is measured against are gov's own gate and do not ship.

**Read the kit README's "What this kit does NOT check" before you trust a clean report.** The
limitation that costs most: a process whose command line names no declared root, whose ancestry has
died, AND which carries no owner evidence, a session's or a launcher's names in what it inherited, is
unattributable, and the report names that count rather than passing over it. With owner evidence the
owner cleanup reaches it. A tree launched by a relative path with no owner evidence falls into it the
moment its parent exits — which is why a launcher worth monitoring invokes its program by absolute path.

### 3a — Migrating an existing repo off the sharded session ledger (BREAKING)

**The sharded authored session ledger is RETIRED** at **playbook v2.4 / memory-tree kit 1.8** — two
products, two version lines, and the ruleset change is the playbook's, not the kit's. If your repo
carries `<MEMORY_ROOT>/project/IN-FLIGHT.md` (the pointer stub) plus `<MEMORY_ROOT>/project/in-flight/<tag>.md`
(the per-node shards), it was scaffolded by kit ≤ 1.7 and this is a breaking upgrade: the scaffolder
no longer writes that shape and hygiene check 3 no longer admits it, so an untouched tree goes red on
its first run of the new gate. Skip this whole section if you are scaffolding fresh.

1. **Relocate the shards — never delete them.** `git mv` each one byte-identically to
   `<MEMORY_ROOT>/archive/ledger/<tag>.md`, and fold `IN-FLIGHT.md`'s protocol prose into
   `<MEMORY_ROOT>/archive/ledger/README.md`. Status content in those rows is redundant with git, but
   the shards are the ONLY carrier of worktree names, review ids and session narrative. Verify the
   move was a rename, not a delete-plus-add:
   `git log --follow -p --find-renames -- <path> | grep -m1 'similarity index'` → `similarity index 100%`.
2. **Take work state from the generated index instead.** `python <prefix>/memory-tree/gen_build_index.py --write`
   renders `LIVE.md` and the `ledger/<month>.md` shards from each build's `README.md` front matter plus
   every spec's `**Status:**` header. Nothing about work state is authored after this, so nothing about
   it can rot.
3. **Front matter is the prerequisite, and it is per build.** `slug` · `opened` · `ids` are
   REQUIRED on every `builds/<slug>/README.md`. Type no `node`, `roster` or `streams`: the generator
   derives them, and refuses them typed on a new README. `status:` is required *only*
   when no spec under that build carries a parseable `**Status:**` header. Once one does,
   `gen_build_index.py --write` takes the scaffold's `status: OPEN` out, and `--check` names the README
   as drift until it has. Any other `status:` value beside such a spec is refused, because that is two
   answers to one question. A build with no README front matter is invisible to the index — it does not
   fail loudly, it simply does not appear.
4. **Budget it as its own unit.** Measured on the one adopter on this node (`swydee`): kit 1.4, a
   pre-flatten tree, three live ledger rows, no `LIVE.md`, no `ledger/`, and **zero** build READMEs
   carrying front matter. For that repo the migration is a flatten plus a front-matter backfill across
   every build folder, then step 1 — its own work unit in its own repo, not a step in this runbook.

Then re-pull §3, §5 and this kit's handling per the v2.4 banner, and drop any ledger row, pointer stub
or self-prune rule from your kickoff manifest (§4) and from the charter you rendered in §2.

<!-- govkit:entry codebase-map -->
## 3b — Adopt the codebase-map kit (if chosen in §0)

1. Copy the kit dir into the project as a directory **named `codebase-map`** (the fixed name the
   gate template resolves — don't rename): `cp -r <gov-repo>/<prefix>/codebase-map <project>/<prefix>/codebase-map`.
   The NAME is fixed and the prefix is ONE segment: `test_codebase_map.template.py` resolves the kit
   at the root, at `<x>/codebase-map`, and nowhere deeper, and `adopt-codebase-map.sh` refuses a
   two-segment prefix before writing anything. Every kit here goes under the one `<prefix>/` you chose.

   **Then delete the GOV-ONLY files that copy brings with it.** `kit.toml` withholds it from
   `govkit apply`, but a `cp -r` does not read `kit.toml`, so this path needs its own step:
   ```bash
   rm -f <project>/<prefix>/codebase-map/{adopt-codebase-map.test.sh,selftest.py,test_codebase_map.py}
   ```
   These are gov's own suites: they grade the kit against fixtures and against gov's tree, a corpus
   you do not have.
2. `cp <kit>/.codebase-map.conf.example .codebase-map.conf` and fill MAP_ROOT · GATE_FILE ·
   MAP_DIFF_CMD (per the §0 decisions). It lives at the project **root** whatever the kit's prefix:
   the kit walks up from its own directory looking for this file, and that is how it finds the root.
3. `cp <kit>/map_extractors.template.py <kit>/map_extractors.py` and declare the
   project's inventories — this is the real work; follow `<kit>/INVENTORY-DERIVATION.md`
   (prefer registry imports; fail-closed helpers; full extension sets; POSIX keys).
4. `<kit>/adopt-codebase-map.sh --scaffold` — scaffolds the map tree, seeds the shrink-only
   baseline from live inventories AND the shrink-only `affordance-exempt.txt` from existing
   dossiers (so the graced `## Reuse affordance` check never retro-reds an adopter), installs the
   gate at GATE_FILE and runs it once (green on a fresh seed, by construction). `MAP_PY` overrides
   the launcher; unset, the kit RUNS each candidate (`python3`, `python`, `py`) and takes the first
   that executes, because the Microsoft Store `python3` stub answers `command -v` and then exits
   9009 without running anything. A NEW dossier is never exempt — new work records its reuse decision
   (`seam: <id> — reuse for <need>; extend via <point>`, or `none — <why>`) or the gate reds.
   **DoR (before building):** the reuse scout reads the house index, `python <kit>/house_index.py`,
   and records the seams it found as `<date>-build-<id>-reuse-scout-<x>.md` (see `help/reuse.md`);
   list any layer with no symbol extractor in `.codebase-map.conf` `RECALL_DARK_LAYERS` so the gap
   is declared instead of a falsely-confident "no seam fits".
   **DoD (at review):** run `python <kit>/map_diff.py <base>..<head> --drop-affordance-exempt`
   — touching a graced feature's files drops its `affordance-exempt.txt` grace mechanically, so the
   gate then demands its `## Reuse affordance` block (no human remembering).
   To converge the active surface up front, `python <kit>/gen_map.py --seed-affordances --top
   <N>` lists the N highest-fan-in seams no dossier yet declares as the backfill worklist.
   Both CLIs read only committed artifacts, so nothing fails closed for them: each exits **2** with
   a refusal when the resolved root carries no `.codebase-map.conf`. Treat that as "not adopted /
   wrong tree", never as "no seam fits" — the refusal names the root it resolved and the kit dir.
5. Verify the project's test suite COLLECTS the gate (run the suite; the map tests must appear) —
   for a Python repo that is the entire CI wiring: zero pipeline changes by design.
   **Non-Python repo** (no pytest/py collector to discover the `.py` gate): wire it as an explicit
   leg instead — add `python <GATE_FILE>` (the gate's `__main__` runner; `${MAP_PY:-python}` if the
   launcher differs) to BOTH your CI config and your local gate runner, grep-guarded so a re-run
   doesn't duplicate the leg. Without this the freshness/coverage ratchet silently never runs.
6. Fill the manifest's "Codebase map" section (§4) and keep `codebase-map` in `kits`, so the
   charter keeps its tools line.
7. Commit `<kit>/ .codebase-map.conf <GATE_FILE> <MAP_ROOT>/` as one landing.

<!-- govkit:entry memory-recall -->
## 3c — Adopt the memory-recall kit (if chosen in §0)

Retrieval over the §3 tree: `query.py` indexes the corpus offline (stdlib only, no network, nothing
written inside the worktree) and answers a plain-English question with the records that bind it. It
declares no config of its own — it reads `.memory-tree.conf` for the corpus root and the id families,
and **refuses** when that file is absent, printing a two-key stub to paste. It never creates one;
memory-tree owns that file, which is why §0 makes this decision depend on §3.

1. Copy the kit dir in **as `<prefix>/memory-recall/`**. The kit dir's NAME is load-bearing; the prefix
   is not — `adopt-memory-recall.sh` derives its own with `git rev-parse --show-prefix` and
   `check-wiring.sh` probes both spellings — but every kit here goes under the one `<prefix>/`, and
   the id grammar this kit reads ships in memory-tree's `id_grammar.py`, so install memory-tree first,
   and its rows live in the playbook kit's tag index, so `<prefix>/playbook/` sits beside it too (without
   it `query.py` exits 2 with one line naming that kit):
   `cp -r <gov>/<prefix>/memory-recall <project>/<prefix>/memory-recall`.

   **Then delete the three GOV-ONLY files that copy brings with it.** `kit.toml` withholds them from
   `govkit apply`, but a `cp -r` does not read `kit.toml`, so this path needs its own step:
   ```bash
   rm -f <project>/<prefix>/memory-recall/{check-recall.py,recall-fixture.json,test_recall_floor.py}
   ```
   They are gov's recall floor: a question set keyed on gov record ids, the gate that grades it, and
   its arms. A question set from another corpus grades nothing in yours, and a floor copied from one
   is `memory/gotchas/pin-copied-from-another-corpus.md`. Keeping them is loud rather than silent —
   `check-recall.py` refuses with `RECALL_FLOOR is not declared` — but it is still a file you did not
   ask for. If you later want a floor, author your own fixture and MEASURE your own value.
2. Render the Skill from the conf and prove the index sees your ids. The Skill's `description` is the
   whole trigger mechanism and it names project values (id families, query path, corpus root), so it
   is GENERATED, never shipped:
   ```bash
   cd <project>
   bash <prefix>/memory-recall/adopt-memory-recall.sh --scaffold   # -> .claude/skills/memory-recall/SKILL.md
   # One throwaway record first: §3 step 2 scaffolds DECISIONS.md files that are header-only,
   # so a fresh tree has NO id for the record arm to anchor and this step cannot pass without
   # one. `<FAM>` is one of YOUR families; the corpus is tracked-only, hence the `git add`.
   echo '- <FAM>-aSeed-1 · a throwaway record, delete after this step' >> memory/DECISIONS.md
   git add memory/DECISIONS.md
   python3 <prefix>/memory-recall/query.py "why is <X> the way it is" --terms "8-14 words in YOUR jargon"
   ```
   The header must now report **at least one record** — the seed. `index 0 records + N chunks`
   plus a `ZERO RECORDS` block on stderr has TWO causes and the block names both: no decision
   has been written yet, or `FAMILIES` matches no id in the corpus. On a freshly scaffolded tree
   the first is the expected state and not a bug — the seed record is what tells the two apart.
   With it staged, zero records means `FAMILIES` — fix the conf and re-run (the cache keys on the
   resolved conf, so the repair is not silently served from cache). Delete the seed when green.
3. **Wire both gates — without this the skill-drift check silently never runs.** Add them to the
   project's local gate runner **AND** its CI config, grep-guarded so a re-run doesn't duplicate the
   leg:
   ```bash
   python3 <prefix>/memory-recall/selftest.py                   # kit contract: conf-vs-bash parity, the refusals,
                                                       # cache freshness + eviction, writes-nothing-by-path
   bash <prefix>/memory-recall/adopt-memory-recall.sh --check    # the rendered SKILL.md still matches the conf
   ```
   The `--check` leg resolves its own interpreter by RUNNING each candidate (`RECALL_PY` first if
   set, then `GOV_PYTHON`, then `python3`, `python`, `py`), so a `python3`-only adopter needs no
   extra step — a gate runner that rewrites `python`
   in a leg's argv provably cannot reach this leg, whose first token is `bash`.
4. **Optional, and separately: the `recall-opened` hook.** It records which hit actually answered a
   query (PostToolUse on `Read`, bounded 128 KB log tail, never blocks the tool). Only if wanted:
   ```bash
   mkdir -p <prefix> && cp <gov>/<prefix>/settings-merge.py <prefix>/    # the merge tool — nothing else copies it
   bash <prefix>/memory-recall/adopt-memory-recall.sh --scaffold --with-hook   # the hook already ships in the kit dir
   python3 <prefix>/settings-merge.py --fragment <prefix>/memory-recall/recall-opened.fragment.json
   ```
   The copy is not optional plumbing: nothing else delivers that tool, so without it the merge dies
   with errno 2. Run the two in this order — `settings-merge.py` refuses to wire a hook whose script
   is not there, because settings would then dispatch `node` against nothing on every `Read`.
   The merge adds or refreshes this kit's pack in `.claude/hook-packs.json` and keeps every other kit's.
   Declining the hook is a supported end state, not a gap: with no hook file and no settings block,
   `check-wiring.sh` prints a `skip … opt-in not taken` line. Copying the hook and skipping the merge
   is the one bad state — it prints UNWIRED at every session start until you merge it, and so does
   the reverse (a settings block whose script has gone missing).
5. Commit `memory-recall/` + `.claude/skills/memory-recall/SKILL.md` (+ the hook, `<prefix>/settings-merge.py`
   and the settings block if step 4 was taken) as one landing.

<!-- govkit:entry lexicon -->
## 3f — Adopt the lexicon kit (if chosen in §0)

A closed verb table every definition leads with, a banned type-suffix list, and a (language,
surface) case-convention matrix. Opt-in: with no `.lexicon.conf` the engine reports NOT ADOPTED and
exits 0, so an installed-but-undeclared kit is a legal state rather than a red.

1. Copy the kit dir into the project as a directory **named `lexicon`** (don't rename):
   `cp -r <gov-repo>/<prefix>/lexicon <project>/<prefix>/lexicon`. The name AND the one-segment
   `<prefix>/` are both load-bearing here: `codebase-map`'s `lexicon-verbs` inventory resolves
   the kit at `<root>/<prefix>/lexicon` to borrow its conf reader, so a kit installed anywhere else
   yields an empty verb inventory rather than an error.

   **Then delete the GOV-ONLY GRADING INSTRUMENTS that copy brings with it.** `kit.toml` withholds
   them from `govkit apply`, but a `cp -r` does not read `kit.toml`, so this path needs its own step:
   ```bash
   rm -f <project>/<prefix>/lexicon/{selftest.py,ts-conformance-fixtures.json}
   ```
   Both grade the KIT, not your tree. `selftest.py` stages breaks into copies of the checkers in
   this directory and asserts the checkers still catch them, which has a job only when the kit's own
   source changes and none at all in a tree that copy-installs it. `ts-conformance-fixtures.json`
   holds bounded, provenance-stamped excerpts of a THIRD-PARTY TypeScript tree, drawn to score this
   kit's TypeScript reader — `selftest.py` is its only reader, so shipping it onward would be a
   disclosure of somebody else's source with no consumer at the far end.
   **Delete nothing else.** `SKILL.template.md` is withheld from `apply` too, and it must SURVIVE a
   copy-install: it is the file step 3 renders the adopter's Skill from. Delete it before rendering
   and `--check` prints `not installed, nothing to render` and grades nothing; delete it AFTER, and
   `--check` reds with `cannot verify drift` — neither is a state you want. The two waiver registries ship as
   empty headed files and are yours to fill. The `codebase-map` section above omits
   `map_extractors.py` from its own `rm -f` line for the same reason.
2. `bash <project>/<prefix>/lexicon/adopt-lexicon.sh --scaffold` — DERIVES a proposed verb table
   (which concepts are live in YOUR corpus; each verb's SPELLING from the kit's frozen canon, never
   from your identifiers), seeds the `LANGS` and `CELLS` rows for the extensions it recognises,
   MEASURES both offender pins against your tree, writes `.lexicon.conf` at the project root and
   renders the Skill.
3. **Curate the seed, then stamp it.** The seed lands marked PROPOSED with an empty `ratified` key
   and `--check` reds while that key is empty, so an uncurated table cannot reach your merge bar
   disguised as a vocabulary. Write the NEGATIVE definitions your domain needs (`LEXICON.md` is the
   authoring guide), delete rows you did not mean, arm or leave `dark` each `CELLS` row, then set
   `ratified="<date> node <tag>"`. Re-render with `--render` after any conf edit; the wiring check
   byte-compares, so an edit nobody re-rendered reds.
4. `bash <project>/<prefix>/lexicon/adopt-lexicon.sh --check` — the drift mode, green when the conf
   parses, the stamp is present and the Skill is in sync. `govkit apply` emits the kit's gate
   leg, `lexicon naming predicates`, and so does `govkit update --write`; this drift mode is one line of
   the run-gates kit's `kit wiring (every descriptor's check)` leg. A `cp -r` install wires both into
   your own gate runner by hand.
5. Commit `<prefix>/lexicon/`, `.lexicon.conf`, the two waiver registries and
   `.claude/skills/lexicon/SKILL.md` as one landing. Pin the Skill to LF — it is a rendered artifact
   its own gate byte-compares.

<!-- govkit:entry roles -->
## 3g — The roles kit (default)

The role catalogue: one agent definition per governed role, the workflow table that says which role
drives which workflow, and the `/build` Skill, which opens and follows a build its owner asked to attend. It is
in the default selection, so `govkit apply` installs it, and `govkit update --write` installs it into
a tree whose receipt predates it, printing `default-gained`.

1. **What the default install renders.** The kit's adopter, `bash <prefix>/roles/adopt-roles.sh
   --scaffold`, runs at install and at every update unless `GOVKIT_RERENDER=0` declines it. It
   writes `.claude/skills/build/SKILL.md`, one agent type per agent role under `.claude/agents/`,
   and `.claude/roles.json`, the role index the hooks kit's write gate and spawn guard arm on. Your
   own definitions under `.claude/agents/` are never touched. `--check` grades all three and runs
   as the roles line of the `kit wiring (every descriptor's check)` leg.
2. **A role's project rules are overlay units.** Put your project's rules for a role in your overlay,
   `.governance/instructions.toml`, as a level-5 unit selecting `role.<role>`, written through the
   overlay's door (`instructions_edit.py add --manifest overlay`); the base files under `agents/` are
   the kit's and are overwritten. The render reads the overlay at `HEAD`, so commit the unit, then
   re-run `--scaffold`, or the leg reds. The house text files the kit once seeded under
   `<prefix>/roles/house/` are moved into units by the upgrade step
   `roles/house-overlays-to-instructions`; only `house/policy.toml`, the effort policy, is seeded.
3. **Restart before spawning.** A Claude Code session reads its agent registry when it starts, so
   a session that ran the install or the update cannot spawn a newly rendered agent type. Start a
   new session first.
4. **`/build` needs the review harness.** The Skill drives harnesses the workflow table names,
   and they all ship in the `review-harness` kit, which is not a default. Without it the role
   agents, the handoffs and the gates still work, and `check-wiring.sh` prints one `note` per absent
   harness. Add `review-harness` to `kits` in `.governance/deploy.toml` to use `/build`.

The roles need the governing doc `.memory-tree.conf` names by `CHARTER` to carry every section 1
rule tag a role's `rules` key cites bare, and its `## Facts` section;
`roles catalogue` reds naming the missing one, and a tag cited with a trailing `?` is a note. A
pre-tag (v3.x) charter renders every agent type with no charter text and prints one note: reseed
the charter template from gov, then re-render. With no file at
`CHARTER` the install still succeeds: the adopter renders the Skill alone, renders no agent type and
no role index, and exits 3, which the kit declares as its `no-governing-doc` outcome. Write that doc,
or point `CHARTER` at the one you have, then re-run `--scaffold`.
`check-wiring.sh` reports an install left unrendered as `UNWIRED  roles`, with `--scaffold` as the
remedy, and names the doc and the `CHARTER` key first when that is the cause.

<!-- govkit:entry loop -->
## 3j — The loop kit (default)

The loop definition, `<prefix>/loop/loop.toml`: the steps, items, transitions, phases and workflow
orders a build moves through, and the commands that read it, among them the position engine
`position.py`, the transition tables' `loop_table.py` and the parent route's `loop_parents.py`.
`help/loop.md` is its page. It is in the default selection because the roles kit requires it: the
roles kit's catalogue checker and its adopter read each workflow's order from this definition, so a
selection holding `roles` and not `loop` is refused. `govkit apply` installs it, and `govkit update
--write` installs it into a tree whose receipt predates it, printing `default-gained`.

1. **What the install runs.** The kit renders nothing and seeds nothing, so its adopter has one verb:
   `bash <prefix>/loop/adopt-loop.sh --check` runs `loop_lib.py --check` beside it through the
   resolved python. It exits 0 where the definition reads, 1 where the reader refused it, naming the
   row on its own line, and 2 on a wrong invocation or no python. `govkit apply` and
   `govkit update --write` run it at install and update, and it is the kit's whole adoption.
2. **Its legs.** The descriptor's `loop definition` and `loop transition tables` legs ship with it,
   so your bar reads the definition and its tables on every run.
3. **Without it.** The roles adopter's `--check` exits non-zero naming
   `no loop kit places the workflows`, and the `/build` Skill cannot order its workflows. Put the kit
   back with `govkit update --write`.

<!-- govkit:entry runtime -->
## 3k — Adopt the runtime kit (optional)

The one act launcher, `<prefix>/runtime/launch.py`, whose `launch_act` turns an act's work order into a
`claude -p` command line and starts nothing, and the platform spike `spike.py` that measured what it
launches. `help/runtime.md` is its page. It requires the policy kit, whose `runtime.spawn-backend` key
it reads at each launch, so `govkit` refuses a selection naming `runtime` without `policy`.

1. A selection other than the default adds `runtime` to `kits` in `.governance/deploy.toml`.
2. **What the install runs.** The kit renders nothing and seeds nothing:
   `bash <prefix>/runtime/adopt-runtime.sh --check` exits 0 where the policy kit resolves beside it,
   and 2 naming `policy` where none does.
3. **Its suite is gov's.** `selftest.py` and its fixtures are withheld from the install, so the
   `runtime selftest` leg runs on gov's bar and not yours.

<!-- govkit:entry integrations -->
## 3l — Adopt the integrations kit (optional)

The adapters to services outside the repository, and the release program, `release.py`, which promotes a
landed commit through your environments. `help/release.md` is its page. It requires the loop, runtime and
unattended kits, so `govkit` refuses a selection naming `integrations` without them.

1. A selection other than the default adds `integrations` to `kits` in `.governance/deploy.toml`.
2. **What the install runs.** `ci/ci_emit.py render`, which writes your merge bar as a GitHub Actions workflow
   where `.governance/deploy.toml` holds `[gate_runner.ci]`, and nothing where it does not. `help/emitted-ci.md`
   is its page. The leg `integrations adapters` then grades the header of each adapter in your point registry,
   and `emitted ci pins` each action the template of that workflow uses.
3. **It is off until you turn it on.** `release.environments` is empty by default, and
   `python <prefix>/integrations/release.py tick` then prints `release — no environments` and exits 0.
4. **Without it.** A build closes at its landing. The release slot prints
   `release slot — release-runner · unarmed`, and the daily tick's row prints `not installed`.

<!-- govkit:entry improve -->
## 3m — Adopt the improve kit (optional)

Three commands: one grades one commit against its parent, is it a proven improvement and which kind, one ranks the
code files of a range by where to look for one, and one runs the improvement step of a build.
`help/improve.md` is its page. It needs git and Python 3.12 or newer, no conf and no wiring: it runs
by path and works in copies outside the repository. The third alone writes into it, in the build's own folder.

1. `cp -r <gov>/<prefix>/improve <project>/<prefix>/improve`, then
   `rm -f <project>/<prefix>/improve/selftest.py`, gov's own suite, which `kit.toml` withholds from
   `govkit apply` but a `cp -r` does not. A selection adds `improve` to `kits` in
   `.governance/deploy.toml`.
2. `python <prefix>/improve/prove.py <commit>`. It finds the commands that exercise a changed Python
   file in `<prefix>/gate-legs.json` and in the file's own `--check`; with no manifest, in the second
   alone. A changed file with neither reads `unproven`.
3. `python <prefix>/improve/measure.py <base>..<head>`. It ranks the code files the range changed and names
   the four to look at first. It finds the commands in the same way, at the head, and starts one only under
   `--order aimed`.
4. **The improvement step of a build, optional.** Beside the unattended kit, a build whose README carries `improve: <date>`
   owes one step before its closing review, and the driver finds `improve.py` by itself. The policy keys `improve.close`
   and `improve.gates` say when it is owed and whether a proven gate change waits for you. With no policy kit their
   defaults hold, `opt-in` and `auto`.

<!-- govkit:entry branch-reconcile -->
## 3h — Adopt the branch-reconcile kit (optional)

One read-only report over every worktree, local branch, remote branch and stash entry, each with a
verdict and its evidence, so a cleanup removes only what landed. It needs no conf and no wiring: the
CLI runs by path and reads the repository it is pointed at.

1. `cp -r <gov>/<prefix>/branch-reconcile <project>/<prefix>/branch-reconcile`, then
   `rm -f <project>/<prefix>/branch-reconcile/selftest.py`, gov's own suite, which `kit.toml`
   withholds from `govkit apply` but a `cp -r` does not.
2. `bash <prefix>/branch-reconcile/adopt-branch-reconcile.sh --scaffold` renders the
   `/cleanup` skill, and the `kit wiring (every descriptor's check)` leg runs its `--check`.
3. `git fetch`, then `python <prefix>/branch-reconcile/branch_reconcile.py`. A node whose remote is
   not `origin` needs nothing: the remote comes from the same ladder every kit inlines, and
   `GOV_REMOTE` names it where several remotes leave the choice open. `--write` deletes only what
   landed, after a recovery manifest; `--remote` adds the remote branches in one push.
4. An adopter that installed the kit before its skill became `/cleanup` (kit 1.4): `govkit update`
   runs `--scaffold`, which withdraws the old `.claude/skills/branch-reconcile/SKILL.md`; commit the
   removal. Then delete the manifest's `branch-reconcile skill wiring` leg row, which the
   `kit wiring (every descriptor's check)` leg replaces with the same `--check`.

<!-- govkit:entry policy -->
## 3i — Adopt the policy kit (with the review harness)

One file per repository, `.governance/policy.toml`, holds the policy values its gates and hooks
read, each checked against the kit's catalogue. The kit is in the default selection because the
`playbook-render` kit requires it, as the `review-harness` kit does, and `govkit` refuses a selection
that names a kit without what it requires, naming the missing id.

1. A selection other than the default adds `policy` to `kits` in `.governance/deploy.toml`, with
   `memory-tree`, which it requires.
2. **What the install renders.** The kit's adopter, `bash <prefix>/policy/adopt-policy.sh
   --scaffold`, runs at install and at every update unless `GOVKIT_RERENDER=0` declines it. It
   writes the starter policy file only where none exists, and says `kept` otherwise: the file is
   yours from its first write. It then renders the harness's two concurrency settings in
   `.claude/settings.json` and the JSON mirror the hooks read, `.governance/policy.json`.
3. **Commit, then re-run.** The mirror renders a commit, so on install day `--scaffold` prints one
   line deferring it, ending `commit, then re-run --scaffold`, and exits 0. Commit the install and
   the policy file, then run `--scaffold` again.
4. **The leg ships.** The kit's `policy check` leg runs `python <prefix>/policy/check_policy.py`
   over your policy file, and `adopt-policy.sh --check` runs the same check. Every key, its allowed
   values and its default are rows of `<prefix>/policy/catalogue.toml`, whose grammar
   `<prefix>/policy/README.md` gives.

## 4 — Write the kickoff manifest (the engine's project layer)

The engine (§1) discovers the manifest by searching `<project>`, **first hit wins**:
the locations `bash <prefix>/manifest-check.sh --locations` prints, in order →
`SESSION-KICKOFF.md` → else the charter row of `.governance/instructions.lock`, the row whose
`template` is set (the playbook from §2). Write the manifest to one of those paths so it resolves.

1. Instantiate it:
   ```bash
   mkdir -p <project>/memory/guides   # or whichever dir --locations names first
   cp <gov>/skills/session-kickoff/MANIFEST-TEMPLATE.md <project>/memory/guides/SESSION-KICKOFF.md
   ```
2. Fill **§B (orientation)** from the repo: repo layout · remote + default branch · branch conventions ·
   governing docs · the **path to the charter from §2** · the pointer map (area → doc → entrypoints) ·
   the gate commands · the tier rule · the **ID protocol** (id format + slug rules + collision grep +
   where work state is READ from, e.g. the generated `memory/LIVE.md`) · the environment traps. Fill the
   **`manifest-audit` block** per the template's Customize notes: `watch` = the pathspecs the gate/layout
   claims derive FROM (never lockfiles; ≤~8); `verify-paths` = the 2–3 tracked anchors; stamp
   `last-audit` = ISO-8601 datetime with offset (e.g. `date -Iseconds`) `@` full sha per the stamp
   rule those notes state; `registry` = the repo-relative file whose first table
   under `## Node registry` names the project's nodes (the charter from §2, whose generated table
   comes from the fleet registry) — the checker's `--card` verbs resolve the session's node from its Machine/user
   column; tag claims whose truth lives in another repo
   `(cross-repo — verify at use)`. Keep it SHORT — only what the engine can't derive from
   git/`CLAUDE.md`; reference the playbook, never duplicate it. (§A is derived by the agent per
   kickoff — leave it as the shape, don't fill it.)
3. Delete the "Customize before use" block.
4. **Wire the ratchet gate:**
   ```bash
   mkdir -p <project>/<prefix> && cp <gov>/skills/session-kickoff/manifest-check.sh <project>/<prefix>/
   ```
   (Non-default home → record it in the block's `check-script:` and adjust every path below.) Append
   `<prefix>/manifest-check.sh text eol=lf` (or a repo-wide `*.sh text eol=lf`) to the project's
   `.gitattributes` — the gov repo's EOL rules don't travel with `cp`, and a CRLF checkout kills bash
   silently. Keep the template's standing gate-fence line pointing at the checker. Then `git add` the
   manifest, the checker, and `.gitattributes` — the checker tests TRACKED-ness; an unstaged fresh
   adoption cannot pass.
5. **Offered hardening (each optional, separately):**
   - pre-commit leg, guarded like the memory-tree hook so a scripts-less checkout stays green — note
     it deliberately narrows the drift remedy to "bundle the re-stamp into THIS commit":
     ```sh
     top=$(git rev-parse --show-toplevel 2>/dev/null) || exit 0
     if [ -f "$top/<prefix>/manifest-check.sh" ]; then bash "$top/<prefix>/manifest-check.sh" --staged || exit 1; fi
     ```
   - CI leg: run `bash <prefix>/manifest-check.sh` in a job whose checkout uses **`fetch-depth: 0`** —
     MANDATORY, not advisory: the actions/checkout default (depth 1) makes the drift check
     WARN-and-skip on every run, so a shallow CI leg never enforces the one check that matters.

**Verify:** `grep -nE '\{\{[A-Z]' <project>/memory/guides/SESSION-KICKOFF.md` prints nothing, and
`cd <project> && bash <prefix>/manifest-check.sh; echo $?` → `0` (the checker resolves the repo from
the INVOKING directory, not from its own location — run it with the cwd inside `<project>`).

**Retrofit an existing v1.0 manifest** *(the durable recipe — the checker's C2 failure points here)*:
1. **Body deltas first:** rewrite the §B intro/heading to the current wording ("derived at
   instantiation; re-audited every kickoff; accretes"); insert the template's ratchet section; insert
   the dated-corrections section (empty — prunable per-entry, never deleted); add the traps-accrete
   note. Without this the file keeps its standing freeze directive and the older in-file contract wins.
2. Insert the `manifest-audit` block (derive `watch`/`verify-paths` as in step 2 above; tag cross-repo
   claims; stamp only AFTER actually re-verifying §B).
3. Copy the checker + `.gitattributes` line + gate-fence line; `git add` everything (step 4 above).
4. `bash <prefix>/manifest-check.sh` → 0.
5. Re-render the charter the way §2 does, rather than re-pulling lines into it: since v4.0 it carries no
   manifest lines, and the DoD write-back and the merge exception are the `kickoff-manifest ratchet`
   leg's refusals. The render writes the version marker of the template it read into the charter
   row of `.governance/instructions.lock`, never into the charter, so the row cannot lie about the
   version; the kickoff engine's Step-2 fallback reads it.
5b. Add `registry: <path>` to the audit block (v1.4) — the file whose first table under
   `## Node registry` names the project's nodes, read by the checker's `--card` verbs for the
   session card's `node —` cell. Without it every card the project writes reads `node — UNKNOWN:
   no registry`, and nothing else fails: the key is what the version WARN is now for.
5c. Re-paste the sealed region from `--task-skeleton` into §A (v1.5) — it gained `**To-do:**` and
   `**Reuse:**`, and the append refuses a kickoff body without all eight fields filled. Until the
   marker moves, check 10 still passes the format-1.4 region and prints a NOTE naming this step.
6. Bump the manifest marker to `kickoff-manifest: v1.5` **LAST** — the bump silences the kit's
   format WARN, the only standing signal that the body still predates the ratchet. The WARN compares
   the marker with the checker's `MANIFEST_FORMAT`, never with `KIT_MANIFEST_VERSION`: that one is
   the kit's vintage and moves whenever its bytes do, with no upgrade step owed.

<!-- govkit:entry push-main -->
## 5 — Optional: worktree tooling + SessionStart nudge

Optional for any pytest project: adopt `<prefix>/pytest-parallel-guardrails/` (bounded + attributable
`pytest-xdist` runs; aiosqlite suites also get the closed-loop seam patch + its regression gate) —
adoption steps in that kit's README; no wiring beyond the adopter's own `pyproject.toml`/conftest.

Only if the project runs multiple nodes/worktrees (the charter's `[isolate]` practice):
- A `new-stream` script (sibling worktree on a fresh branch off fast-forwarded `main` + dependency
  install) → fill `{{WORKTREE_SCRIPT}}`.
- **The remote ladder.** Every kit that asks which ref "landed" means resolves the remote the same
  way, and none assumes it is called `origin`: `GOV_REMOTE`, else the current branch's configured
  remote, else the repository's only remote. A clone with several remotes and none chosen refuses,
  naming `GOV_REMOTE`; export it once per node, as a per-node variance. The default branch is
  `GOV_DEFAULT_BRANCH`, else the OBSERVED branch: what that remote's HEAD names (`git remote set-head
  <remote> -a`), or the branch that one names in `.governance/landing-branch`. A project whose builds
  land beside its default branch commits that file, one line, on the default branch; a file the ladder
  cannot follow is a refusal, never `main` (`help/landing.md`). Three readers take ONLY the observed
  branch, so an environment value
  cannot move what they grade against: the run-gates scope base, the codebase-map baseline assert
  and the playbook render. Two more take the observed branch FIRST: `migrate_backlog.py` refuses
  when `GOV_DEFAULT_BRANCH` disagrees with it, and the straggler guard warns, but the guard
  cross-checks only when the observed branch carries `.memory-tree.conf`. Otherwise the pin chooses —
  the straggler guard falling back to `main` with no pin, and `migrate_backlog.py` refusing.
  A checkout with no HEAD symref (common in CI) sets it with `set-head`.
- The tracked pre-commit **branch guard** (refuse a primary-tree commit while off the default branch).
  coding-governance ships a portable reference block in its own `.githooks/pre-commit` (default branch
  `GOV_DEFAULT_BRANCH`, else the branch the ladder above observes, else `main`; only fires in the primary tree,
  not linked worktrees; red/green self-test `.githooks/pre-commit.test.sh`) — copy that block into the
  project's pre-commit. For a multi-worktree project, also add a per-machine install that points
  `core.hooksPath` at an **out-of-tree copy** under `$(git rev-parse --git-common-dir)`, so a branch that
  lacks `.githooks/` can't render the guard inert.
- Optionally a SessionStart hook that nudges `/session-kickoff` and reports `git worktree list` state.

**Wiring-health self-heal (recommended for ANY project — a fresh clone starts with hooks dormant):**
- Copy `<prefix>/check-wiring.sh` (+ `<prefix>/check-wiring.test.sh`) into `<project>/<prefix>/`. It detects
  coding-governance tools installed-but-unwired — chiefly `core.hooksPath` not resolving to `.githooks`,
  which leaves every pre-commit gate (incl. the branch guard) dormant on a fresh clone — and prints the
  fix. `--fix` wires the zero-risk hooks case; `--session` does the same but always exits 0.
- Wire the SessionStart hooks through the merger, never by hand — each is a fragment beside the
  script it runs, and every one carries a MATCHER, because an entry without one runs on every
  compaction (measured 35–81 s per compaction for the wiring check alone):

  ```bash
  python <prefix>/settings-merge.py --fragment <prefix>/check-wiring.fragment.json          # startup|resume|clear
  python <prefix>/settings-merge.py --fragment <prefix>/process-monitor/procmon-session.fragment.json   # same, if adopted
  python <prefix>/settings-merge.py --fragment <prefix>/orientation-card.fragment.json      # startup|clear — writes the card
  python <prefix>/settings-merge.py --fragment <prefix>/orientation-replay.fragment.json    # resume|compact|fork — replays it
  bash <prefix>/check-wiring.sh --check                                                   # `ok card`, or which half is missing
  ```

  Each command adds or refreshes that kit's pack in `.claude/hook-packs.json` and keeps every other kit's
  packs, so running one of the four, or any subset, unwires nothing; the table lists the packs by
  fragment path whatever order the commands ran in.

  The merger RE-MATCHES: an entry already in the file under no matcher, or under a different one,
  is moved under the fragment's matcher rather than duplicated, so a tree wired by hand before this
  step migrates by running the same four commands. `check-wiring.sh --session` auto-sets an unset
  `core.hooksPath` and NEVER overwrites a deliberate value (e.g. the out-of-tree copy above), so a
  fresh clone self-heals. The two `orientation-*` fragments ship with the kickoff-manifest kit
  (beside `manifest-check.sh`), and the card they write is what `scratch-guard.js` reads before it
  lets a `git commit` through — read that deny's ceiling in the hooks README before relying on it.
  **Installed through `govkit`, this step runs itself:** `apply` and `update` wire every fragment
  they land through your own `settings-merge.py`, before any kit's check runs, and print one line
  per fragment (`wired`, `already wired`, or why not); a rolled-back kit's new entries are removed
  with it. The commands above are for a hand copy, or a run with `GOVKIT_RERENDER=0` exported.
  **To hold the guards where the project cannot edit them**, set `install.guards = "managed"` and run
  `python <prefix>/settings-merge.py --install-guards` as an administrator on each machine: read
  [`help/managed-guards.md`](help/managed-guards.md) first, since that file counts for every project there.
- Add `bash <prefix>/check-wiring.test.sh` as a gate-runner leg. Do NOT run `check-wiring.sh --check` itself
  as a merge-bar leg — it would false-fail in CI, where `core.hooksPath` is correctly never set.
- **Land the default branch via `<prefix>/push-main.sh`** (TOOL-aLeasedGauntlet-1): it fetch-reconciles
  origin BEFORE the pre-push gate so the ~min gate never runs on a stale tree, and bounds a during-gate
  remote race at `GOV_PUSH_MAIN_MAX_RETRIES` (default 3). The `pre-push` hook refuses a raw default-branch
  push that bypasses it (a local marker; `--no-verify` bypasses). Add `bash <prefix>/push-main.test.sh` as a
  gate-runner leg (the lander self-test) declared `"subject": "kit"`, so your bar holds it unless
  `GATE_SELFTESTS=1`; do the same for `.githooks/pre-push.test.sh` and `.githooks/pre_push_bar_selftest.py`
  if you add them. They test gov's engine files, which you never edit, and `govkit` emits them that way.
- **Optional, to stop a doc push paying the whole bar**: declare `GATE_DOC_PATHS` in
  `.githooks/gate-env.sh` — your non-code paths, e.g. your memory tree and root markdown. A push that
  changes only those runs just the legs whose `doc_reads` moved; kit legs arrive declared, and a leg of
  your own runs every time until you give it a `doc_reads` list in your manifest.
- **Optional, to land on the scoped bar and run the full bar after the merge**: declare
  `GATE_POST_MERGE=local` or `GATE_POST_MERGE=ci` in `.githooks/gate-env.sh` and commit it. A push
  then lands on the bar the boundary decides, and the full bar runs on the landed sha afterwards. Its
  red is published as `refs/gov/bar-red` on your remote and forces the full bar on every later landing
  until a full green descends from it. What each part asks of you:

  | To get | Declare | Where |
  |---|---|---|
  | the lag counted in first-parent landings, a push whose tree already carries a recorded green running no bar, and a full bar after a red re-running only what failed or moved | nothing: `govkit update` | — |
  | the green of your own wrapper bar recorded, at the push boundary and at the unattended close | nothing: both record it | — |
  | one bar per machine, for a bar that is not the runner | enter it through `<prefix>/run-gates/run-gates.sh --hold -- <your bar>`, or have the bar script re-exec itself through that | your bar script |
  | the post-merge full bar, its binding red, and the unattended close landing on the scoped bar | `GATE_POST_MERGE=local`, where the lander starts it on the landing machine, or `GATE_POST_MERGE=ci`, where remote CI runs it; committed | `.githooks/gate-env.sh` |
  | remote CI running it | a job that runs `<prefix>/run-gates/post-merge.sh <sha>` on every push to the default branch, with a token that can push `refs/gov/*` | your CI workflow |
  | the unattended close landing without a full bar | relaxing any rule of your own that demands a full bar per unattended landing; this kit does not change it for you | your charter |

**Also copy, if you want the gates this repo runs on itself** (each is a leg, none is wired for you):

- Nothing for kit versions. Gov mints every kit's version and grades it with the deployer's
  `govkit.py version` verb, which reads gov's registry and history and so stays in gov: a kit you
  installed carries the constant and the `gov:kit` marker you grep, and nothing in your tree edits
  them. An older install's own version-marker script is released by `govkit update`.
- `<prefix>/gate-lint/` — the gate-authoring lints. It ships no legs of its own; its README hands leg
  wiring to the consuming project.
- `<prefix>/push-main.sh` + `<prefix>/push-main.test.sh` + `.githooks/pre-push` — §5 already tells you to
  LAND through the lander, and nothing above copies it in. Do that here.
- `<prefix>/check-install-prefix.sh` + `<prefix>/check-install-prefix.test.sh` — only if your project also
  ships kits onward. It polices the SHIPPING surface, not an installed one.

**Concurrency guard and write gate (they arrive with a default install):** the hooks kit, which
carries both, is in `govkit`'s default selection beside `settings-merge` and `check-wiring`, and
the hooks kit requires `kickoff-manifest`, the card writer whose `## route` the gate reads. `apply`
and `update --write` wire every hook a default install lands through `settings-merge.py`; an
adopter who unwires one keeps it unwired, and `check-wiring.sh` reports it. A default install wires:

| Kit | Hook | Event | Matcher |
|---|---|---|---|
| `roles` | `spawn-guard.js` | PreToolUse | `Workflow\|Agent` |
| `agent-cap` | `scratch-guard.js` | PreToolUse | `Bash\|PowerShell\|Edit\|Write\|MultiEdit\|NotebookEdit` |
| `agent-cap` | `scratch-guard.js` | SubagentStart | `*` |
| `review-harness` | `spec-audit-optin.js` | PreToolUse | `Workflow` |
| `kickoff-manifest` | `manifest-check.sh --card --write` | SessionStart | `startup\|clear` |
| `kickoff-manifest` | `manifest-check.sh --card --replay` | SessionStart | `resume\|compact` |
| `check-wiring` | `check-wiring.sh --session` | SessionStart | `startup\|resume\|clear` |

An opt-in hook the target declined, as memory-recall's `recall-opened.js`, lands its fragment and
is reported `not wired`, never refused. The manual steps below are for a project wiring by hand.

**Concurrency guard (recommended for ANY project that fans out `Workflow` agents — the charter's `[bound]`):**
- The guard is the roles kit's `<prefix>/roles/spawn-guard.js` (TOOL-dBoundRoles-25), which reads the hooks kit's
  `<prefix>/hooks/scratch-guard.js`: copy both kits into the project **under the same kit prefix as your other
  kits**. **NOT `<project>/.claude/hooks/`**, which this runbook prescribed until TOOL-dRetiredFork-14/21 withdrew
  that destination. A tree still wiring the retired hooks kit file moves through the upgrade step
  `agent-cap/spawn-guard-to-roles-pack-2`, which wires the pack before it unwires the old command.
- Wire the `PreToolUse` hook into `.claude/settings.json` idempotently (from the project root):
  ```bash
  python <gov>/<prefix>/settings-merge.py    # merges/creates .claude/settings.json; re-run = no-op; `--check` verifies; backs up to settings.json.bak on change
  ```
  It adds or refreshes the spawn guard's pack in `.claude/hook-packs.json` and keeps every other kit's packs.
  With no `--fragment` it wires the roles kit's `spawn-guard.fragment.json`, inserting the block below (a hand-merge works too):
  ```json
  "PreToolUse": [ { "matcher": "Workflow|Agent", "hooks": [ { "type": "command",
    "command": "node \"${CLAUDE_PROJECT_DIR}/<prefix>/roles/spawn-guard.js\"" } ] } ]
  ```
  The matcher is a LIST OF EXACT STRINGS separated by `|`, in ONE group — not a regular expression,
  and not two blocks. `Workflow` is a harness call and `Agent` the direct-spawn modality; the hook
  judges both calls and reads no script since TOOL-dFairHearing-16. `<prefix>/check-wiring.sh` asserts
  this matcher VALUE, not merely that the file mentions `spawn-guard.js`: a group left at `Workflow`
  alone contains the string and used to report ok.
  The review protocol's TWO rules have two enforcers since TOOL-dGroundRules-10. How
  many agents run AT ONCE is the policy key `runtime.agents-in-flight`: the policy kit renders it into
  the harness's own two concurrency settings in `.claude/settings.json` (`python <prefix>/policy/policy.py
  settings --write`, which every landing re-runs), the harness enforces them, and the hook refuses
  any call whose checkout's settings are absent or above the landed limit. Run that render once at
  install, after the policy kit, or the hook refuses every spawn. A review's verify stage spawning
  at most `MAX_VERIFIERS` agents TOTAL, the constant in the review kit's `script-views.js`, is its `check-verifier-fanout.js`,
  run over every committed harness by the merge bar's `verifier fan-out` gate (TOOL-dFairHearing-16). A `FANOUT_CAP` line in `.agent-cap.conf` lowers the limit through the policy reader and
  never raises it; the hook reads no conf and no environment variable. A wide fan-out trips the
  server rate
  limiter. The binding rules ship as `<prefix>/workflows/REVIEW-PROTOCOL.template.md` — install it at
  `<MEMORY_ROOT>/guides/REVIEW-PROTOCOL.md` (the path `check-protocol-parity.test.sh` treats as LIVE)
  and cite THAT copy from your manifest, not this runbook.
- Copy the kit dir in as `<project>/<prefix>/workflows/` for a ready consolidated review harness
  (`tier2-review.js`): five finder lenses, then at most five BATCHED verifiers, then one synthesis
  pass — 7–11 agents over the whole run, all within the verify-stage bound
  `<prefix>/workflows/script-views.js` resolves and the agent limit the policy kit renders.
- Then run `bash <project>/<prefix>/workflows/check-protocol-parity.test.sh --render` once. The kit
  ships the unattended build harness as `unattended-build.template.js`, and this writes
  `unattended-build.js` beside it with your install paths filled in, and the protocol copy with it.
  A copied template with no render is a harness that does not exist. When the memory-tree kit's
  `gotchas.py` is tracked at neither `<tool root>memory-tree/` nor `<tool root>`, the render SKIPS
  the harness out loud, by name, and still renders the protocol; export `MEMORY_TREE_DIR=<dir>` if
  yours lives elsewhere, and an override naming nothing tracked is refused.
- Verify all five workflow legs, not two — the dogfood bar runs every one of these:
  `bash <project>/<prefix>/roles/spawn-guard.test.sh` · `bash <project>/<prefix>/workflows/check-protocol-parity.test.sh` ·
  `bash <project>/<prefix>/workflows/check-verifier-fanout.sh` · `bash <project>/<prefix>/workflows/check-review-join.sh` ·
  `node <project>/<prefix>/workflows/check-workflow-syntax.js` — each → exit 0.

## 5b — A tree that already carries kits: bootstrap its receipt (`adopt`)

Everything above is the FRESH path — a project with no gov bytes in it, where `apply` lands the files
and writes the receipt as it goes. This section is the other one: a repository somebody already
vendored kits into by hand, which has no `.governance/install.json` and therefore cannot be updated
at all. `update` refuses without a receipt, by design, so such a tree is stuck until one exists.

`adopt` writes it, by MEASURING the tree against gov's own history. It puts no byte into the working
tree — one file under `.governance/`, and `install.sums` beside it — and it is read-only until
`--write`.

```bash
python <gov>/<prefix>/govkit/govkit.py intake --target <project> --kits a,b,…   # the descriptor, once
python <gov>/<prefix>/govkit/govkit.py adopt  --target <project>                # READ-ONLY: read this
python <gov>/<prefix>/govkit/govkit.py adopt  --target <project> --write        # then record it
python <gov>/<prefix>/govkit/govkit.py update --target <project>                # now the tree is live
```

**Read the read-only run before you write it.** Each destination prints with its role and what the
walk found, and the tally at the end is the answer to "is this tree adoptable":

- `verbatim` — the target holds gov's bytes exactly. Nothing to explain.
- `eol` / `relocate` — the bytes differ for a reason gov already knows about: a CRLF checkout, or an
  install at a `prefix` other than the default. Both are PROVEN per row on every run, never read back
  off the receipt.
- `unattributed` — no gov vintage explains these bytes. The row is recorded with no base, and every
  later `update` prints it and writes nothing to it. This is a REPORT, not a failure: partial
  attribution is the normal state of a hand-vendored tree, and a bootstrap that demanded totality
  would bootstrap nothing.
- `forked` — the descriptor declares gov's copy a derivative of the target's. Report-only in both
  directions, whatever the walk found.
- `not-installed` — a destination the kit would write and this target does not track. No row.

**`--pin <path>=<rev>` is how an operator corrects one row**, and only one: it fixes that
destination's base by assertion, and the row records `evidence: "pinned"` so an assertion is never
read back as a proof. Repeat the flag per path. Use it on an `unattributed` row you know the vintage
of; a wrong pin makes a later merge noisier and never destructive, because the raw-write arm stays
closed wherever the two identities differ.

**`--re-adopt` re-measures from scratch** and is the only way past the refusal over an existing
receipt. It preserves nothing the old one recorded — not the commit, not the rung, not the role,
which is re-read from the descriptor on every run anyway.

**The four refusals**, so you can tell them apart from a bug: `--target` resolving to the gov
checkout itself; a gov commit that is no release, where the target's `install.from` takes a release
alone, on the read-only run too; an existing `install.json` without `--re-adopt`; and a target index
that differs from HEAD. That last one is the INDEX only — an unstaged edit in your own worktree does
not block, because `adopt` reads identities out of the index and writes nothing you could lose.

**The receipt's `attestations` key says which kits gov's own self-tests proved.** Every receipt
`apply`, `update --write` and `adopt --write` writes carries a top-level `attestations` list, one
entry per kit, each with a `digest` over the sorted `(source, gov_oid)` pairs of the kit's shipped
files and of every kit it requires, the `gov_commit` it was taken at, those `sources`, and the `legs`
that proved it.
The evidence for `attestations` is gov's own: a kit enters it only when each of its `kit` self-test
legs passed first time on a clean gov tree, under the leg's current manifest row, and at a commit
holding the same blob for every one of those sources. `apply` and `update` print
`attestations: <n> kit(s) attested at <sha8>`. An `update --to` other than gov's HEAD writes
`"attestations": []`. **A missing, empty or unmatched `attestations` key changes nothing in your bar**:
every leg runs as before, `check-receipt.py` reads `files` alone, and `install.sums` is unchanged.

### One thing `apply` will refuse to hand you

A kit can declare a gate leg whose argv runs an engine gov does not actually ship — and until this
was gated, `apply` would emit that leg into your runner and record it in the receipt as coverage for
a check that can never run. It now names the kit, the leg and the offending path, withholds THAT leg
and emits the rest, and exits 1. **The install still stands and the receipt is still written**: the
condition is a defect in a gov-authored descriptor, not something you can fix in your own tree.

`plan` previews the same condition, over what you already track plus what the plan itself would
write — so a first install is not warned about being new.

If you see one, it is gov's to fix: either the leg is withdrawn or the file starts shipping.

### The leg rows gov emits are gov's to rewrite

A gov-side change to a leg — a new `argv`, a different guard — is a new vintage and is **delivered**,
not refused, however far it has moved from what you hold. Do not answer a newly red leg by editing
its row in your own manifest: that row's NAME is one the receipt claims, so the next `apply` or
`update --write` compares your row against what the receipt records, reports drift naming the leg,
and withholds the whole manifest rather than writing half of it against a file it cannot grade. Put
the row back as gov wrote it, and take the argument you wanted through the leg's own flags or through
a leg of your own under a name gov does not emit.

### Before any of that: how much of each kit did this tree actually take?

`adopt` measures the files a target HOLDS. It says nothing about the ones it never took, and the
only signal this engine had for that was whole-kit — `update`'s `available (not installed)` line,
which needs the receipt you are trying to create. So a tree that took 80 files of a kit and left 20
read exactly like one that took all 100.

`plan --coverage` is the read-only join that answers it, and it needs no receipt — only
`.governance/deploy.toml`:

```bash
python <gov>/<prefix>/govkit/govkit.py plan --target <project> --coverage --kits a,b,…
python <gov>/<prefix>/govkit/govkit.py plan --target <project> --coverage --emit-declines --kits a,b,…
```

**Pass `--kits` deliberately.** The selection resolver branches on `--all`, `--kits` and the
registry's own default set, and it never reads `deploy.toml`'s `kits` — so the same command without
the flag answers a different question, correctly. Ask the one you meant.

It prints one `GAP` row per missing planned write, naming the kit and the gov source it came from,
then a per-kit tally and a total. `gap 0` prints out loud: a clean run that printed nothing is
indistinguishable from a check that never ran. **A gap never changes the exit code** — it is a state
of the world, not a fault in the run.

**Coverage answers PRESENCE only.** A file the target holds and has hand-edited reads as covered
here; that is what `adopt`'s two identities measure instead. And a file the target took under a
different name reads as absent, because rename detection for coverage is a stated non-goal —
`--emit-declines` prints paste-ready `[[decline]]` skeletons to STDOUT, one per gap row, for you to
paste into `deploy.toml` yourself. It never opens that file: a deployer that edits the document
carrying your decisions has made one for you.

### Saying "we deliberately did not take that" — the `[[decline]]` contract

A coverage report with no way to record a deliberate omission is one you read once. The rows you
chose not to take keep being named, the run starts crying wolf, and the only way to quiet it is to
stop running it — which loses the whole signal.

A `[[decline]]` block in the target's own `.governance/deploy.toml` records the decision. It is
graded on every run, and it dies when the world moves underneath it, which is the difference between
a declaration and a fork with a friendlier name.

```toml
[[decline]]
kit  = "review-harness"
dest = "scripts/review-harness/tier2-review.js"
why  = "we vendored this kit under .claude/workflows/ years before adopting gov"
taken_as = ".claude/workflows/tier2-review-indexed.js"   # at most ONE evidence field
```

`kit`, `dest` and `why` are required. **`why` is graded for EXISTENCE only** — grading prose is how
a gate starts lying, and every content predicate is satisfiable by typing something.

**At most one evidence field**, from three: `taken_as` (gov's bytes live at this path instead —
hash-graded against gov's blob, CR-stripped, so a CRLF checkout is not a different file);
`consumed_into` (folded into this tracked file — deliberately weak, because gov cannot know what a
fold means byte-wise); `discharge = { command = [...] }` (this probe proves it is handled, exit 0).
Two evidence fields on one row is two rows, and it reds before either is evaluated.

**A `taken_as` mismatch is not a failure.** The row reclassifies to `diverged`, keeps its reason,
and the run's exit code does not move. Redding it would red the honest adopter who relocated a file
and then edited it, whose only route back to green would be deleting the decline.

**Three staleness arms red, and they are the point.** An empty `why`. A `dest` the target now
tracks — the file arrived, so delete the row. A `dest` no claimed kit ships any more — gov withdrew
it, so delete the row. A row that reds excuses nothing, so a stale decline can never hide a gap.
Both `check` and `plan --coverage` run the same predicate: a decline may only hide a gap row in a
run that also grades it.

Declined rows PRINT, with their state and their reason. A gap that vanishes from a report without
saying why is the failure mode of every exclusion list.

### Recording a kit file you deliberately EDITED — the carve-out ledger contract

A `[[decline]]` records a kit file you did not take. This records one you took and then changed:
a **carve-out**. The two are different questions and want different registers, because a declined
file has no bytes to grade and a carved-out one has bytes that must never be silently overwritten
by the next `update`.

**The contract, in three rules.** Each exists because the obvious design fails, and the failure is
named rather than left for the adopter to rediscover.

1. **The id carries NO denominator.** Tag each site `carve-out <stable-id>` — a number, a slug,
   anything stable — and never `<n>/<total>`. A tag encoding the population size means retiring
   ONE carve-out requires editing every other tag in the tree, so the cheapest operation in the
   whole retirement programme is also the one that touches the most files. Adopters do not do
   expensive things; they leave the carve-out in place.
2. **The population lives in ONE tracked registry**, not in the tags. The tags say "this site is
   carved out"; the registry says how many there are and what each is for. A count derived by
   grepping the tags is a count that changes whenever somebody adds a comment, and a count typed
   into a document is wrong on the next commit.
3. **The guard asserts the registry is READABLE, never that it is NON-EMPTY.** This is the rule
   that decides whether the programme can ever finish. A guard written as "fail if zero
   carve-outs found" reds the moment the last one retires — it makes SUCCESS indistinguishable
   from a broken probe, so the tree can never reach the state the programme exists to produce.
   The anti-vacuity instinct behind it is right and must be kept; it just has to point at the
   registry rather than at the count.

**What rule 3 is protecting, because it is worth keeping.** A census that greps for its own
subjects can be scoped so narrowly that it reaches none of them and reports a clean run. That has
happened twice in the field, both times letting a real regression through a green bar. So the
guard still has to prove it could have found something. It proves it against the REGISTRY — which
is tracked, has a known path, and is readable or not — instead of against the tag count, which is
legitimately zero at the end.

```
# the guard, in shape:
[ -r "$REGISTRY" ] || fail "the carve-out registry is unreadable: the census cannot see its subjects"
declared=$(count rows in "$REGISTRY")
tagged=$(grep -rhoE 'carve-out [A-Za-z0-9_-]+' $ROOTS | sort -u | wc -l)
[ "$declared" = "$tagged" ] || fail "registry has $declared rows, tree has $tagged tagged sites"
# declared == tagged == 0 is a PASS: the programme finished.
```

**Worked example — retiring one carve-out, touching only its own files.** A tree carries carve-outs
`cap-is-four`, `prefix-scripts` and `flat-index`. `cap-is-four` converges upstream, so it goes:

1. Delete the `carve-out cap-is-four` tag from each site that carries it, and take the upstream
   bytes. Only those files are touched.
2. Delete that one row from the registry.
3. Run the guard. Registry rows and tagged sites both fell by one and still agree, so it passes.
   **No other tag was edited**, because no other tag ever named the total.

Retire the last two the same way and the tree reaches zero carve-outs: registry readable, zero
rows, zero tags, guard green. Under an `N/M` scheme step 1 would have meant editing every
remaining tag in the tree, and the final state would have RED the bar.

**Migrating an existing `N/M` ledger.** One commit, and it is mechanical: rewrite each
`carve-out <n>/<total>` to `carve-out <stable-id>` (the old `<n>` is a fine id — it is already
unique and already grep-able), write the registry with one row per id, and repoint the guard at
the registry. Do it BEFORE retiring anything, or the first retirement pays the cost this contract
exists to remove.

### Saying "this program is ours, not gov's" — the `[[own]]` declaration

A carve-out is gov's file with your edit in it. Some trees hold something else under gov's
filename: a program written before gov wrote its own, with no gov vintage behind it. `adopt`
records such a file `unattributed`, and one `unattributed` row withholds the receipt's
`gov_commit` re-stamp on every `update`, whose last line then says so and never `applied`. Pinning it to the nearest vintage records a base its bytes
never came from. Declare it instead:

```toml
[[own]]
path = "scripts/gen_build_index.py"          # your file, repo-relative
implements = "memory-tree:gen_build_index.py" # <entry>:<gov source relative to the kit home>
why = "written before gov's, a parallel program"
```

Then run `govkit adopt --re-adopt --write`. The row is recorded `adopter-owned` with
`evidence: "declared"` and no gov vintage. After that:

- `update` counts it under `adopter-owned`, writes it in neither direction, and still re-stamps.
- `update` and `check` read the same `[[own]]` rows. A row declared after the file landed is still
  recorded `engine` until you re-adopt, so both refuse that row by name, `update --write` writes
  nothing into it, and the refusal names `adopt --re-adopt` as the step that makes them agree.
- `apply`, `--resume` included, reads the same `[[own]]` rows before it writes anything. It skips
  the owned path with one `SKIPPED [adopter-owned]` line and keeps the row `adopter-owned`. A
  malformed row stops it at exit 1, the same way it stops `adopt`.
- `update` and `check` print one parity line per contract gov declares for that source, such as
  `contract memory-tree/corpus-ids <- scripts/corpus_ids.py: 1/2 clauses hold`. Each failing clause
  is listed with the gov file that needs it. A failing clause never reds, because you own the file.
  Two things change that. When the file that needs the clause is installed in your tree, its line
  says `INSTALLED CONSUMER CANNOT RUN`. When that installed file is also in the argv of a leg your
  receipt emitted, `check` reds.
- A hole whose probe would run gov's program against yours stands down and says so, for example
  memory-tree's `measured-pins` when you own `corpus_ids.py`.
- Your file may sit at a different path from gov's copy, as a stand-in. Gov keeps landing its own
  copy, and each run prints one line saying whether any emitted leg runs it.

`adopt` exits 1 and names the row when `path` carries anything outside the strict path class,
leaves the repository, or is not canonical: `./x`, `a//x` and `a/./x` are refused and the
canonical spelling is named, because every reader matches the exact path. It does the same when `implements` names a source gov ships as a seed, or
as rendered, generated, forked or project-owned, because each of those already says who owns the
bytes. It also exits 1 when the entry is not in your selection, and when your index does not track
`path`. The declaration is a bridge, not a fork: once your program converges onto gov's, delete the
row and re-adopt.

## 6 — Verify the whole chain, then commit

- Codebase-map (if adopted): `python <kit>/selftest.py` (kit contract) · run the gate file
  directly (`python <GATE_FILE>`) · `python <kit>/gen_map.py --check` (freshness) · make one
  throwaway inventory addition and watch the gate go red with the claim remedy, then revert. On a
  **non-Python repo**, also confirm the explicit `python <GATE_FILE>` leg is actually standing in
  your CI config + gate runner (§3b step 5) — not merely runnable by hand. Last, run
  `python <kit>/house_index.py` and confirm its `Symbols and callers` section lists symbols rather
  than `absent`: an absent section there means the root resolved somewhere unadopted, and every
  later "no seam fits" would be an answer from an empty population.
- Memory-recall (if adopted): `python3 <prefix>/memory-recall/selftest.py` (kit contract) · one real query
  whose record arm anchors the §3c step-2 seed record (zero records with no decision written yet
  is the expected state, not a `FAMILIES` bug) · `bash <prefix>/memory-recall/adopt-memory-recall.sh --check`
  → 0 · then edit `FAMILIES` in `.memory-tree.conf`, re-run `--check`, watch it go RED naming the
  drift, and revert. Confirm **both** legs are actually standing in your CI config + gate runner
  (§3c step 3) — a kit copied in beside a skill nobody rendered otherwise reads as fully wired.

1. **Kickoff resolves:** run `/session-kickoff` in `<project>`. The engine must find your manifest (§4)
   and surface the playbook + gate + ID protocol. If it can't, re-check the §4 search paths.
2. **Gate green** (if memory-tree adopted): `bash <prefix>/memory-tree/check-memory-hygiene.sh ; echo $?` → 0.
3. **No stray placeholders:** `grep -rn '{{' <project>/docs/PARALLEL.md` → empty, and
   `grep -rnE '\{\{[A-Z]' <project>/memory/guides/SESSION-KICKOFF.md` → empty (the manifest check is
   shape-scoped: its gate fence may legitimately hold `${{ … }}` / Go-template braces).
4. **Commit the chain FIRST:** `cd <project> && git add -A && git commit` (do NOT commit the
   per-machine skill junction — it lives under `~/.claude`, not the repo). The probe below needs the
   chain COMMITTED — §4 leaves it only staged, and a probe commit that sweeps the still-staged
   manifest in would introduce the stamp and stay green instead of demonstrating red.
5. **Ratchet red/green probe** (the drift check reads COMMITTED ranges — an uncommitted touch is
   invisible; use a throwaway branch off the chain commit): *commit* a throwaway change to a watched
   file → `bash <prefix>/manifest-check.sh` goes red (check 5) → re-stamp `last-audit` (bundled or
   follow-up commit) → green → **revert the throwaway AND the probe re-stamp together in ONE
   commit** → still green (a bare revert touches the watched file again and would end the wiring
   session red). If a CI leg was wired: push the probe branch and confirm the CI job actually reds —
   proof it isn't WARN-skipping on a shallow checkout. Then delete the probe branch.
6. **Work state generated, not authored:** `python <prefix>/memory-tree/gen_build_index.py --check` → 0, and
   `memory/LIVE.md` exists. Nothing under `memory/project/` but the six `*.txt` waiver registries.

## 5c — Send a fix back: `contribute`

An adopter that fixes a gov defect in its own copy has, until now, held that fix privately: it gets
re-merged on every release, and gov keeps shipping the defect to everybody else. This build absorbed
eight such fixes by hand, one at a time, because there was no route. `contribute` is the route.

```bash
python <gov>/<prefix>/govkit/govkit.py contribute --target /path/to/adopter
```

It is **read-only in both directions**. It writes nothing to gov and nothing to the adopter; the
output goes under gov's own git dir, and the verb's acceptance includes the adopter's `git status`
being byte-identical before and after. It emits a patch set. A person lands it, through the merge
bar and the review protocol like any other change.

**What it looks at.** Only rows whose bytes appear in NO gov commit ever. A row that merely differs
from gov's current tip is an OLDER GOV VINTAGE — the adopter is behind, which is `update`'s job.
Proposing one of those would be proposing gov's own history back to it. Rows rendered from a gov
template are excluded and listed separately, because diffing a render against its template measures
the render.

**Every class is a PROPOSAL and none of it is a decision.** The report says so at the top, and the
reason is the failure that matters: a fact true only of one tree, taken as a gov defect, absorbed,
and shipped to every adopter as gov's behaviour. The four classes are gov defect, gov gap, project
fact and layout carriage; the first two carry a patch, the last two carry a reason and nothing else.

**A patch that does not apply is withheld, not shipped.** Each one is run through `git apply --check`
against the vintage it names before it is emitted, and a row whose patch fails is reported with that
fact — it means the map reached a wrong gov path, usually two unrelated files sharing a basename.

**The patches are untrusted content.** They are bytes from a foreign tree. Read one before applying
it.

## Result — what the project now has

```
<project>/
├── AGENTS.md / CLAUDE.md        # (optional) project charter / agent-instruction file (playbook-render kit)
├── docs/PARALLEL.md             # governance playbook, filled (its provenance in .governance/instructions.lock) — ONE file; §2 ships no companion
├── memory/guides/SESSION-KICKOFF.md  # kickoff manifest (v1.5: audit block + sealed eight-field §A region + registry key) — the engine reads this
├── <prefix>/manifest-check.sh # ratchet gate — engine-identical copy (overwrite wholesale on kit updates)
├── .gitattributes               # EOL rules — the checker (+ the memory tree if §3 adopted)
├── .claude/settings.json        # the hooks a default install wires (§5's table), by settings-merge
├── <prefix>/hooks/              # scratch-guard.js, format-guard.js + their fragments (hooks kit, default)
├── <prefix>/settings-merge.py   # the one writer of .claude/settings.json (default)
├── <prefix>/check-wiring.sh     # reports an unwired hook or an UNARMED ROUTED_PATHS (default)
├── <prefix>/roles/              # the role catalogue + its adopter; house/policy.toml is yours (default)
├── <prefix>/loop/               # the loop definition, its readers and its gates (default)
├── .claude/agents/<role>.md     # one rendered agent type per agent role (roles kit, §3g)
├── .claude/roles.json           # the role index the write gate and spawn guard arm on (roles kit)
├── .claude/skills/build/SKILL.md  # the rendered /build Skill (roles kit)
├── .memory-tree.conf            # memory-tree config           ┐ (+ ROUTED_PATHS, ROUTED_COMMIT_CUTOFF)
├── <prefix>/memory-tree/        # the hygiene kit (copied in)  │ only if §3 adopted
└── memory/                      # scaffolded tree; LIVE.md = GENERATED work-state index      ┘
~/.claude/skills/session-kickoff # the engine (per-MACHINE junction/symlink — not in the repo)
```

- Codebase-map (only if §3b adopted): the `codebase-map` kit dir at whatever prefix you chose +
  project-owned `<kit>/map_extractors.py` · `.codebase-map.conf` at the ROOT · the gate at GATE_FILE ·
  `<MAP_ROOT>/` (FOUNDATION.md, baseline.txt, affordance-exempt.txt, features/, generated/).
- Memory-recall (only if §3c adopted): `memory-recall/` kit dir + the generated
  `.claude/skills/memory-recall/SKILL.md` (+ the kit's own `recall-opened.js`, `<prefix>/settings-merge.py`
  and the settings block only if the step-4 opt-in was taken). The index and query log live under the
  common git dir, never in the worktree — nothing to ignore, nothing to commit.

### A check your project needs and gov does not have

Do not edit a kit engine. Write the check as your own script, in your own tree, and register it as a
leg in your gate manifest — `govkit apply` leaves a leg it does not own alone, and so does
`govkit update --write`.

Measured, not assumed: a fixture whose manifest held one project-authored leg came out of `apply`
holding 23, the project's row byte-identical. The run reports nothing about it, so silence is the
success case.

### Gate legs arrive on the safe verb too

`update --write` emits them, from the same implementation `apply` uses. That closes the gap where a
leg gov newly declared over a file you already hold reached you only when you re-ran the verb that
overwrites engine bytes unconditionally — the population is the kits your receipt claims, narrowed
by `--kits`, so a kit whose bytes did not move this run still gets its legs. Two exceptions, both
deliberate: a kit whose writes the verify pass rolled back gets none, because its engine went back
with them; and a read-only `update` emits nothing at all, because it wrote nothing else either.

If your runner file is malformed when the step is reached — hand-edited, or truncated by something
else — the run says so by name and emits nothing, keeps every byte it already wrote, and does not
re-stamp the receipt. Restore that file from your own history and re-run.

Two limits worth knowing before you hit them. Give the leg a **ceiling**, because the runner reds one
that arrives without it. And pick a name gov does not use: a collision makes `apply` exit 2 *after*
partially writing the install, and while your leg is protected rather than overwritten, the tree then
needs a re-run once you rename. Prefixing the leg with your project name is enough.

The full contract, including why this kit will never grow a plugin loader, is in the memory-tree
kit's own README.

## Maintenance

**One command does §2 to §5 on a repository with no kits yet.** `python <gov>/<prefix>/govkit/govkit.py install --target <project>
--kits a,b,…` writes the descriptor, lands the kits and runs each one's set-up in one pass, then ends on `outcome: <word>`. What
waits for the owner is one order under `.governance/outbox/`, and `govkit.py attend` runs the commands among it from the owner's own
terminal. [help/install.md](help/install.md) says what each word asks for. Do not run `attend` for the owner: it refuses a caller
that has no terminal.

**You do not have to start an update yourself.** Where your project granted it, gov leaves the update of a release on the branch
`gov/update-<release>` of your own remote, having run none of your code. The branch's `.governance/outbox/update-offer-<release>.md`
lists what is left for you to run. [help/offers.md](help/offers.md) says how to finish one, and which rule your remote needs before
you hand gov a grant.

### What `update` exits with

| Exit | Meaning |
|---|---|
| 0 | clean |
| 1 | findings, each on a line of its own, and no change of the adopter's is lost. A hook that could not be wired for one of the harnesses is one |
| 2 | refused |
| 3 | a change of the adopter's is lost: a line that opens with `lost` names each one, and any findings still print |

A lost change is a patch in `.governance/instructions.toml` whose gov row ended or no longer has the field it names, or a gov leg the
adopter had deleted, put back. Tell the owner about each one before you commit the update: no later run names it again.
[help/overlay-rows.md](help/overlay-rows.md#reading-the-updates-report) says what to do about each.

### The orders `update` leaves under `.governance/outbox/`

**Your own bar counts them.** The leg `receipt sync (installed files match the receipt)`, which is `check-receipt.py` of the
run-gates kit, prints one line and then one for each order that is `open` or `unrecorded`:

```text
orders: 1 open · 0 discharged · 2 absent · 5 unrecorded
order open: .governance/outbox/map-extractors.md · hole map-extractors
```

| State | What it means |
|---|---|
| `open` | your install receipt has a row for the order, and its file is here |
| `discharged` | the row reads `state = "applied"` |
| `absent` | the row's file is not in this tree: you deleted it, or this is a clone and you do not track the folder |
| `unrecorded` | a `.md` file here that no row names. Most of what `update` writes is one |

It never fails your bar over an order, since you may have read one and decided against it. Delete a file you have dealt with, where
it is `unrecorded`. Only a row that names no file fails, and the receipt is then damaged. `orders: none` says that there is nothing,
and `orders: no outbox` that the folder is not there.

`update-declined-red-<kit>.md` means that kit's own `[check]` went green-to-red across this run and
the cause was a render step **this run declined**, not the bytes it wrote: nothing was rolled back,
the writes stand, the receipt is not re-stamped, and its first sentence names the declined step to
fix — a missing `[[regenerate]]` argv, or the `GOVKIT_RERENDER=0` that declined a step `update`
otherwise runs by default. Its siblings are
`update-rollback-<kit>.md`, where this run's writes really were reverted, and
`update-preexisting-red-<kit>.md`, where the kit was red before the run started. A rollback order
headed `was HELD BACK` was written because a row of that kit was refused — most often a three-way
conflict with its own `update-conflict-<slug>.md` order — and not because a check went red: a kit
lands whole or not at all, whatever its check says. Resolve the conflict and re-run `update`. Two
other refusals hold a kit the same way (DEPL-aHalvedInstall-5): a receipt row `update` cannot
classify, and a file gov starts shipping this vintage at a path your tree already occupies outside
the receipt. Move your file, or declare a `[[decline]]` for that path; a path gov already shipped at
your receipt's vintage is reported as `REFUSED` and holds nothing.

When the LAST kit declaring an `[[lf_pin]]` leaves a target — dropped from `kits`, or its descriptor
retired the pin between vintages — `update` reports `pins-withdrawn` rather than `pins-moved`, and
under `--write` it REMOVES gov's marked region from your `.gitattributes` and drops the matching row
from the receipt. Both halves go together on purpose: the region without the row leaves gov's bytes
in a repository gov no longer claims, and the row without the region leaves the next `check` reading
a block that is not there. Nothing outside the marked region is read or rewritten, so a
`.gitattributes` you also maintain by hand keeps every line of its own, byte for byte. A read-only
run says `REMOVED` in so many words before any of it happens.

**Uncommitted edits to `.gitattributes` outside gov's marked region now stop a write.** Both writing
verbs already refuse when a path your receipt claims is uncommitted, and that file is one it claims:
gov writes its pin block there, stages it, and a rollback restores the pre-run index entry over it,
so an uncommitted line of your own would go with it. Commit or stash that edit and re-run. Edits
INSIDE gov's block are not counted — gov rewrites that region on every run and reports it as
`pins-moved` — so the ordinary state straight after an `apply` still proceeds.

**A receipt path that leaves your repository is reported as a receipt defect, and there is nothing to
stage.** `update` grades every path its receipt claims for containment before it asks anything about
your index, so a row carrying `..` or a drive letter is refused by name, naming the row that supplied
it. That refusal is the one you want: the untracked-shadow refusal above would tell you to `git add`
the path, and git answers that a path outside the repository cannot be added. Fix the row in
`.governance/install.json`, or the `prefix` in `.governance/deploy.toml` that produced it.

### `role-moved` — gov changed its mind about who owns a file

A row lands under a role, and a later vintage of gov's descriptor can declare that same destination
under a different one — most often moving a file gov used to supply into your project's own keeping.
`update` re-resolves every row's role against the descriptor as it stands, at every receipt schema,
and prints `role-moved` naming the role the row landed under, the role gov declares today and the
path. **Nothing is written for such a row and nothing in your receipt changes**, with one exception
named below. The two rules disagree about who owns those bytes, so the file on disk is exactly as
you left it — including a destination you have edited or emptied, which an older gov would have
restored from its own copy. There is nothing to undo and no order to read.
`govkit update --write --accept-role-moves` re-records the row under the role the descriptor
declares now, prints `role-recorded` for it, and writes no byte; the line then stops appearing.
A move INTO `engine` first takes the attribution walk `adopt` runs, so the row is recorded
`vintage-match` when your bytes descend from a gov vintage and `unattributed` when they do not, and
the NEXT `update --write` grades it through the verdict table like any other engine row. `apply`
is not the remedy: it writes every engine destination raw. The flag is opt-in for one release,
and it does not take the exception below: that run writes the destination either way, so the row
is still reconciled, and refused on a conflict.

**The exception is the move where standing back would protect nothing.** Where the role gov now
declares is served by that kit's own re-render — the argv an `update` runs for every kit it touches —
skipping the row does not stop that argv. It removes only gov's half of the same run, the half that
compares your copy against both vintages and refuses when the three-way conflicts, so the render
lands on your edit with nothing in the run naming it. Such a row therefore keeps the disposition it
landed under: it is graded, reconciled and written like any other row of the role it landed under,
and the move is said on a line of its own rather than in place of that row's verdict. A move to a
role that writes nothing — your project's own keeping, a file your own tooling generates — stands
back exactly as described above.

One exception, and it is deliberate: on a receipt still at schema 1 the same disagreement REFUSES
the row instead. A schema-1 receipt is known to stamp roles its own descriptor contradicts, so
neither answer can be trusted there and acting on either would be a guess.

**A conflict leaves a byte-exact starting file.** Beside each `update-conflict-<slug>.md` order,
`update --write` writes `base`, `ours`, `theirs` and `candidate` under
`.governance/outbox/update-conflict-<slug>/`, each through a binary write, so a lone CR survives.
`candidate` is `git merge-file -p --diff3` over the other three, and the order prints the one line
that reproduces it. Your file itself is left byte-identical, as before; resolving is still yours.

**Other things `update` and `check` now say rather than do silently.** `update` prints a `lone-CR`
line for an engine row whose copy holds fewer CR-not-followed-by-LF bytes than gov's blob at the
row's commit, and on `--write` that is a finding. `check` grades a file that differs from its
recorded hash through your own clean filter, so a `core.autocrlf=true` checkout counts `eol-only`
rather than reporting a mismatch. A rollback also restores what the kit's `[[regenerate]]` argv
re-rendered (its `rendered` and `generated` rows, and any path that block's optional `writes` list
names), and names any path it wrote that no snapshot covered. When the render stands, `update
--write` re-measures each `rendered` row from the bytes it landed, so the row's `sha256`, `oid`,
`commit` and `version`, and its `install.sums` line, name the file you hold. A rendered row whose
render did not run, refused, stopped at an accepted outcome without rendering, or was rolled back
keeps its record and prints a `KEPT` line saying why, and
`rendered receipts: <n> re-measured · <m> kept` counts both. A `[[hole]]` whose probe fails
before the render prints `probes undischarged before the render` and is probed again after it; only
a hole still failing then prints `is undischarged`, and one the render discharged says so. The
per-kit version delta reads the
constant from your own copy of the kit's version file. A gate leg your runner already carries with
gov's own resolved argv is `claimed` rather than refused.

**Two `adopt` flags for a hand-resolved fork.** `adopt --re-adopt --staged --write` measures from a
STAGED index, refuses when a planned destination differs between your worktree and the index, and
stages `.governance/install.json` and `install.sums` beside the bytes, so the fork and its receipt
are one commit with no `--no-verify`. `adopt --suggest-pins` prints, for each `unattributed` row, the
gov revision nearest your bytes by changed-line count and a ready `--pin <path>=<rev>` when the
changed share is within `NEAREST_PIN_FRACTION`, which each line prints; past it the line names
`adopter-owned` as the remedy.

**`update-conflict-*.md` orders are REAPED, and they are the only family that is.** A conflict order
records a STATE — this row still conflicts — which every run re-derives from scratch, so an order
left standing after the conflict is resolved is a lie the operator keeps reading. An unscoped
`update --write` therefore removes every conflict order it did not itself write this run, unstages
each one from your index alongside the file, and prints the count and the names. The count prints
even when it is zero. Nothing else is touched: a withdrawal, rollback, preexisting-red or
declined-red order records an ACTION, and the row it belongs to has LEFT the receipt, so no later run
could re-derive it — and `apply`'s machine and hole orders are recorded in your receipt's `orders`
list, which `check` asserts against disk.

**A run carrying `--kits` reaps NOTHING and says so in one line.** A scoped run classifies only the
named kits' rows, so an order belonging to a row it never looked at is not stale — it is unexamined,
and removing it would destroy the only record that that row is still conflicted. Widen the scope, or
run unscoped, if you want the outbox tidied.

**A scoped run guards exactly the rows it can write, which is why it and a full run can disagree
about one target.** The refusal over a file that is present in your worktree and missing from your
index covers the named kits' rows only: a row outside the scope is never classified and never
written, so nothing there can be clobbered and nothing there is refused over. Gov's own
`.gitattributes` row belongs to no kit, so a scoped run neither rewrites its LF-pin block nor stands
in front of it; run unscoped to get both. The separate refusal over **uncommitted bytes** at a
claimed path is not scoped and never was — it protects work you have not committed, which a rollback
can destroy whichever kits this run named.

The first unscoped `--write` after you pull this vintage will remove every conflict order written by
an earlier one, because those carry the old filename key. Any whose conflict is still open is
rewritten by the same run under the new key before the reap runs, so you are never left without one.

A rollback order that names `.gitattributes` among its restored paths is not a mistake. Where this
run rewrote govkit's own LF-pin block, that block goes back with ANY kit's rollback, because it is
rendered from every claimed kit's pins at once and so belongs to no single one of them. A run that
rolled one kit of six back therefore restores a block the other five still want; the fix is the next
`update --write`, which re-renders it from the pin set that survived.

A `NOT restored <path>` line in a rollback order means your git refused the call that would have put
that path back — the line names which call — so the rollback is PART done and its receipt row was
deliberately left at this run's values rather than reverted, because a row claiming a pre-run state
the tree does not have is what makes the next run classify from bytes that are not there. The repair
is yours and the order is the only record of it: the next `update` sees that row at this run's
vintage and will not re-offer the work. Where `git checkout-index` is the call that refused, the
index was already reverted to the pre-run blob before it ran, so `git status` shows a change at that
path you did not make.

Where the path was one this run WITHDREW — a `--write-withdrawals` run, whose rollback then could not
put the deleted file back — the line says so instead, and says that its receipt row was KEPT rather
than dropped. A completed withdrawal drops the row; one the rollback left half-undone must not,
because that row is then the only thing naming bytes the target still holds. Expect the path to
appear in `git status` and expect the next `update` to classify it from where it actually is.

### `gate-lint` withdrew its seeded registry — a receipt already carrying that row keeps it silently

The tree-scan leg used to read a registry gov SEEDED under `{memory_root}/project/`. That rule is
gone: the leg's argv names no registry, and the scanner's registry argument is now optional — absent
means an empty declaration, and a path that was supplied and does not resolve is a refusal. Check 3
of the memory-tree hygiene gate treats that directory as a closed name set, so the seed was shipping
a red gate to anyone who cannot widen their own case list, and a FORKED checker takes a widening
never.

**`update` will not tell you.** The row's role is `seed`, `UPDATE_ROLE` maps `seed` to
`report-reseed`, and the seed branch in `update`'s disposition loop rewrites any surviving verdict to
`current` or `patched`. Its only exemptions are `missing` and `renamed`, and a withdrawal grids to
`withdrawn` — so a row gov no longer ships reads as `current` in every future run, and no order
names it. That override is deliberate and this release does not change it: widening its exemption set
re-adjudicates every seed row in every receipt, a verdict change on a population nothing here has
measured.

**So the step is manual, once, and only for a receipt written before this vintage.** That is inCMS
core and NicoCares, the two trees carrying an installed copy of this kit.

1. Pull the kit as usual.
2. Delete `substitution-fed-loops.txt` from the `project/` directory under your `memory_root`, and
   delete its row from `.governance/install.json`. Nothing reads either one from this vintage on.
3. If you had rows in that registry they were always yours — the shipped copy was empty — so carry
   them to wherever your scanner now reads its declaration from before you delete the file.
4. Your own gate manifest still carries the old argv element naming that file. Leg rows arrive as an
   order under `.governance/outbox/`, not as a write, so nothing removes it for you; drop it when you
   apply that order, or the scan refuses a path that no longer resolves.

### The build harness is rendered from review-harness 1.8 — migrating a receipt that rows it as an engine file

Before review-harness 1.8, `unattended-build.js` shipped as an engine file, so a receipt written
then rows `<kit>/unattended-build.js` with role `engine`. From 1.8 it is `rendered` from
`unattended-build.template.js`, and **`update` does not move the row**. It re-resolves every row's
role against the descriptor at every schema, but a destination whose NEW role is served by that
kit's own re-render keeps the disposition it landed under — standing back would not stop the
re-render, only gov's reconciliation of it. So on a schema-3 receipt the row is still graded as an
engine file: with no local edit `update` writes gov's own render, which spells gov's `tools/`
layout, over yours, and with one it reports a three-way conflict, leaves your copy in the index and
writes an order. Every later run then grades that row as an engine file, and a correct render reads
as a local edit. This needs govkit 1.11 or later,
which lands a new template BEFORE it re-renders; an older govkit refuses the render with
`missing shipped copy`.

**For the vintage that introduces review-harness 1.8, this migration REPLACES your routine pull of
this release's kits.** Run it instead of your usual `update --write`, not after it, and pull every
other kit you are behind on once it is done. A tree that already took that pull still migrates:
`update` then finds nothing left to move in review-harness and runs no regenerate, so block 1 runs
the kit's declared regenerate argv itself and carries on.

**The migration is three blocks, with a reading step before the last.** Run block 1 once, from a
clean tree. Set four variables in the shell you run them from, at `<project>`'s root:

```bash
GOV=<gov>        # a gov checkout at the vintage you are moving to
KIT=<kit>        # where review-harness is installed, e.g. scripts/workflows
PY=python        # whatever runs Python 3 here
TRAILER=         # the attribution line your commit-msg hook requires, or empty where none does
```

**`TRAILER` is what lets these commits land where a `commit-msg` hook refuses a message without
an attribution line**, as inCMS core's does. Unset there, every commit below is refused. An agent
sets it in every tree, to the attribution line its charter mandates, because the charter mandates
it on every agent commit. Each commit passes it as a paragraph of its own with a second `-m`, so no
`--trailer` support is needed.

Each block is a subshell, so a `STOP` ends that block and leaves your shell standing. Everything
the blocks pass between them, including the small program block 1 writes, sits in your git
directory and never in the tree. Each block also exports `PYTHONUTF8=1`, because govkit prints an
em dash on every line and, on Windows outside UTF-8 mode, writes it in the ANSI code page, which
the program then cannot read.

**The scope.** Block 1 moves this release's kits and no others. Unscoped, `update --write` moves
every kit your receipt is behind on. At NicoCares that was nine kits. At inCMS core it landed
gate-lint's seed under `memory/project/`, which core's memory hygiene refuses, so block 1 stopped on
every run (`ABL-dMuffledSentinel-7`). Your tree cannot work out which kits one release moves: the
receipt records only how far behind each kit is, and a kit behind for another reason reads the
same. So gov names them in block 1's `RELEASE`, review-harness 1.8 and unattended 1.20, which one
unit released together because the harness and the unattended Skill print one checklist command.
Block 1 drops any your receipt does not claim, and stops if that drops review-harness. `update`
then adds every kit your receipt claims that shares a version marker with one in scope, read from
each descriptor's `marker_carriers`, and prints a `scope:` line naming it. That is how drift-audit
comes along wherever it is installed: its two workflow harnesses sit in review-harness's directory
and carry drift-audit's marker, so moving one kit without the other reds cross-kit version parity.
Every other kit you are behind on waits for your routine pull, after the migration.

<!-- harness-migration 1 -->
```bash
( export PYTHONUTF8=1; G=$(git rev-parse --git-dir); V=$(git -C "$GOV" rev-parse HEAD)
  GK=$(git -C "$GOV" ls-files -- '*govkit.py' | grep -E '(^|/)govkit[.]py$')   # gov's deployer, by its own file
  [ "$(printf '%s\n' "$GK" | grep -c .)" = 1 ] || { echo "STOP: GOV does not track exactly one govkit.py, so its deployer cannot be located."; exit 1; }
  RELEASE=review-harness,unattended   # the kits this release moves, named by gov: see "The scope"
  rm -f "$G/harness-migration-ready" "$G/harness-migration-moved-to.txt"
  git ls-files -z --others --exclude-standard > "$G/harness-migration-before.txt"
  cat > "$G/harness-migration.py" <<'PY'
import hashlib, json, os, re, subprocess, sys, tomllib
g, mode = sys.argv[1], sys.argv[2]
RECEIPT = (".governance/install.json", ".governance/install.sums")
BLOCK_ROLES = ("merged", "attributes")  # adopt re-synthesizes these, and prints no row for them
def read(name):  # text mode, so output a platform wrote with CRLF reads the same
    with open(f"{g}/harness-migration-{name}.txt", encoding="utf-8") as fh:
        return fh.read()
def stop(why):
    print("STOP: " + why); sys.exit(1)
def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True)
def ran_ok():  # kits whose every regenerate argv exited 0, unrefused, in step 1
    ok = {}
    for kit, rest in re.findall(r"  ran ([\w.-]+): .*? -> exit (\d+.*)$",
                                read("update") + read("regen"), re.M):
        ok[kit] = ok.get(kit, True) and rest.strip() == "0"
    return {k for k, v in ok.items() if v}
def tracked(*args):
    return {p for p in git("ls-files", "-z", *args).stdout.split("\0") if p}
def planned():  # every destination the plan at this vintage resolves: {path: (role, kit)}
    return {d: (r, k) for m, r, d, k in re.findall(r"^  (\S+) +\[(\S+) *\] (.+?)   <- (\S+)$",
                                                   read("plan"), re.M) if m != "UNRES."}
def rendered_here():  # every TRACKED destination the plan renders, with its kit
    t = tracked()
    return {d: k for d, (r, k) in planned().items() if r == "rendered" and d in t}
def receipt():
    with open(RECEIPT[0], encoding="utf-8") as fh:
        return {f.get("path"): f for f in json.load(fh).get("files", [])}
def deployer(gov):  # gov's deployer, located by its own file: every other gov path follows from it
    hits = [p for p in git("-C", gov, "ls-files", "-z", "--", "*govkit.py").stdout.split("\0")
            if p == "govkit.py" or p.endswith("/govkit.py")]
    if len(hits) != 1:
        stop(f"gov at {gov} tracks {len(hits)} govkit.py file(s), so its deployer cannot be located")
    return hits[0]
# The `{prefix}` resolution (TOOL-aRepatriatedFork-47), INLINED byte-identically from the
# canonical copy named on its marker line and gated by the resolve-python self-test.
# >>> resolve_prefix_token -- canonical copy: resolve_prefix_token.py in the gov lib dir (byte-identical; gated)
def resolve_prefix_token(spelled, troot):
    """<spelled> with its {prefix} token resolved against the tool root <troot>.

    An empty or "." root is a root install: the token drops with its slash, and a bare token
    becomes ".". Any other root replaces the token. Text with no token passes unchanged.
    """
    spelled = str(spelled)
    if not troot or troot == ".":
        return spelled.replace("{prefix}/", "").replace("{prefix}", ".")
    return spelled.replace("{prefix}", troot)
# <<< resolve_prefix_token
def templates(gov):  # {rendered destination: [gov template]}, from gov's own descriptors and the plan
    with open(f"{gov}/{os.path.dirname(deployer(gov))}/registry.toml", "rb") as fh:
        entries = tomllib.load(fh).get("entry", [])
    tr = os.path.relpath(os.path.dirname(os.path.dirname(fh.name)), gov).replace(os.sep, "/")
    plan, out = planned(), {}
    for e in entries:  # a registry path names the tool root as `{prefix}`, a kit home kit-relatively
        with open(f"{gov}/{resolve_prefix_token(e['descriptor'], tr)}", "rb") as fh:
            d = tomllib.load(fh)
        home = (d.get("home") or "").strip("/")
        if "home" in d and not d.get("home_root_relative"):
            home = tr if home in ("", ".") else f"{tr}/{home}"
        for rule in d.get("files", []):
            if rule.get("role") != "rendered":
                continue
            inc, to = rule.get("include") or [], rule.get("to") or []
            srcs = [f"{home}/{i}" if home else i for i in ([inc] if isinstance(inc, str) else inc)]
            for pat in [to] if isinstance(to, str) else to:
                rx = re.compile(re.sub(r"\\\{\w+\\\}", ".+", re.escape(pat)))
                for dest, (role, kit) in plan.items():
                    if kit == e["id"] and role == "rendered" and rx.fullmatch(dest):
                        out.setdefault(dest, []).extend(srcs)
    return out
def moved(gov, to, dest, tmpl, rec):  # does every template `dest` renders from hold gov's blob at `to`?
    copies = {f["source"]: p for p, f in rec.items()
              if f.get("source") and f.get("role") != "rendered"}
    for src in tmpl.get(dest) or [None]:
        if src not in copies:
            return False
        have = git("ls-files", "-s", "--", copies[src]).stdout.split()[1:2]
        want = subprocess.run(["git", "-C", gov, "rev-parse", f"{to}:{src}"],
                              capture_output=True, text=True).stdout.strip()
        if have != [want]:
            return False
    return True
if mode == "scope":
    release = [k for k in sys.argv[3].split(",") if k]
    with open(RECEIPT[0], encoding="utf-8") as fh:
        claimed = set(json.load(fh).get("kits") or [])
    if release[0] not in claimed:
        stop(f"this receipt does not claim {release[0]}, the kit this migration moves, so it has "
             "nothing to migrate.")
    for k in release:
        if k not in claimed:
            print(f"scope: {k} is in this release and this receipt does not claim it, so it is left out")
    with open(f"{g}/harness-migration-kits.txt", "w", encoding="utf-8") as fh:
        fh.write(",".join(k for k in release if k in claimed))
elif mode == "step1":
    upd, par = read("update"), read("parity")
    rc = re.search(r"^update exit (\d+)", upd, re.M).group(1)
    if rc != "0" or " 0 conflict(s)" not in upd:
        stop(f"update exited {rc} or left a conflict, and nothing is committed. Return the tree to "
             "HEAD FIRST, with git reset -q --hard HEAD: it discards everything uncommitted, a "
             "resolution included, and leaves update's order under .governance/outbox/. Then "
             "resolve what that order names and COMMIT the resolution, which the restore block "
             "does for a local edit on a row that records a base. Then run this block again.")
    if "review-harness" not in ran_ok():
        stop("the review-harness regenerate did not run at exit 0, so the harness is gov's render.")
    if not re.search(r"^parity exit 0$", par, re.M) or re.search(r"SKIP \S*unattended-build\.js", par):
        stop("the parity check did not grade the harness green, and its output above says why.")
    for p in sorted(tracked("--others", "--exclude-standard") - set(read("before").split(chr(0)))):
        print(f"FLAG {p}: step 1 created it and nothing rows it, so it is NOT staged")
    # The renders are the only regenerate output block 3 stages. Anything else a regenerate did to a
    # tracked file, a deletion included, goes back to what update left, and is named.
    rendered, renders, back = rendered_here(), [], []
    z = git("diff", "--name-status", "-z").stdout.split("\0")
    for st, p in zip(z[0::2], z[1::2]):
        if p not in RECEIPT:
            (renders if st == "M" and p in rendered else back).append((st, p))
    if back and git("checkout", "--", *[p for _st, p in back]).returncode:
        stop("a file a regenerate changed outside every rendered destination could not be restored.")
    for st, p in back:
        print(f"FLAG {p}: a regenerate {'deleted' if st == 'D' else 'changed'} it and no rendered "
              "row names it, so it is restored to what update left and NOT staged")
    with open(f"{g}/harness-migration-renders.z", "w", encoding="utf-8", newline="") as fh:
        fh.write("".join(p + "\0" for _st, p in renders))
elif mode == "pins":
    to, gov, rendered, ran, rec = sys.argv[3], sys.argv[4], rendered_here(), ran_ok(), receipt()
    tmpl = templates(gov)
    # A render's bytes are this vintage's only when its kit re-rendered it AND its template holds
    # gov's bytes here: update writes no fork, and a regenerate over a fork renders the fork.
    pins = [f"--pin {d}={to}" for d, k in sorted(rendered.items())
            if k in ran and moved(gov, to, d, tmpl, rec)]
    t, plan = tracked(), planned()
    for p, f in sorted(rec.items()):
        if (p in t and p in plan and p not in rendered and f.get("commit")
                and f.get("role") not in BLOCK_ROLES + ("rendered",)):
            pins.append(f"--pin {p}={f['commit']}")
    with open(f"{g}/harness-migration-pins.txt", "w", encoding="utf-8") as fh:
        fh.write("".join(x + "\n" for x in pins))
elif mode == "check":
    old, rendered = receipt(), rendered_here()
    pinned = {x.split(" ", 1)[1].rsplit("=", 1)[0] for x in read("pins").splitlines() if x}
    counted, bad, seen = [], [], set()
    for key, role, d, base in re.findall(r"^  (\S+) +\[(\S+) *\] (.+?)( <- [0-9a-f]+)?$",
                                         read("adopt"), re.M):
        if key == "not-installed":
            continue
        was = old.get(d)
        seen.add(d)
        # adopt prints a fork's key as `forked` whatever it measured, and a base only when it has one
        if key != "unattributed" and not (key == "forked" and not base):
            if was is None:
                print(f"FLAG {d}: new to the receipt, measured {key}")
            continue
        if d in rendered and d not in pinned and rendered[d] in ran_ok():
            why = ("its template does not hold gov's bytes at this vintage, a fork update does not "
                   "write, so the regenerate rendered the fork. Carry gov's diff into it, then run "
                   "blocks 2 and 3 again")
        elif was is None:
            why = "new to the receipt, so nothing ever recorded a base for it"
        elif was.get("evidence") == "unattributed":
            why = "it was unattributed before this migration"
        elif d in rendered and d not in pinned:
            why = "its kit did not regenerate it in step 1, so no vintage is claimed for its bytes"
        elif not was.get("commit"):
            why = "it recorded no base before, and adopt now says so"
        else:
            bad.append(d)
            continue
        counted.append(d)
        print(f"FLAG {d}: unattributed, because {why}")
    for d in sorted(set(old) - seen):
        if old[d].get("role") not in BLOCK_ROLES:
            print(f"FLAG {d}: the receipt rows it and the re-adopt does not measure it as "
                  "installed, so block 3 drops its row")
    for d in bad:
        print(f"STOP: the receipt recorded a base for {d}, and the re-adopt cannot attribute it")
    print(f"the re-adopt leaves {len(counted)} row(s) unattributed, and the next update withholds "
          "its stamp over exactly those, or re-stamps when there are none")
    sys.exit(1 if bad else 0)
elif mode == "restore":
    gov = sys.argv[3]
    with open(RECEIPT[0], encoding="utf-8") as fh:
        doc = json.load(fh)
    rows, bodies = {f.get("path"): f for f in doc.get("files", [])}, {}
    paths = re.findall(r"^govkit: '(.+?)' diverged and the three-way conflicts", read("update"), re.M)
    if not paths:
        stop("block 1's last update named no three-way conflict, so there is nothing to set aside.")
    for path in paths:  # every check before any write, so a STOP leaves the tree as it was
        row = rows.get(path, {})
        if not (row.get("commit") and row.get("source") and row.get("gov_oid")):
            stop(f"the receipt records no gov base for {path}, so there is no blob to restore it to.")
        if row.get("carry") == "relocate":
            stop(f"{path}'s row carries a relocate rung, so gov's blob at its base spells gov's "
                 "prefix and not this tree's. Resolve it by hand, the way update's order asks.")
        if git("ls-files", "-s", "--", path).stdout.split()[1:2] == [row["gov_oid"]]:
            stop(f"{path} already holds gov's blob at its recorded base, so this conflict is not a "
                 "local edit's. Resolve it the way update's order asks.")
        body = subprocess.run(["git", "-C", gov, "show", f"{row['commit']}:{row['source']}"],
                              capture_output=True)
        if body.returncode:
            stop(f"gov holds no {row['source']} at {row['commit'][:8]}.")
        bodies[path] = body.stdout
    for path, body in bodies.items():
        row, keep = rows[path], f"{g}/harness-migration-local-edits/{path}"
        os.makedirs(os.path.dirname(keep), exist_ok=True)
        with open(path, "rb") as fh, open(keep, "wb") as out:
            out.write(fh.read())
        with open(path, "wb") as fh:
            fh.write(body)
        if git("hash-object", "--", path).stdout.strip() != row["gov_oid"]:
            stop(f"{path} does not hash to its row's gov_oid once restored.")
        row["oid"], row["sha256"] = row["gov_oid"], hashlib.sha256(body).hexdigest()
        print(f"restored {path} to gov's blob at {row['commit'][:8]}, and set this tree's edit "
              f"aside at {keep}")
    with open(RECEIPT[0], "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(doc, indent=2) + "\n")
    with open(RECEIPT[1], "w", encoding="utf-8", newline="\n") as fh:
        fh.write("".join(f"{f['sha256']}  {f['path']}\n" for f in doc["files"] if "sha256" in f))
    with open(f"{g}/harness-migration-restored.z", "w", encoding="utf-8", newline="") as fh:
        fh.write("".join(p + "\0" for p in bodies))
PY
  # 0. The scope: this release's kits that this receipt claims. `update` adds each claimed kit that
  #    shares a version marker with one of them, and prints it.
  "$PY" "$G/harness-migration.py" "$G" scope "$RELEASE" || exit 1
  # 1. Move forward and re-render, then grade the harness this install holds. STOP unless update
  #    exits 0 with no conflict, the review harness's regenerate exited 0, and the harness is green.
  GOVKIT_RERENDER=1 "$PY" "$GOV/$GK" update --target . --write \
    --kits "$(cat "$G/harness-migration-kits.txt")" > "$G/harness-migration-update.txt"
  u=$?; echo "update exit $u" >> "$G/harness-migration-update.txt"; cat "$G/harness-migration-update.txt"
  #    A tree a flag-off pull already moved leaves update nothing to act on in review-harness, so
  #    update ran no regenerate there. Run the kit's declared regenerate argv the same way.
  : > "$G/harness-migration-regen.txt"
  if [ "$u" = 0 ] && ! grep -qF '  ran review-harness: ' "$G/harness-migration-update.txt"; then
    { bash "$KIT/check-protocol-parity.test.sh" --render --tracked-only 2>&1
      echo "  ran review-harness: bash $KIT/check-protocol-parity.test.sh --render --tracked-only -> exit $?"
    } > "$G/harness-migration-regen.txt"; cat "$G/harness-migration-regen.txt"
  fi
  bash "$KIT/check-protocol-parity.test.sh" --tracked-only > "$G/harness-migration-parity.txt" 2>&1
  echo "parity exit $?" >> "$G/harness-migration-parity.txt"; cat "$G/harness-migration-parity.txt"
  "$PY" "$GOV/$GK" plan --target . > "$G/harness-migration-plan.txt" \
    || { echo "STOP: plan failed."; exit 1; }
  "$PY" "$G/harness-migration.py" "$G" step1 || exit 1
  # 2. Commit update's own writes with the receipt that records them, and nothing the regenerate
  #    wrote: the renders stay unstaged until block 3 rows them `rendered`.
  git add -- .governance/install.json .governance/install.sums
  git diff --cached --quiet || git commit -q -m "govkit update: review-harness 1.8" ${TRAILER:+-m "$TRAILER"} \
    || { echo "STOP: that commit was refused."; exit 1; }
  echo "$V" > "$G/harness-migration-moved-to.txt" )
```

<!-- harness-migration 2 -->
```bash
( export PYTHONUTF8=1; G=$(git rev-parse --git-dir)
  rm -f "$G/harness-migration-ready" "$G/harness-migration-stamp.txt"
  V=$(cat "$G/harness-migration-moved-to.txt" 2>/dev/null) || { echo "STOP: block 1 has not finished clean."; exit 1; }
  [ "$(git -C "$GOV" rev-parse HEAD)" = "$V" ] \
    || { echo "STOP: GOV is not at $V, the vintage block 1 moved this tree to, so step 1's log says nothing about it."; exit 1; }
  GK=$(git -C "$GOV" ls-files -- '*govkit.py' | grep -E '(^|/)govkit[.]py$')   # gov's deployer, by its own file
  [ "$(printf '%s\n' "$GK" | grep -c .)" = 1 ] || { echo "STOP: GOV does not track exactly one govkit.py, so its deployer cannot be located."; exit 1; }
  # 3. Derive the pins from the plan at this vintage. 4. Run the re-adopt READ-ONLY and check it.
  #    Nothing here writes to the tree, so this block can be run again after you fix a STOP.
  "$PY" "$GOV/$GK" plan --target . > "$G/harness-migration-plan.txt" \
    || { echo "STOP: plan failed."; exit 1; }
  "$PY" "$G/harness-migration.py" "$G" pins "$V" "$GOV" || exit 1
  "$PY" "$GOV/$GK" adopt --target . --re-adopt $(cat "$G/harness-migration-pins.txt") \
    > "$G/harness-migration-adopt.txt"; rc=$?; cat "$G/harness-migration-adopt.txt"
  [ "$rc" = 0 ] || { echo "STOP: the read-only re-adopt refused."; exit 1; }
  "$PY" "$G/harness-migration.py" "$G" check || exit 1
  echo "$V $(git hash-object .governance/install.json)" > "$G/harness-migration-stamp.txt"
  touch "$G/harness-migration-ready" )
```

Read every `FLAG` line blocks 1 and 2 printed before you run block 3. Each names its reason, and the
paragraphs after block 3 say why each reason is expected.

<!-- harness-migration 3 -->
```bash
( export PYTHONUTF8=1; G=$(git rev-parse --git-dir); PINS=$(cat "$G/harness-migration-pins.txt" 2>/dev/null)
  [ -f "$G/harness-migration-ready" ] || { echo "STOP: block 2 has not finished clean since the last block 3."; exit 1; }
  [ "$(cat "$G/harness-migration-stamp.txt")" = "$(git -C "$GOV" rev-parse HEAD) $(git hash-object .governance/install.json)" ] \
    || { echo "STOP: GOV or the receipt moved after block 2 derived these pins. Run block 2 again."; exit 1; }
  GK=$(git -C "$GOV" ls-files -- '*govkit.py' | grep -E '(^|/)govkit[.]py$')   # gov's deployer, by its own file
  [ "$(printf '%s\n' "$GK" | grep -c .)" = 1 ] || { echo "STOP: GOV does not track exactly one govkit.py, so its deployer cannot be located."; exit 1; }
  # 5. Re-row, then commit the re-rendered files with the receipt that now rows them `rendered`.
  "$PY" "$GOV/$GK" adopt --target . --re-adopt $PINS --write || { echo "STOP: adopt refused."; exit 1; }
  git add -- .governance/install.json .governance/install.sums
  [ ! -s "$G/harness-migration-renders.z" ] \
    || git add --pathspec-from-file="$G/harness-migration-renders.z" --pathspec-file-nul
  git diff --cached --quiet || git commit -q -m "govkit adopt --re-adopt: the build harness is rendered" ${TRAILER:+-m "$TRAILER"} \
    || { echo "STOP: that commit was refused. Unstage it with git reset -q, then run blocks 2 and 3 again."; exit 1; }
  # 6. Re-adopt once more. Step 5 read each render's identity from the index before the render was
  #    staged, and this run reads the commit that holds it. A STOP from here on is recovered by
  #    running block 2 again and then this block, whose commits are skipped when nothing is staged.
  "$PY" "$GOV/$GK" adopt --target . --re-adopt $PINS --write || { echo "STOP: adopt refused."; exit 1; }
  git add -- .governance/install.json .governance/install.sums
  git diff --cached --quiet || git commit -q -m "govkit adopt --re-adopt: record the committed renders" ${TRAILER:+-m "$TRAILER"} \
    || { echo "STOP: that commit was refused. Unstage it with git reset -q, then run blocks 2 and 3 again."; exit 1; }
  # These pins describe this receipt at this vintage and no later one, so they go with the migration.
  rm -f "$G/harness-migration-ready" "$G/harness-migration-pins.txt" "$G/harness-migration-stamp.txt" )
```

**Why the re-adopt.** It is the only verb that re-reads a row's role from the descriptor, and it
re-measures EVERY row, not just this one.

**Why step 1 stops on update's exit code, and not on the parity check.** When the three-way merge
conflicts on a file, `update` leaves that row untouched at its old commit, writes an order under
`.governance/outbox/` and exits 1. It also holds that row's whole kit back: every other write the
run made for the kit is rolled back and its regenerate is declined (DEPL-aHalvedInstall-4), so the
kit stays one vintage behind rather than landing half new. Carried on, block 3 would record the
harness as current at a vintage the target does not hold. Any STOP in block 1 leaves update's writes in the tree uncommitted, and `update` refuses to
run over dirty paths it claims. **So the remedy runs in one order.** Return the tree to HEAD with
`git reset -q --hard HEAD` FIRST. Then resolve what update's order names, commit the resolution,
and run block 1 again. The reset discards everything uncommitted, so a resolution made before it
is lost: the STOP text once put the resolution first, and NicoCares lost one that way. The order
under `.governance/outbox/` is untracked, and the reset leaves it where it is.

A conflict comes from a local edit on a row that records a base, the harness's or any other file's.
The restore block below resolves it by setting the edit aside: it restores every file block 1's
last `update` named as conflicting to its row's `gov_oid`, which is gov's blob at the row's
`commit`, and commits that. It judges whether the file holds a local edit by its INDEX blob, never
by the row's `oid`, because a receipt `apply` wrote records gov's blob there whatever the tree did
to the file since, while in a receipt `adopt` measured `oid` is your edited bytes, so restoring to
it would recreate the conflict. It refuses a row that carries a `relocate` rung, because gov's
blob at its base spells gov's prefix and not yours; resolve that one by hand. It reads gov's bytes with `git -C "$GOV" show <commit>:<source>`,
saves each edit under `harness-migration-local-edits/` in the git directory, and sets each row's
`oid` to the restored blob in the same commit, which is what a commit-time receipt check needs.
Then run block 1 again, which merges gov's change over the restored file. Carry each edit back
after block 3, the way the paragraph on local edits below carries the harness's into the template.

<!-- harness-migration restore -->
```bash
( export PYTHONUTF8=1; G=$(git rev-parse --git-dir)
  [ -f "$G/harness-migration.py" ] || { echo "STOP: run block 1 first, which writes the program this block runs."; exit 1; }
  [ -z "$(git status --porcelain --untracked-files=no)" ] || { echo "STOP: return the tree to HEAD first."; exit 1; }
  "$PY" "$G/harness-migration.py" "$G" restore "$GOV" || exit 1
  git add --pathspec-from-file="$G/harness-migration-restored.z" --pathspec-file-nul
  git add -- .governance/install.json .governance/install.sums
  git commit -q -m "set each conflicted file's local edit aside: it holds gov's blob at its recorded base" ${TRAILER:+-m "$TRAILER"} \
    || { echo "STOP: that commit was refused."; exit 1; } )
```

**Why block 1 commits only what `update` staged.** Until block 3 the receipt still rows the harness
as an engine file. A commit-time check that compares staged engine blobs with the receipt therefore
reds the re-rendered harness, and the re-adopt that would clear that refuses a staged tree. So step
2 commits update's own writes with the receipt that records them, which passes such a check, and
block 3 stages the renders once their rows are `rendered`. It stages them by name, from the list
step 1 recorded, and that list holds only tracked destinations the plan renders that a regenerate
modified. A file step 1 CREATED is flagged and never staged, because nothing rows it. Anything else
a regenerate did to a tracked file, a deletion included, is restored to what `update` left and
flagged. Staged, such a change would land under the renders' commit subject, and a deleted row the
receipt still pins makes block 3's second re-adopt refuse after that commit has landed. Once step 2
has committed, block 1 is done: its regenerated files stay unstaged, and `update` would refuse them
as dirty. Block 2 writes nothing to the tree, so run it again as often as a STOP needs. Block 2 and
block 3 each refuse a GOV that has moved since block 1, because step 1's log, which says which kits
regenerated, describes that vintage and no other.

**Why these pins, and where each one comes from.**

- Every tracked row that records a `commit`, and that the plan at this vintage still resolves, is
  pinned to it. Unpinned, a row carrying a local edit matches no gov vintage and comes back
  `unattributed`, which loses the base its three-way merge needs. A row the plan no longer resolves
  is not measured, and `adopt` refuses a pin on it.
- A render never equals its template, so it comes back `unattributed` too unless it is pinned. A
  rendered destination is pinned to the vintage you moved to only when its kit's regenerate ran at
  exit 0 in step 1 AND the template it renders from holds gov's blob at that vintage, because only
  then do its bytes come from that vintage. `update` writes no fork, so a template this tree forked
  keeps its own bytes, and a regenerate over it renders the fork: inCMS core's unattended Skill was
  pinned at the new vintage while its template was a 1.19 fork. The template for each render comes
  from gov's own descriptors, `include` against `to`, and its copy here from the receipt row whose
  `source` names it.
- The rendered destinations come from `plan` at that vintage, never from the receipt. A receipt
  `adopt` bootstrapped rows only what was tracked when it ran, so a destination tracked since then
  is one the receipt never names, while `adopt` measures every destination the plan and the index
  share.
- A render whose kit declined its regenerate keeps the bytes of the vintage it was rendered at, so
  it stays unpinned. Pinned to the new vintage, it would record stale bytes as current, and the
  next update would grade it `patched` rather than `re-rendered`. Pinning it to the receipt's old
  stamp is true only when that stamp is the vintage it was rendered at, which a flag-off update can
  break, so that is an assertion you make by hand and never a default.
- A rendered destination is never pinned to a recorded commit. After a conflicted step 1 that
  commit predates the template, and `adopt` refuses a pin naming a base gov does not hold.
- Block rows (`merged`, `attributes`) are left to `adopt`, which re-synthesizes them and prints no
  row for them. Every other role that records a `commit` is pinned to it, `project-owned` and
  `generated` included. `adopt` measures those with the same walk as an engine row, so an edited
  one would come back `unattributed` without its pin, and the check would stop on it. The pins and
  the check read one list of the roles left to `adopt`, so the two cannot disagree about a row.

**What block 2's check reports.** It flags every row new to the receipt, pinned or not, because
nothing recorded a base for it before. It flags every row the re-adopt leaves `unattributed`, with
one of five reasons: a render regenerated from a forked template, new to the receipt, unattributed
before, a render its kit did not regenerate, or a row that recorded no base before. The first is
checked first, because it is the one that asks you to do something. A `forked` row counts as
unattributed when `adopt` prints it with no base, because `adopt` prints a fork's key as `forked`
whatever it measured. The check also
flags every row the receipt holds that the re-adopt does not measure as installed, because block 3
drops that row. It STOPs on a row the receipt recorded a base for that the re-adopt cannot
attribute, because the migration would have made that row worse. Its last line counts the
unattributed rows. `adopt` re-measures only the kits `.governance/deploy.toml` names in `kits`, so
check that list covers every kit the receipt claims first. The pin list is split on whitespace, so
a path holding a space needs its flags passed by hand.

**A local edit to the old harness does not survive step 1.** The re-render overwrites the harness
with the template's render. Carry the edit into `<kit>/unattended-build.template.js` after block 3,
re-run `bash <kit>/check-protocol-parity.test.sh --render`, commit the template and its render, then
run blocks 2 and 3 again, which record the template's delta. A target whose pre-commit compares
staged engine blobs with its receipt refuses that commit, as it refuses any local edit to an engine
file, and that is its own check's rule rather than this migration's.

**A forked kit file takes gov's diff by hand, after block 3.** `update` writes no row it cannot
attribute to a gov vintage. It says how many with "matched no gov vintage at adoption, so there is
no base to write against and none was written", and block 2 flags each one "unattributed before".
A kit file you forked therefore keeps its old bytes through this migration, whatever gov changed in
it. inCMS core held seven unattended forks. For each fork in a kit in scope, carry gov's diff from
the receipt's old `gov_commit` to the vintage you moved to by hand, after block 3 has landed. Then
run the kit's regenerate by hand where the fork is a template, so its render follows it: the review
harness's is `bash "$KIT/check-protocol-parity.test.sh" --render --tracked-only`. Commit the forks
and their renders, then run blocks 2 and 3 again. A fork the carry leaves as gov's bytes then
measures vintage-matched, and a render whose template is now gov's is pinned, which block 2 had
flagged "its template does not hold gov's bytes" and left unpinned. After block 3, and not before,
because block 1 runs from a clean tree and names the forks itself. A target whose pre-commit
compares staged engine blobs with its receipt refuses the carry's commit, and `adopt` refuses the
staged tree that would re-measure it, which inCMS core records as `ABL-dMuffledSentinel-3`. Core
committed its carry in a throwaway `--shared` clone, ran blocks 2 and 3 there, and brought the
receipt back.

**Done looks like this.** The receipt rows the harness `rendered` with `evidence: "pinned"`, and
every row blocks 1 and 2 did not flag keeps the attribution it had. The next `update --write` writes
nothing to the harness. It either re-stamps, or it withholds the stamp over exactly the rows block
2's last line counted, and says how many. That withheld stamp is the migration's end state, not a
fault in it. The message names `adopt --re-adopt --pin <path>=<rev> --write`, and that IS the form to
run. **Do not answer it by dropping the `--pin`.** The bare `--re-adopt --write` is the unpinned
re-adopt: it drops the harness's `pinned` evidence and every edited row's base, and it re-walks the
same bytes to the same answer. Re-running the migration does not clear the message either, because it
measures the same rows the same way. Pin the rows it counted, or live with the withheld stamp; there
is no override, and `DEPL-cMendedVintage-4` retired the one there used to be, because its only
effect was to advance the base those rows must be attributed FROM. Every row of a kit outside the
scope keeps its base, and the re-adopt stamps each
row with its kit's version at the vintage its bytes come from, so `update`'s per-kit delta still
reads that kit behind rather than `level`. Before govkit's re-adopt did that, NicoCares' re-adopt
stamped memory-tree's rows 2.69 over bytes at 2.68. Blocks 2 and 3 are run again only to recover
from a STOP inside the migration, or after carrying a fork, at the vintage block 1 moved to. Block
3 deletes its pins when it finishes, and blocks 2 and 3 refuse a
GOV that has moved since block 1, because pins derived at one vintage and replayed after a later
update would rewind every row that update moved. Having the message name the pinned form is
`DEPL-dPolishedVitrine-1`'s, and so is `update` learning to move a role itself, which retires this
section.

The govkit selftest's `[-PV]` arms cut these blocks out of this file and run them on every
self-test run, so the text you copy is the text that was tested. They run on fixtures `apply`
installed and on ones `adopt` bootstrapped, through inCMS core's two commit-time hooks: a pre-commit
holding its receipt check and the arm of its memory hygiene that refuses a `memory/` file a commit
adds, and a `commit-msg` rule that wants an attribution line. The fixtures carry a row unattributed
before the migration, an edited `project-owned` row, a fork `adopt` cannot attribute, a kit that
declines its regenerate, a kit whose regenerate deletes and edits tracked files, two destinations
the receipt never rowed, a flag-off pull taken first, a conflicting harness edit, a conflict on a
file that is not the harness, a kit outside the release that ships a seed and moves its version,
two kits whose version markers ride in another kit's files, a forked template carried after block
3, and a later update after Done. The blocks run with Python's UTF-8 mode off, so a node that
exports it cannot hide an encoding dependency.

### The hooks ship ONE copy each — migrating a tree that has two

Before `TOOL-dRetiredFork-14`, the agent limit hook and `scratch-guard.js` installed to both
`{prefix}/hooks/` and `.claude/hooks/`, and the wired command named the second. Only the first ships
now. A tree adopted before that change has two copies and a command pointing at the one that is no
longer maintained.

**The order is the whole instruction.** Move the wired command to the surviving copy, THEN withdraw
the second. Reversed, the hook is unwired for the window between, and an unwired agent-cap is a
security guard that is silently off:

```bash
python <prefix>/settings-merge.py                                            # repaths agent-cap
python <prefix>/settings-merge.py --fragment <prefix>/hooks/scratch-guard.fragment.json
bash <prefix>/check-wiring.sh --check                                        # confirm before step 2
govkit update --write-withdrawals                                         # only now
```

Each `settings-merge.py` line refreshes that one kit's pack and keeps every other kit's, so the two
calls leave the rest of `.claude/hook-packs.json` as it was.

`check-wiring.sh` REPORTS a legacy copy instead of failing on it, precisely so this two-step is
possible: a tree mid-migration is told what remains, not blocked from finishing.

Whatever your `<prefix>` is, nothing above changes — the fragments declare their hook path with
a `{kit}` token and both the writer and the checker expand it against the fragment's own location.

- Codebase-map engine files (`map_lib.py`, `gen_map.py`, `map_diff.py`, `house_index.py`, the two
  templates, `selftest.py`, `adopt-codebase-map.sh`) are identical across repos — update by
  overwriting from `<gov-repo>` wholesale; NEVER overwrite the project-owned
  `<kit>/map_extractors.py` or `.codebase-map.conf`.
  When an overwrite first introduces the graced `## Reuse affordance` check, run
  `python <kit>/gen_map.py --seed-affordance-baseline` ONCE (or re-run the adopter) and
  commit `<MAP_ROOT>/affordance-exempt.txt` in the same landing — that seed graces the existing
  dossiers so the new check does not retro-red them (it is a no-op once the file is present).
  Any overwrite that moves `KIT_CODEBASE_MAP_VERSION` also owes one `python <kit>/gen_map.py
  --write` in the same landing: the version rides `inventories.json`, `MAP.md` and `symbols.json`
  as `codebase-map@<v>`, and the freshness gate byte-compares them. **1.0 → 1.1** is such a bump.
  It also frees a prefixed install: if the repo carried a `CODEBASE_MAP_ROOT` workaround (an env
  export, or an `os.environ.setdefault` in `map_extractors.py`) to correct the old grandparent
  rule, delete it — the resolver now agrees with it, and a stale override outlives the tree it
  named. An installed `<GATE_FILE>` is project-owned and is NOT overwritten by this rule, so it
  keeps its old kit-dir walk until you re-copy the template; that is safe at a root install and
  required before moving the kit under a prefix.

- **memory-recall is three maintenance classes, not one** — `union.py` is a byte-identical upstream
  copy (its sha prefix is pinned in `verbatim.json` and gated by the kit selftest): overwrite it
  wholesale. `bench.py` is pinned the same way and is NOT a wholesale overwrite any more — it
  carries one deliberate delta (`TOOL-dTracedLattice-7`, `run_rm3` made hash-seed-independent), so
  overwriting it reverts that fix and the pin goes green over the revert. `extract.py`, `query.py`
  and `recall-opened.js` are FORKS — each carries a header naming the upstream path and sha it was
  taken from, so a re-pull is a three-way merge, not archaeology. Gov ships all three as `engine`
  since TOOL-aRepatriatedFork-36, so an adopter runs them verbatim. `recall_conf.py`, `selftest.py`, `SKILL.template.md`, `adopt-memory-recall.sh` and the
  fragment are this kit's own. Never overwrite the RENDERED `.claude/skills/memory-recall/SKILL.md` by
  hand — re-run `--scaffold`, which is what `--check` grades. After any `FAMILIES`/`MEMORY_ROOT` edit,
  re-run `--scaffold`; the cache invalidates itself on the resolved conf, so no manual purge is needed.

- **Precedence on any conflict:** `CLAUDE.md` > manifest > skill — follow the winner, fix the loser.
- **Pull upstream improvements:** the charter's row in `.governance/instructions.lock` carries the template's `vN.N`. `govkit update`
  refreshes the engine, its declarations and the template the `playbook-render` kit lands beside the
  engine, and re-renders the region from it (unless GOVKIT_RERENDER=0), so a new template version
  arrives with the update. A copy seeded earlier at `playbook_path` is no input of the render. The manifest
  carries its own `kickoff-manifest: vN.N`. The `memory-tree/` scripts are identical across repos —
  copy the newer versions in wholesale.
  **v4.1 (2026-10-09), the first v4 release, REPLACES the charter's shape:** sections §0 to §16 are gone. Section 1 is
  one-line practices, each with a handle such as `[gate]`; section 2 is the adopter's
  `[charter] adopter_rules`; section 3 is generated. Every v3.5 rule's destination is the ledger in
  `memory/builds/aDistilledCharter/` in gov. Cite a rule by its handle or by the guide or gate that
  owns it, never by a section number. Take the fleet's node tags per §2 "Nodes". Snapshot of the
  prior release: `memory/archive/coding-governance-agents.template-v-3-5.md`.
  **v2.7 (2026-08-11) DELETES text you may already hold:** companion §1's unattended block is now a
  single pointer at `<MEMORY_ROOT>/guides/UNATTENDED-PROTOCOL.md`, and §8's restatement of the §1
  landing rule is a pointer too. Both were paraphrases of documents the kits install; re-pull §8 and
  the companion together, and delete rather than merge — a kept paraphrase is the drift the collapse
  removed.
  **v2.6 (2026-08-10) moves a rule you may already hold:** §1's Landing bullet and §8's commit bullet
  now accept a committed standing mandate in place of the explicit ask, and the kickoff-manifest
  merge exception left §1 for the new companion §1. Re-pull §1, §8 and the companion in lockstep, and
  read §2's "The two blocks that are not about a kit" plus `drop_blocks` in the target's
  `deploy.toml` first — that is where the conditional-sections row went — because the mandate clauses are keyed on
  adopting `unattended/`, and a repo that keeps them without that kit is carrying a rule nothing can
  make true. Snapshot of the prior release: `memory/archive/parallel-coding-governance.template-v-2-5.md`.
- **`manifest-check.sh` is engine-identical** across repos — overwrite wholesale from `<gov>` (this also
  delivers the version-WARN constant that flags out-of-date manifest bodies). The `manifest-audit`
  block and the manifest BODY are project-owned — never overwritten by kit updates.
- **Stall review (rides this same Maintenance cadence):** at each kit re-pull, the owner compares the
  manifest's BODY-change commits (diffs touching more than the `last-audit` line) against watch-commit
  volume and elapsed time — **≥10 watch-pathspec commits or ≥3 months with zero body growth = the
  manifest is stalling**; that is the trigger for reconsidering heavier accretion tooling (mining the
  build records). Kickoff delta lines are supporting color, not the data source — squash merges and
  chat don't preserve them.
- **memory-tree kit updates** never carry project data (no brand gate, no migrations) — those stay in the
  project. Safe to overwrite `memory-tree/*.sh` + `HYGIENE.template.md` from `<gov>`.
