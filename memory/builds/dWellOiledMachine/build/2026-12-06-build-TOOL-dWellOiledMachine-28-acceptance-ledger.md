# TOOL-dWellOiledMachine-28 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-28
**Caused-by:** TOOL-dWellOiledMachine-28

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py`, exit 0, verb offenders back at its pin, none in a file this pass wrote). Each
criterion was observed with the unit's own CLI: `python unattended_dissolve.py fixture <case> <dir>` plants a scratch
adopter under `%TEMP%` from this install's tools tree, and the moved hooks, the tick and the driver ran over it, on
node a (win32), from base `bfd7c7f0f` on 2026-12-16. (PINNED 2026-12-16)

Built from spec rev-8 as committed; its §8 F6 was already RESOLVED and was built as resolved.

Folded by M3:

- AC4 names the block's `--plan <slug>`; at this base the run-open block's next command is the runtime kit's
  `next.py <slug>` (TOOL-dWellOiledMachine-2 S9), so the observation reads the resolved directory in the abort
  command, `bash <driver dir>/unattended.sh --abort <slug>`, and the stub's one `--liveness` call.
- S6 writes the attempt line as `held <held-at> launched <pid> <utc> <image>`; the tick's `derive_attempts` counts
  `attempt <n> out <path>` lines, so the line is `<utc> held <held-at> attempt <n> out <path>`, with
  ` launched <pid> <utc> <image>` appended once the launch returns a pid, a superset of the spec's words.
- S6's one-shot skip reads an attempt line that LAUNCHED for the `held-at`; a line whose launch was refused names
  no pid, and is retried by the next tick under the `RESUME_ATTEMPTS` cap, as the STALE row's failed launch is.
- S6's fresh launch is `build_act_launch` without `resume`; the tick reaches it through a new `supervise.py
  restart-argv <slug> <payload file>`, `write_resume_argv` with no session, beside the `resume-argv` it shares.
- S10's U1 names govkit's `remove_wired_fragments` and `run_fragment_merges`; both write the live settings file
  from receipt rows, and the before-image needs the after-state first, so U1 runs the program they run, the
  target's `settings-merge.py`, `--fragment <old> --unwire` then `--fragment <runtime fragment>`, over scratch
  copies and then the target, as `tools/govkit/steps/spawn_guard_pack.py` does. The old fragment is no longer a
  file after an update, so the unwire reads a scratch copy of the runtime fragment re-pointed at the old path.
- S4's forwarder is "one command"; a renamed home is found only by the canonical `resolve_kit_dir`, which a
  copy-installed kit file carries inline with `resolve_python`, so the forwarder is its header, those two marker
  blocks byte-copied, and its one `exec` line, holding none of the tick's logic.
- The files-touched list omits the codebase map's dossiers: the moved hooks' `harness-hooks` keys move from
  `memory/map/features/unattended.md` to `memory/map/features/runtime.md`, declared by `--dispatch --writes`.
- U2's up writes nothing, so AC10's flip for U2 is observed across the forwarder's landing, copied into the
  fixture as an update lands it.

## Observations

**Evidences:** TOOL-dWellOiledMachine-28
- AC1 — `git ls-files tools/unattended | grep -cE '(gate-guard|stop-guard|stall-recorder|mail-notice|run-lease)'` printed 0; `python settings-merge.py --resolve-pack` over each of the 4 moved fragments printed `owner=runtime` and a `hook_path` under `{kit}/runtime/`; the 4 budget rows read `runtime <suite> selftest` with argv `bash {prefix}/runtime/<suite>`. (PINNED 2026-12-16)
- AC2 — `grep -cE 'unattended/(gate-guard|stop-guard|stall-recorder|mail-notice)\.js' .claude/hook-packs.json .claude/settings.json` printed 0 for each file and the `runtime/` count over `.claude/hook-packs.json` printed 4; the `PreToolUse`, `PostToolUse`, `Stop` and `StopFailure` entries each name `dispatch.js`. (PINNED 2026-12-16)
- AC3 — `bash driver.sh --dir` printed the fixture's `tools/unattended` in `pre-image` and `tools/ops-unattended` in `renamed-home`; with that kit and its receipt removed it exited 2 naming the receipt, the probe and the parent probe. (PINNED 2026-12-16)
- AC4 — a `Stop` payload for `k-stop` piped to `node stop-guard.js` in `stop-lease` printed a block naming `bash tools/unattended/unattended.sh --abort tRun`, and the stub driver recorded 1 call, `--liveness tRun`. (PINNED 2026-12-16)
- AC5 — `bash tools/unattended/resume-tick.sh --repo <dir> --dry-run` and the runtime copy over `held-past` printed byte-identical stdout, 5 lines; the forwarder's one command beyond its header and resolvers is its `exec` line. (PINNED 2026-12-16)
- AC6 — `git grep -c -- '--dangerously-skip-permissions' -- tools/unattended '*resume-tick.sh'` printed nothing; the stub's recorded restart argv carried 1 `--settings`, 0 `--permission-mode` and 1 `--session-id`. (PINNED 2026-12-16)
- AC7 — the tick over `held-past` printed `restart · HELD · fire 2026-01-01T00:00:00Z passed · attempt 3`, the stub recorded 1 `-p` launch whose prompt ends with the rewritten third line, and a second tick printed `skip · HELD · restart launched`; over `held-future` it printed `skip · HELD · fire 2099-01-01T00:00:00Z` and over `held-owner` `skip · HELD · no restart owed (owner)`, the stub recording no `-p` in either. The launch ran with a planted `preset-session-id yes` table and a stub roles kit: see Owed. (PINNED 2026-12-16)
- AC8 — `git grep -nE 'RESUME_SCHEDULE' -- tools .claude memory/guides .unattended.conf` printed hits only in `unattended_dissolve.py`, the U3 `surfaces` row, 2 inert lines of `tools/workflows/unattended-build.test.sh` and the `govkit.py` comment; `bash unattended.sh --hold tRun --code platform-unavailable --until "probe api"` printed `resume-owed unattended-resume-trun · fire <utc> — the node tick launches it` and no line naming a delete or create tool. (PINNED 2026-12-16)
- AC9 — `grep -c 'run <slug>' SKILL.md` over `.claude/skills/unattended/SKILL.md` printed 2 and `grep -c 'unattended-build.js'` printed 0. (PINNED 2026-12-16)
- AC10 — `python unattended_dissolve.py <step> up <dir> tools` over `pre-image`: U1, U2 and U3 each printed `witness` exit 1 before and 0 after (U2 across the forwarder's landing), and each `down` left `git -C <dir> diff --exit-code` at 0. (PINNED 2026-12-16)
- AC11 — `grep -nE 'driver.sh|gov-resume-tick|RESUME_SCHEDULE|run <slug>' runtime.md` named each term: 5, 5, 2 and 2 lines. (PINNED 2026-12-16)
- AC12 — a `PostToolUse` payload for `k1` piped to `node mail-notice.js` from the runtime kit in `mail-notice` printed 1 `hookSpecificOutput` object with `hookEventName` `PostToolUse`, and within 2 seconds the stub driver at the resolved directory recorded `--mail notice tRun`. (PINNED 2026-12-16)

## Owed to the close

- The §7 arms, each RED-first observation the main loop's: `tools/runtime/resume-tick.test.sh` (AC3 AC5 AC6 AC7),
  `tools/govkit/selftest.py` (AC10, `check_unattended_dissolve_steps`), `tools/runtime/gate-guard.test.sh`,
  `tools/runtime/stop-guard.test.sh` (AC4), `tools/runtime/stall-recorder.test.sh`,
  `tools/unattended/unattended.test.sh` (AC12) and `tools/unattended/check-unattended.test.sh` (AC8); their floors
  as this pass set them are DERIVED counts of the asserts it added or deleted, to be re-read at the close.
- `ARMS_FLOORS` for the driver, the kit gate and the adopter set to `check-arms.py --emit-floors`' reading.
- A fresh restart's launch at this base refuses twice before it starts, in code this unit does not own: `act.py`
  refuses `preset-session-id unmeasured` on node a's `claude-code` table, and `launch.read_role_act` over the
  empty role the tick's work order carries refuses `roles.harness.` as no TOML key, the same refusal the STALE
  row's `resume-argv` meets at this base. AC7's launch was observed only past both, by a planted table and stub.

## Fix pass

The pass legs over `bfd7c7f0f..706740120` went red on 7 legs this unit caused; each is fixed below and each leg's own check, run alone, is OWED to the main loop, since the scratch guard refuses it to the builder role. (PINNED 2026-12-16)

- `harness arms` — the 5 pins of the deleted fragment loop's exits, rows 128 to 132 of `memory/project/unarmed-branches.txt`, are dropped; arm 11 of `adopt-unattended.test.sh` is restored on `KEEPALIVE_INTERVAL`, as the retired `RESUME_SCHEDULE_CREATE` carried it, asserting the placeholder refusal's whole text. Its shape over a hand seed: adopt exit 0, `--check` exit 0, then with the key deleted `--check` exit 1 printing that text and `{{KEEPALIVE_INTERVAL}}`. (PINNED 2026-12-16)
- `govkit selfcheck` — `runtime`'s `settings-merge` edge moved from `requires` to `requires_if`, a declaration that selects nothing; `run_fragment_merges` wires the packs once every kit has landed, so no order needs it. `derive_install_order` over all 28 entries returned an order, and with the plain edge restored in memory it refused naming the cycle. (PINNED 2026-12-16)
- `docs` — `verb:unattended.sh:--restart-prompt` is anchored in `help/runtime.md` at fingerprint `fb43cdb9`, and `script:{prefix}/runtime/run.py` has a `[[usage]]` row with `--follow` and `--host-act`, anchored at `f87d01c9`; `docs_leg.py --fingerprints` names `help/runtime.md` for both, and `--list --undocumented` printed 303 ids, neither of them. (PINNED 2026-12-16)
- `shell hygiene` — the `PARITY` row of `memory/project/substitution-fed-loops.txt` is re-keyed to `tools/runtime/gate-guard.test.sh` and re-sorted; its count stays 1. (PINNED 2026-12-16)
- `install-prefix` — the `renamed-home` fixture's receipt `source` is spelled from the resolved home; the leg's kit-segment pattern matched 1 span on the old line and 0 on the new, and the fixture wrote the same receipt bytes. (PINNED 2026-12-16)
- `positional` — `positional.py shrink` dropped 36 stale rows; the 2 conf tokens are listed through `ratchet.py widen` in widen 59, with this record's own quotes, 4 keys, since a blob pin rewrites a floor's gate path. A probe over the list read 0 stale rows. (PINNED 2026-12-16)
- `kickoff-manifest ratchet` — the gate-guard trap now names the runtime kit, `last-body-change` and `last-audit` stand at `8e4775b54`. (PINNED 2026-12-16)

## Second fix pass

The pass legs over `bfd7c7f0f..72aef58e3` went red on 1 leg, `govkit selfcheck`: 5 lines, one per moved hook (`gate-guard.js`, `mail-notice.js`, `run-lease.js`, `stall-recorder.js`, `stop-guard.js`), each carrying `gov:kit unattended@1.145`, a path entry `unattended` neither claims nor lists in `marker_carriers`. (PINNED 2026-12-16)

- Each of the 5 header comments now carries `gov:kit runtime@1.0`, the runtime kit's marker, worded as the selfcheck pairing it with `KIT_RUNTIME_VERSION`; 2 comment lines changed per file, no code line, and `node --check` passed on all 5. `kit.toml` is unchanged: its `include = "**"` already claims the 5 paths. (PINNED 2026-12-16)
- A probe calling govkit's own `read_descriptors` and `derive_marker_basis` read the runtime constant `1.0` and all 5 markers claimed by entry `runtime` at that version, and found 0 reverse-arm reds across every claimed file; it exits 0. The `govkit selfcheck` leg run alone is OWED to the main loop, since the scratch guard refuses it to the builder role. (PINNED 2026-12-16)
