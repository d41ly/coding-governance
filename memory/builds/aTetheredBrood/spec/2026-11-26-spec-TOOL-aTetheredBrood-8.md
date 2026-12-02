# TOOL-aTetheredBrood-8 — four repairs the builders reported: the Git Bash read survives SIGHUP, an already-ending target reads as gone, and two leg guards name what their arms read

**Status:** CLOSED · rev-1 · 2026-11-26 · node a · Tier-1 · base 3d6c1702 · streams tooling · order 4

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-26-build-TOOL-aTetheredBrood-8-1-acceptance-ledger.md](../build/2026-11-26-build-TOOL-aTetheredBrood-8-1-acceptance-ledger.md) | journal | — |
| [2026-11-26-build-TOOL-aTetheredBrood-8-red-fix-5.md](../build/2026-11-26-build-TOOL-aTetheredBrood-8-red-fix-5.md) | red-fix | — |
| [2026-11-26-build-TOOL-aTetheredBrood-8-widen-4.md](../build/2026-11-26-build-TOOL-aTetheredBrood-8-widen-4.md) | widen | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-8-1-spec-writer.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-8-1-spec-writer.md) | journal | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-8-2-builder.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-8-2-builder.md) | journal | — |
| [2026-11-26-prompt-TOOL-aTetheredBrood-8-brief.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-8-brief.md) | research | — |
| [2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round1.md](../reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round1.md) | diff-review | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 |
| [2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md](../reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md) | diff-review | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-9 TOOL-aTetheredBrood-10 |

<!-- /gen:spec-records -->

## 1. Goal

A hangup signal no longer blinds the cleanup, and a target that was already ending no longer makes a
clean sweep exit 1. The two gate legs of the kit run when a file their arms read changes, and neither
reds another build's spec.

## 2. Scope (IN)

- **S1** — `owner.py#MSYS_BODY` ignores SIGHUP from its first line, so a HUP sent to the read's shell or
  to the `find` it starts leaves the read answered. Observed by AC1.
- **S2** — `owner.py#resolve_shell` keeps only a shell it found. A probe that failed is asked again at the
  next read, so one HUP during the probe does not blind a watcher for the rest of its life. Observed by
  AC2. §7 F1 is the choice.
- **S3** — In `tether.py#run_end` an end that was refused is judged by the verifying read of the process
  table: gone is `already gone`, still there after the settle is `denied`. Observed by AC3 and AC4.
- **S4** — The guard of `process-monitor census selftest` names `procmon-hook.js` and
  `process-monitor.template.conf` beside the modules it names now. Observed by AC5.
- **S5** — The guard of `leak shapes (every leftover ends within its bound)` spells
  `skills/session-kickoff/` where it spelled `skills/`, and two rows of the spec-token waiver ledger hold
  the two hits in another build's specs. Observed by AC6 and AC7. §7 F2 is the choice.
- **S6** — The comment above `MSYS_BODY` says that what sends the signal is unknown, and that a read ended
  by any other signal stays blind. NOT OBSERVED: a comment, which the closing diff review reads.

## 3. Non-goals (OUT)

- What is judged a leftover, any rule of `owner.py#derive_ownership`, and any bound, grace or tick.
- The cause of the signal. It is recorded as unknown.
- A retry of a blind read, and a trap on any signal but HUP. No other was seen.
- `scan_bash`, which is a generated copy of a shared block. S2 changes the adapter's memo alone.
- A target whose handle could not be opened. It stays `denied` with no wait: no end was sent to it, and
  an exiting process opened without an error in all twenty tries of the probe below.
- What a git that refuses its end does to the hooks under it. They are held for that pass, as today.
- An arm that derives a leg's guard from the files its suite opens.
- An edit to any spec, record or ask of another build.

## 4. Design

### Where the code was read

At `d7a770f3a`. Every probe below ran on node a on 2026-11-26 over the landed files or a scratch clone of
them, and ended only processes it had started.

- `tools/process-monitor/owner.py#MSYS_BODY` opens with `LC_ALL=C; n=0` and traps nothing.
  `#run_shell` refuses any exit that is not 0. `#resolve_shell` appends the answer of `scan_bash` to
  `_SHELL` whatever it is, so a refusal is held for the life of the process.
- `tools/process-monitor/tether.py#run_end` asks `check_exited` once, with no wait, after a refused end,
  and then leaves the target out of its verifying read, whose loop runs over `sent` alone.
  `#cmd_sweep` exits 1 on any `denied`. `#derive_counts` leaves an `already gone` target out of the figures.
- `tools/process-monitor/selftest.py` opens, under its own folder, `reap.py`, `owner.py`, `tether.py`,
  `procmon-hook.js` and `process-monitor.template.conf` (DERIVED by a `grep` for its `HERE`), and imports
  the modules the guard names already.
- `tools/govkit/govkit.py` check 7c puts every guard in exactly one class. `skills/` starts with no class
  prefix, the nearest being `skills/session-kickoff/`, so it falls into none. The predicate, run by hand
  over today's manifest, leaves that guard alone unclassified. So `govkit selfcheck` reads as red on this
  branch, a fifth defect that S5 closes; that leg was not run by this writer.

### The read

`trap '' HUP` is the first line of the body. A shell that ignores a signal passes that on to what it
starts, so `find` ignores it too. Staged through `BASH_ENV`, a DEBUG trap that sends the shell a signal at
a named command gave, over the landed body, exit 256 for HUP at `n=0` and at `find`. With the trap both
reads answered 14 rows (PINNED). TERM gave 3840 before and after, which is the control that the stage sends.

What stays open: a HUP between the start of the shell and its first line, and one to Git's wrapper
process. The read is then blind and the next tick reads again, as today.

The read's own shell now shows SIGHUP as ignored to another reader. No verdict rests on that: a watcher's
shell carries no owner name and is FOREIGN by rule 1, a sweep's shell has a live ancestry and is LIVE by
rule 3, and the job object of `run_shell` ends the shell with the program that started it.

### The memo

`resolve_shell` returns `("", refusal)` without keeping it, and keeps a found shell as today. Probed: with
every probe shell ended by HUP once, the landed function still refuses after the signal has stopped. A
host with no Git Bash pays the probe at each of the two calls of a read; here three candidates took
0.11 s in all (PINNED, node a, 2026-11-26).

### The refused end

`run_one` adds a refused target that has not exited to a list, `refused`, and writes `denied` as today.
The settle loop runs while there is anything in `sent` or `refused`, over both, with its own deadline of
`reap.SETTLE_S`. Where it ends today, a refused target that is no longer listed under its start becomes
`already gone`. One still listed stays `denied`. A verifying read that fails leaves it `denied`.
A refused target joins neither `order` nor `sent`, so the kit never claims to have ended it.

Windows stages this exactly. A second `TerminateProcess` on a process that is ending is refused with
error 5 while `check_exited` is false, in twenty tries of twenty over a small and a large process.
The large one held 600 MB (PINNED, node a, 2026-11-26). The small one was already out of the table, the
large one shortly after. Over a prototype of this change the large target read `already gone` in three
runs of three, and `denied` at the base. A live target whose end always fails read `denied` in both.

A pass with a target that really is denied now waits the settle, which is what a survivor costs a pass
already. Everything the pass could end has been ended before that wait.

`test_tether_ends_through_one_handle` runs a copy whose end always answers False over a live process.
It sets `reap.SETTLE_S` to 0 around that copy, or the suite gains the whole settle.

### The two guards

Both are edited in their `[[exempt_leg]]` rows of `tools/govkit/registry.toml`, and
`python tools/run-gates/leg_factory.py --write` renders `tools/gate-legs.json`.

The catalogue leg's new guard is `{prefix}/`, `skills/session-kickoff/`, `.githooks/`. Every shell, Python
and JavaScript source under `skills/` stands in that folder today (DERIVED by `git ls-files skills`), and
the skill of the other folder is one markdown file.

The waiver rows go through the ledger's own door, which writes the widen record with them:

```
python tools/memory-tree/ratchet.py widen spec-token-waivers \
  --key "leak shapes (every leftover ends within its bound) <- skills/session-kickoff/manifest-check.sh" \
  --key "leak shapes (every leftover ends within its bound) <- skills/session-kickoff/SKILL.md" \
  --reason "<both specs belong to aScoutedSeam, opened before this leg; neither is this build's to edit>" \
  --unit TOOL-aTetheredBrood-8
```

Run over a scratch clone with both guards edited, the checker printed two unwaived hits before the door
and none after it, and no hit came from the two files S4 adds.

What this does not cover:

- A shell source in another folder under `skills/`. The scan reads it and no guard selects the leg for it,
  so it waits for a run that ignores guards. Check 7c reds any guard that would name such a folder, until
  a class for it is declared.
- The waiver is keyed by the token, not by the spec. A later spec that names either file first and leaves
  this leg out is silent too. The leg itself still runs on that change.
- The rows go stale when the last of the specs they hold closes, and the checker then names them.

### Inventory

No function, file or key is minted outside the suite. `refused` is a local of `run_end`. The arms are
`test_a_shell_read_survives_sighup` and `test_tether_reads_an_ending_target_as_gone`, graded by
`lexicon naming predicates`, cell `python.function`.

### Files touched (estimate)

- `tools/process-monitor/owner.py`
- `tools/process-monitor/tether.py`
- `tools/process-monitor/selftest.py`
- `tools/govkit/registry.toml`
- `tools/gate-legs.json`, rendered
- `memory/project/spec-token-waivers.txt`, through the door
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamped, because `watch:` names the manifest
- `memory/map/generated/symbols.json`, regenerated by `gen_map.py --write`

Also the widen record the door writes and this unit's acceptance ledger, both in this build's `build/`
folder.

### Alternatives rejected

- **A signal mask set by the Python side before the shell starts**: the parent is a native program, and a
  Git Bash child takes its dispositions from its own start.
- **Calling every refused end `already gone`**: a protected process would read as gone while it runs.
- **A longer `check_exited` in `run_one`**: the ends are sent microseconds apart on purpose, and a wait
  between two of them is the gap in which a loop shell starts another child.

## 5. Acceptance criteria

Each probe runs the kit's own functions from a scratch script and ends only what it started. AC1 to AC4
need Windows with a Git Bash, which node a is.

- **AC1** — When `read_msys_identities` runs under a `BASH_ENV` file that sends the read's shell a HUP at
  `n=0`, and again at `/usr/bin/find`, it answers rows both times. With TERM in place of HUP it raises
  naming exit 3840.
  Red when: the trap line is taken out of `MSYS_BODY`, and both HUP reads raise naming exit 256.
- **AC2** — When `resolve_shell` is called while a `BASH_ENV` file ends every probe shell with HUP, and
  again in the same process once that file is empty, it answers a refusal and then a shell.
  Red when: the refusal is appended to `_SHELL`, and the second call refuses too.
- **AC3** — When `sweep` runs in a fixture repository, with a `WindowsPin` whose `run_terminate` ends the
  process and then answers Windows' refusal of a second end, over one leftover of a gone fixture owner, it
  exits 0, its `sweeps.log` line ends `already gone`, and no `tree-killed` health line is written.
  Red when: `run_end` loops over `sent` alone, and the line ends `denied` with exit 1.
  fixture: `build_tether_repo` and `build_owned_host` of the kit's suite, every process in one job object.
- **AC4** — When `run_end` is handed a live fixture whose pin's `run_terminate` answers False and ends
  nothing, with `SETTLE_S` at 1, its outcome is `denied`. The same over a verifying read that raises is
  `denied`.
  Red when: a refused target reads `already gone` without the read having shown it gone.
- **AC5** — When the `process-monitor census selftest` row of `tools/gate-legs.json` is read, its `guard`
  holds both `procmon-hook.js` and `process-monitor.template.conf` under the kit's folder, and a second
  `leg_factory.py --write` moves no byte.
  Red when: either name is left out, as at the base, or the manifest was edited without its registry row.
- **AC6** — When `python tools/check-spec-tokens.py` runs over the tree, it prints no row naming another
  build's spec and no stale waiver, and `ratchet.py never-gains` names no `spec-token-waivers` key.
  Red when: either waiver row is taken out, and the checker names that file's `aScoutedSeam` spec.
  permission: both are gate legs' own programs, so where the builder's role may not run one the main loop
  observes it.
- **AC7** — When the catalogue leg's `guard` is read from `tools/gate-legs.json`, it is `{prefix}/`,
  `skills/session-kickoff/` and `.githooks/`, and `git ls-files skills` lists no `.sh`, `.py`, `.js` or
  extensionless file outside `skills/session-kickoff/`.
  Red when: the guard is `skills/`, which check 7c of `govkit.py` puts in no class.
  permission: `govkit selfcheck` itself is a gate leg, and the main loop's.

## 6. Gates

The kit's suite is held, so the main loop runs it directly at the close, with the catalogue leg.

`process-monitor census selftest` · `leak shapes (every leftover ends within its bound)` · `govkit selfcheck` · `spec tokens (a spec's own names resolve)` · `ratchet (never gains)` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `kickoff-manifest ratchet` · `recall floor` · `recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `measure-legs selftest` · `policy fixtures` · `run-gates canary` · `run-gates gov canary`

New arm: tools/process-monitor/selftest.py · covers AC1 AC2 · the trap line out of a copy of `owner.py`, then the refusal kept in its memo · none
New arm: tools/process-monitor/selftest.py · covers AC3 AC4 · the settle loop of a copy of `tether.py` over `sent` alone, then every refused target read as gone · none

## 7. Open questions

- **F1 — does this unit also stop `resolve_shell` keeping a refusal?** Options: (a) yes, S2; (b) the trap
  alone, as the brief's item 1 spells it. With (b) the read survives a HUP and the probe before the first
  read does not, and one HUP there blinds that watcher until it ends, through the same signal in the same
  minute. (a) is one branch, changes no rule and no bound, and was seen red. Recommendation (a).
  RESOLVED (agent, 2026-11-26, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F2 — how does the catalogue leg's guard stop asking other builds' specs for this leg?** Options:
  (a) `skills/session-kickoff/` and two waiver rows; (b) a pathspec with a star, which the join never
  matches; (c) the exact shell files; (d) `skills/` as it is, and the same two rows. (b) hides the leg
  from the join for every future spec, is spelled by no guard of today's manifest, and the runner's input
  key matches an uncommitted edit by literal path, so a guard with a star lets a stale green be reused.
  (c) keeps one of the two hits, since that spec names the file, and misses a new file. (d) leaves check
  7c with a guard in no class. Recommendation (a): the leg runs on any change to the folder, the join
  stays alive, and the two hits carry their reason in a record.
  RESOLVED (agent, 2026-11-26, delegated): (a).
  options: (a) > (b) > (c) > (d) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 8. Revision log

- rev-1 · 2026-11-26 · initial draft.

## 9. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "a bash read of /proc that survives SIGHUP, and a verified already-gone outcome for a refused process end"`
  ranked generic readers only. The seams extended are the ones read above: `owner.py#MSYS_BODY`,
  `owner.py#resolve_shell`, the settle loop of `tether.py#run_end`, which is `reap.py`'s own answer to a
  signal refused by an exiting process, the two registry rows with `leg_factory.py`, and `ratchet.py widen`.
- Recall returned `TOOL-dFairHearing-49` and `TOOL-dGroundRules-111`, where a waiver row in the same ledger
  held another build's guards-join hit, which F2 repeats.
- Recall terms used: `SIGHUP exit-256 git-bash run_shell denied already-gone exiting settle sweep waiver guards-join leg-guard spec-token-waivers widen`
