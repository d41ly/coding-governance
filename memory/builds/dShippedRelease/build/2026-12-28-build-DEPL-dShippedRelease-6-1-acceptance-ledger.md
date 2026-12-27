# DEPL-dShippedRelease-6 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-6
**Caused-by:** DEPL-dShippedRelease-6

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each
criterion was seen by its own `python compose_systemd.py --fixture --case <name>` run, over stub daemons on a scratch PATH and a
scratch repository whose policy file is committed.

**Evidences:** DEPL-dShippedRelease-6
- AC1 — `--case promote` — `read-current` prints the stub's digest, `promote` swaps it and `read-back` prints the new one, exit
  0. A container then replaced by hand, the env file left as it was, is what `read-back` answers on. Under
  `--case read-back-other` a commit whose image does not run exits 2, and one no registry knows exits 4.
- AC2 — `--case stale-rollback` — the first holder's `rollback` with its old id exits 3 naming the live digest, the stub records
  no further swap, `read-current` prints the second holder's image and no lock is left.
- AC3 — `--case already-there` — exit 0 and `already there` with a wrong `--expect`, and no swap recorded.
- AC4 — `--case locked` — exit 4 and `locked`, the planted lock still there and no swap. Under `--case lock-released` a swap that
  fails, and one the compose file did not take up, each exit 2 and leave no lock.
- AC5 — `--case systemd-promote` — the override file, `daemon-reload`, then `restart`, and docker asked for no container. Under
  `--case compose-promote` one `up -d` with the env file last, over a stub transport, and systemd not asked.
- AC6 — `--case unsigned` — exit 2 where the command fails, does not start or never names the image, with no lock and no swap.
  `--case no-verify-value` refuses the empty value the same way, naming its key.
- AC7 — `--case planted-policy` — `read_engine_values` returns the seven planted values, and `policy.py check` over a repository
  whose one revision holds a `transport` with a semicolon exits 2 with `policy: refused`. `--case unset-image` exits 2 naming the
  key, and nothing was asked of the stub.
- AC8 — `--case dead-probe` — `adapters.py --check` over this tree's registry prints `cas built` for the row and exits 0. The
  row's own probe answers over a live stub, and over a dead one `check_adapter_probe` says `its probe is dead, exit 4`.
- AC9 — `--case cas-rule` — over a planted row, `cas = "none"` exits 1 naming the row and `deploy.runs` under `landing-node` and
  under `adopter-ci`, and 0 under `operator`, and `cas = "maybe"` exits 1.
- AC10 — `--case adopter-names` — no name of the adopter list is in either engine file, and `help/release.md` names `GOV_IMAGE`.

**What stopped each hostile word.** `--case hostile-words` puts a space, both quotes, a command substitution in each spelling, a
line break, a semicolon and a leading dash through every argument. The rows' patterns, the listed environments, the commit's
shape and the id's shape refuse each one before a call. Past those, handed straight to `run_host_script`, each arrives as one
argument whole, with and without a transport whose far shell reads its words again, and none ran. The first run of that case
missed: Git's programs on Windows read a single quote and a line break in a command line as syntax, so the quoting a far shell
needs was eaten on this side. `render_host_script` now puts every word in double quotes there.

**Beyond the cases.** The host script also held its cases under `dash`. Over the node's real docker, `resolve` named a public
image's digest and an unknown project read as unreachable, both reads. `docker compose config` over two compose files and two
env files, with `GOV_IMAGE` in its environment, resolved them as the swap hands them over. `release_fixture.py --case no-cas`
held after `check_engine_runs` took the rule over.

No swap ran against a real compose project or a real unit: the fixture never asks a real daemon, by its scope.
