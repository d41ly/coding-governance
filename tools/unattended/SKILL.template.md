---
name: unattended
description: Start, resume, or close a run that will merge and push with NO owner turn between start and finish. Use when the owner wants a committed build carried to landing unattended, when a previous unattended run needs resuming after compaction or process death, or when one needs closing. Do NOT use for ordinary work where the explicit ask before a merge and a push still applies — that is the default, and this skill is the narrow exception to it.
---
<!-- gov:kit unattended@1.165 -->
[.claude/skills/unattended/SKILL.md · Level 4 · A Skill, followed when its trigger holds; yields to levels 0 to 3]

# Unattended runs

The contract is `{{MEMORY_ROOT}}/guides/UNATTENDED-PROTOCOL.md` with
`{{MEMORY_ROOT}}/guides/UNATTENDED-VERBS.md`. This Skill is a ROUTER: pick a path below, then follow
its steps in that verbs file's section `The paths, in order`, which wins any difference. Every
`unattended.sh` here is `bash {{KIT_DIR}}/unattended.sh`.

## Before any path — schedule the idle-wake NOW

First act, before orienting: `{{KEEPALIVE_CREATE}}` at {{KEEPALIVE_INTERVAL}}; keep the id. Each tick
runs `unattended.sh --wake <slug> --keepalive-id <id>`. `HEALTHY` ends the turn. `FULL` runs
`unattended.sh --resume <slug> --keepalive-id <id>`, then `unattended.sh --audit <slug>`. A
background task's starter runs `unattended.sh --register-task <slug> --task <name> --heartbeat <path>`,
later `unattended.sh --release-task <slug> --task <name>`. Readers share
`unattended.sh --liveness <slug>`. A run that never starts still reaps it.

## Which path

A value mixing a slug and ids is refused before any verb.

| You were handed | Path | Declares |
|---|---|---|
| a build folder naming its units, or carrying `asks:` | Start a run | `slug` |
| prose or a prompt file, as `{{AUTH_PARAM}} <value>`, no build folder | Start a run from a PROMPT | `prompt` |
| an existing PLAYBOOK and a number of pieces | Start a PLAYBOOK run | `recipe` |
| a topic and no playbook, handed the same way | Author a PLAYBOOK | `prompt` |
| ids, a prompt naming ids, or a FILING HOME's slug | Ids go through the scaffold | nothing: the OWNER lands the README |

## Start a run

0. **Read `{{MEMORY_ROOT}}/guides/BUILD-METHOD.md` WHOLE, before anything else.** Each directive
   binding this run names a rule and the section of it stating the rule:

| Handle | What it names | Carrier | Scope | From |
|---|---|---|---|---|
| `minimal-prose` | the transcript rule under a mandate | M10 | all | D1 |
| `sub-specced` | one mechanism per spec, and sub-spec agreement | M2 | all | D2 |
| `forks-resolved` | when open questions are settled | M3 | all | D3 |
| `specs-reviewed` | the spec audit that precedes code, when the build or its project declares it | M4 | all | D4 |
| `reuse-first` | the recall and reuse obligation | M5 | all | D5 |
| `parallel-when-disjoint` | the parallelism obligation | M6 | all | D6 |
| `passes-committed` | the commit boundary | M6 | all | D8 |
| `diff-reviewed` | the closing review of the cumulative diff | M8 | all | D7 |
| `land-once-done` | when a build may land | M8 | all | D8 |
| `conflicts-reconciled` | merge-conflict disposition | M8 | all | D8 |
| `wrap-up-derived` | how the wrap-up is composed | M9 | all | D8 |
| `discoveries-adopted` | a beneficial discovery joins the running build, decided at once | M10 | all | D12 |
| `passes-harnessed` | M6's pass sequence, DRIVEN as one program per protocol section 12 | M6 | all | D13 |
| `researched` | the candidate search when no seam fits | M12 | all | D9 |
| `solution-tested` | testing candidates before the pick | M12 | all | D10 |
| `playbook-followed` | the pass loop and its regrounding rule | M7 | recipe | D11 |
| `pieces-recorded` | the wrap-up derivation, over the pieces | M9 | recipe | D11 |

   **`Scope`**: `all` binds every run; a mode binds only a run whose README declared that
   `authorized-by:` value, and waiving its handle on another mode's run is REFUSED.
1. The build folder authorizes at this project's anchor, `{{ANCHOR_SCOPE}}`; read it, it is the roster.
2. Only if a handle to waive was named: ONE `AskUserQuestion`, default-deny.
3. **Preflight:** `unattended.sh --preflight <slug> --keepalive-id <id>`, plus
   `--waive <handle> --reason "<why>"` per confirmed pair. Keep its spec-audit line. It refuses a carried branch.
4. Then `/session-kickoff`, if the project ships it — after preflight, never before.
5. A README carrying `asks:`: read `{{MEMORY_ROOT}}/guides/UNATTENDED-ASKS.md` whole first.
6. A pre-flip BASE is parked with `{{MEMORY_TREE_DIR}}/migrate_backlog.py --recipe`, never relocated.
7. **Then `run <slug>`**, `python {{TOOL_ROOT}}runtime/run.py <slug>`, once.

## Ids go through the scaffold

`unattended.sh --preflight "<the value>" --keepalive-id <id>` refuses and prints the
scaffold recipe: relay it to the owner verbatim, reap the keepalive, and stop.

## Start a run from a PROMPT

Only when the invocation carries `{{AUTH_PARAM}}`, and only under the `published` or `local` anchor; this
project declares `{{ANCHOR_SCOPE}}`.

1. **Orient from the prose**; RUN the orientation probes before step 3.
2. **Decide whether to ask, ONCE**: one `AskUserQuestion`, every gap in it; it confirms a brief that quotes the session.
3. **Dirty tree or carried branch? Use a fresh worktree.** Write the build folder, `{{MEMORY_ROOT}}/builds/<slug>/README.md`, with `authorized-by: prompt`, and the prompt record with its brief.
4. **Commit, then PUSH THE BRANCH.**
5. **Preflight**, as on the slug path.
6. **The kickoff hand-back**, at the slug path's step 4, then `run <slug>` as at its step 7.

## Start a PLAYBOOK run

For declared content; there is no machine half: an ordinary code build takes the
slug or the prompt path. Record each piece and the set:
`unattended.sh --record-piece <slug> --path <piece> --leg <name> --verdict PASS|FAIL|NA` and
`unattended.sh --record-set <slug> --leg <name> --verdict PASS`.

## Author a PLAYBOOK — creation, and owner-instructed amendment

The prompt path: write from `{{MEMORY_ROOT}}/guides/PLAYBOOK-TEMPLATE.md`, validate with
`bash {{KIT_DIR}}/check-playbook.sh`, and land it before the run that follows it.

## Produce pieces ATTENDED

Not a run: the record verbs, slug `-`, `--records-root <root>`.

## While it runs

- **A process not in the ledger is never killed** by name, age or spin rate: it is reported and left
  to a person. The one exception, the bar's own leftover, is `UNATTENDED-STOPS.md` §14's.
- No merge bar or self-test suite in a pass.
- An `owner question — asked live` line: ask the owner with `AskUserQuestion` now, never answer it.

```bash
unattended.sh --phase <slug> BUILDING --witness $(git rev-parse HEAD)
unattended.sh --park <slug> --item "<the question>" --reason "<why>" --pick "<resolution>"|--withheld <class>
unattended.sh --propose <slug> --item "<amendment>" --step "<step>" --reason "<why>"
unattended.sh --refused <slug> --item <item tag> --key <instance key> --reason "<why>"
unattended.sh --repaired <slug> --return <file>
unattended.sh --brief <slug> --unit <unit-id> --path <the brief file>
unattended.sh --rescope <slug> --act retire|supersede|add|defer --item <unit-id> --reason "<why>"
unattended.sh --dispatch <slug> --pass <unit-id> --writes <path> --writes <path>
unattended.sh --plan <slug> --paths
unattended.sh --check-specs <slug> <unit-id>...
unattended.sh --status <slug>
unattended.sh --restart-prompt <slug>
unattended.sh --claims  # RUN_CLAIMS on
unattended.sh --problems-for <item>
unattended.sh --fork-state <slug> <unit>#<F-id>
unattended.sh --lease acquire build <slug>
unattended.sh --quiesce <slug>
unattended.sh --unlease <slug>
unattended.sh --deploy record <slug> <sha>
unattended.sh --register problem <subject> <item> <file>
unattended.sh --mail read <slug> --open
unattended.sh --card-ref write <slug> --message <file>
unattended.sh --request <file>
unattended.sh --request-publish <key>
unattended.sh --request-draw <key> --cause <c> --item <i>
unattended.sh --entry-claim <slug> --request <key>
unattended.sh --request-consent <key>
unattended.sh --request-check <key>
unattended.sh --overlaps  # local
unattended.sh --path-tokens --files-touched HEAD <spec>
unattended.sh --beat <slug>
unattended.sh --feed check
unattended.sh --review <slug> --subject <id-or-slug> --verdict <verdict> --blockers <N>
unattended.sh --trigger <slug> --subject <s> --cause <cause> --pin <path>
unattended.sh --recommend <slug> --stage <s>
unattended.sh --fix-pass <slug> --unit <unit-id> --reds <N>
unattended.sh --pay-leg <slug> --leg "<leg name>"
unattended.sh --exhausted <slug>
unattended.sh --record-round <slug> --subject <s> --audited "<ids>" --blockers <N> --highs <N>
unattended.sh --record-round <slug> --owner-stop <path>
unattended.sh --chain-verdict <slug>
```

A pass commit's `Pass: <unit-id>` trailer is graded by `unattended.sh --check-commit "$1"`.

## Resume

The supervisor runs passes; `python {{TOOL_ROOT}}runtime/next.py <slug>`'s last `next —` line is your
step, then `unattended.sh --resume <slug> --keepalive-id <id>`. A take-over
reaps with `{{KEEPALIVE_DELETE}}` first.

## Close

`unattended.sh --phase <slug> VERIFYING --witness <sha>`, commit, then `unattended.sh --close <slug>`,
under `in-place` after `{{LANDER}} --prepare --slug <slug>` and
`unattended.sh --authorization <slug>`. Attest with `unattended.sh --attest <slug> --item keepalive-reaped|parked-decisions-surfaced`.

**TWO items have NO override: `authorization-reachable` and `pieces-complete`**: protocol §1.

**A `hold ·` line from `gates-green` is your next step, whatever its code.** The item prints one
when the bar ended for a reason that is not this run's to fix: `host-degraded` until `probe gate`
when the bar was killed at its backstop before it acquired the repository, `host-degraded` until
`probe host` when the runner exited HOST, and `inherited-red` until `probe gate` for an inherited red
the policy parks. Take it in this order: commit the staged records, which carry the `gates-run` fact
and any ask the item filed; push the branch; reap the keepalive; then run `--hold` with the code and
the condition the line names, its reason, and `--reaped <id>`. `--hold` refuses a dirty tree, and
under `ANCHOR_SCOPE=published` an unpublished tip, so it comes last. When that push fails as the
remote answers nothing, take the hold as `platform-unavailable` instead, accepted over an unpublished tip.

Other items: `unattended.sh --close <slug> --override <item> --reason "<why>"`.

## Record the run

`python {{TOOL_ROOT}}runlog/runlog.py record <slug> --write`, where that file exists.

## Land

Under `primary`, `{{LANDER}}`. Under `in-place`, the command `--close` printed last: `unattended.sh --deploy land <slug>`,
which takes the build's turn in the landing queue, or `{{LANDER}} --land --slug <slug>` where no loop kit resolves or
`RUN_CLAIMS` is off. Never with a hook-bypass flag.

## Mark it landed

After the lander returns:

```bash
unattended.sh --landed <slug>
unattended.sh --version
```

## If it cannot continue YET — hold it

`unattended.sh --hold <slug> --code <code> --until <cond> --reason "<why>" --reaped <id>`; the node tick launches the restart it records.

## Hand it off

Every fork outside the protocol's "What still waits for the owner" is yours to pick and list in the
wrap-up. Sound work whose landing is the owner's, or itself waits on that list:
`unattended.sh --handoff <slug> --code owner-landing|owner-decision --reason "<why>" --reaped <id>`,
never `--abort` (DISCARD). Once landed: `unattended.sh --settle <slug>`.

## If it cannot finish

`unattended.sh --abort <slug> --code <halt-code> --reason "<what stopped it>"`

## Reap

`{{KEEPALIVE_DELETE}}` the idle-wake before you finish, and attest `keepalive-reaped`.
[/.claude/skills/unattended/SKILL.md]
