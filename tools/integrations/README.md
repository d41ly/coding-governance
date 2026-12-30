<!-- gov:kit integrations@1.0 -->
# integrations — adapters to outside services, and the release of a landed commit through environments

This kit holds what gov needs to reach a service outside the repository: one header that every such adapter carries, and the
release program, which promotes a landed commit through a project's environments. `help/release.md` is the page for a project
that wants releases. This file is for whoever writes an adapter.

- `adapters.py` — the header, its check, the command that adds a row and the one that runs an adapter, with its cases, `--fixture`,
  which the leg `compose-systemd engine fixtures` runs.
- `release.py` — the release program: one pass for one environment.
- `release_fixture.py` — the program's cases, over a stub engine, a stub verify and a bare remote.
- `ci_import.py` — a project's own CI job as a leg of its bar: the plan, the import, the leg and the check of what is imported, with
  its cases, `--fixture`. `help/ci-import.md` is the page for a project that wants one. A runner of tests it does not know is one row
  of its `CI_TEST_PATTERNS`. What refuses a job is the memory-tree kit's `adopt_program.py`, and never a list here.
- `tracker_mirror.py` — every ask copied out to one file for a tracker to read, and nothing read back, with its cases, `--fixture`.
  `help/tracker-mirror.md` is the page for a project that wants one.
- `engines/compose_systemd.py` — the deploy engine `compose-systemd`, for signed container images on compose and systemd hosts,
  with its cases, `--fixture`. `engines/compose-systemd-host.sh` is its half that runs on the host.

- `ci/ci_emit.py` — the merge bar as a workflow for a project that asks for one, `render`, and the check of what a workflow uses,
  with its cases, `--fixture`. `help/emitted-ci.md` is the page for a project that wants it.
- `ci/action-pins.toml` — the one declaration of the actions a workflow may use, each by the full sha of a commit. Move a pin
  there and in gov's `.github/workflows/remote-ci.yml` in one commit: the leg `emitted ci pins` holds the two together.
- `ci/gov-bar.template.yml` — the workflow. It names an action by a token, `{{ACTION_CHECKOUT}}`, and never by a ref. What stands
  below its `jobs:` line is one job, rendered once for each supported platform that has a row of `point.flow.platform-runners`. A new
  token is a row of `ACTION_TOKENS`, `VALUE_TOKENS` or, where it differs from job to job, `JOB_TOKENS` in `ci_emit.py`, and a name in
  the `placeholders` of `kit.toml`. The step `the merge bar` and the job's name `bar-<platform>` are what the run-gates kit's
  `platform_matrix.py` reads a platform's verdict by. The step before it runs that kit's `check_currency.py measure --record-only`,
  since the bar's currency leg reads a record that a fresh clone does not hold.

## Writing an adapter

An adapter is an argv and a row. The row sits in the runtime kit's point registry, `points.toml`, at the point it serves, and
carries the header. The row of an imported CI job names a project's own workflow, so it sits in that project's
`.governance/ci-imports.toml` instead, under the same header:

| Field | What it holds |
|---|---|
| `kind` | `deploy-engine`, `verify`, `release-runner`, `ci-job` or `tracker` |
| `grant` | the service and the scopes the adapter needs, with its `secret` a reference to where the secret lives |
| `witness-source` | where the adapter's outcome is read back from, keyed by the commit or a receipt |
| `probe` | an argv that exits 0 where the adapter can answer now; a `deploy-engine`'s is handed the environment after it |
| `fallback` | what gov does without the adapter |
| `run` | the argv it is run by; the words after it are the kind's own |
| `cas` | on a `deploy-engine`: how it compares and swaps, `native`, `built` around it, or `none` |
| `target` | on a `tracker`: where it writes. `spool`, a file of the clone, is the one value |

`python adapters.py new <point> <name> --kind <k> ...` appends a row and refuses one whose header is incomplete.
`python adapters.py --check` grades every row that carries a `kind`. Name an adapter for the engine it drives, never for the
project that uses it: a project's own values go in its policy file.

**A row that a project adds edits a file of the runtime kit.** `points.toml` is that kit's, and it is the one place a deploy engine
or a verify is read from, so a project that registers one changes an installed file. The leg `receipt sync` of its bar reds from then
on, since the file is not the one the install receipt records. An update keeps the edit and never writes over it: where the release
changed the file too, it merges the two and moves the receipt with them, so the leg is green again. Where they do not merge, as when
each side added a row at the end of the file, it leaves the file, writes an order and fails. After an update, look that the row is
there, and add it again where it is not. An imported CI job has none of this, since its row is in a file of the project's own.

**A secret is named and never written.** `grant.secret` is a reference, the name the secret is kept under where
`runtime.secret-home` says, or `anonymous`. The value is resolved into the adapter's own process alone: every other adapter's
secret variable is taken out of its environment.

**A read that failed is a dead probe, and a dead probe is never green.** An adapter that timed out, lost its credential or
printed nothing says so by its exit. Never print a green, an empty id or a default where you could not ask. The program treats
any exit outside a kind's own list as no answer.

**What a failing probe prints is redacted.** The last line it wrote to standard error is part of the refusal, and so of the tick's
log, with every value that looks like a secret taken out by the runtime kit's `redaction.tsv`. A credential of a shape that table
does not know would stay, so print none.

## The two kinds a release needs

A **deploy engine** takes four verbs. This is what each exit says and what the program does with it after `promote`:

| Exit | Meaning | What follows |
|---|---|---|
| 0 | done, or already there | the verify |
| 2 | refused, and nothing was swapped | one more try, then an owner item |
| 3 | the expected id is not the current one | nothing promoted and nothing recorded |
| 4 | unreachable, or it cannot say | one more try, then an owner item |
| 5 | swapped, and the commit does not run | the route of a failed verify, with no other try |

**Any other exit is read as 4**, and so is 5 from the two verbs that read. An engine that never exits 5 is still a valid one,
but its failed start is then not seen as one. Exit 2 there says that nothing changed, so the program tries again and asks an
owner to retry while the environment may be down. Exit 5 wherever the change was made and what it put there does not run.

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
swap wrote. `read-back` never does: a commit that is configured and down is not there. After an exit 5 the program does not know
which of the two the environment holds, so it asks `read-current` again before it rolls back, and names that id.

A **verify** takes `<environment> <sha>` and exits 0 for green, 1 for red, and 3 where a person or a role must judge what it
printed. Any other exit is a dead probe.

## An adapter that carries the asks to a service

None ships. `tracker_mirror.py sync` writes the asks to the spool, and an adapter that sends them on would read that file and no
ask of its own. The spool's `sha` says which commit the asks were read at, and every worktree of the clone writes the one file, so
read the `sha` before you take the asks for current. Such an adapter reaches outside, so it carries a grant of its own. It is a new
word of `TRACKER_TARGETS` in `adapters.py`, or a row at another point.

A row of the loop kit's `[[selects]]` table names this kit and the file of it that fills a policy value, in `kit` and `anchor`, as an
adapter row does. Give yours one, and the value is refused where this kit is not installed.

## What the program guarantees, and what it does not

- Each setting, both headers and both probes are read before the environment's lease is taken.
- An id, a lease, a record or a setting that does not read stops the pass. None is read as empty. A shallow clone stops it
  too, since a release under the cut would read as none.
- A pick stops at the newest commit with a record in the environment, whatever its outcome, and never goes under it. Where that
  leaves nothing to pick, the tick names the commit and the outcome: `nothing · stopped at <sha> · <outcome>`.
- The records are read from the remote at every tick and before every rollback, never from what the clone fetched before. A read
  that does not answer promotes nothing, `nothing · dead probe · <why>`, exit 2, and halts the environment where a rollback needed
  it. `release.py read` keeps `absent`, exit 1, apart from `dead probe`, exit 2.
- The default branch is read from the remote with them, so a clone that is behind decides as any other does. A release of an
  environment on a commit that the branch's first-parent line does not hold ends that environment's reads as a dead one,
  `nothing · dead probe · <sha> off this clone's line, ...`, exit 2, and no other environment's. It is never dropped, since the
  environment may run that commit. A person puts the commit back, or deletes the ref that the line names; no tick does either.
- `release.py record` takes any commit, one that is not on the default branch too, and that one then holds the environment so.
- A refused compare-and-swap records nothing, and prints `release — <environment> · stale · compare-and-swap refused` for a promotion
  and a rollback alike. The lease is read anew: where it moved on it is another's and is left, and where it still stands at the pass's
  epoch an operator moved the environment, so it is handed back and the next tick picks over what stands there.
- A promotion that failed is tried once more, and again where its owner orders it. Each such retry first draws one `release-retry` on
  the rework budget of the build that landed the commit, by the loop kit's `budget.py draw` (DEPL-dShippedRelease-30). Where the draw
  says `exhausted` nothing is tried and the owner is asked, under a new item each time. Where it says `contention`, because that
  build's lease is not free, the pass waits, exit 3, and its next tick asks again: the file of the pass says that a retry is owed, so
  no try is ever made without its draw. A commit the environment turns out to run already needs no retry and draws nothing.
- A promotion that was made and does not run is a red: nobody is asked to retry it, and `deploy.on-verify-fail` decides. A
  rollback that does not run halts the environment. The id read again before a rollback counts only while the lease stands.
- A record is written once. A second writer with the same outcome changes nothing, and one with another is refused.
- It does not check that an engine whose header says `native` or `built` compares anything. Run your engine against a stale
  id before you register it: `release_fixture.py --case stale-rollback --blind` shows what a pass does when it lies.
- Any clone that may push can write a release record. A record says what its writer said.
