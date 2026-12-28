<!-- gov:kit integrations@1.0 -->
# integrations — adapters to outside services, and the release of a landed commit through environments

This kit holds what gov needs to reach a service outside the repository: one header that every such adapter carries, and the
release program, which promotes a landed commit through a project's environments. `help/release.md` is the page for a project
that wants releases. This file is for whoever writes an adapter.

- `adapters.py` — the header, its check and the command that adds a row.
- `release.py` — the release program: one pass for one environment.
- `release_fixture.py` — the program's cases, over a stub engine, a stub verify and a bare remote.
- `engines/compose_systemd.py` — the deploy engine `compose-systemd`, for signed container images on compose and systemd hosts,
  with its cases, `--fixture`. `engines/compose-systemd-host.sh` is its half that runs on the host.

## Writing an adapter

An adapter is an argv and a row. The row sits in the runtime kit's point registry, `points.toml`, at the point it serves, and
carries the header:

| Field | What it holds |
|---|---|
| `kind` | `deploy-engine`, `verify` or `release-runner` |
| `grant` | the service and the scopes the adapter needs, with its `secret` a reference to where the secret lives |
| `witness-source` | where the adapter's outcome is read back from, keyed by the commit or a receipt |
| `probe` | an argv that exits 0 where the adapter can answer now; a `deploy-engine`'s is handed the environment after it |
| `fallback` | what gov does without the adapter |
| `run` | the argv it is run by; the words after it are the kind's own |
| `cas` | on a `deploy-engine`: how it compares and swaps, `native`, `built` around it, or `none` |

`python adapters.py new <point> <name> --kind <k> ...` appends a row and refuses one whose header is incomplete.
`python adapters.py --check` grades every row that carries a `kind`. Name an adapter for the engine it drives, never for the
project that uses it: a project's own values go in its policy file, and `points.toml` is replaced at every update.

**A secret is named and never written.** `grant.secret` is a reference, the name the secret is kept under where
`runtime.secret-home` says, or `anonymous`. The value is resolved into the adapter's own process alone: every other adapter's
secret variable is taken out of its environment.

**A read that failed is a dead probe, and a dead probe is never green.** An adapter that timed out, lost its credential or
printed nothing says so by its exit. Never print a green, an empty id or a default where you could not ask. The program treats
any exit outside a kind's own list as no answer.

## The two kinds a release needs

A **deploy engine** takes four verbs and has four exits: 0 done, 2 refused, 3 compare-and-swap refused, 4 unreachable.

| Call | What it does and prints |
|---|---|
| `read-current <environment>` | prints the id of the deployment the environment runs, one word, `none` for an empty one |
| `promote <environment> <sha> --expect <id>` | puts the commit there, only where `<id>` is still the current deployment |
| `rollback <environment> <sha> --expect <id>` | the same, for a commit that ran there before |
| `read-back <environment> <sha>` | prints the current id where the environment runs that commit, else exits 2 |

**The compare-and-swap is the fence.** Two nodes can both believe they hold an environment, for instance when one slept past
its lease. The engine is the only place that can tell them apart, so `promote` and `rollback` must change nothing and exit 3
where the current deployment is not the expected one. Do the comparison where the change is made, in one step. An engine that
cannot says `cas = "none"`, and then it runs only where `deploy.runs` is `operator`: `--check` and the program both refuse it
elsewhere. Where the host offers no such step, build one around it, as `compose-systemd` does: a lock on the host, the id, the
comparison and the change, all inside the lock. Read the id from what runs and not from a file, so a change made by hand is
seen. A deployment that is down needs an id too, for the rollback over it, and there `compose-systemd` reads the file its last
swap wrote. `read-back` never does: a commit that is configured and down is not there.

A **verify** takes `<environment> <sha>` and exits 0 for green, 1 for red, and 3 where a person or a role must judge what it
printed. Any other exit is a dead probe.

## What the program guarantees, and what it does not

- Each setting, both headers and both probes are read before the environment's lease is taken.
- An id, a lease, a record or a setting that does not read stops the pass. None is read as empty. A shallow clone stops it
  too, since a release under the cut would read as none.
- A pick stops at the newest commit with a record in the environment, whatever its outcome, and never goes under it. Where that
  leaves nothing to pick, the tick names the commit and the outcome: `nothing · stopped at <sha> · <outcome>`.
- A refused compare-and-swap records nothing and releases nothing.
- A record is written once. A second writer with the same outcome changes nothing, and one with another is refused.
- It does not check that an engine whose header says `native` or `built` compares anything. Run your engine against a stale
  id before you register it: `release_fixture.py --case stale-rollback --blind` shows what a pass does when it lies.
- Any clone that may push can write a release record. A record says what its writer said.
