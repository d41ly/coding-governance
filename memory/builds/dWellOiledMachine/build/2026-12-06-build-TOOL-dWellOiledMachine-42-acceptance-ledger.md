# TOOL-dWellOiledMachine-42 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-42
**Caused-by:** TOOL-dWellOiledMachine-42

No merge bar and no self-test suite ran in this pass. AC3 was observed in a scratch world under `%TEMP%` (`u42m*`):
a bare remote and one clone with `RUN_CLAIMS` on, session `u42-s1` on fleet tag `a` with its machine binding, the
kits resolved from this tree. AC4 over planted adopter trees under `%TEMP%` (`u42s*`). AC6 by `grep` over the page.
The renders were re-run through their own renderers. On node a (win32), base `354f2494`, 2026-12-15.

Folded by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority:

- S1 and §8 F1 retire the `handoff` workflow row as `gov-session`'s one role. At this base the row lists
  `gov-prompt-writer` too, whose `workflow:` is `handoff` (TOOL-dBoundRoles-1), so retiring the row would orphan
  the prompt writer. The row stays with `gov-prompt-writer` alone; AC1's "no `handoff` workflow row" reads as "no
  `gov-session` in the `handoff` row".
- S1 and Files touched: the house seed `tools/roles/house/gov-session.md` is gone at this base, moved into
  `tools/roles/instructions.toml` by `roles/house-overlays-to-instructions`; that file's `role.gov-session` scope
  entry is what retires. Five more tracked files named the role and were re-pointed or re-rendered:
  `tools/roles/instructions.toml`, `tools/memory-tree/HYGIENE.template.md` and `memory/HYGIENE.md` (by
  `record_kinds.py --write` and `adopt-memory-tree.sh --render`), `help/reference/drive.md` (by
  `render_playbook.py --reference`) and `.governance/install.json`, its receipt row dropped. `AGENTS.md`'s render
  rewrites its provenance line in `.governance/instructions.lock` too.
- S1's two `[[drive]]` rows are re-pointed, not dropped: `start · main` frames an `intake` message through the
  prompt writer (S4), and `handoff · main` runs `handoff.py send` (S3).
- S5: the step program is `tools/govkit/steps/gov_session.py`, beside the roles kit's other steps, declared in
  `tools/roles/kit.toml`. Its house-seed half has nothing to act on, since the house step runs first and removes
  every house text file; an adopter's edited seed is by then the overlay unit `repo.house.gov-session`, which the
  up keeps and names, `upgrade — kept repo.house.gov-session: edited by the adopter` (§8 F3). The up removes the
  role file an update leaves and the role's row of `.claude/roles.json`, written in `render_agents.py`'s form, so
  `needs-target = false` holds. `surfaces` names the six members the step gate's readers lose with the role,
  derived by calling each class reader over the tree before and after the change: `agent:gov-session`,
  `role:role.gov-session`, `file:` and `installable:{prefix}/roles/agents/gov-session.agent.md`,
  `drive:drive.start.gov-session` and `drive:drive.handoff.gov-session`; the spec's `workflow:handoff` and
  `file:roles/house/gov-session.md` do not vanish here.
- S3: `--input` names a file whose text the body carries, under a `<name>:` line, never a `###` heading, because
  the receiving render hands the body as the typed input `question`, whose heading lines it refuses. A `node:` or
  `project` recipient is refused by `send` itself (§8 F4); any other `--to` goes to the mailbox, which refuses
  `b` with its own line.
- AC3 names the builds `fx` and `gy`; the slug grammar refuses a two-letter slug, so the world's are `fxSend`
  and `gySend`. The render half ran in this tree with the build `dWellOiledMachine` and its build brief as
  `--input prompt`, since a render names a brief.
- AC1's `git grep` cannot print nothing: the step's id, its `surfaces`, its program and the page's upgrade note
  name the role by the spec's own design, `Gov-Session` in `tools/runtime/commit_keys.py` and `help/runtime.md`
  is a commit trailer, `.governance/steps/roles/house-overlays-to-instructions.before.json` is a frozen snapshot,
  and `tools/roles/render_agents.py`'s `unagent-marked-stop` case types `gov-session` as a planted agent type,
  left as written: with no such role the return check still prints nothing for it, so the case holds, its
  subject now a type the catalogue lacks rather than an `agent: false` one.
- The help page spells the two commands as `handoff.py send` and `unit_holder.py offer` without a leading
  `python`, as the page spells `handoff.py render ... --for`, so the docs leg's command test owes no new usage row.

Owed to the close: AC1's `check_roles.py`, AC2's `render_agents.py --check` and the re-pointed hook tests, AC5's
`check-dead-paths.sh --list`, and §7's legs and `New arm:` lines. `tools/roles/kit.toml`'s two `surfaces` lines
naming `gov-session.agent.md` are dead-path hits by design, as the reviewer merge's were, and owe a
`dead-path-waivers` row each.

**Evidences:** TOOL-dWellOiledMachine-42
- AC1 — owed: `python check_roles.py` over the tree, a gate leg, is the close's. Its `--write`, run here to render
  the README's catalogue region, graded 12 roles with no `gov-session` and printed one defect, an R2 line naming
  `role-row-schema.toml`'s missing `hardware` row, which this pass does not touch. `git grep -n gov-session --
  ':!memory'` prints only the lines the fold above names.
- AC2 — owed: `python render_agents.py --check` is the close's. `render_agents.py --write` wrote
  `.claude/roles.json` with no `gov-session` key and then printed it unchanged, and the re-pointed hook tests
  and the adopter test plant `gov-fx-off`.
- AC3 — `handoff — sent · intake`: `handoff.py send --to build:gySend --build fxSend --for gov-researcher --input
  question=q.md` exited 0 printing `handoff — sent · intake · <id> · build:gySend`; `--mail read build:gySend
  --local` listed one open `intake` row to `build:gySend`, subject the question's first line, and the message
  body read `for: gov-researcher`, then `question:` and the question. `handoff.py render --role
  gov-prompt-writer --build dWellOiledMachine --for gov-researcher --input question=<that body>` exited 0 with
  the body under its task and the researcher's `input:work-order`. `send --to b` exited 2 printing `mail —
  refused · recipient b: a recipient is build:<slug>, unit:<id>, node:<fleet tag> or project`; `send --unit
  TOOL-fxSend-2` exited 1 printing `handoff — refused · a unit is offered: unit_holder.py offer fxSend
  TOOL-fxSend-2 --to <target>`.
- AC4 — `python gov_session.py up` over a planted tree holding the role file and an index naming the role exited
  0, the file gone and the index naming no `gov-session`; the `witness` exited 1 before and 0 after; a second up
  exited 0 writing nothing; `down` restored every file byte-identical and removed the image. With an overlay
  unit `repo.house.gov-session` the up printed `upgrade — kept repo.house.gov-session: edited by the adopter`
  and left it. The up's index equals this tree's own `render_agents.py --write` output.
- AC5 — owed: `bash check-dead-paths.sh --list` reads a committed deletion, so it is the close's; the needle
  `tools/roles/agents/gov-session.agent.md` is a basename git tracked and no longer tracks once this commit lands.
- AC6 — `grep -n "handoff.py send"` over `help/roles.md` printed the section "How work passes to another
  session", which names the message route, the offer route and the prompt writer's work order.
