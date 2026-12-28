**Serves:** journal DEPL-dShippedRelease-77
**Caused-by:** DEPL-dShippedRelease-6

# Brief: DEPL-dShippedRelease-77 re-grounded on the engine DEPL-dShippedRelease-6 built

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. The spec of `DEPL-dShippedRelease-77` was written before its engine existed. The engine landed on the run's branch at `ff600bc211`, and the spec's section 10 still says that no engine code has landed.

## The brief

### Goal

Revise the spec of `DEPL-dShippedRelease-77` in place, as one rev bump with one revision-log line, so that it states the repair against the engine as it stands at HEAD and a builder reads one design in it.

### Items

Read first, whole: `tools/integrations/engines/compose_systemd.py`, `tools/integrations/engines/compose-systemd-host.sh`, `help/release.md` from its engine heading, the spec of `DEPL-dShippedRelease-6` at its last rev, and items S27, S28, S33, S34 and S58 of `DEPL-dShippedRelease-106`'s section 2.

1. The key. S2 names `release.env.<environment>.service`. The seven rows that landed are `release.engine.compose-systemd.<environment>.<field>`, and `DEPL-dShippedRelease-106` S33 rules the same for this one. State it so everywhere.
2. The read. `DEPL-dShippedRelease-106` S27, S28 and S58 correct this unit's `read-current` after the fact: the override or env file wins where it exists, `none` needs a positive empty answer from a daemon that answered, and any other failure is exit 4. Building the wrong read first and correcting it later is waste, so state the corrected read here, name those three items as the source, and leave their ids to `DEPL-dShippedRelease-106`, whose spec you do not edit.
3. The hole no spec names. `run_compose_swap` learns the project's directory, its compose files and its env files from the labels of the RUNNING containers. A first deployment has no container, so AC1's `promote --expect none` has nothing to start from. The ruling, made by the run's driver: one more value, `release.engine.compose-systemd.<environment>.project-dir`, the directory on the host that holds the compose file, read only where the project has no container. Empty there, the swap refuses, exit 2, naming the key, before it writes anything. It owes the same rows, preset names, grant and help as `service`. A systemd unit needs no such value, since its unit file is on the host already. Record the ruling in section 8 as a resolved fork, with the alternative rejected: asking the operator to run `docker compose create` by hand, which fails while `GOV_IMAGE` is unset.
4. `read-back` stays strict. `cmd_read_back` calls the same `read_live_digest` as `cmd_read_current`. Once `read-current` answers the CONFIGURED digest of a failed unit, a `read-back` over the same read would verify an environment that is down. Give `read-back` its own rule, that the unit or every container of the service is running, a scope item, and a criterion with its failing case.
5. `already there` in S4 has the same shape for compose: a project whose containers have exited, with the target configured, runs its swap again.
6. Section 4's Files touched, Evidence and exit table, section 5, section 7's leg line and arm, and section 10 read as the tree stands. The exit of a failed restart stays 2 here: `DEPL-dShippedRelease-105` moves it.
7. Leave the `**Derived:**` line and the generated records block byte-identical. Every criterion that changes keeps its id, and a new one takes the next free id.

### Acceptance

- `python tools/check-spec-tokens.py --spec` and `--run-checks` over this one spec exit 0.
- No sentence of the spec contradicts the engine at HEAD, and each item above is answered in it or refused by name in the return.

### Gates

The two calls of `tools/check-spec-tokens.py` named under Acceptance. Run no bar, no gate leg and no suite.

### Non-goals

No other spec, no code, no index render, no commit.

### Limitations

- Write a Python edit to a scratch file and run the file. Never `git stash`.
