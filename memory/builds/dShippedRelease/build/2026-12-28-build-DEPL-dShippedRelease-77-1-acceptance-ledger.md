# DEPL-dShippedRelease-77 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-77
**Caused-by:** DEPL-dShippedRelease-77

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each
criterion was seen by its own `python compose_systemd.py --fixture --case <name>` run, over stub daemons on a scratch PATH and a
scratch repository whose policy file is committed. A refusal is compared whole, its key and its last line among it.

**Evidences:** DEPL-dShippedRelease-77
- AC1 — `--case first-deploy` — `read-current` prints `none` with no container, and `promote --expect none` records one `up -d` in
  the `project-dir`, its `.env` kept and `COMPOSE_FILE` unset, and exits 0. With `project-dir` empty it exits 2 naming the key,
  with nothing in the state directory and no swap. A loaded unit with no `GOV_IMAGE` prints `none` and takes the same promote.
  `--expect none` over either deployment exits 3.
- AC2 — `--case two-services` — `service` empty exits 2 naming the key, for `read-current` and for `promote`. Set, the digest is
  that service's. A name no container carries exits 2 naming the key.
- AC3 — `--case restart-fails` — under each `host-kind`, a restart that exits 1 and one that exits 0 and leaves the deployment
  down each exit 2 with `swap written · restart failed` and why. The file stays, `read-current` prints its digest, and `rollback`
  over that digest exits 0. An `up -d`, and a `daemon-reload`, that fails over a deployment still running leaves the old digest
  as the id, and a rollback to it puts it back in the file by a swap.
- AC4 — `--case target-stopped` — under each `host-kind` a promote of the target that is down records a swap and prints
  `promoted`, never `already there`. With another `--expect` it exits 3 and records none.
- AC5 — `--case read-back-stopped` — a failed unit, and one of two containers exited, each exit 2 from `read-back` with nothing on
  stdout while `read-current` prints the commit's digest. Running, `read-back` prints it.
- AC6 — `--case daemon-down` — a silent docker, a silent systemd and a `LoadState` of `not-found` each exit 4 from `read-current`,
  with the engine's file and without it. `--case two-replicas` exits 2 naming the service with no file, prints the file's digest
  with one, and exits 2 naming a file with no digest, a digest cut short or no variable. One that cannot be read exits 4.
- AC7 — `--case planted-policy` — `read_engine_values` returns the nine planted values. `--case hostile-words` shows the rows of
  `service` and `project-dir` admit no metacharacter, a word of `/srv-x` form alone for the directory, and
  `grep -nE 'environment>\.(service|project-dir)' help/release.md` prints a row for each.
- AC8 — `--case hand-change` — with the file on one digest and the containers on another, `read-current` prints the one that runs,
  `promote --expect` the file's digest exits 3 with no swap and the file as it was, and over the one that runs it exits 0.

**Each verb over each state.** A scratch probe drove `read-current`, `read-back`, a `promote` with a wrong id and a `rollback`
over the right one, over every row of the table in the spec's section 4 and under both host kinds, two digests being a compose
row alone. Each answered as the table says.

**What stopped each hostile word.** The rows' patterns refuse a space, both quotes, a command substitution in each spelling, a line
break and a semicolon in every value but `transport` and `verify-signature`, where a space parts two words of a command. A dash
that leads the value is admitted by those two alone, as a word of its own command. The environment is refused by the list, the commit and the id by their
shapes. Past those, the scratch probe handed each word to every argument of `read-current`, `read-running` and `swap` in turn:
the quoting carried it whole and none ran. A wrong kind, service or image is then refused by name, and a wrong id is stale.

**Each new arm against a break.** With one line of the host script or the engine undone at a time, `read-back-stopped`,
`restart-fails`, `target-stopped`, `hand-change`, `daemon-down`, `two-replicas`, `first-deploy` and `planted-policy` each missed,
and held again with the line restored. The leg's own reading over the landed host script is the main loop's.

**Over real daemons.** The host script ran under `dash` against this node's docker and a throwaway compose project, since taken
down: a first deployment from its directory, `already`, a stale id, a swap, a stopped container started again, a container that
exits at once, a compose file that does not parse with the old container still running, and a second service. Its systemd reads ran
in this node's Linux under systemd 249, over a missing unit and a loaded one. A state directory this user may not look into was
answered there as unreachable, not as an absent file. No unit was swapped for real.
