# The runtime kit and `runtime.spawn-backend`

**What it is.** The runtime kit, under `tools/runtime/`, is how the loop starts a role agent for one
act. Its launcher, `launch_act` in `launch.py`, turns an act's work order into a `claude -p` command
line and starts nothing itself. Beside it, `spike.py` is the platform spike that measured how a
headless act session behaves, and wrote what it measured as rows of `harnesses/claude-code.toml`.
<!-- usage: entry:runtime -->

## Choosing the backend

The policy key `runtime.spawn-backend` says how a single-agent act starts. It is read at every launch,
so a change takes effect on the next act.

- `in-session`: the act session runs a Workflow whose role-typed agent does the work, and returns
  the agent's answer as its own structured output.
- `headless`: the act session is the role itself, started with `--agent <role>`.

An act that fans out to more than one agent always runs `in-session`, whatever the key says. Any other
value is refused by the policy kit's catalogue, and the launch is refused with a line opening
`launch — refused · runtime.spawn-backend`. Set the key in `.governance/policy.toml`:

```toml
[runtime]
spawn-backend = "in-session"
```

The key's default, `headless`, is the backend the spike found cheaper among those that returned the
act's answer: the `single-agent-backend` row below.

## What a launch is granted

A launch carries one `--settings` holding the work order's `permissions` merged with the kit's
baseline, `baseline.settings.json`, whose `ask` rules name the gated tools (Bash, PowerShell, Write,
Edit, MultiEdit, NotebookEdit, Agent, Workflow). It is one mapping because of two `--settings` the
binary keeps the last, and a scratch or untrusted workspace ignores the permission rules in its own
`.claude/` settings. A work order with no `permissions` gets the baseline alone. The launch also sets
`GOV_SESSION_KIND=act`, so the dispatcher below denies any gated call no pack approves. A launch never
carries `--dangerously-skip-permissions` or `--permission-mode`.

An act is launched only where its harness's session id can be known: `preset-session-id` reads `yes`,
or `returned` beside a measured `start-event` row. Otherwise the launch is refused before anything
starts, `launch — refused · preset-session-id <value> · the act's session cannot be known` (or
`start-event <value>` where only that row is missing), until a conformance run measures the rows.

## The launch preflight: what refuses an act before it starts

Every act launch passes the preflight in `preflight.py` before anything starts. A refusal prints
`launch — refused · <rule> · <detail>`, naming the flag, variable, file or hook, and nothing starts.

- `skip`: the command line carries `--bare`, `--safe-mode`, `--dangerously-skip-permissions`,
  `--allow-dangerously-skip-permissions` or `--permission-mode bypassPermissions`, or a
  `--setting-sources` list without `project`; the environment carries `CLAUDE_CODE_SIMPLE` or
  `CLAUDE_CODE_SAFE_MODE`; or a settings file the act would load (the managed file, your user
  `settings.json`, the workspace's `.claude/settings.json` and `settings.local.json`, and each enabled
  plugin's `hooks/hooks.json`) holds `disableAllHooks: true`, `permissions.defaultMode`
  `bypassPermissions`, an `allow` rule on a gated tool, or a `PermissionRequest` hook other than the
  dispatcher's. Remove the key the line names. Only the platform spike admits its own capture hook.
- `worktree-pointer`: the act's worktree records its location as an absolute path, which WSL's git
  cannot open. The preflight runs `git worktree repair --relative-paths` and reads again; it refuses
  only when that git lacks the option or a pointer stays absolute.
- `untrusted-hook`: for a Codex act, a hook file `.codex/hooks.json` wires whose SHA-256 is not in
  the trusted set the Codex adapter's `hook-trust-store` row names. That row ships `unmeasured`, so
  every Codex act is refused until a measurement fills it.

**The act's environment is an allowlist.** `LAUNCH_ENV_ALLOW` keeps only the operating system's own
variables (`PATH`, `HOME`, `USERPROFILE`, `APPDATA`, `LOCALAPPDATA`, `SYSTEMROOT`, `SystemDrive`,
`COMSPEC`, `PATHEXT`, `TEMP`, `TMP`, `TMPDIR`, `LANG`, `LC_ALL`, `TERM`, `USER`, `USERNAME`, `LOGNAME`,
`SHELL`). Your session's messaging token, entrypoint and session id, every other `CLAUDE_*` variable,
`ANTHROPIC_API_KEY` and every `GOV_SECRET_*` never reach an act; the launch then sets
`GOV_SESSION_KIND=act` and the act's own id.

**Each role has its own harness and credential order.** An act runs as a role, such as `builder` or
`judge`, and both are read for that role from `.governance/policy.toml`:

| Key | Unset, it reads | What it sets |
|---|---|---|
| `roles.harness.<role>` | `runtime.act-harness`, default `claude-code` | the harnesses the role runs on, first one first |
| `roles.auth.<role>` | `runtime.act-auth`, default `["setup-token", "oauth-shared"]` | the role's credential order |

A harness name with no adapter table under the runtime kit's `harnesses/` is refused, naming the key. A
role whose first harness is not the one the act launches is refused, for example `launch — refused ·
harness · judge resolves codex, not claude-code`. With no `roles.*` key set, every role reads the two
`runtime.*` keys, as before.

**The credential order** tries each class in turn, printing `credential — <class> · <outcome>`:

- `setup-token` and `api-key` read a secret where `runtime.secret-home` says: `os-keychain` (Credential
  Manager on Windows, libsecret on a Linux desktop) or `env-injected` (the `GOV_SECRET_<NAME>` variable
  your service manager hands the supervisor on a headless node). The secret is the shared `act_<class>`,
  `act_setup_token` or `act_api_key`, which every role without its own `roles.auth.<role>` reads. The value
  reaches only the act's environment, as `CLAUDE_CODE_OAUTH_TOKEN` or `ANTHROPIC_API_KEY`.
- `oauth-shared` passes nothing: the harness uses its own login, one per node.

**Give a judge role its own subscription.** Set the role's own order, then store its own setup token
under `act_setup_token_judge` (`GOV_SECRET_ACT_SETUP_TOKEN_JUDGE` under `env-injected`):

```toml
[roles.auth]
judge = ["setup-token"]
```

A role that sets `roles.auth.<role>` reads `act_<class>_<role>`, with `-` read as `_`. A reference keyed
to another role is refused before any secret is read, `launch — refused · credential-role ·
act_setup_token_builder is not judge's`, so a judge never draws on the workers' plan by accident. A
per-role harness login is not offered: `oauth-shared` is the node's one login.

**After updating: re-store a secret named `setup-token`.** The shared secret used to be named after its
class. Store the same value again as `act_setup_token` (and `api-key` as `act_api_key`). Until you do,
`setup-token` reads `absent` and the order moves on to `oauth-shared`. The old secret is left in place.

**A class the harness cannot be handed is skipped.** The adapter's `credential-read` row says how the
harness reads each class. A class it does not name, or names as `unmeasured`, prints `credential —
<class> · skipped: credential-read unmeasured` and the order moves on.

A missing secret, or a start that fails as expired or rejected, moves to the next class; a failure
that looks transient, such as an overloaded API, is retried on the same class twice, apart from
`RESUME_ATTEMPTS`. With no class left the launch is refused, `launch — refused · no-credential`. A
list that is empty or puts `api-key` before another class is refused when the policy is read, as
`"api-key" must be last`, under `runtime.act-auth` and under each `roles.auth.<role>`. gov never reads
or copies the harness's own credential file.

**An act never launches in bare mode.** Bare mode reads no subscription login, only an API key, and a
future `claude -p` may default to it. The adapter's `bare-default` row says whether it does: `no` adds
nothing, `yes:<flag>` adds the flag that turns it off, and `yes` or `unmeasured` refuses every launch,
`launch — refused · bare-default · claude-code reads yes`. A newer binary reads the row of the newest
version measured until you measure it again.

`python preflight.py --fixture` runs the planted cases over a scratch repository; `--live` launches
one short act per class your store holds and prints each outcome, never a value. `python launch.py
--fixture` runs the per-role, credential-read and bare-default cases the same way.

## What the spike recorded

`harnesses/claude-code.toml` holds one `[[capability]]` row per measurement, with the day it was
measured and the `claude --version` it was measured on:

| Row | What it says |
|---|---|
| `subagent-start`, `subagent-stop` | whether those hooks fire for a Workflow agent |
| `subagent-stop-killed`, `-owner-stopped`, `-stalled` | whether SubagentStop fires when the session is killed, an owner stops the agent, or the agent stalls; `unmeasured` where no program can trigger the case |
| `return-byte-match` | whether the return read from the agent's transcript equals what the Workflow received |
| `schema-return` | whether the session's result carries the act's answer as `structured_output` |
| `hook-hold-seconds`, `hook-hold-timeout` | the longest a PreToolUse hook held a call that then ran, and what happened when a hook outran its timeout |
| `permission-request` | whether an `ask` rule sends a Workflow call to the PermissionRequest hook |
| `single-agent-backend` | the backend picked as the key's default |

To re-read recorded measurements, run `spike.py --transcript <dir>` from the kit directory over a
directory of case directories; `spike.py --fixture --case env` checks, offline, that no session variable of
yours reaches a launched case, whose `case.toml` lists the keys it was handed; `spike.py --check` exits 1 when the catalogue's default and the
`single-agent-backend` row disagree. A fresh measurement, `spike.py --live --write`, needs a logged-in
`claude` and the live API, and takes about forty minutes. A row it could not trigger is written
`unmeasured`, and the run then exits 3 rather than 0.

## Harness adapters: capability tables, `runtime.harnesses` and install targets

Each harness gov runs through is an adapter registered in `points.toml` at `point.harness-adapters`,
today `claude-code` and `codex`. Its table, `harnesses/<name>.toml`, holds what the harness was
measured to do and where an install lands its files:

```toml
[install]
skill = ".claude/skills"

[[capability]]
name = "permission-request"
value = "yes"
measured-on = "2026-12-04"
binary-version = "2.1.332"
```

A row is written only from a measurement, never from documentation or help text. A row whose value is
`unmeasured` counts as absent: nobody has measured it yet, so anything that needs it refuses rather
than guesses. Every codex row is `unmeasured` today.

From the kit directory:

- `python harness.py capability <adapter> <name>` prints `<value> · <binary-version> · <measured-on>`,
  or `unmeasured` with exit 1. `--version <v>` asks for one binary version; without it the newest
  measured one answers. `check-wiring.sh`'s session arm reads `on-failure` this way, taking the first
  ` · ` field and reading exit 1 as `no`.
- `python harness.py --check` checks every table: an unknown capability name, a measured row with no
  date or version, a malformed date or version, or two rows for one name and version is refused.

`runtime.harnesses` names the harnesses your repository uses, `["claude-code"]` by default:

```toml
[runtime]
harnesses = ["claude-code"]
```

An install reads it at your committed HEAD and puts each Skill at the one `skill` target those harnesses
declare: `.claude/skills` for claude-code. A name with no adapter is refused, and so is a set where
no harness, or more than one, declares a Skill target. codex declares no Skill target yet, so under
`["codex"]` alone a kit that has a Skill refuses. A kit's adopter run by hand renders its Skill under `GOV_SKILL_HOME`, or
`.claude/skills` when that is unset.

**Hooks go to each harness you name.** An install writes gov's hook entries to the settings file of each harness in
`runtime.harnesses`:

| Harness | Its settings file |
|---|---|
| `claude-code` | `.claude/settings.json`, or the file that `GOV_SETTINGS_JSON` names |
| `codex` | `.codex/hooks.json` |

With `["codex"]` alone, no `.claude/settings.json` is written. The list of the hooks themselves is one file for both,
`.claude/hook-packs.json`, so that file is there either way. Entries you wrote yourself stay as they are. If you add a harness
later, run `govkit.py apply` again: an `update` writes a settings file only when it brings a new hook. Nobody has measured yet
whether Codex runs a hook by the command written there.

**Codex asks you to trust each hook.** It skips a hook until you do, and again after the hook changed. So `govkit.py apply`
prints one line for each hook that it wired for Codex, and `govkit.py update` one for each hook that it changed:

```text
codex — trust step · 1 hook(s) · codex · tools/runtime/dispatch.js
```

The words after the count are the command to run, `codex`, and the hook. Start `codex` in the repository: it says that hooks need a
review. Read them and trust them there. An update also leaves an order under `.governance/outbox/` with the hooks it changed and that
command, and an open `codex-retrust` row in the install receipt. [`govkit.py attend`](install.md#run-what-was-left) starts `codex`
from your own terminal and marks the row done. Leave the order's file where it is, since `govkit.py check` looks for it.

`python harness.py --check-targets` reads every kit descriptor and lists each one that spells a Skill
path as a literal instead of `{skill_home}`, or a `.claude/` path outside the targets claude-code's
`[install]` declares.

**The claude-code-only readers.** A few readers outside the kit descriptors and suites spell the
claude-code Skill path `.claude/skills/runlog/` or `.claude/skills/unattended/` itself rather than
`{skill_home}`, so under another harness they read nothing: the template-size leg's argv and its
budget rows (`tools/govkit/registry.toml`, `tools/gate-legs.json`, `tools/template-size-limits.txt`,
`tools/template-size-highwater.txt`), the policy kit's size cap and its plant (`tools/policy/caps.toml`,
`tools/policy/check_policy.py`), govkit's note on the rendered unattended Skill (`tools/govkit/govkit.py`),
and the kits' own prose: the Skill templates' level banners, the runlog README's scaffold line and
`.unattended.conf.example`. The unattended kit's check 31 resolves its Skill path instead:
`GOV_SKILL_HOME`, else `harness.py install-target skill` over your `runtime.harnesses`, else
`.claude/skills`.

## The conformance fixture: what each harness binary can do, `runtime.binary` and `runtime.owner-harness`

The conformance fixture, `conformance.py` in the runtime kit, measures what each harness binary on
this node can do and writes it where the readers look. Two tools write a capability table: the spike
and this fixture. Both write through one writer. A row replaces the row for that name at that binary
version, and every other row stays.

From the kit directory:

- `python conformance.py run --live [--binary <path>] [--write]` finds each binary: `claude` and
  `codex` on PATH, the application-bundled copies the adapter table's `[binary] app-paths` globs
  match, a path `runtime.binary` pins, and `--binary`. It then launches about fourteen short sessions
  per binary through the act launcher, in a scratch repository under your temp folder. It never
  passes a flag that skips permissions or hooks. Four of them measure the credential rows under an
  empty home with fake credential values, never yours: no credential, a setup token, an API key, and
  the setup token again under `--bare`. It spends your plan's tokens, so run it yourself
  when a binary changes; the merge bar never runs it. `--write` adds the rows to the adapter
  table with the binary version and today's date. It also adds the binary's `[[binary]]` row to
  the node facts: `binary`, `version`, `os`, `shell`, `bash`, `path`, `interpreters` (python and
  node), `measured-utc` and `conforms`. The run keeps its record and prints its path. Copy that
  record over the synthetic one under `fixtures/conformance/`.
- `python conformance.py run --replay <dir>` reads the same rows from a recorded run, through the
  same derivation, and compares each with the rows the record states. Exit 1 names any
  difference. A record whose `source` file reads `synthetic` is never written into a table. The
  claude-code record under `fixtures/conformance/` is composed from the spike's 2.1.332 cases, and
  the codex one from Codex's documented shapes, until a live run replaces each.

The rows, each one `[[capability]]` name:

| Row | What it says |
|---|---|
| `program-launch` | a session launched by a program returned a result |
| `preset-session-id` | `yes` the session id can be set in advance, `returned` the start event names it, `no` neither |
| `start-event` | the stream line that names the session id, `<JSON object type>:<field>`: `system:session_id` or `thread.started:thread_id` |
| `resume`, `headless-fork` | a session resumes, and forks into a new id, headlessly |
| `schema-return` | the result carries the schema's structured output |
| `hook-events` | each event the packs hook fired, with the payload fields they read (`fired`, `missing`) |
| `on-failure` | a hook that crashes under `onFailure = "block"` denies the call |
| `hook-trust` | a hook edited after Codex trusted it is `skipped-after-edit` or `ran-after-edit` |
| `live-inbox` | a message sent while the session runs is answered |
| `transcript-home`, `transcript-retention` | where transcripts are kept, and for how many days (`cleanupPeriodDays`) |
| `hook-bash` | which bash a hook runs in; `missing` lists which of `sed`, `awk`, `grep`, `mktemp` do not resolve, and `timeout` says whether it is coreutils' |
| `credential-read` | how the harness reads each credential class, `<class>=<how>` joined by `; `: `env:<variable>` for a variable it read, `harness-store` for its own login; claude 2.1.332 reads `setup-token=env:CLAUDE_CODE_OAUTH_TOKEN; oauth-shared=harness-store; api-key=env:ANTHROPIC_API_KEY` |
| `bare-default` | `no` when `-p` reads the setup token and `--bare` does not, `yes` when neither does; claude 2.1.332 reads `no` |

A row the run could not observe reads `unmeasured`, never `no`. A binary conforms when
`program-launch`, `schema-return`, `hook-events` and `on-failure` read `yes`, and
`preset-session-id` reads `yes` or `returned`. `runtime.act-harness` reads these same rows.

`runtime.binary` picks the binary the runtime uses for an adapter: `newest-conforming` (the default),
`path`, `app-bundled`, or a pinned path. `python conformance.py binary claude-code` prints
`<path> · <version>`. It refuses with `binary — none conforming` when no `[[binary]]` facts row that
conforms answers the value. `runtime.owner-harness` names the harness the owner's sessions run.
`auto`, the default, matches the running session to an adapter's `[detect]` row: claude-code's is the
`AI_AGENT` prefix `claude-code_`. A harness not in `runtime.harnesses` is refused. Until a registry
admits a pinned path or a named harness, the policy kit refuses either value, so a caller passes the
value directly instead.

```toml
[runtime]
binary = "newest-conforming"
owner-harness = "auto"
```

`unattended.sh --preflight` prints `preflight — warn · <adapter> transcripts kept <n> days, shorter
than runtime.journal <m>` when a measured retention is shorter than the journal keeps. Under
`runtime.journal = "all"`, any finite retention warns, and an unmeasured retention warns too. These
warnings refuse nothing. Preflight does refuse when the node the facts measured is below the node
floor, `[toolchain] node` in the runtime kit's descriptor, and the refusal names both versions. Node
runs every hook fragment that names no interpreter. `python conformance.py --check-toolchain` checks,
in both directions, that each kit shipping such a fragment declares `toolchain = ["node"]`. The runtime
kit's floor table is its own declaration, and a `[toolchain]` table in any other kit declares nothing. It
also checks that the deploy answer `toolchain_notes` names node and its floor.

## Host adapters and cadence witnesses

A host is where the supervisor and its sessions run. Each one is an adapter registered in `points.toml`
at `point.host-adapters`, today `os-scheduler`, `requesting-node` and `session-start`. The first two are the
node tick, the task you register as `gov-resume-tick`; the third is [a session's start](#the-tick-of-a-sessions-start):

```toml
[[adapter]]
point = "point.host-adapters"
name = "os-scheduler"
tick = "gov-resume-tick"
remote-time = "http-date"
custom-refs = true
auth-class = "ambient"
```

`tick` names the task the tick runs under. `remote-time` says how a node reads the remote host's clock:
`http-date` or `none`. `custom-refs`, `auth-class` and `fallback` say how the host reaches your remote:
see [the transport points](#the-transport-points-lease-stores-doorbells-and-offer-sources). From the kit
directory:

- `python hosts.py --check` checks every host row. A row with no `tick`, a `remote-time` outside the
  two, or any field that looks like a credential, such as a URL carrying a user and token, is refused;
  so is one missing `custom-refs` or `auth-class`, or `fallback` where `custom-refs` is `false`. The
  row's grant is checked as every adapter's is. It exits 1 naming each refused row.
- `python hosts.py ready <name>` asks whether the tick is registered: `schtasks` under Git Bash on
  Windows, the crontab listing elsewhere. It prints `host — <name> · ready` (exit 0),
  `host — <name> · not registered` (exit 1), or `host — <name> · could not ask · <why>` (exit 2) when
  the command it asks with is not there. "Could not ask" never means either answer. A name with no row
  exits 2. `session-start` has no scheduled task, so it reads `ready` only inside the tick a session's start runs.

A cadence item runs once per period across every node that shares the remote. Its period key is the
ISO week, `2026-W44`, or the ISO date, `2026-10-26`, of a UTC instant:
`python cadence.py period weekly --at 2026-10-26T00:00:00Z` prints `2026-W44`. A third kind,
`every-session`, names the session instead of a date. Its key is `s-` and 12 hex digits, such as
`s-a9b13c9a211b`, hashed from the environment variable `GOV_SESSION_ID`, and it does not move with `--at`.
The session or hook that runs the item sets that variable. Where it is unset or empty,
`python cadence.py period every-session` names it and exits 2.

`python cadence.py run <cadence> --period <key> -- <command>` runs the command under the period's
lease, `refs/gov/leases/run/<cadence>/<period>`. A lease record reading `landed` is the period's
witness: the run happened. It needs `RUN_CLAIMS="on"` and a session id, as every lease does, and prints
one line:

- `cadence — <cadence> <period> · witnessed by <tag>`: a node already ran this period; nothing runs.
- `cadence — <cadence> <period> · held by <tag>`: another node holds the lease now; nothing runs.
- `cadence — <cadence> <period> · ran · exit 0 · landed`: it ran, and its witness is written.
- `cadence — <cadence> <period> · ran · exit <n> · released`: it failed, and the lease is handed
  over, so the next wake runs the period again.
- `cadence — <cadence> <period> · not read · <why>` or `· not taken · <why>` (exit 2): the lease could
  not be read or written, so nothing ran.

The witness is read before the lease is taken and again after, so two nodes waking together run the
period once.

### Cadence items: `point.cadence-items`, the tick and the period's budget

A program that runs on a cadence, such as Maintain or the Loop Review, registers as an `[[adapter]]` row
of `points.toml` at `point.cadence-items`. The owning build adds the row. These ship:

- `release`: the daily [release](release.md) tick. It runs nothing where the `integrations` kit is not installed.
- `kits-cut`: cuts [a release of the kits](releases.md) on the host `kits.host` names. Everywhere but in gov it says
  `kits.cut — not installed: no deployer here`.
- `kits-currency`: measures [how far behind the kits](currency.md) this install is, as often as `kits.watch-cadence` says.
- `kits-adopters`: reads how far behind each adopter is, just as often. It has something to read in gov alone.
- `tracker-mirror`: copies your asks out for [a tracker](tracker-mirror.md) once a day, on the host `kits.host` names. It does nothing
  until you turn the copy on.

```toml
[[adapter]]
point = "point.cadence-items"
name = "loop-review"          # the cadence segment of the period lease
host-key = "maintain.host"    # the policy key naming the host it runs on
period = "weekly"             # daily, weekly or every-session; or period-key, below
run = ["{python}", "{tool}"]  # filled as a command adapter's: {tool} from kit and anchor, {prefix} the tool root
kit = "observability"
anchor = "loop_review.py"
events = []                   # landed, and the tags of record kinds, record.<kind>
tenancy = "local"
retention = "none"
region = "local"
grant = { service = "local", scopes = [], secret = "anonymous" }
```

To let a policy value set the period, write `period-key` in place of `period`, naming the policy key:
`period-key = "maintain.cadence"`. The tick reads that key's value each time. A row carries exactly one of
the two.

`python cadence.py --check`, from the runtime kit's folder, checks every row. It refuses a `host-key` or a
`period-key` the policy catalogue has no row for, a row with both `period` and `period-key` or with neither,
a `period` other than `daily`, `weekly` or `every-session`, a `run` that is not a non-empty argv list, an
event that is neither `landed` nor `record.<kind>`, and a `name` the lease grammar refuses. It prints one `· refused ·` line per refused
row and exits 1. Otherwise it prints `cadence — <n> item(s) registered` and exits 0. An empty point prints
`cadence — 0 item(s) registered · unarmed` and exits 2, so it never reads as a pass.

**The tick.** The node tick, `resume-tick.sh`, runs `python cadence.py tick` once after its supervisors.
For each row, in file order, the tick:

1. reads the row's host key through `policy.py get`, and asks `hosts.py ready` about that host;
2. takes the period from the row, or from its `period-key`'s value, and keys it, then reads the period's lease;
3. reads the period's budget, and while it is open, runs the program as `cadence.py run` does.

A row whose kit is not installed prints `cadence — <name> · not installed · <why>` before any of these.
A row that cannot go ahead prints one line and runs nothing: `cadence — <name> · <key> refused`,
`cadence — <name> · host <host> not ready`, or `· not read · <why>` when the remote does not answer.
A `period-key` the policy does not answer prints `cadence — <name> · <key> refused` too. A value that is no
period kind prints `cadence — <name> · period <value> refused`. An `every-session` row with no session id
prints `cadence — <name> · period every-session refused · <why>`, naming `GOV_SESSION_ID`: the scheduled
node tick holds no session, so host such a row where a session runs it. The tick goes on to the next row.
`resume-tick.sh --dry-run` passes `--dry-run` on: each row prints its decision with ` (dry-run)` and no
lease is taken. `--now <UTC instant>` keys the periods at that instant instead of now.

**The `landed` event.** A row whose `events` names `landed` is also woken by a landing. After the host reads ready, the tick
asks the remote for the newest landing on the default branch: the newest commit that has a [landing record](deploy.md), whatever was
landed on top of it since. The program runs once for that commit, under the lease `run/<name>/<first 12 digits of the commit>`, even
where the row's own period was already witnessed. Two landings between two ticks wake it once, for the later one. A remote that
does not answer prints `cadence — <name> · landed · <why>` and wakes nothing.
An event `record.<kind>` wakes nothing yet: it says which records the program writes or waits for.

**The period's budget.** Each period has its own rework budget. The total is the base of
`flow.rework-budget`: 4 under the default `4+2`, since a period has no units. The spend is the number of
`released` records on the period lease's chain, one for each run that failed. Nothing is typed beside the
chain. A wake that finds the lease held, or the remote silent, writes no record and spends nothing.
`python budget.py state --key run/<cadence>/<period>`, from the loop kit's folder, prints
`open <spent>/<total>` or `exhausted <spent>/<total>`.

**The two endings.** An exhausted period ends as `flow.on-exhausted` says, read by
`budget.py ending --key run/<cadence>/<period>`:

- `best-effort-ending`, the default, and `close-incomplete` both end the period: the tick takes the lease
  and releases it `--as aborted`, printing `cadence — <name> <period> · budget spent 4/4 · ending
  close-incomplete`. Later wakes print `· ended aborted` and run nothing.
- `park-for-owner` writes nothing. Each wake prints `cadence — <name> <period> · parked · budget spent
  4/4` until the next period begins with a fresh budget, or you end the period yourself with
  `unattended.sh --lease acquire run <name> <period>` and then `--lease release run <name> <period>
  --as aborted`.

A program that fails every time spends a daily period in five wakes, about fifty minutes on the
ten-minute tick, and runs again the next period.

### The tick of a session's start

`session-start` is the host for a machine with no scheduled task, and the default of `kits.host`. Its hook, <!-- usage: hook:session-tick a223510c -->
the `session-tick` pack, runs `session-tick.sh` when a session starts or resumes. The hook starts the tick in the background and
returns at once, so a session never waits for it, and a tick that fails never fails the session. What it did is in
`<git-common-dir>/gov/session-tick.log`, which starts over once it is past 256 KB.

The tick runs `cadence.py tick` with the session's id set as `GOV_SESSION_ID` and `CLAUDE_CODE_SESSION_ID`, so an
`every-session` row is keyed and a lease can be taken. It then runs `python kits_cut.py session`, which cuts what a daily row could not:
under `kits.cadence = "every-landing"`, and under `owner-cut` with `kits.watch-cadence = "every-session"`. With no session id in
what the harness sent, it runs neither and says so in the log.

Wire the pack as any other, from the target's root:
`python <prefix>/settings-merge.py --fragment <prefix>/runtime/session-tick.fragment.json`. The deployer does it for you at the
next `update`. Under `kits.host = "os-scheduler"` the node tick holds no session, so it can take no lease: a cadence row there
prints `· not taken ·` and runs nothing.

## The transport points: lease stores, doorbells and offer sources

Three more points in `points.toml` say how coordination travels between nodes:

- `point.lease-stores`: where a lease lives and how it is fenced. Its one adapter is `git-refs`, the
  unattended kit's lease verbs writing `refs/gov/leases/*` on your remote. Its tenancy is `project`, its
  retention `forever` (a tombstone is pruned only by `--lease prune`) and its region `remote`.
- `point.doorbells`: a live channel a mail post rings once its message is in the mailbox. A ring carries
  only the message's mail ref and id. No doorbell adapter ships; `deps.messaging` admits a doorbell's name
  once an `[[adapter]]` row at `point.doorbells` registers it, and refuses any other name.
- `point.offer-sources`: where a node finds the units it may claim. Its one adapter is `node-pick`, the
  node's own pick.

Every host row at `point.host-adapters` also declares whether its remote takes custom refs:

```toml
[[adapter]]
point = "point.host-adapters"
name = "requesting-node"
tick = "gov-resume-tick"
remote-time = "http-date"
custom-refs = true          # can this host push a refs/gov/ ref?
auth-class = "ambient"      # the remote's credential: ambient, token or oauth
# fallback = "branch"       # only with custom-refs = false: branch or none
```

`custom-refs` and `auth-class` are required, and `fallback` is required when `custom-refs` is `false`;
`python hosts.py --check` refuses a row missing one, naming the field. Each shipped host declares
`custom-refs = true` and `auth-class = "ambient"`, which is how they behaved before the fields existed.

The fallback applies to the host your `run.host` policy key names. With `fallback = "branch"`, every lease
the unattended driver writes or reads moves to `refs/heads/gov/leases/<rest>`: `--lease acquire build fx`
writes `refs/heads/gov/leases/fx/build`. Mail and binding refs do not move. With `fallback = "none"`,
every `--lease` act prints `lease — not acquired · host <name> writes no refs`, exits 2 and writes
nothing.

To learn whether your remote can hold the lease store, run its conformance probes from the runtime kit's
directory against a remote it may write scratch refs to:

<!-- run: no — writes scratch refs to a remote you name, and carries placeholders the shell reads as redirects -->
```bash
python lease_store.py conform --remote <url> [--host <name>]
```

It prints one line per probe, `<probe> — pass` or `<probe> — fail · <why>`, and exits 1 if any probe
failed:

- `fence`: a holder whose lease was taken over cannot land a branch and a beat on the old lease tip, and
  the lander refuses a fence beat that is the lease tip itself.
- `tombstone`: a claim queued against an absent lease loses to another holder's claim, and to that
  holder's `landed` tombstone, which stays on the remote after the release. A store that prunes the
  tombstone fails, naming the queued claim that won.
- `atomic-landing`: one atomic push of a branch, a lease beat with `renews: no` and a mail ref writes all
  three, and the lease still reads `live`. A remote that refuses any of them leaves the branch and the lease
  unmoved.
- `host`, with `--host <name>`: a host declaring `custom-refs = true` must be able to push a scratch
  `refs/gov/` ref, else `host — fail · <name> declares custom-refs and the remote refused <ref>`; one
  declaring `fallback = "branch"` must be able to push a scratch branch.

The probes write only under `refs/gov/conform/` (and `refs/heads/gov/conform/` for a branch fallback) and
delete what they wrote. A remote that does not accept `git push --atomic` fails `fence` and
`atomic-landing`; set `fallback` on the host that uses it.

## The node profile

Each machine has one profile describing it, kept outside every repository in the node home: the
folder `GOV_NODE_HOME` names, else `%LOCALAPPDATA%\gov` on Windows,
`~/Library/Application Support/gov` on macOS and `~/.local/state/gov` elsewhere. The file is
`profile.toml`:

```toml
schema = "1.0"
fleet-tag = "d"        # this node's tag in tools/playbook/fleet.toml
capacity = 6           # how many agents this node runs at once

[hardware]
cpus = 16
memory-gb = 32

[[harness]]
name = "claude-code"
plan-tier = "max"
pool = "personal"

[[project]]
name = "coding-governance"
share = 2

[[project]]
name = "another-repo"  # no share: an equal share, read as 1
```

No other field is accepted, and a value that looks like a credential is refused. To see the profile,
run `python tools/runtime/profile.py show`; add `--repo <root>` to check its `fleet-tag` against
that repository's fleet registry. <!-- usage: script:tools/runtime/profile.py#show 1348c39f --> It exits 0 for a good profile, 1 when there is none, and 2 for one
it cannot accept, with the reason.

To change it, run `python tools/runtime/profile.py set <field> <value>` yourself, in a terminal: <!-- usage: script:tools/runtime/profile.py#set fc722c2e -->

- `fleet-tag`, `capacity`, `hardware.cpus`, `hardware.memory-gb`
- `harness.<name>.plan-tier`, `harness.<name>.pool`, which add the harness if it is new
- `project.<name>.share`, or `project.<name> equal` to add a project at an equal share
- `harness.<name> absent` or `project.<name> absent` to take a row out

An agent's call has no terminal, so it is refused and shows the change it proposed instead. If the
file on disk is not valid, fix it by hand first: `set` will not edit a profile it cannot read.

## The node's facts and the clock offset

Beside the profile, the node home holds `facts.toml`: what gov measured about this machine, rather
than what you stated. Nothing in it is committed, and a value that looks like a credential is never
written to it.

```toml
schema = "1.0"

[clock]
offset-seconds = -8        # the remote host's clock minus this node's, or "-" when not measured
read-utc = "2026-12-05T18:19:05Z"
source = "http-date"       # how it was read, or why it was not

[git]
autocrlf = "true"          # core.autocrlf, or "-" when it is unset

[process]
start-ms = 29              # the median time to start python, over five launches
measured-utc = "2026-12-05T18:19:10Z"

[[user-guard]]             # one row per hook in your harness settings
event = "PreToolUse"
command = "node guard.js"
on-failure = "absent"      # its onFailure, or absent
```

From the kit directory:

- `python facts.py measure-clock` measures the clock offset. The host `run.host` names says how the
  remote's time is read: under `http-date` gov sends one HTTPS `HEAD /` to your remote's host, `https`
  or ssh remotes only, never following a redirect, and reads its `Date` header. A remote that is a
  local path, a `remote-time` of `none`, a timeout or a missing header writes `"-"`, with the reason in
  `source`, never `0`.
- `python facts.py measure-node` measures `[git]`, `[process]` and `[[user-guard]]`. The node tick
  runs it with `--due`, so it measures again once a day.
- `python facts.py offset` prints this node's offset, or `-`.

Each run of a lease heartbeat measures the offset first, and every lease record gov writes carries it
as one more line, `clock-offset: <seconds>` or `clock-offset: -`. An older record without the line
reads as `-`.

**When a lease expires.** A lease runs out after `leases.expiry-hours` with no renewal, judged by two
rules, either of which expires it:

- the observer rule: how long ago this node first saw the holder's last renewing heartbeat;
- the corrected rule: how old that heartbeat's own timestamp is once both clocks are corrected,
  `(now + this node's offset) - (beat-utc + the holder's clock-offset)`.

So a holder whose clock runs an hour fast cannot keep its lease an hour too long, and a holder that
reports a wrong offset still loses its lease once this node sees no renewal. When either offset is
`-`, the observer rule judges alone.

## The node beat: what a heartbeat publishes about this node

Each lease heartbeat, `unattended.sh --beat`, also publishes this node to the project whose lease it renews,
as seven more lines on the lease record after `clock-offset`. The node's fleet tag is the record's own
`fleet-tag`. No other write of a lease record carries them.

```
node-capacity: 6
node-free-slots: 2
node-load: 0.25
node-load-source: system-times
node-hold: none
node-plan: claude-code · unknown · none · - · personal
node-unaccounted: 0
```

- `node-capacity`: the profile's `capacity`.
- `node-free-slots`: the capacity less the slots of every live reservation in the node ledgers, every
  project's together, never below 0.
- `node-load`: how busy the CPUs are, a fraction from 0 to 1. `node-load-source` says how it was read:
  `loadavg`, the one-minute load average over the CPU count, where the system has one; `system-times` on
  Windows, the busy share of CPU time since the previous heartbeat, whose sample the facts file keeps as
  `[load]`. The first heartbeat with no sample prints `-`. Neither runs a command.
- `node-hold`: `none`, or one `<pool>@<reset utc>` line per pool of the plan ledger under a limit hold.
- `node-plan`: one line per profile harness, `<harness> · <allowance hours, or unknown> · <reading source> ·
  <reading age in seconds, or -> · <pool>`.
- `node-unaccounted`: how many of the profile's projects have never charged the ledgers.

With no profile every value is `-`. Only counts, decimals, UTC times, `none`, `-` and the profile's own
harness and pool names are published: no project name, build, unit, act or path. A line outside that,
such as a pool named for another project's build, refuses the whole set, `beat — refused · <key> · not a
node value`, and the heartbeat renews the lease with no node line.

From the kit directory, `python beat.py render` prints the lines the next heartbeat publishes, and
`python beat.py fixture` runs its cases over a scratch node home.

To read the values back, run the unattended driver's `--lease fields` with the keys you want. It prints one
TAB-separated line per lease: the lease's name, then each key's value in the order you named them.

```text
$ unattended.sh --lease fields node-capacity node-free-slots offer
fxPick	6	2	-
gyPick	-	-	b/s1
```

`-` means the lease's newest record holds no such value. Only a heartbeat writes the `node-` keys, so a lease whose
newest write was something else reads `-` until its next heartbeat. A key written twice, as `node-hold` is for two
held pools, prints every value joined by `; `. The command writes nothing, and a key it does not print is refused
with the list of those it does.

To see which nodes are working in a project, run `python beat.py members --repo <root>`, or leave `--repo` out to
read the project you are in. It prints one line per node that holds a live lease there and has beaten on it, sorted
by fleet tag:

```text
$ python beat.py members
a · capacity 6 · free 2 · load 0.25 · beat 2026-12-19T10:15:00Z
```

A node holding several live leases is listed once, from its newest heartbeat. A node whose heartbeats stopped for
longer than `leases.expiry-hours` is not listed, and neither is one that holds no live lease in this project. The
list is read each time and stored nowhere. Three answers are not a list:

- `beat — no live node beat`, exit 0: the leases were read and none carries one.
- `beat — members not read · RUN_CLAIMS is off, so no lease is read and none is taken`, exit 2: the project takes no
  leases, so there is nothing to read.
- `beat — members not read · <the command, its exit and its last line>`, exit 2: the read was refused or the remote
  did not answer, so who is working is unknown rather than nobody.

## Grants and secrets: `runtime.secret-scan` and `runtime.secret-home`

Every adapter row of the point registry, `points.toml`, says what it may reach with a `grant`:

```toml
[[adapter]]
point = "point.notification-adapters"
name = "push-service"
grant = { service = "push.example", scopes = ["notify:send"], secret = "push-service-token",
          probe = ["python", "{kit}/push_probe.py", "--scopes"] }
```

`secret` is either `anonymous` or the NAME of a secret, never the secret itself: a name is letters,
digits, `_`, `.` and `-`, and a value that looks like a credential is refused. A row with scopes names a
`probe`, a command that prints the scopes the credential really grants, one per line. `grants.py --check`
in the kit directory lists every row whose grant is missing or malformed, and `grants.py register <point>
<name>` runs the probe and refuses the row when the credential grants a scope the row does not declare, or
when the probe cannot run, fails or prints nothing.

Where gov finds a secret by its name is `runtime.secret-home`:

- `os-keychain`, the default: the Windows Credential Manager entry `gov:<name>`, or on a Linux desktop
  `secret-tool lookup service gov name <name>`.
- `env-injected`: the variable `GOV_SECRET_<NAME>`, upper-cased with `-` and `.` read as `_`, which the
  service manager hands the process.

gov never copies or writes a secret anywhere.

Every push is checked before it leaves: the pre-push hook looks for each adapter's secret value, and
its base64, percent and hex encodings, in every pushed commit message and every file the push adds or
changes, `memory/` records and `refs/gov/` objects included. It prints one line per adapter row:

```
secret-scan — pre-push · point.fixture/fixture · value yes · commits 1/1 · blobs 1 · matches 0 · id -
```

`value` is `yes`, `no` (the secret could not be found where `runtime.secret-home` says) or `anonymous`.
`commits` is the commits read against the commits the push carries, or `none carried`. `id` is a code
drawn fresh each run, so the line shows that a value matched and never which. The line is also kept in
the push's run log.

`runtime.secret-scan` says what else runs beside it. Under `value-gate+shape-report`, the default, a
line `secret-shape — pre-push · <kind> <count>` reports text that looks like a credential, such as a
GitHub token, and never stops the push. Under `value-gate` only the value check runs:

```toml
[runtime]
secret-scan = "value-gate"
secret-home = "env-injected"
```

**When a push is refused with `secret-value`.** Either a secret's value is in what you pushed, or the
check could not measure the push (a "dead probe"). For a value: take it out of every commit that carries
it, rewriting those commits, and rotate the credential, since a value that reached a commit counts as
leaked. For a dead probe: make the secret findable where `runtime.secret-home` says, then push again.
`git push --no-verify` skips this check along with every other.

**Coordination writes and adapter payloads are scanned for token shapes.** Leases, beats, mail and
request records leave your node through the record door, and the door refuses any of them whose message
holds text shaped like a credential, before anything is pushed:

```
door — refused · refs/gov/mail/<slug>/<tag>/<session> · token-shape github-token · population mail
```

The populations are `lease`, `mail`, `beat`, `mirror`, `request` and `adapter`; a lease renewed by a beat or
`--lease renew` is a `beat`. The refusal names the kind of credential and never its value. Take the value out
of what you were writing (a mail body, a lease's witness) and run the verb again. An adapter that publishes
anywhere other than a gov ref, such as the memory mirror or a notification channel, runs the same scan on the
bytes it is about to send and sends nothing on a hit:

```
python <prefix>/runtime/secret_scan.py payload mirror event.json
```

It exits 0 printing `scan — clean · mirror`, 1 printing `scan — refused · mirror · <kind> …`, and 2 for an
unknown population or a file it cannot read.

**A request's text is published redacted and bound to its intake.** When your session records a request
with `unattended.sh --request <file>`, it then publishes the text with `--request-publish <content key>`:
only a session whose binding reads `owner: yes` may, and only for words it typed here. The text is redacted,
each credential becoming `<redacted:<kind>>`, and written to the request's ref with a proof: the first 12 hex
of SHA-256 over the content key, the intake's digest, the redacted text's digest, the session and the fleet
tag. A node that claims the request (`--lease acquire request <key>`) checks that proof first and refuses an
unproven request with `request — <key> · unproven: <reason>`, such as `no text` for a request recorded before
this check, which stays unclaimable until its typing session runs `--request-publish`. The limit is the
door's own: a process outside the door that holds push rights to the remote and computes the proof is not
stopped. <!-- usage: verb:unattended.sh:--request-publish ee8ebc41 -->

## Hook packs: one dispatcher entry per event, `runtime.hook-failure` and `runtime.attended-judge`

Every kit's `*.fragment.json` is a pack. Besides its name, event, matcher, marker and hook path, a pack
names its `owner`, its `class` (`refuse`: its refusal blocks the call; `warn` and `record`: never
block), its `failure` mode (`closed` or `open`), its `budget-ms` and the policy `key` it reads, or
`none`. A Stop-time pack may name a `witness`, the record it leaves and the tool that reads it. A pack
that does nothing without some environment variable may name it as `needs-env`, in upper-case letters,
digits and underscores: the pack is not started where that variable is unset or empty.

`settings-merge.py` renders them: the packs go into the target root's `.claude/hook-packs.json`,
whatever settings file `GOV_SETTINGS_JSON` names, which is where `check-wiring.sh --check` reads it,
and `.claude/settings.json` holds ONE hook entry per event, which runs
`node <prefix>/runtime/dispatch.js <Event>`. Never edit either file by hand: re-run the kit adopters,
or `python <prefix>/settings-merge.py --fragment <file> ...` for one kit or several, and run <!-- usage: script:tools/settings-merge.py c7e588b1 -->
`bash <prefix>/check-wiring.sh --check`, whose `packs` lines grade the result. The render refuses <!-- usage: script:tools/check-wiring.sh 49b42492 -->
when the runtime kit is not installed, since every entry it writes runs that kit's dispatcher.
A call naming one fragment adds or refreshes that kit's packs and keeps every other kit's: it reads
the table, sets those rows and re-renders every entry from the whole table. Each row records its
`fragment` path, and the table lists each event's packs by that path, then by name, so the same
fragments render the same table whatever order they were wired in.

`check-wiring.sh` reads each fragment's keys through `settings-merge.py --resolve-pack`. A fragment
missing a pack key reads `UNWIRED <arm> — <fragment> declares no marker/matcher/event/hook_path`;
with no merger installed, or no python to run it, the fragment is not read at all, and the line says
`was not read` and names the merger to install at the install's own prefix.

The dispatcher runs the packs whose matcher takes the call, in fragment-path order. The first refusal from a
`refuse` pack ends the run and is the answer; the contexts the packs add are joined. On `UserPromptSubmit` a
refusal is emitted as the pack gave it, and its context joined; `PostToolUse` packs record and add context
but never refuse; `StopFailure` and `SessionEnd` packs only record, so nothing they print is emitted.

A pack whose `needs-env` variable is unset or empty is passed over without a journal line, so it can neither
refuse nor fail. The render grades only the shape of the name: a misspelled one passes, and that pack then
never runs.

**How a pack says why it refused.** A `refuse` pack declares a `refusal` list, one entry per rule it
refuses under: `rule` (lowercase words joined by `-`, once per pack), `remedy` (one line, at most 200
bytes) and `actor`, who carries the remedy out: `self`, `producer`, `driver`, `owner` or
`build:<slug>`. A `warn` or `record` pack carries no `refusal`.

```json
"refusal": [{"rule": "gate-shapes", "remedy": "leave the bar to the main loop", "actor": "self"}]
```

The pack ends every refusal, on stderr or in a `{"decision": "block"}` object's `reason`, with the line
`rule — <rule>`. The dispatcher takes that line off and ends the reason with the declared one:

```
refusal — <pack> · rule <rule> · actor <actor> · remedy <remedy>
```

The rest of the pack's text, its first line included, stays as the pack wrote it. A refusal with no
rule line, or one naming a rule the pack does not declare, counts as a failed pack (below).

The render refuses a fragment, writing neither file, when a `refuse` pack has no `refusal` or an empty
one, an entry missing a field, an actor outside the five, a remedy with a line break or over 200
bytes, a rule declared twice, or when a `warn` or `record` pack carries one. To see what a fragment
declares, run `python <prefix>/settings-merge.py --resolve-pack <fragment>`: it prints one
`refusal.<rule>=<actor> · <remedy>` line per rule, or the refusal naming the file and the field.
`check-wiring.sh` checks both ways that every declared rule is spelled as a `rule —` line in the pack
script's directory and that every such line is declared. A source may also compose the line, joining the
rule to it at run time: `"rule — " + rule`, `"rule — %s"`, or a `{rule}` or `${rule}` placeholder after
the dash. In that source a declared rule counts as spelled where it stands whole between two equal
quotes, such as `"no-binding"`, and only if the command of a pack that declares the rule names the
source: `act-binding.js` as its script, or `inflight.py` as the argument of `pyrun.sh`. A quoted name in
any other file of the directory does not count. The check cannot see an undeclared rule in a composing
source, nor tell a rule's name quoted there for another purpose from its spelling.

**How a hook or a harness adds a message.** A hook's message text, and a Workflow harness's prompt
text, is never written in its code. It is a section of a template in the playbook kit's `templates/`
folder: `hook-message.template.md` for a hook, `harness-prompt.template.md` for a harness. A section
is a `## <key>` heading, then only slot lines:

```text
## hooks.gate-guard.run-lease.landed

<!-- units: message.hooks.gate-guard.run-lease.landed -->
<!-- slot: slug -->
<!-- slot: phase -->
```

- The key. A refusal is `hooks.<pack>.<rule>`, the pack and one rule of its `refusal` list, with a
  fourth `.<site>` segment where one rule has several texts. A context text is `hooks.<pack>.<name>`.
  A harness prompt is `harness.<script>.<stage>`.
- The units line selects the section's own `message.<key>`. Its text is the instruction units, the
  `[[unit]]` rows of the hook's kit's `instructions.toml`, whose `scope` names that member: level 3
  for a hook, 6 for a harness. A refusal's statement is a `constraint` whose `enforced-by` opens with
  the hook file's name, and its remedy is a `pointer`.
- Each slot line is a value the code passes at run time. It renders as a `{name}` line, filled once;
  any other brace, `{{...}}` included, is kept as written.

Then render: `python <prefix>/playbook/render_playbook.py --render-scope messages`. Each hook kit
gets one `messages.json`, and each harness script the region between its `/* gov:harness-prompts */`
and `/* /gov:harness-prompts */` lines, in its `.template.js` where it has one. Never edit either by
hand: `--check-render --scope messages`, and `--check-render` with no scope, are red when one is
stale, naming its path.

A hook calls the hooks kit's `render-message.js` with the key, its slot values and its own directory.
`renderRefusal` ends the text with the `rule — <rule>` line the dispatcher swaps; `renderMessage`, for
a context text, never does. `check-wiring.sh` reads a quoted `hooks.<pack>.<rule>` key opening a
`renderRefusal(` call as that rule's spelling, so the rule needs no `rule —` line of its own. A
missing table, key or slot value still renders a refusal, naming the key and why. A harness calls
`agent(renderHarnessPrompt('<key>', {...}))`, which throws naming the key and any slot left
without a value.

**What fails closed where.** A pack fails when it cannot start, exits with a code other than 0 or 2,
runs past its budget, or prints output that starts with `{` and is not JSON. Then:

- `runtime.hook-failure = "closed"`, the default: the call is refused, naming the pack and why.
- `runtime.hook-failure = "open"`: the call goes ahead and one `hook-failure` line is journaled.
- Where the policy names no value of its own, each pack's own `failure` field decides. The packs on
  `Stop` and `SubagentStop` say `open`, because a closed failure there would stop the session from
  ever stopping.
- A pack table that cannot be read fails closed. So does the dispatcher entry itself: it carries
  `onFailure: "block"` unless the policy says `open`.

```toml
[runtime]
hook-failure = "open"
```

**Who answers a permission prompt: `runtime.attended-judge`.** The dispatcher is the one hook on
`PermissionRequest`. A pack that allows or denies decides. With none:

- In an act session (`GOV_SESSION_KIND=act`, set by the launcher) the call is denied.
- `classifier-or-person`, the default: the dispatcher gives no answer, so the harness asks as usual.
- `allowance`: a call matching one rule of `runtime.attended-allowance`, written `Tool(pattern)` with
  `*` matching anything, is allowed. A compound command, one with `;`, `&`, `|`, a backtick, `<`, `>`,
  `$(` or a line break, is never allowed this way; it falls through to the person.
  A rule ending `:*` matches its prefix alone or followed by a space, so `Bash(git log:*)` admits
  `git log -1` and not `git log-tree`. A PowerShell call carrying `(`, `)`, `{` or `}` is never
  allowed this way either, because PowerShell runs a command inside a bracketed argument or a script block.
- `person`: the dispatcher never allows; every gated call is asked.

Under `allowance` or `person` the render also writes the baseline's `ask` rules into the tracked
settings, so a gated tool is asked even where another setting would admit it.

```toml
[runtime]
attended-judge = "allowance"
attended-allowance = ["Bash(git status:*)", "Bash(git log:*)"]
```

`check-wiring.sh --check` reds an `allow` rule in the tracked settings, a second `PermissionRequest`
hook, an entry on an event with no pack, and a pack whose dispatcher entry is missing.

**A hook no fragment renders: `[[foreign-hook]]`.** An entry in `.claude/settings.json` that no
fragment wrote is kept as it is, and `check-wiring.sh --check` reds it unless
`.governance/deploy.toml` declares it:

```toml
[[foreign-hook]]
event = "PostToolUse"
script = "path/to/the-script.js"
owner = "the unit that wired it"
why = "what it does and why it is not a pack"
```

A row whose entry is gone also reds. A foreign hook on `PermissionRequest` is never allowed.

**The git hooks run from a trusted copy.** `core.hooksPath` names `<git-common-dir>/gov/hooks`, a copy
of every hook tracked under `.githooks/` as the DEFAULT branch has it. `check-wiring.sh --session`
(run at session start) and `--fix` write the copy and the shared `core.hooksPath` in the primary tree
only, so in a linked worktree they move neither. Where `extensions.worktreeConfig` is true, a linked
worktree's own `config.worktree` value overrides the shared one: when that value points into a
checkout and the primary tree has already written the copy, `--session` or `--fix` in that worktree
moves that one value to the copy with `git config --worktree`. A value naming a directory outside
every checkout is kept and reported. A branch's own `.githooks/` is never copied, so a branch cannot weaken the hooks that
grade it. `check-wiring.sh --check` reds a `core.hooksPath` that points into a checkout, and
`push-main.sh` refuses to land, exit 2, naming both paths, when a trusted copy exists and
`core.hooksPath` names something else. A clone with no trusted copy yet lands with one line,
`hooks-path — no trusted copy yet · run check-wiring.sh --fix in the primary tree`: run that once
the change carrying the copy is on the default branch. A change to a hook takes effect once it has
landed and the next session in the primary tree has refreshed the copy. A refresh
replaces each hook whole, so a running push or commit finishes with the hook it started with.

The pre-commit, commit-msg and pre-rebase hooks refuse when they are killed by a signal (exit 128
plus its number), and pre-commit and commit-msg append one line to
`<git-common-dir>/gov/commit-witness.log` when they let a commit through. A KILL cannot be caught.

## What now: `next.py` and the `next —` line

`next.py <slug>`, run from the runtime kit's directory or by its path, asks the loop kit's position
engine where the build `<slug>` stands and prints the engine's lines, then ends with exactly one
`next —` line, the step to take. `next.py <slug> --json` prints the engine's JSON object with one more
field, `next_line`, holding that same last line. Asking writes nothing. The build skill
loops until that line opens `next — none · terminal`, and an open unattended run's stop guard names
`next.py <slug>` as the step to take before a turn may end.

The last line has two forms. When there is something to do, it names the item, its unit, who acts
and the item's key:

```text
next — item.build.base · unit TOOL-tPos-3 · actor command:build.base · key item.build.base@TOOL-tPos-3#30f8b7d0
```

Otherwise it says `none`, then the engine's answer and its reason:

```text
next — none · terminal · every unit deployed
```

It exits 0 for every answer but `invalid-input`, which exits 2. `next.py --tail <slug>` prints the
last line alone, for a command to end with; with no slug it reads `GOV_BUILD`, and with neither it
prints `next — none · unbound · no build named` and exits 0. The shape is defined once, in the
charter's micro-formats.

**Every declared command ends with the tail, or says it is terminal.** A kit declares a command as a
`[[command]]` row of its `kit.toml`, a `verb` and the `run` file beside it. `next.py
--check-commands`, the `runtime next tails` leg, reads every row: a row whose `run` file spells a call
to `next.py --tail` passes, and so does a row whose command has no next step, such as a check whose
exit its caller reads, when it says so:

```toml
[[command]]
verb = "seen-red"
run = "seen_red.py"
terminal = true
```

Any other row is a laggard, named `command.<kit id>.<verb>`. The check prints the count of commands,
terminal rows and laggards, and `unarmed` where no row exists, which is never a pass. The laggards are
held in the shrink-only list `memory/project/next-laggards.txt`: a laggard the list lacks is red, and
so is a listed name that is no longer a laggard. When you add a command, end its script with the tail
or mark the row `terminal = true`; after fixing a listed one, `next.py --check-commands --write` drains
its name. The check reads the `run` file and never runs it, so an early exit before the tail passes.

## The announcement: `step.py` and the `step —` line

While you attend a build, gov tells you which step, item and role it is about to take, and why, before
it takes it:

```text
step — fx · step.build · item.build.unit · gov-builder · unit TOOL-fx-1 is designed and unbuilt · writes product
```

The fields are the build, the item's step, the item, the role that acts (or the actor, for a command
item), the position engine's reason, and what the item may write. Nothing types the line: it is the
`step` shape of the charter's micro-formats, filled from the position engine's answer and the item's
declaration, and a reason holding ` · ` reads `, ` in it. `step.py <slug>`, run from the runtime kit's
directory or by its path, prints the line for where the build stands now. When nothing is to be done it
prints the `next — none · <answer> · <reason>` line `next.py --tail` prints instead. It exits 0, or 2
when the line cannot be filled (a charter with no `step` shape, an item no loop row declares, a kit not
found), naming why.

**When it prints.** The supervisor prints and records the line before each act it launches and each
command item it runs, while your `attendance` value adds `announce`: `announce`, `confirm-steps` and
`confirm-acts` do, and `unattended`, the default, does not, so nothing is announced unless you attend
(`lifecycle.py attend`, above). On the first beat you attend it records the current line once, ending
` · begins`, so you learn what comes next before anything runs; a restarted supervisor reads the log and
does not announce a second beginning. An announcement never holds work: a line that cannot be filled,
or an attendance value that cannot be read, is printed as a refusal and the act still launches.

**Where it is kept.** Each line is appended to `<git-common-dir>/gov/announce/<slug>.log`, on this
machine only, as `<utc> <line> · attendance <value>`.

## Starting a build: `run.py`, its client, and the hosted path

The supervisor drives a build whether you attend it or not, wherever this node can start one; your session is
then its client. Start a build,
from the runtime kit's directory or by its path: <!-- usage: script:tools/runtime/run.py f87d01c9 -->

```text
python run.py <slug>
```

**The verb.** It decides who drives, takes the build lease (`unattended.sh --lease acquire build
<slug>`; a refusal prints the lease's own line and exits 1), and hands the build over. When the
supervisor drives, it runs the node tick for that build alone, `resume-tick.sh --build <slug>`, which
starts the build's supervisor or finds it live, and then prints one `run —` line that names the driver. No
other build's supervisor is started, and the tick's other steps wait for the scheduled tick. Its last line
is always the `next —` line `next.py --tail` prints. Running it again is safe: the lease is yours already
and the tick finds the supervisor live, so a second one never starts.

**The `run —` line** says who drives, as the tick answered. It takes one of three forms:

```text
run — aFoo · supervisor · epoch 1
run — aFoo · this session drives · not started: run.host requesting-node not registered · next: python <path>/next.py aFoo
run — aFoo · driver not known · resume-tick: timed out after 600 s · next: python <path>/run.py aFoo
```

- **`supervisor`**: the build's supervisor started, was live already, or is being started by another tick. Your
  session is its client.
- **`this session drives`**: no supervisor started, for the reason the line gives. Your session drives the build
  itself, from the command after `next:`. `run.py` writes the marker described under "The hosted path" with the
  one line `driver session`, so a tick registered later starts no second driver.
- **`driver not known`**: the tick could not tell whether a supervisor runs, or it outlasted its bound and may
  have started one. Run the verb again, as the line says.

Once you have repaired what the reason names, `run.py <slug>` removes the marker, asks the tick again and hands
the build to the supervisor. The lines above the `run —` line are the tick's own;
`resume-tick: exited <n>` carries its reason when it refused.

**Who drives.** `run.py` reads `runtime.act-harness` through the policy kit and then two rows of that
harness's capability table, `subagent-start` and `schema-return`: the spike's proof that a role-typed
Workflow agent runs inside a headless act session and that its return reaches the session. Both `yes`,
the build is handed to the supervisor, and the `run —` line above says whether one drives. Any other value, `unmeasured` included, or a `runtime.act-harness` the policy kit
refuses, and your session hosts the driver instead, printing which row decided it:

```text
run — fx · hosted in session · schema-return no
```

It reads the rows at every `run`, so a binary that later fails its spike falls back without a rebuild.

**Following a build.** `python run.py <slug> --follow` prints its first line naming your controls
(`lifecycle.py pause|resume|withdraw <slug>` and `supersede`, which the supervisor honours at its next
beat), then every five seconds each new line of the announce log (above) and the `next —` line whenever
it changes. It stops at `next — none · terminal`. An interrupt ends the client, never the supervisor,
and it writes nothing.

**The hosted path.** When your session hosts, `run.py` writes the marker
`<git-common-dir>/gov/supervisors/<slug>.hosted` holding the lease's epoch, and `/build` follows its
hosted section. Before each harness call it runs `python run.py --host-act <slug>`, which asks the
position engine, mints the act exactly as the supervisor does, writes the act's named call and binding,
prints the `step —` line while you attend with `announce`, and prints the harness args with `act` set as
its last line; the Skill passes them unchanged. The act-binding pack then judges that `Workflow` call in
your session against the act's binding, named call and the marker's epoch: a call after the lease's
epoch moved is denied `stale-epoch`, and a call carrying no `act` is your own and keeps
`runtime.attended-judge`'s answer. A marker reading `driver session` names no epoch, so no act is hosted
there: `--host-act` refuses, exit 2, `run — refused · <slug> · this session drives the build, so no hosted act
is minted · next: python <path>/next.py <slug>`. A hosted build with a run passes `mode: 'unattended'` in each
harness call. Only a build with no run uses the harness's attended mode, and loses the checks that mode leaves out.

**One driver per build.** The node tick skips a slug whose hosted marker exists, printing `supervisor —
<slug> · hosted in session`; `run.py --host-act` refuses, exit 2, `run — refused · <slug> · supervisor
<pid> drives it`, while the slug's supervisor is alive; and `run.py <slug>` under the supervisor clears
a marker an earlier run left. So a model session never drives a build a supervisor can drive.

**The actor kinds.** Every item names an actor of one of five kinds, registered as `point.actor-kinds`:
the supervisor launches a role act for `role`, runs a command item through its adapter row for `command`
and `executor`, and holds `hook` and `owner`, asking again at its next beat. A kind with no handler is
refused and journaled. `python supervise.py --check-actors` prints each kind's handler and exits 1
naming any kind without one.

## Acts: the act id, `session: pending` and the act record

Every launch the loop makes is one **act**, and the act has its own id, minted before anything starts:
`act-` and twelve hex digits, derived from this node's fleet tag, the work order's instance key and the
launch time. `build_act_launch` in `act.py` wraps `launch_act`, writes the act's pending record under
`.git/gov/acts/<act>.md` on this node (never committed) and hands the act its id as `GOV_ACT`.

The record also needs the harness's own session id, and how it arrives is a row of the harness's
capability table. Where `preset-session-id` reads `yes`, the launch passes `--session-id <uuid>` and the
record holds that id at once. Where it reads `returned`, the record holds `session: pending` until the
harness prints the event its `start-event` row names, `<JSON object type>:<field>`. A harness whose rows
say neither is refused before anything starts, as "What a launch is granted" above shows.
`python act.py --fixture --case shipped-table` prints which branch the shipped claude-code table selects.

Nothing is committed for an act while its record reads `session: pending`: `act.py ready <act>` exits 0
once the id is there and 1 while it is pending, and `act.py read <act>` prints the record. A start event
that never arrives fails the launch: after 60 seconds (`GOV_ACT_START_SECONDS` changes the bound) the act's
processes are killed, the record reads `state: failed` and the launch prints
`act — launch failed · <act> · no start event in 60s` and exits 3.

When the act ends, `act.py record <act> <result.json> --build <slug>` writes its **act record** once,
through the record door (`gov_record.py new act`), a file `<date>-build-<unit id>-act-<n>.md` in the
build's `build/` folder, caused by the build's first unit. Its fields are `Act`, `Item`, `Work-order`,
`Harness`, `Session`, `Node`, `Cause`, `Epoch`, `Transcript` (`transcript=<harness>:<session>`),
`Tokens-in`, `Tokens-out` and `Wall`. The cost and the wall come from the session's JSON result, its
`usage` and its `duration_ms` (`7m47s`), never from a clock on this machine. Two policy keys choose what
it may carry:

- `trace.cost`: `tokens+wall` (the default) writes all three; `tokens` writes `Wall: withheld`; `none`
  writes all three `withheld`.
- `trace.identity`: `session` (the default) writes the harness session id in `Session` and
  `Transcript`; `act-only` and `salted` write both `withheld`.

```toml
[trace]
cost = "tokens"
identity = "act-only"
```

A run's record lists its acts under `## Units`: an `acts` count and one `act | session | tokens | wall`
row per act record added during the run. The run log's schema check admits a session id in that
`session` cell only, and only under `trace.identity = "session"`.

## Spend: what a build cost, the trend and `build.spend-cap`

A build's **spend** is derived from its act records, never typed: the `Tokens-in` plus `Tokens-out` of each, and
their `Wall`, summed by `spend.py` in the runtime kit's folder. It is tokens and wall time as `trace.cost` records
them, never money. An act record whose token fields read `withheld`, or an act that ended on this node with no act
record written, is **unrecorded**.

`python spend.py trend` prints one row per build that has act records, then the trend over
the builds the build index derives `CLOSED`:

```
spend — fx · 41200 tokens · 1h12m · 9 act(s)
spend — gy · 88010 tokens · 2h40m · 17 act(s)
spend — trend · 2 closed build(s) · p50 41200 · p90 88010
build.spend-cap — measured · the evidence suggests 88010; the owner sets it
```

- `build.spend-cap` reads `measured` in every preset: nothing is capped, and the trend's last line suggests the p90
  of the closed builds' spend as the `build.spend-cap` you might set. Setting it is yours, in the policy file:

```toml
[build]
spend-cap = 90000
```

- The close refuses unrecorded spend whatever `build.spend-cap` reads: `unattended.sh --close <slug>` runs
  `python spend.py check <slug>`, which prints one `spend — unrecorded · <act> · <why>` line per unrecorded act and
  exits 1, and the close refuses naming those lines. A `build.spend-cap` set while `trace.cost = "none"` refuses too,
  `spend — cap unenforceable · trace.cost none`, since no spend is recorded to hold it; with the key at `measured`
  under `none` the check prints `spend — not recorded · trace.cost none` and the close goes on.
- The cap's ending: once `build.spend-cap` holds a count, each act record written checks the build's spend, and at
  or past the cap it prints `spend — cap reached · <slug> · <tokens> of <cap>` and ends the build with
  `unattended.sh --exhausted <slug> --by spend-cap`, which parks the ending `flow.on-exhausted` names
  while rework budget remains. Its row ends ` · cause spend-cap · pick <ending>`, or
  ` · cause spend-cap · withheld policy` under `park-for-owner`. The cap is checked after the act that crosses it, so a
  build overruns its `build.spend-cap` by at most one act.

## Map reads outside a slice: `memory.project-map` and the count

The project map is delivered by slice: the structural roles receive it in their work order, and the unit
workers, the builder among them, receive none. A **map read** is a shell call running `gov map`, or its
stand-in `gov_map.py`, by a role. The `map-reads` pack <!-- usage: hook:map-reads d582f544 --> (`map-reads.js` in the runtime kit's folder, a `record`
pack at `PostToolUse`) sees every such call, and for one whose role reads outside its slice writes one
`map-read-outside-slice` journal line: the session, the act where there is one, the role and the
`memory.project-map` value, never the command's text. A main loop's or your own session's call names no role
and is never judged. The pack never blocks a call.

Which roles have the map in their slice, by `memory.project-map`:

- `structural-roles` (the default): every role whose `writes` class in `.claude/roles.json` is not `product`,
  so a `gov-builder` read is counted and a `gov-spec-writer` read is not.
- `every-role`: every role the roles index names.
- `owner-only`: no role; every role's read is counted.

A role the roles index does not name has no declared slice, and its read is counted. Until the work order's
`map` slot lands, the roles' `writes` stand in for it. A refused read of the key takes `structural-roles`.

`python map_reads.py count [--since <utc>] [--role <role>]`, in the runtime kit's folder, prints the count:

```
map reads outside a slice — 3 · gov-builder 2 · gov-skeptic 1
```

roles ordered by count then name, or `map reads outside a slice — 0` on none. **Until a `gov map` command
lands, the count reads 0:** no map command is in the tree yet, so no live call matches, and the 0 is for want of
a call, not of a read. A map command spelled through a variable or run from a script is not seen.

## The supervisor: its start, `run.host`, `runtime.relaunch`, the reconcile and the fence

Each build lease this node holds gets one **supervisor**, `supervise.py run <slug> --epoch <n>`, a
process that launches the build's acts and watches them. Nobody starts it by hand: the node tick,
`resume-tick.sh`, starts it after its worktree scan, for each build lease whose fleet tag is this
node's and whose status is `live` or `held`, and restarts it when it has died. Each start prints one
line:

```
supervisor — <slug> · started · adopted <n> · killed <m>
supervisor — <slug> · live
supervisor — <slug> · not started: run.host os-scheduler not registered
supervisor — <slug> · not started: this node holds no live or held build lease of it
```

`live` means the pid file `.git/gov/supervisors/<slug>.pid` names a supervisor that is still running.
`--dry-run` names the row and starts nothing. `--build <slug>` serves that build's lease alone and runs no
other step of the tick; `run.py <slug>` passes it. The last line above is its answer where this node holds no
such lease. A value that is no build slug is refused, exit 2, and starts nothing. Leave `--build` out of the
task you register: that tick must serve every lease.

**Where it may run: `run.host`.** The tick starts a supervisor only where the host `run.host` names is
ready, as `hosts.py ready <name>` answers. `requesting-node` (the default) and `os-scheduler` are both
the node tick itself, so each needs the tick registered on this node; a host with no row in the host
adapters prints `no host adapter <name>`, and nothing starts.

```toml
[run]
host = "requesting-node"
```

**The reconcile.** Before it starts a supervisor, the tick reads the runtime journal for every act the
build launched that has not ended. An act whose session is still alive, whose pid is in the build's
process ledger, and which was launched under the lease's current epoch is **adopted**: the new
supervisor takes it over, and it is journaled `act-adopt`. Every other live act session is killed and
journaled `act-killed`. So a supervisor that dies while an act runs leaves exactly one session on the
item once the tick has restarted it.

**One act session per act.** Every beat, once a minute, the supervisor asks the loop kit's position
engine what runs next. An act for a role launches one session through `build_act_launch`, under the
one `--settings` grant every act carries, never a permission-skipping flag or `--permission-mode`,
with `--max-turns` from `RESUME_TURNS`. A second launch on an item whose session is alive is refused
and journaled. When a session ends, the supervisor journals `act-exit`, with `witness=missing` where a
commit the act made never passed the `commit-msg` hook, and writes the act record. Decision, backlog
and run-record rows an act returns are committed by the supervisor alone, with `Pass: none`.

**Relaunch: `runtime.relaunch`.** A session that exits non-zero, ends on an error or runs out of turns
is launched again: `fresh` (the default) starts a new act, `resume` resumes the dead session with
`--resume <id>`. Relaunches of one item stop at `RESUME_ATTEMPTS`, counted over the item's life and reset
only by a new witness (see Progress below), journaled `relaunch` with `cap reached`; the item is then routed
back to its producer and launches nothing more.

```toml
[runtime]
relaunch = "resume"
```

**Limit holds.** When a session stops on a usage limit with a reset time, the supervisor launches
nothing until that time and journals `limit-hold`; its beat goes on.

**The fence.** Each beat re-reads the build lease from the remote. If another node took it over, its
epoch moved, so the supervisor kills every act session it launched, journals `act-killed` with
`reason=fenced` and exits 3.

**Agent slots: `runtime.agents-in-flight`.** Every session and supervisor of a clone counts its agents
against one **slot ledger**, `.git/gov/slots/`: one directory `slot.<k>` per agent in flight, holding
the reservation it belongs to, its owner (`act:<act>`), its run, its agent (`-` while only reserved),
a pid, a heartbeat and a ttl. Before each launch, a relaunch's too, the supervisor clears every slot
whose heartbeat is older than its ttl, then **reserves** the act's agents: the largest stage `cap` of
the workflow its item names (the most of a stage's agents in flight at once, never its `fan`), or one
agent for an item that names none. A reservation is all or nothing. When the slots in flight plus the
act's size pass the limit, nothing launches that beat and the supervisor prints

```
slots — <slug> · short · <i> in flight · <r> reserved · need <n> · limit <k>
```

and the act waits for a later beat. The supervisor beats each reservation it holds every beat, with a
ttl of three beats, and releases it when the act exits or the fence kills it; a supervisor that died
leaves slots whose heartbeat stops, and they are cleared once their ttl passes. The tick's reconcile
rebuilds an adopted act's slots, from the `slots=` its `act-launch` line carries, and releases a
killed act's, by its `res=`; a rebuild that passes the limit still happens, since the act already
runs, and prints `slots — <act> · rebuilt · over limit <k>`.

```toml
[runtime]
agents-in-flight = 4
```

`python slots.py status` in the clone prints the ledger, and `python slots.py reap` clears its stale
slots:

```
slots — 3 in flight · 3 reserved · limit 6
slot.1 · act:act-0a1b2c3d4e5f · act:act-0a1b2c3d4e5f · - · heartbeat 12s
```

If the policy kit cannot answer, the limit is the default, 6, and the line names why.

A cleared slot is never deleted in place: it is renamed into `.git/gov/slots/graveyard/` under a name
unique to that clear, so of two clears of one slot exactly one wins, and a slot claimed again in the
meantime is found there and renamed back. In the instant between that rename and the rename back the
slot is not counted, so a reservation made in that instant may pass the limit by one. Each `reap` first
deletes the entries of clears that died midway, and `status` ends with `graveyard · <n>` while any wait.
A lock the runtime waits on (`hold_lock`) is broken the same way when it goes stale, with the same window.

**Command adapters.** An item run by a command rather than a role runs only through its row at
`point.command-adapters` in `points.toml`. A row names the commands it serves, `run` and its `class`:
`idempotent`, safe to run twice, or `reconcile`, which adds a `probe` that exits 0 when the effect has
already landed. The landing (the row `lander`, which runs [`--deploy land`](deploy.md#run-the-deploy-steps))
is `reconcile`, probing whether the remote already holds the commit, so a landing that already happened is
recorded and never pushed twice; the other deploy steps and the bar are `idempotent`. `python supervise.py
--check-adapters` refuses a row with no class, another class, or a `reconcile` row with no probe, and exits 1
naming each. A row with `owed` names a command that is not built yet and the unit that will build it.

The journal lines are `act-launch`, `act-adopt`, `act-killed`, `act-exit`, `relaunch` and
`limit-hold`, each keyed by `act=`. `python supervise.py --fixture` runs every case over a scratch
install.

## The in-flight ledger: one session's spawns under `runtime.agents-in-flight`

The supervisor's reservations cover the acts it launches. A session's own spawns, its direct `Agent` calls and
the agents of each `Workflow` run, are bounded together on the same slot ledger by four hook packs, each running
`inflight.py` through the kit's `pyrun.sh`:

| pack | event | what it does |
|---|---|---|
| `inflight-admit` <!-- usage: hook:inflight-admit bdb587b4 --> | `PreToolUse` on `Agent\|Workflow` | reserves the call's slots, or holds the call until they fit |
| `inflight-launched` <!-- usage: hook:inflight-launched e33ab4a9 --> | `PostToolUse` on `Workflow` | keys the call's slots to the run its response names |
| `inflight-start` <!-- usage: hook:inflight-start 8b8e97fa --> | `SubagentStart` | counts a starting agent once |
| `inflight-stop` <!-- usage: hook:inflight-stop 2329c48d --> | `SubagentStop` | returns or clears a stopping agent's slot |

**What a call reserves.** An `Agent` call reserves one slot. A `Workflow` call reserves its harness's cap: the
largest stage `cap` the roles kit's `handoff.py stage-rows <script>` prints, the most of a stage's agents in
flight at once. Where the script serves no workflow, the call reserves one slot. Any of its agents past that
take a fresh slot when they start, so the total is never undercounted. Each slot is owned `session:<session id>`.
In an act session, the `Workflow` call takes over the reservation the supervisor already made for the act, so
the act is not reserved twice.

**The arming: `ledger` or `split`.** The ledger needs SubagentStop to fire for every agent, however the agent
ends. `python inflight.py mode` reads the harness adapter's four rows `subagent-stop`,
`subagent-stop-owner-stopped`, `subagent-stop-stalled` and `subagent-stop-killed`. All four `yes` gives
`ledger`. Anything else gives `split`, and so does a row it cannot read. The answer is the one line of the tracked
`inflight.mode` beside it: `mode --write` writes it, and `mode --check` exits 1 when the file and the rows
disagree.

| | `ledger` | `split` |
|---|---|---|
| direct spawn | admitted while the total plus one stays within the limit | admitted while the session's direct slots stay under `ceil(L / 2)` |
| `Workflow` call | admitted while the total plus its cap stays within the limit | one live run per session: held while an earlier run has no saved result |
| harness settings | `L` and `L` | `ceil(L / 2)` and `L - ceil(L / 2)` |
| an agent's slot | converted at its start, returned at its stop | none: each slot counts as in flight from admission, and a direct agent's stop clears one |

Under `split`, `python policy.py settings --write` renders `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` as the
direct share and `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS` as the rest. The spawn guard's settings rule bounds
each variable by that share, not by the limit. With no runtime kit, or under `ledger`, both carry the limit.

**The hold.** A call that does not fit is held inside the hook, in its turn in the admission queue (below), for as
long as the adapter's `hook-hold-seconds` row allows, less 10 s, and it is admitted as soon as it is first in line
and fits. A held call never starts over the limit. If it is still waiting when the hold runs out, it is handed to
the session's executor and denied with:

```
admission — waiting · 6 in flight · 0 reserved · limit 6
inflight — held 590s, hook-hold-seconds less 10s, and the Agent call still waits its turn
handed to this session's executor as ticket 01797244609431021200-13157b0a; its return: python admission.py wait 01797244609431021200-13157b0a
refusal — inflight-admit · rule held-past-hold · actor driver · remedy the admission queue takes the call over and re-asks once a slot frees
```

**Releases.** A run's slots are freed when its `Workflow` call's task notification reaches the session's
transcript. Every pack reads that through `handoff.py run-state`, from a byte cursor kept per session. A
direct agent's slot is freed when it stops.

**The sweep.** Once per session, a pack finds the harness process it runs under through process-monitor's
`scope.py --self-chain` and caches its pid and image under `.git/gov/slots/sessions/`. At most once a minute,
any pack clears every slot of a session whose cached pid no longer runs that image. These slots carry a ttl of
thirty days, so the supervisor's heartbeat reaper leaves them to this sweep.

`python inflight.py status` prints the ledger, then one line per owner:

```
inflight — split · 4 in flight · 0 reserved · limit 6
session:8c1d2e3f-0a1b-4c2d-9e8f-001122334455 · 4 in flight · 0 reserved
```

`python inflight.py --fixture` runs every case over a scratch repository.

## The admission queue: `admission.py`

Every agent spawn and `Workflow` call that asks for room under `runtime.agents-in-flight` waits its turn in one
queue per clone: the in-flight ledger's hold, the session executor, and the supervisor's launches. A caller takes
a ticket under `.git/gov/slots/queue/`, and only the first ticket asks for room, once a second, so nobody overtakes:
a one-agent call behind a four-agent call starts after it. A waiting call is never refused for want of a slot. A
ticket whose process has ended is cleared at the next ask.

**What a call asks for.** An `Agent` call asks for one slot. A `Workflow` call asks for its largest stage `cap`,
cut to the most it could ever hold: the limit under `ledger`, the Workflow share `L - ceil(L / 2)` under `split`.
So a cap of 4 under a limit of 3 asks for 3, and never waits for room it cannot have. The supervisor's acts ask
for the size it reads for them; an act larger than the limit is short at once and takes no ticket.

**Past the hook's hold.** The held call's hook payload is written to `.git/gov/admission/handed/<ticket>.json`,
and the session's executor, `python supervise.py serve --session <id>`, is started if none runs. It keeps the
call's ticket, launches the call as one act session when its turn comes, and writes the act's return beside the
ticket. The executor exits after five minutes with nothing to do.

`python admission.py wait <ticket>`, run in the clone, blocks until that return is written and prints it, exit 0,
or prints `admission — <ticket> · failed · <reason>`, exit 1. `python admission.py status` prints the queue:

```
admission — waiting · 6 in flight · 0 reserved · limit 6
ticket 01797244609431021200-13157b0a · session:8c1d2e3f-0a1b-4c2d-9e8f-001122334455 · agent · size 1
ticket 01797244610599090800-bcc56043 · session:8c1d2e3f-0a1b-4c2d-9e8f-001122334455 · workflow · size 3
```

The supervisor prints the same `admission — waiting` line, then its `slots — <slug> · short` line, on a beat whose
act must wait, and keeps the act's place for the next beat. `python admission.py fixture` runs every case over a
scratch repository; `--case <name> --plant <break>` stages a case's planted break.

With no measured `hook-hold-seconds` row there is no hold: a call that does not fit is denied at once with the
same notice, and a `limit-hold` journal line names the unmeasured row.

**The hook entry's timeout.** The dispatcher runs an event's packs one after another, so `settings-merge.py`
writes `"timeout"` on each event's dispatcher entry as the SUM of its packs' `budget-ms`, in seconds rounded up,
plus 10 for the dispatcher, wherever that passes the harness's default for that event, so no hold is cut short.
The default is 600 s, except 30 s for `UserPromptSubmit`, `Interrupt`, `PreModelSwitch` and `PostModelSwitch`,
10 s for `MessageDisplay` and 1.5 s for `SessionEnd`, whose hooks share it. Packs of 300000 and 400000 on one event
render `"timeout": 710`; packs of 20000 and 15000 render 45 on `UserPromptSubmit` and nothing on `PreToolUse`. An
`update` that lands `settings-merge.py` renders the wired entries again, unless `GOVKIT_RERENDER=0` is exported,
and leaves an unwired hook unwired.

## The node ledgers: `runtime.admission-scope`, the shares and `ledgers.py status`

Every project the node serves draws on the same plan and the same cores, so admission keeps two ledgers at the
node home (`GOV_NODE_HOME`, else the per-user state directory + `gov`), outside every repository:

- `ledgers/hardware.json`: the `reservations` (each `id`, `project`, `slots`, `kind`, `act`, `charged-utc`,
  `expires-utc`, and the plan reading it was admitted against, `plan-source` and `plan-age-seconds`), the projects
  `waiting` for room, and `projects-seen`, each project's last charge.
- `ledgers/plan.json`: the `pools`, each read as `allowance-hours`, its `source`, `read-utc` and `hold-until`, and
  the `reservations`' hours on each pool.

Each file carries `schema = "<major>.<minor>"`. An install that finds a major newer than its own (`1`) admits
nothing, prints `ledgers — refused · <file> · schema <v> is newer than 1`, and journals a `ledger-refused` line, so
an older install never counts blind on a node a newer one has migrated. A reservation past its `expires-utc` reads
as released. A charge or release carries the project as the basename of the repository's main worktree, and one
naming another project is refused `ledgers — refused · forged · …`.

**Every project charges both ledgers before each launch, whatever its scope.** The admission queue charges each
reservation it admits under the slot reservation's id; `slots.py release` and every removal through
`remove_reservation` release it. Its hours are its slots times the estimate for its item kind: the nearest-rank p90
of the `Wall` of that kind's act records once 10 of them exist, `runtime.act-ceiling` hours (1.5 by default) until
then. A `trace.cost` of `tokens` or `none` writes no `Wall`, so its estimate stays at the ceiling.

**`runtime.admission-scope`, one of `session`, `project`, `node` or `pool`, narrows only what this project's own
admission checks**, each value adding to the one before it, on top of the agents in flight under
`runtime.agents-in-flight`:

| `runtime.admission-scope` | checks before admitting |
|---|---|
| `session` | nothing more |
| `project` | this project's slots against its share of the profile's `capacity` |
| `node` | every project's slots against the profile's `capacity` |
| `pool` (the default) | the hours drawn on the act harness's pool (the profile's `[[harness]] pool`) against its `allowance-hours`, and nothing while its `hold-until` lies ahead |

A call that fails a check waits in the queue, its `ledgers — waiting · …` line printed once. A pool with no reading,
or whose hold has passed, is checked against nothing. The only reading today is the supervisor's limit hold: a
stall line naming a rejected limit writes the pool at 0 hours until its reset, so every project on the node stops
admitting on it until then.

**The shares.** A project contends while it holds a live reservation or waits. With one contending project its
cap is the capacity; with more, each one's is `floor(capacity * share / sum of the contending shares)`, at least
1, the shares the profile's `[[project]] share`, 1 where absent. Capacity 8 and shares 3 and 1 admit 6 and 2.

`python ledgers.py checks --scope <value>` prints the checks a value names, `admission-scope — pool · checks session
project node pool`. `python ledgers.py status` prints the pools, the reservations by project, the waiting projects,
and one `unaccounted — <project>` line for each profile project that has never charged, a project whose gov
predates the ledgers. `python ledgers.py fixture` runs every case over a scratch node home; `--case <name> --plant
<break>` stages a case's planted break.

## Act binding: the named call, the held epoch and the reconcile

An act session, one the supervisor launched with `GOV_SESSION_KIND=act` and `GOV_ACT=<act>`, may make
only the calls its act names, and only while this node holds the build's lease at the epoch the act
was launched under. This is act binding. Attended sessions are not touched: in any other session the
two packs below decide nothing. The launch also carries the act's committer, `GIT_COMMITTER_NAME=gov-act`
and `GIT_COMMITTER_EMAIL=<act>@gov-act.invalid`, so its commits name it.

When the binding cannot be written, for example with the remote unreachable, the supervisor launches
nothing, writes an `act-launch` journal line with `binding=failed <why>`, releases the act's slots and
tries again at a later beat.

**The named call.** Before the act session starts, the supervisor writes
`.git/gov/acts/<act>.named.json`, once:

- `tool`: `Workflow` when the work order names a harness script, else `none` (a headless act, where
  the session is the role agent itself). An act the supervisor launches is always headless; an act your
  own session hosts names the `script` its loop item declares;
- `target`: the script's path from the repository top, and `workflow`: the workflow entries whose
  harness is that script, as `handoff.py stage-rows` lists them. A script no entry names refuses the
  launch;
- `args-sha`: a hash of the harness args, `act` among them and `returns` left out;
- `task-sha`, and `allow`: the shell commands the act may run from its main loop, as permission rules
  such as `Bash(git status:*)`. They are the `allow` list of the act's loop item, hosted or supervised, and a
  relaunched act keeps the list of the act it replaces. An item with no list gives an empty one, and the
  act runs no main-loop shell command. No item gov ships declares `script` and `allow`, so an act runs one
  only where your own item lists it; [the loop page](loop.md) shows the two keys;
- for a Workflow act, `shape-workflow`: the one entry it runs, the work order's `workflow`, else the
  harness's only entry (a harness serving two, with none named, refuses the launch); and `shape` with
  `shape-parts`: that workflow's resolved shape, below. The act's args carry `roles` and `efforts`, the
  work order's where it gives them, else the shape's own.

**The shape digest.** `handoff.py shape-digest <harness> <workflow>`, in the roles kit, prints 12 hex:
the hash of `{"efforts": E, "fan": F, "roles": R}` as sorted compact JSON, where `R` is what
`harness-args <harness>` prints, `E` what `stage-efforts <workflow>` prints (`--model` passes through),
and `F` each stage key's `fan` from the workflow's stage rows, its kind's default where the row gives
none. `--json` prints the hash and the three parts. Run it twice and it prints the same hash; change
one stage's `fan`, role or effort level and it prints another.

**The role-harness rows.** `point.role-harnesses` in this kit's `points.toml` holds one row per harness
script the roles kit's `workflows.toml` names (`tier2-review`, `unattended-build`, `unattended-unit`, `experiment`, `plan-streams`):
its `script`, spelled as the `harness` token, and its `fan`, the most agents the script spawns at each
stage key, which is what the script's own literals spawn. `shape.py --check-rows` grades them and
prints `5 row(s) · 0 finding(s)` over a clean tree; it exits 1 naming a declared harness with no row, a
row naming no declared harness, and a stage key whose `fan` differs from the stage row's. A harness
with no row has no known fan, so every call to it differs in `fan`.

**The held epoch.** The supervisor's pid file, `.git/gov/supervisors/<slug>.pid`, carries a second
line, `epoch <n>`: the lease epoch this node holds. It is written when the supervisor starts and
removed when it exits or is fenced, so with no supervisor running every gated call is denied.

**The seven rules.** The `act-binding` pack, on `PermissionRequest`, <!-- usage: hook:act-binding cb843868 -->
decides each gated call (the tools of the permission baseline); it fails closed. Its twin,
`act-binding-early` on `PreToolUse`, <!-- usage: hook:act-binding-early c04c26b8 --> refuses the same
calls earlier, fails open, and never allows anything. The first rule that applies
answers:

1. no session binding, or one naming another act: denied, `no-binding`;
2. the act's published binding is missing here, malformed, or on another epoch than the held epoch:
   denied, `stale-epoch`, for subagents' calls too;
3. a call made by an agent inside the admitted Workflow: allowed (the guard packs judge it);
4. a main-loop `Workflow` call: allowed once, when its `scriptPath` is the target, its `args.act` is
   the act and its args hash to `args-sha`; a second call, or any field that differs, is denied,
   `unnamed-call`, naming each field. A call that matches is then hashed by the shape digest's rule,
   its `args.roles`, its `args.efforts` and its harness row's `fan`: equal to `shape`, it is allowed.
   Otherwise `roles.shape-enforce` decides: `refuse`, the default and what an unreadable policy reads,
   denies it, `shape`, naming each part that differs (`roles`, `efforts`, `fan`); `record` allows it and
   writes `.git/gov/acts/<act>.shape-mismatch.json` naming those parts;
5. a main-loop `Agent` call: denied, `agent-call`;
6. a main-loop `Bash` or `PowerShell` call: allowed only when an `allow` entry matches it, else
   denied, `shell-allow`; a command chained with `;`, `&`, `|` and the like never matches;
7. a main-loop `Write`, `Edit`, `MultiEdit` or `NotebookEdit` call: allowed in a headless act, denied
   in a Workflow act, `write-tool`.

A denied call is refused with its first line naming the rule, the act and what differs, and its last
line the dispatcher's:

```
BLOCKED by act-binding: stale-epoch · act-0123456789ab · stale epoch: the binding holds 4, the node holds 5
refusal — act-binding · rule stale-epoch · actor driver · remedy the supervisor fences or relaunches under the held epoch
```

| rule | actor | remedy |
|---|---|---|
| `no-binding` | `driver` | the supervisor relaunches the act, whose SessionStart writes its binding |
| `stale-epoch` | `driver` | the supervisor fences or relaunches under the held epoch |
| `unnamed-call` | `self` | call only the Workflow the work order names, once |
| `agent-call` | `self` | spawn agents only inside the named Workflow |
| `shell-allow` | `self` | use only the shell commands the work order allows |
| `write-tool` | `self` | write only from inside the named Workflow's role agents |
| `shape` | `driver` | the driver re-derives the work order's roles and efforts from the shape and relaunches |

**The reconcile.** No hook sees the agents a Workflow script starts, so when an act session ends the
supervisor reconciles them, the runtime kit's `act_binding.py reconcile <act>`, before it
journals `act-exit`. It reads the session's transcript on this node, each Workflow run under it, and
each run's started agents and their types, and compares them with the stage rows of the named call's
workflow entries: a role may start as many agents as its stages' `fan` adds up to in one entry, the
larger entry where a harness serves two. It prints one line, which the supervisor's log carries:

```
reconcile — <act> · <clean|void> · <n> agent(s) · <reason>
```

`void` means an agent of a type no stage declares (or of no type), more agents of a role than
declared, more than one run in the session, or a lookup that failed. A void act exits with
`witness=void`, so its commits never count as its item's witness and the item runs again. A session
with no Workflow run, or whose transcript is not on this node, reconciles `clean` with 0 agents.

For an act whose named call carries `shape`, the reconcile also reads each agent's `effort` and holds
the run to the shape: an agent's effort must be the level `E` gives a stage whose role is its type, and
a role may start no more agents than its stages' `F` adds up to. A difference adds
`shape efforts differs` or `shape fan differs` to the line; under `roles.shape-enforce` `refuse` it makes the act
`void`, and under `record` the act stands and the line says `, recorded`. An experiment act, below, is the
exception: it is held to its `[workflow.experiment]` table alone.

**The shape-run row.** The reconcile's last step, for an act with a shape whose workflow's kind is not
`panel` (a review harness writes its own row from its `review-shape` line), runs the runtime kit's
`shape.py row <act>`: one shape-run record through the record door, `gov_record.py new shape-run --act`,
with `Workflow`, `Shape`, `Shape-match` (`yes`, or the parts that differed at the call or in the run),
`Agents`, `Efforts`, `Out-tokens`, and the door's `Kind` `act`, `Act` and `Caused-by`, the build's
anchor unit. It is written once per act: a second run makes no door call. Its outcome ends the
reconcile line, `shape-run written`, `skipped` or `refused` with why.

**The experiment act.** A workflow entry of kind `experiment` runs variants over a frozen set of
cases, each `<variant>.<level>` key run as many times as its `[workflow.experiment]` table's `reruns`
says. One act runs every rerun still owed, in one call of the entry's harness:

- **the bound corpus**: the entry's shape gains a fourth part, `experiment`, holding the blob id of
  the cases file at HEAD and the table's `fan`, `reruns` and `variants`, so editing one line of the
  cases file or changing `reruns` changes the shape;
- **`done`**: before launch, the experiment's named call counts the reruns already run, the
  `Rerun` of the build's tracked shape-run rows for that entry, per key, and hands them to the harness as
  `args.done`, inside `args-sha`. No rows reads `done = {}`. When every key is spent the launch is
  refused, `experiment — <workflow> · reruns spent`, and no act starts;
- **the label grammar**: the harness starts at most `reruns[key] - done[key]` runs of each key and
  labels each agent `<variant>.<level>#<n>`, `<n>` counting from `done[key] + 1`; its
  `point.role-harnesses` row carries `labels = "variant.level#n"`, which `shape.py --check-rows`
  reds where absent;
- **the reconcile**: each agent is held to its label. A label that does not parse, a variant the table
  does not list, a key with no `reruns` entry, an effort other than `<level>`, an `<n>` past the key's
  `reruns`, a label that repeats a label an earlier agent carries, or a cases file whose blob at HEAD is
  no longer the bound one (a moved corpus) adds `experiment <cause>` to the line: `void` under
  `roles.shape-enforce` `refuse`, and under `record` the act stands and its rows say `experiment` in
  `Shape-match`. An experiment act is not held to `E` and `F`, nor to its stages' agent count: its
  efforts are its labels' levels and its runs at most each key's `reruns`. The table's `fan`, a bound on
  runs in flight at once, is the harness's contract and is not checked here;
- **the rows**: one shape-run row per `<variant>.<level>` the run started, with `Variant`, `Effort`
  (the level), `Rerun` (the runs of that key this act started), `Agents` and `Out-tokens` in place of
  `Efforts`. The next act's `done` is their sum.

A killed act's started runs count as run, so the next act starts only the reruns no act started.

`act_binding.py --fixture` and `shape.py --fixture`, beside it, run every case over scratch
repositories.

## Persisted returns: the store, `GOV_RETURN_KEY` and `deferred-platform`

A role agent's return outlives the session that spawned it. When an agent inside an act stops, the
`returns` pack on `SubagentStop` <!-- usage: hook:returns 2329c48d --> writes what it returned to the
node-local store `.git/gov/returns/<key>/<site>.json`, never committed:

- **The key** is the act's `GOV_RETURN_KEY`, which the supervisor sets at every launch: twelve hex
  digits derived from the item's instance key and its work order, so a relaunch of the same item with
  the same work order finds the same directory.
- **The site** is the agent's label, the one a harness passed to `agent()`, or `direct · <description>`
  for an agent spawned with the Agent tool. The agent id changes on a relaunch and the label does not.
  A harness's label carries its **input print** as the segment before the stage,
  `<slug> · <scope> · #<print> · <stage>`: eight hex digits of FNV-1a over the prompt and every
  option but the label, so the site names what the agent was asked as well as where it was spawned,
  and the last segment is still the bare stage.
- **The return** is the input of the agent's last `StructuredOutput` call, else its last message.
  A persisted return never changes: a second, different return for the same site is refused.

Outside an act session, where `GOV_ACT` and `GOV_RETURN_KEY` are unset, the pack prints nothing and
writes nothing.

**Hold, then refusal.** An empty return, one that does not parse, or one over 256 KiB
(`RETURN_CAP_BYTES`) is held: the pack prints a `{"decision":"block"}` object naming why, under its
declared refusal rule `return-unusable`, and the agent keeps running to return it again. After `roles.retries` holds (3 by
default) the site is written with `outcome: refusal` and the reason instead.

```toml
[roles]
retries = 2
```

**The hand-back.** When an act dies and `runtime.relaunch` is `fresh`, the supervisor hands every
persisted return to the new act as its harness's `returns` argument, a map from label to return. Each
harness asks it before every spawn, so only the agents with no return run again. A `headless` act's
own result is kept as site `headless`. Once the act exits with its commits witnessed, the key's
directory is removed.

**A kept return is never paired with the wrong input.** A label alone does not say what an agent
judged: a review's skeptic batch is `verify:batch-2` whichever findings it holds, and when a dead
lens is re-run on the relaunch the findings shift between batches. Reused by label alone, the old
verdicts would be handed to new findings, and the review certified over findings no skeptic judged.
So each harness asks for a kept return under its label and the input print of the prompt and
options it is about to spawn with, and a site whose input moved spawns again. Returns kept before
the print existed carry no print and are not reused.

**`deferred-platform`.** When an agent comes back with nothing, the review, build and unit harnesses
all return one shape:

```
{exit: 'deferred-platform', key, pending: [<labels with no return>], durable}
```

The unit harness's `why` reads `deferred-platform` too, never a bare `committed: false`. Re-run the
harness once with identical args; on a second `deferred-platform`, hold the run. The shape is one
block, `gov_returns_js`, copied into each harness from `returns-block.js` by its `[[inline]]` row in
`tools/lib/kit.toml`: `python tools/lib/inline_blocks.py --check` names a copy that drifted, and `--write` renders it again.

`python returns.py read <key>` prints the kept returns of one key; `python returns.py --fixture`
runs the store's cases over a scratch repository.

## The intake record: each prompt you type, redacted and capped

The `intake` pack on `UserPromptSubmit` <!-- usage: hook:intake 75cbfa14 --> writes each prompt you type to
the **intake record**, node-local under `<git-common-dir>/requests/` and never committed. The record is
two files, named by the prompt's content key, the twelve hex digits the loop kit's `request.py key` prints
for the words you typed:

- `<key>.md` holds the prompt's text. It is written once: a prompt typed again, or typed differently in
  case, spacing or dates only, keeps the first copy, as `--request` does.
- `<key>.intake` holds one receipt line per arrival:

```text
origin=hook session=6c1e… received-utc=2026-10-26T21:00:00Z redacted=0 bytes=412 capped=no
```

**Secrets are redacted before anything is written.** The prompt reaches the key verb on its stdin, never
through a file, and every secret value the redactor finds is stored as `<redacted:<class>>`. The receipt's
`redacted` counts them. A redacted prompt's stored text differs from your words, so a later `--request`
of the same words is refused as a collision naming the stored copy.

**The cap.** The stored text is cut to `INTAKE_CAP_BYTES`, 65536 bytes, at a whole UTF-8 character, after
redaction. The receipt then reads `capped=yes`, and `bytes` is always the length of the prompt as typed.

**Only your own sessions write.** The pack reads the session's binding: `owner: yes` writes; an act's or
a machine launcher's session writes nothing, since its prompt is a work order and not your words; a
session with no binding writes nothing and says `intake — not written · no session binding for <id>` on
stderr. An empty prompt writes nothing.

**When the record cannot be written**, or the hook's input is not JSON or carries no `prompt` or no
`session_id`, the pack exits 1 with one `intake — not written · <why>` line; an empty prompt writes nothing.
That is a failed pack, never exit 2, because the dispatcher shows a `record` pack's exit 2 and never
obeys it. Under `runtime.hook-failure` `closed`, the default, your prompt is refused with
`BLOCKED by dispatch: pack intake failed (exited 1) · hook-failure closed` rather than passed with no
record. Under `open` it is admitted and one `hook-failure` line is journaled. The pack ships in the
runtime kit and is not yet wired into this repository's settings.

`python intake.py show <key>`, from the runtime kit's folder, prints a key's receipts and its text, or
`intake — <key> · none` with exit 1. `python intake.py log --session <id>` prints that session's
receipts, one `<key> <receipt>` line each. `python intake.py fixture` runs the record's cases over
scratch repositories.

## Requests that reach no owner session: the mailbox, cadence and landing origins

A request can reach a machine with no owner session to type it: as an `intake` message in a build's
mailbox, sent by a session that does not hold the build's lease, filed by a cadence item, or filed for a
landing whose full bar was red. Each still
gets an intake record, in the same `<key>.md` and `<key>.intake`, its receipt marking where it came from.

Four origins write receipts, and three can ratify: `origin=hook` ratifies, `origin=mailbox` ratifies only when its `proof` is its own content key and names a request ref whose owner-binding proof checks, `origin=landing` ratifies only for a recorded landing of a build you already approved, and `origin=cadence` never ratifies.

```text
origin=hook session=6c1e… received-utc=… redacted=0 bytes=412 capped=no                     ratifies
origin=mailbox sender=9a2b… tag=b message=m-17 proof=3f2a9c01b4de received-utc=… …          ratifies when the proof checks
origin=mailbox sender=act-0a1b2c3d4e5f tag=a message=m-18 proof=none received-utc=… …        does not
origin=cadence filer=item.maintain.sweep received-utc=… …                                    does not
origin=landing build=dFoo sha=1a2b3c4d… received-utc=… …                                     ratifies when the landing is that build's
```

**The mailbox files itself.** At each item boundary the loop's position engine files every open `intake`
message of the build, whatever `mailbox.reads` says about interrupting you: the body is the text, the
message's `from-session` and `from-tag` are its `sender` and `tag`, and a `refs/gov/requests/<key>` the
message names becomes its `proof`. A message already filed is skipped by its id. By hand, from the runtime
kit's folder, `python intake.py file --origin mailbox --message <id> --sender <session> --tag <tag>
[--proof <content key>]` files the text on its stdin, and filing one message id twice exits 2 with no new
receipt. A cadence item files with `python intake.py file --origin cadence --filer <item tag>`; no item
registered at `point.cadence-items` files yet.

**A red landing files its own patch.** When the full bar on a landed commit is red, the step
`--deploy core` ([The landing record](deploy.md)) files `python intake.py file --origin landing --build
<slug> --sha <landed sha>`, with the text `default-branch-red <landed sha>`. [A finding of a landing's
review](deploy.md#review-a-landing) is filed the same way, by `dispose-landing`. One build and commit file one text once: a
second filing exits 2. The patch needs no new approval from you, because it repairs a build that you approved. So nothing else can be
filed under a landing: a text that is not one of these two, whole and about that same commit, exits 2.

Its receipt ratifies only while all of these hold: the text is one of the two, the build's README is on the default branch, and the landing
record of that commit names the build. For a finding, the landing's review must also have ended, and its report must confirm that
finding. A receipt for a commit that no record names does not ratify.

**What ratifies.** `python intake.py ratifies <key>` prints `intake — <key> · ratifies · <origin>` (exit 0)
when any receipt ratifies, else `intake — <key> · does not ratify · <origins>` (exit 1), each receipt's
reason on stderr. A hook receipt ratifies because the pack writes one only for a session whose binding
reads `owner: yes`. A mailbox receipt ratifies only through `unattended.sh --request-check <proof>`, the
check a claiming machine runs on the request ref, so a request an act proposes, whose session can never
publish a proof, stays unratified. A proof whose fetch fails reads as not ratifying, with the reason.
The proof must also be the receipt's own key: a mailbox message carrying an owner's published request
verbatim ratifies, and one carrying other words under that request's ref does not, its reason
`intake — <key> · does not ratify · mailbox · proof names <other key>`.

**Where an unratified request goes.** `placement.py check` refuses every disposition but `breakpoint`
and `ask` for a request whose intake holds receipts and none ratifies, printing `placement: refused —
<disposition> · intake <origins> does not ratify`. Such a request reaches your breakpoint or an ask, and
never a build of its own.

**The interim roots are drained from 2026-12-28.** Until then a build README and a claim were roots of
the record walk that needed no cause. The registry's `build-readme` and `claim` rows now carry
`root-until = "2026-12-28"`: a README opened on or after that date needs a `caused-by:` in its front
matter, and a claim cached after it is read through its `content-key`. The cause resolves as a family id,
a record key, an intake key this machine holds (`python record_causes.py --print-intake-keys` from the
memory-tree kit's folder lists them), an act or a session. `gov_record.py new build-readme` writes
`caused-by:` for you: the claim's content key where it carries one, else your session's id. Anything
dated before the drain date stays a root, so nothing already landed turns red.

**An act id in `Made-by` needs its binding.** When a record's `Made-by` names an act, `record_causes.py --check`
asks for that act's binding and turns red, `Made-by <act> does not resolve: not-local`, where neither this clone
nor the remote holds it. On `not-local`:

1. If the machine was offline, the binding may be on the remote only. Run
   `git fetch <remote> '+refs/gov/bindings/*:refs/gov/bindings/*'` and the check again.
2. If it still reads `not-local`, no such act was published: correct the id in the record's `Made-by`.

`malformed` means the binding exists and its message does not parse; `refused: <why>` means it could not be
read, and says why. Neither passes. An owner or a lease in `Made-by` is not checked.

## Plan's ratification: the intake record, and the fallback drained per harness

A build leaves Plan only once you have ratified it. The witness is read by `python ratify.py check --build
<slug> --request <key>`, from the runtime kit's folder, and the loop kit's plan gate runs it for any build
whose claim carries a `content-key`. Its answer, in this order:

- **`intake · <origin>`** (exit 0) when a receipt of the request's intake record ratifies, as `intake.py
  ratifies` judges it. The plan gate then reads `ratified intake · <origin>` and needs no disposition record.
- **The fallback**, your disposition record that releases the gate at `item.plan.exit`. Before the intake
  hook existed this was the only witness, and it still is on a harness with no prompt-submit event.
- **`none`** (exit 1) when neither holds. The gate reads `held`, and `breakpoints.py list` prints
  `breakpoints: held at item.plan.exit · none`.

**The fallback is drained per harness, never globally.** Each harness is drained at its own commit: the
oldest commit on the default branch's first-parent line at which `ratify.py` exists and that harness's
`harnesses/<adapter>.toml` reads `prompt-submit` `yes`. Nobody types that commit; it is derived from the
history, so a harness whose table lacks the event, Codex's today, is never drained and keeps the
fallback. The harness a disposition is judged under is `runtime.owner-harness` at the commit that added
it. Under `auto`, the default, it is judged against every registered harness's drain.

```text
fallback · codex undrained                          accepted: codex is not drained at any commit
fallback · before drain 3f2a9c01                    accepted: committed before claude-code drained at 3f2a9c01
fallback refused · claude-code drained at 3f2a9c01  refused: committed after that harness's drain
```

**A build that crosses the drain keeps its witness.** A disposition committed before the drain reads
`before drain` at any later time, so a build ratified under the fallback is never re-read as unratified.
Only a disposition committed after its harness's drain is refused. A `runtime.owner-harness` that does not
read at that commit refuses too: `fallback refused · runtime.owner-harness unreadable at <commit>`.

**Where the fallback reads your record.** It runs the loop kit's `budget.py disposition --build <slug>
--item item.plan.exit`, which prints the path of your newest disposition record for the plan gate, and
judges the commit that added it. A record not yet committed reads `none`, so commit it before you expect
the gate to release. A build with no claim keeps its `authorization` release.

**The disposition a request was placed with.** `python ratify.py disposition --build <slug> --request
<key>` prints the `disposition`, `build`, `playbook` and `reason` lines. They come from the newest passed
placement in the request's intake record, else from the build's claim commit, which is what another node
sees, since the intake record never leaves the machine. It prints `disposition — <slug> · none` (exit 1)
when neither holds one. `placement.py record` reads its lines through this verb.

## Owner items: a deadline on every question left to you, and the push while you are away

A question gov leaves to you is an owner item. It carries a deadline, `run.owner-deadline` hours after it is
raised (24 by default), and past that deadline `run.on-owner-silence` decides it if you have not answered. While
you have no session open, the item is also pushed to you through `notify.channel`, as `notify.owner-items` says.

The item is a `question` in the mailbox, addressed to the word `project` and holding its own deadline. Raising
one prints:

```text
owner item — fork · dFoo · deadline 2026-12-16T09:30:00Z
```

Raising the same kind for the same build and key a second time does not post again. It prints `owner item —
already open · <id>`. From the runtime kit's folder, `python owner_items.py raise <kind> <build> --option <name>...
--recommend <name> [--key <text>]` raises one by hand. `python owner_items.py ask <kind> <build> ...` asks
`handoff.py owner-question` first and raises an item for every answer but `resolve`. Whether you attend comes from
that door alone: `ask` takes no `--attended`, and while you attend it raises the item whatever
`run.on-owner-question` says; `raise --attended` only says so of an item you raise by hand. An item raised
while you attend waits for its deadline like any other.

**The four keys.**
- `run.owner-deadline`: the hours an item waits for you, 24 by default. A raise of it loosens.
- `run.on-owner-silence`: what happens past the deadline (the table below), `apply-recommendation` by default.
- `notify.owner-items`: when an item is pushed. `push-when-away` (the default) pushes each item while you are
  away. `push-items-and-parks` also pushes each park. `turn-end-only` never pushes, and you read items at a turn's
  end.
- `notify.channel`: `terminal` prints the item's line where it was raised. Any other value names a channel row
  registered at `point.notification-adapters`. Under `terminal`, every channel row registered there is pushed to.

You count as away when no session bound with `owner: yes` has written its transcript in the last ten minutes.

**The silence table**, for an item still unanswered past its deadline:

| `run.on-owner-silence` | An ordinary item | A ratification or an owner-only write | An approval that loosens |
|---|---|---|---|
| `apply-recommendation` (default) | decided: its recommended option | one reminder, then parked | decided: `decline` |
| `remind-then-park` | one reminder, then parked | the same | the same |
| `wait` | parked, no reminder | parked, no reminder | parked, no reminder |

A decision is posted as the item's answer: `decided <option> · witness deadline <utc> · run.on-owner-silence
<value>`. A park records `--park <build> --item <id> --reason parked at deadline <utc>`, releases the build's
lease and acknowledges the item, so it reads `acked` and is never decided twice. Your later answer is still
taken. An item of a build whose run is already over, such as one that waits for its release, has nothing to park. It is
acknowledged alone, its lease left as it is, and the line reads `owner item — held · <id> · park refused: run terminal ·
deadline <utc>`. The reminder is `owner item — reminder · <id> · parked at deadline`, sent under every
`notify.owner-items` value but `turn-end-only`. The node tick runs `python owner_items.py decide` each period.

**Owner-only kinds.** A `ratification` and an `owner-write` are never decided by silence, whatever
`run.on-owner-silence` says.

**The loosening rule.** An `approval` raised with `--change <key>=<value>` loosens when the key's catalogue row
says a raise loosens it (read by `policy.py get <key> --row`) and the value is above the key's current one. A
read that is refused also counts as loosening. An approval raised with `--flow-change` loosens too. That is a
change to the build's own flow waiting for you because `flow.adapt` reads `owner-approves`, as the `strict` and
`guarded` presets set it. A loosening item always recommends `decline`, prints `recommendation — decline ·
loosens <key or flow>`, and is refused when it offers no `decline`. Silence never applies a loosening.

**Answering.** `python owner_items.py answer <id> <option>` posts your answer, `owner <option>`, only from your
own terminal. Run from anywhere else, it prints the proposal and exits 2, and the item stays open. An option the
item does not offer is refused.

**A run stopped by its login or its limit.** Each node tick reads the end of the transcript of every run it finds
`LIVE` or `STALE`. Where the last reply is an API error for an expired login or a usage limit, it raises one item of
kind `session-stopped`, offering `resume` (recommended) and `withdraw`. Two things have to be registered first, and
neither ships: without the scheduled task `gov-resume-tick` nothing is reported, and without a channel row at
`point.notification-adapters` nothing is pushed, so the item only waits in the mailbox.

The tick prints the stop, `session stop — <slug> · <error> · since <utc>`, with ` · resets <utc>` where the error
names when the limit resets. One stop is one item, however many ticks see it, and a new error after a normal reply is
a new one. The item is pushed also while you count as present, since the stopped session has just written its own
transcript; `turn-end-only` still pushes nothing. A new item leaves a `session-stopped` line in the health log, which
the session card counts for 24 hours.

Your answer runs nothing: sign in or wait for the reset and let the run go on, or withdraw the build yourself. A run
that went on by itself leaves its item open. Past the deadline the silence table applies to it as to any ordinary
item, so under `remind-then-park` and `wait` an unanswered one parks its build.

A post that is refused prints `resume-tick: <slug> · session stop — exited <n>` on standard error and leaves a
`session-stop-unreported` line in the health log, which holds that exit alone; the reason is in the tick's own output.
`python owner_items.py stopped <build> <transcript> [--dry-run]` is the tick's own call. A transcript it cannot
judge prints `session stop — <build> · not read · <why>` and raises nothing. It sees no stop that began and ended
between two ticks and none inside a sub-agent, and a stop with over 1 MiB of other records behind its last error
reads as `not read`. A `HELD` run is not reported: it already waits on a recorded reason.

**No push channel.** No channel row ships. `python owner_items.py channel` prints `notify — <channel> · <value>`.
When the value pushes and no row is registered, it also prints this and exits 0:

```text
notify — terminal · push-when-away: no push channel registered at point.notification-adapters
```

A raise or a decision prints the same line once when a push had nowhere to go. Every push is secret-scanned
first. A text holding a token shape is pushed nowhere and prints `scan — refused · adapter · <class>`.

**Reading an answer from a program.** `python owner_items.py read <kind> <build>` prints each item of that kind the build
raised, oldest first, as `<id>`, its key, when it was raised and the option it was answered, separated by tabs. An item still
open reads `-`. A mailbox that does not read exits 2 and prints no row.

Your answer carries a proof that it was typed at a terminal: `python owner_items.py answer <id> <option>` writes it. The one other
answer is the tick's own, once the deadline has passed. A message anybody else sends to the item is no answer. It reads `-` as an open item does, and nothing acts on it. The command says on standard error what
the message lacks, for example `its first line is neither the owner's word with its proof nor the silence rule's`.

**Notices to dependents.** `python owner_items.py notify-dependents <slug> withdrawn|superseded [--by <slug>]` is
the lifecycle's `life.notify` step. It posts one `withdrawn` or `superseded` mail to each build whose README names
`<slug>` among its `parents:`, and prints `notify — <slug> · <verb> · <n> dependent(s)`. A second run posts
nothing new.

## Waits: woken by the record they wait on, raised once past their deadline

A wait is gov waiting for one record to arrive, with a deadline past which something else happens. Each wait has
a record of its own on the remote, so any node can wake it or raise it, including a node that holds none of the
build's leases.

**The record.** A wait lives at `refs/gov/waits/<build>/<wait id>`. Its key is the wait's kind, the id of the
record it waits on and the build, and the wait id is derived from that key, so one key is always one ref. Every
state is one commit on that ref, written with a compare-and-swap through the same writer every governance ref
uses. The commit holds `kind`, `record`, `build`, `on`, `after`, `deadline-seconds`, `outcome`, `state`,
`fleet-tag` and `session`, plus `by` once the wait moves on. The states are `open`, `woken`, `raised` and
`closed`.

**Declaring one.** From the runtime kit's folder:

```text
python waits.py declare <kind> <record id> <build> --on <ref> --seconds <n> [--outcome <name>]
wait — owner-request · 7c1d02aa9b3e · dFoo · deadline 2026-12-18T09:30:00Z
```

`--on` names the ref the awaited record arrives at, under `refs/gov/`. A ref ending in `/` means every ref under
that prefix, a whole namespace such as `refs/gov/core-verdict/` included, and `-` means a timed wait that no record ends. Declaring a key whose wait is already `open` prints
`wait — already open · <wait id>` and writes nothing. A kind or outcome gov does not know is refused, exit 2. A
waiter that ends its own wait runs `python waits.py close <kind> <record id> <build>`. `python waits.py show
<build>` prints one line per wait of the build with its state.

**The sweep.** The node tick runs `python waits.py sweep` once each period, after the owner items are decided.
It reads every wait from the remote, then:
- An `open` wait whose `on` ref has moved since the declaration is written `woken`, and the sweep prints `wait —
  woken · <kind> · <record id> · <build>`.
- A woken wait whose build no lease holds (none, `released`, `landed` or `withdrawn`) runs its kind's wake once,
  under the cadence lease `run/wake/<wait id>`. A build whose lease is live belongs to its holder. A wait that is
  declared again can wake again: its second wake runs under `run/wake/<wait id>-2`, and so on.
- An `open` wait past its deadline is written `raised` once, and only the sweep that wins the write runs its
  outcome. It prints `wait — raised · <kind> · <record id> · <build> · <outcome>`.
- A wake that did not get done ends its line on `not done, so the next sweep runs it again`. That is any wake whose command did
  not succeed: the remote stopped answering, another landing held the ticket, or a step was refused. The outcome
  `release-hold` is run again too, for as long as its wait still reads `raised`, and the sweep prints `wait — again · …` for it. So a node that dies in the middle leaves nothing undone.

The deadline is counted on each node's own clock from when that node first saw the declaration, so a wait no
node has seen is never raised. A wait already `woken`, `raised` or `closed` is never raised again. `resume-tick.sh
--dry-run` prints what the sweep would wake or raise, with ` (dry-run)` appended, and writes nothing.

**Outcomes.** `owner-item` raises an owner item of kind `wait-deadline` for the build, offering `keep-waiting`
and `default`, with `default` recommended (see Owner items above). `default` only writes `raised`, which the
waiter reads as its declared default taken. An outcome marked holder-only is raised only by the sweep on the node
whose fleet tag the wait names.

**Kinds.** Nine kinds ship. `owner-request`'s outcome is `owner-item`, and its wake applies a lifecycle request
on a build no lease holds. `pause`'s outcome is `pause-ceiling`, which raises an owner item of kind `owner-write`
offering `resume`, `withdraw` and `stay-paused`, and it has no wake (see Lifecycle requests below). `limit-hold`
is the supervisor's session-limit hold, and its outcome is the holder-only `hand-over` (see The supervisor's waits
below). `parent-landing` is a landing held for a parent build, waiting on the parent's mailbox prefix
`refs/gov/mail/<parent>/`; its outcome is the holder-only `parent-route`, which prints the loop kit's parent route
and moves nothing (see [help/loop.md](loop.md), When a landing waits for a parent build). `landing-turn` is a
landing the landing queue or another landing's ticket holds, waiting on the ticket
`refs/gov/landing-ticket/<branch>`; its outcome is `turn-ceiling`, which raises an owner item of kind `wait-deadline`
offering `keep-waiting`, `leave-queue` and `default`, with `default` recommended, and it has no wake (see
[help/loop.md](loop.md), When several builds are ready to land). `core-settled` is a landed build whose full bar was
red, waiting on every ref under `refs/gov/core-verdict/`; its outcome is `owner-item`, and its wake runs
`--deploy close` again (see [help/deploy.md](deploy.md#when-the-close-waits)). `deploy.released` is a landed build that closes after
its release, waiting on every ref under `refs/gov/release-exit/`, and `release-hold` is that build once you were asked,
waiting on your answer. Their outcome is `release-hold`. `landing-review` is a landed build whose review was started and is not
finished, a timed wait that the end of that review closes; its outcome is `review-ceiling`, which raises an owner item of kind
`landing-review-stalled` offering `re-fire` and `dispose-with-reason`, with `re-fire` recommended, and it has no wake (see
[help/deploy.md](deploy.md#review-a-landing)). Each later kind joins with the unit that needs it.

**The release ceiling.** `build.release-ceiling` is the deadline of `deploy.released`, counted from the landing record. Past it
the outcome `release-hold` raises one owner item of the kind `release-hold`, offering `close-unreleased` and `keep-waiting`,
with `keep-waiting` recommended. An answer to keep waiting starts the hours again, and one item is open at a time. See
[Wait for a release before the close](deploy.md#wait-for-a-release-before-the-close).

## The supervisor's waits: `runtime.hold-ceiling`, `runtime.act-ceiling`, `runtime.restarts` and `invalid-input`

Every wait the supervisor holds has a deadline and an outcome, so no stalled build holds its lease, its slots or
its wakes forever. Three policy keys set the deadlines. Raising any of them loosens, so an approval that raises one
recommends `decline` (see Owner items above).

| Key | Default | What it bounds |
|---|---|---|
| `runtime.hold-ceiling` | 6 hours | how long a session-limit hold keeps the build's leases |
| `runtime.act-ceiling` | 1.5 hours | how long a launched act session runs, and how long an admission ticket waits before it is reported |
| `runtime.restarts` | 3 | how many supervisor starts an hour the node tick allows |

**The hold ceiling and the hand-over.** When the supervisor holds on a session limit, it declares the wait
`limit-hold <act> <build>`, timed, with `runtime.hold-ceiling` as its deadline. If the policy read is refused, the
supervisor uses the 6-hour default and prints the refusal. When the limit resets, the supervisor closes the wait and
launches again. If the hold outlasts the ceiling, the wait sweep on the node that holds the build hands the build
over:
- It releases the build lease and every unit lease of the build held under this node's fleet tag, with no `--as`,
  so each one reads `released` and a node that still has quota can take it over with `--lease acquire`.
- It raises an owner item of kind `hold-ceiling`, offering `resume` and `withdraw`, with `resume` recommended.
- It writes a `stall` journal line with `reason=hold-ceiling`.

The sweep prints:

```text
hand-over — dFoo · 2 lease(s) released · owner item 3f9a0c1d2e7b
```

The supervisor's next fence read finds its lease `released` and exits. The tick starts no supervisor on a
`released` lease. A resume schedule that still fires runs `unattended.sh --resume <build>`, which now prints
`resume — <build> · handed over at runtime.hold-ceiling: nothing to resume on this node` and launches, holds and
schedules nothing, so the wakes stop.

**The act ceiling.** At each beat the supervisor checks every act session it launched. A session whose pid is a row
of the build's process ledger and which has run longer than `runtime.act-ceiling` hours since its `act-launch` line
is killed through `reap.py --kill`, and the journal gets `act-killed` with `reason=act-ceiling`. Its slots are
released when it exits. An attended session has no process-ledger row, so it is never killed here: its slots go
only when the in-flight ledger finds the session gone. A long act that legitimately needs more time is killed too,
so raise the key if your acts run longer.

**The stall line.** At each beat, a ticket in the admission queue that has waited longer than `runtime.act-ceiling`
with no reservation released in that time gets one `stall` journal line, with `waited=<seconds>` and
`holders=<act>+<act>`, the acts holding the slots, and the supervisor prints:

```text
admission — stalled · waited 5412 · holders act-1a2b3c4d5e6f+act-6f5e4d3c2b1a
```

A later beat writes no second line for the same ticket.

**Nested spawns.** A spawn the admission queue is asked for inside an act session, where the environment carries
`GOV_ACT`, never takes a ticket. It charges one reserved slot of its parent act's reservation and starts at once,
so a child never queues behind room its own parent holds. A spawn past the act's reservation is refused, naming the
act and its declared fan. That is a declaration error in the act, not a wait.

**Restarts.** Each supervisor start appends its time to `<git-common-dir>/gov/supervisors/<build>.starts`. Before a
start, the node tick counts the starts in the last hour. If that count is more than `runtime.restarts`, the tick
starts nothing, prints `supervisor — <build> · stopped: <n> restart(s) in an hour`, and raises one owner item of
kind `restarts` for that hour, offering `restart` and `withdraw`.

**`invalid-input`.** When the position engine answers `invalid-input`, for example because the build's README
does not parse, the supervisor launches nothing and at once raises an owner item of kind `invalid-input`, offering
`fix-input` and keyed by the path the answer names, and prints the path. Fix the file and the next beat goes on.

`python limits_fixture.py` runs every case of these waits over scratch clones; `--case <name>` runs one.

## The wait graph: two builds waiting on each other, and a parent that ends incomplete

Two builds that wait on each other would otherwise both wait until their deadlines pass, and a build held on a
parent that ends incomplete would wait forever. The wait graph finds both.

**The trigger.** The graph is built only when a wait passes half its deadline. At the end of each `waits.py sweep`,
every `open` wait the sweep did not wake or raise is checked against half its `deadline-seconds`, on the same clock
as the deadline itself. If any is past half, the sweep builds the graph once and prints:

```text
graph — 2 build(s) · 2 edge(s) · 1 cycle(s)
edge — dFoo → dBar · mail question 1a2b3c4d5e6f
edge — dBar → dFoo · wait refs/gov/waits/dBar/9e8d7c6b5a41
```

If no wait is past half, no graph is built. To build and print it yourself without acting on it, run `python
wait_graph.py show` from the runtime kit's folder.

**The four edge sources.** An edge points from a build that waits to the build it waits on:
- **Parent holds.** A build whose README's `parents:` front matter names a parent whose state is not terminal. The
  state is the `state` field of the loop kit's `position.py <parent> --json`, read from the parent's transitions.
- **Interface waits** and **lease waits.** An `open` wait whose `on` ref names another build, the segment after
  the namespace in `refs/gov/leases/<slug>/`, `refs/gov/mail/<slug>/`, `refs/gov/life/<slug>`,
  `refs/gov/waits/<slug>/` or `refs/gov/builds/<slug>/`.
- **Open mailbox questions.** An `open` `question` a build sent to `build:<other>`, or to a `unit:` id of another
  build, read with `--mail read <build> --sent`.

A source that cannot be read is named at the end of the `graph —` line, as ` · unread <source>`, and adds no edge.

**One owner item per cycle.** Each cycle raises one owner item of kind `cycle` for its smallest member. It offers
`replan:<build>` for every build in the cycle and recommends replanning the newest one, the build whose README's
`opened:` date is latest. Its body names the whole cycle on one line, such as `cycle: dBar → dFoo → dBar`. The item
is keyed by the cycle's members, so the same cycle found at a later sweep posts nothing new. Acting on your answer
is the named build's own driver's job.

**A parent that ends incomplete.** A parent whose state reads `incomplete` or `withdrawn` makes no edge. Instead,
each build that names it in `parents:` is released as `deps.on-parent-withdrawn` says:
- `replan` and `adopt-parent-work` record the dependent's move back to `planning` through the loop kit's
  `loop_transition.py record`, on the parent row `item.deploy.parents`.
- `withdraw-too` raises one owner item of kind `owner-write` for the dependent, offering `withdraw` and `keep`, keyed
  by the parent.

A dependent already in `planning` is skipped, so each dependent is released once for each parent that ends. The loop
kit's `loop_parents.py` reads a parent as withdrawn when its last recorded transition moved it to `incomplete` or
`withdrawn`, as well as when its run-state file says it aborted.

`python graph_fixture.py` runs every case of the wait graph over scratch clones; `--case <name>` runs one.

## Progress: the ledger, `runtime.no-progress`, the lifetime relaunch cap and `leases.renewal: progress`

Activity is not progress. An act that writes its transcript every turn and never finishes, or a holder that commits
and loops while active, looks busy. The supervisor tells such a loop from real progress with a ledger of what each
act produced.

**The ledger.** Each act's exit, and each reap at `runtime.act-ceiling`, appends one row to the node-local file
`<git-common-dir>/gov/progress/<build>.tsv`. A relaunch and a route append rows too. The rows are never committed,
and a node taking a build over starts its counts from its own rows. Each row is tab-separated:

| Field | What it holds |
|---|---|
| `t` | the time, in epoch seconds |
| `key` | the item's instance key |
| `act` | the act id |
| `kind` | `exit`, `reap`, `relaunch` or `routed` |
| `witness` | the newest commit since the act's launch that records a transition of the build, or `-` |
| `unit-commit` | the unit branch's tip, where the act moved it and every commit since its launch passed the `commit-msg` hook, or `-` |
| `digest` | the first 12 hex digits of the SHA-256 of the return's `findings`, or `-` |
| `rule` | the rule of a `refused` return, or `-` |
| `wait` | an open wait of the build inside its deadline when the act ended, or `-` |
| `new` | `yes` or `no` |

**What counts as new.** A row is `new: yes` when its witness differs from the item's last recorded one, its unit
commit moved, or its findings digest differs from the act before's. A refusal, an unchanged digest, an item's first
digest, a commit that skipped the `commit-msg` hook and a moved transcript are all `no`.

**The two detectors.** Both only write journal lines for now, each with `route=none`:
- `repeat`: an act whose findings digest, or whose refusal rule, equals the act before's on the same item. The line
  carries `of=digest` or `of=rule`.
- `no-progress`: the item's `new: no` act rows since its last `new: yes` row reach `runtime.no-progress`, default 3.
  The line carries `count=`, once per item and count. A row that names a wait is not counted, so polling inside a
  declared wait is not a loop.

Raising `runtime.no-progress` loosens, so an approval that raises it recommends `decline`. The detectors route
nothing until you decide to arm them. To see how often they would have stopped a unit that later closed, run
`python progress.py replay <run record>...` from the runtime kit's folder over the committed run logs,
`memory/builds/*/build/*-runlog-*.md`. It prints each unit the `no-progress` detector would mark, and whether that
unit's spec later reached `CLOSED`, which makes the mark a false positive. `--write` records the totals in this
build's folder. Arming the detectors is a later change, made after you read that record.

**The lifetime relaunch cap.** The supervisor counts an item's relaunches over its life: the `relaunch` rows since
its last `new: yes` row. A transcript entry resets nothing. Past `RESUME_ATTEMPTS` the item is routed back to its
producer. The same rule holds for the node tick's stalled-run resume: its attempts count since the run worktree's
last commit, not since its last transcript entry.

**Reaped twice.** An item whose acts are reaped twice at `runtime.act-ceiling` with no `new: yes` row between is
routed back to its producer, and no third act is launched for it.

**The route.** A routed item takes the backward move its build's state allows, recorded through the loop kit's
`loop_transition.py record`, which draws `route-back` on the build's rework budget:

| Build state | Move |
|---|---|
| `building` | B8, back to `designing` |
| `testing` | B16, back to `designing` |
| `deploying` | B17, back to `testing` |
| `planning`, `designing` or no move yet | no move; `budget.py draw --cause re-dispatch` alone |

The supervisor prints `progress — <build> · routed · <key> · ...` and writes a `routed` row. No park and no owner item
is written, and nothing more launches for that item.

**Renewal only on progress.** Under `leases.renewal` `progress`, `--lease renew` accepts two more witnesses: a commit
that a `new: yes` row of this build's ledger names, and the declaration commit of an `open` wait of this build that
is still inside its deadline. The supervisor renews its build lease at each `new: yes` row and, while an open wait
is inside its deadline, once an hour on that wait. Its heartbeat, `--beat`, writes `renews: no` unless a new
transition was recorded, and a fence beat with no new witness renews nothing. So a holder that is active but makes
no progress loses its lease once `leases.expiry-hours` passes, and another node can take the build over.

`python progress_fixture.py` runs every case of the ledger over scratch clones; `--case <name>` runs one.

## The refusal breaker: `runtime.refusal-repeats`, the typed return and `remedy-call`

A guard that refuses the same thing over and over, to an agent that keeps rephrasing it, is a loop. The breaker
counts refusals by their rule and ends the act once one rule has refused it too often.

**Every refusal is journaled with its rule.** Each refusal the dispatcher sends back runs the runtime kit's
`breaker.py refusal`, which appends one `class=refusal` line to the runtime journal, `runtime.log` under the git
common dir. The line carries `rule=<pack>/<rule>` and `actor=<actor>`, and `act=<act id>` when the session is an
act, else `session=<id>`. The git hooks do the same at their refusing exit: `pre-commit` names each gate that
refused by its file's base name (or `branch-guard`, `straggler-guard`, `policy-guard`), `commit-msg` names
`check-commit`, `commit-keys`, `routed-commits` or `transition-audit`, and `pre-rebase` names `straggler-rebase`, each under the pack
`git:<hook>` with actor `self`. A commit or rebase typed at your terminal, with neither `GOV_ACT` nor
`CLAUDE_CODE_SESSION_ID` set, writes no line and is refused exactly as before. When the journal cannot be written
the call is still refused, and `breaker — not recorded · <why>` is said.

**The count keys on the rule, never on the call.** Inside one act, the count is the act's `refusal` lines carrying
the same rule. Three writes of three different contents to one locked file are three lines of one rule, so the
third trips the breaker under the default. A session that is not an act, yours included, is journaled and never
broken.

**`runtime.refusal-repeats`** is that limit, a count from 1 to 10, default 3. The presets set it to 5 under
`velocity`, 3 under `standard` and `guarded`, and 2 under `strict`. Raising it loosens. When the policy cannot be
read, the breaker reads 3 and prints `breaker — NOTE · runtime.refusal-repeats unreadable, read 3 · <why>`.

**A refusal its target cannot act on opens the breaker at once.** A rule whose `actor` is not `self` (the
`producer`, the `driver`, the `owner` or another build) never waits for the count: the first such refusal ends the
act, so the remedy reaches whoever can carry it out.

**The act ends with a typed refusal return.** When the breaker opens it writes `<git-common-dir>/gov/breaker/<act
id>.json`, journals one `breaker-open` line and prints:

```text
breaker — open · act-0123456789ab · rule fx-guard/locked-file · 3 of 3 · actor self
```

The return is the roles kit's refusal shape plus two fields, `breaker` and `count`:

```json
{"outcome": "refused", "rule": "fx-guard/locked-file", "remedy": "write the change to src/open.txt",
 "actor": "self", "breaker": "open", "count": 3}
```

From then on the `breaker` pack, on `PreToolUse` over the gated tools, <!-- usage: hook:breaker c04c26b8 --> refuses
every call of that act, `BLOCKED by breaker: act <act id> ended by rule <pack>/<rule>`, with the return in its
reason and the instruction to give it as the act's final answer. Its own refusals are journaled under
`breaker/breaker-open` and never counted. The driver routes the return to the remedy's actor with the roles kit's
`handoff.py route-refusal --return <file>`, which draws one `re-dispatch` on the build's rework budget and ends its
line `draw none · budget drawn`. It reads the build from the work order the return's `answers` names. The file the
breaker writes has no `answers`, so over that file, or any return without one, it exits 2 and draws nothing. The
pack reads one file and starts no process. It declares `"needs-env": "GOV_ACT"`, so a session that holds no act
never starts it. It ships with the runtime kit and is wired like any pack:
`python <prefix>/settings-merge.py --fragment <prefix>/runtime/breaker-gate.fragment.json`. The dispatcher runs
packs in fragment-path order, so a pack that sorts before it may answer an ended act's call first; that call is refused all the same.

**`remedy-call`: a remedy another guard refuses is refused at registration.** Every refusal row whose actor is
`self` declares the tool call its remedy makes, or `none` where the remedy is to refrain or is no tool call. A row
of any other actor carries `none` or no `remedy-call` at all.

```json
{"rule": "locked-file", "remedy": "write the change to src/open.txt", "actor": "self",
 "remedy-call": {"tool": "Write", "input": {"file_path": "src/open.txt"}}}
```

A `self` row without the field is refused at its next render, naming `remedy-call`. Add it to each such row of
your own packs. Every render then sends each declared call, as a `PreToolUse` call of session `remedy-probe`,
through every other refusing pack whose matcher takes its tool. A refusal prints
`remedy — refused · <pack>/<rule> remedy refused by <pack>/<rule>`, and the render exits 2 and writes neither
`.claude/settings.json` nor `.claude/hook-packs.json`. Each render prints one summary line:

```text
remedy probe — 1 probed · 3 none · 0 refused
```

or `unarmed` when no row declares a `remedy-call`. The probe runs your packs with `GOV_PACK_PROBE=1` set and no
`GOV_ACT`: a pack that writes a record or a witness should write nothing when it sees that variable. The probe asks
only whether another guard refuses the remedy, never whether the remedy is right.

`python breaker.py fixture`, from the runtime kit's folder, runs every case of the breaker over scratch clones;
`--case <name>` runs one.

## Lifecycle requests: pause, resume, withdraw, supersede, attend and unattend

You pause, resume, withdraw or supersede a build, or change who attends it, with one command run from the runtime
kit's folder at your own terminal:

```text
python lifecycle.py pause <slug>
python lifecycle.py resume <slug>
python lifecycle.py withdraw <slug>
python lifecycle.py supersede <slug> --by <successor slug>
python lifecycle.py attend <slug> [--value announce|confirm-steps|confirm-acts]
python lifecycle.py attend <slug> --confirm <item tag> [--confirm <item tag> ...]
python lifecycle.py unattend <slug>
```

Add `--repo <path>`, the folder of the worktree the build is in, and the command runs from any folder. The lines a
held run prints for you carry it already.

**The terminal proof.** Every verb first checks that standard error is your interactive terminal. Without that
proof it prints `life — proposal · …` with the record it would have written, and exits 2 having written nothing.
An agent's shell has no terminal, so an agent can only propose. `supersede` without `--by`, or with a `--by` that
names no build folder, exits 2 naming the flag.

**The request.** Each of the four verbs writes one request commit on `refs/gov/life/<slug>`, with the keys `id`,
`verb`, `build`, `by`, `session`, `fleet-tag` and `requested-utc`. `python lifecycle.py requests <slug>` lists
them, newest first. Then the verb runs its steps, each printing `life — <step> · <slug> · <outcome>`:

- `pause` holds the run (`unattended.sh --hold <slug> --code host-owner-action --until owner
  --keepalive-unreachable <this node's fleet tag>`) where the build has a run-state file, records the loop move
  into `paused` on `--item item.life.request`, and declares a `pause` wait. A dirty working tree refuses the hold, and
  the pause then prints `life — refused · <slug> · <the driver's line>` and moves nothing.
- `resume` records the move back to the state the pause left, and the resume's request wakes the pause wait. A
  held run stays held: resuming it is a take-over that needs a keepalive id, which a terminal does not hold, so
  the session that will drive it runs `unattended.sh --resume <slug> --keepalive-id <id>`. The command prints
  that line for you.
- `withdraw` and `supersede` end the run (`unattended.sh --abort`) and close the build, in this order:
  1. The unit leases are quiesced (`--quiesce`). While a unit holder has neither acked nor passed
     `runtime.act-ceiling`, the command prints `life — waiting · <n> unit lease(s)` and exits 3. Run it again later.
  2. Every dependent build gets one `withdrawn` or `superseded` mail.
  3. The build card's terminal snapshot is committed, printed `snapshot — <slug> · <state> · <record>`. If no
     snapshot is written, the close stops here with exit 2, before any lease is closed.
  4. Every unit lease and the build lease are written `withdrawn`, and every message gets a `mailbox-message`
     record in the build folder before the mail refs are pruned (`--unlease`).
  5. The loop move into `withdrawn` or `superseded` is recorded on `--item item.life.close`.

  Each step is skipped when its result already stands, so running the command again finishes a close that a crash
  left half done.

**The pause ceiling.** The pause wait's deadline is `flow.wait-ceiling` hours. If the build is still paused past
it, the node tick's sweep raises one owner item of kind `owner-write`, offering `resume`, `withdraw` and
`stay-paused`. You answer it by running the verb: `resume` or `withdraw` answers it with that name, and `pause`
on a paused build answers `stay-paused` and starts a fresh wait. Silence never decides this item. Left unanswered
past `run.owner-deadline`, it parks the build and releases its build lease. If `flow.wait-ceiling` does not read,
the pause is refused: `life — refused · flow.wait-ceiling · <reason>`.

**A build no lease holds.** When the build lease is absent, `released`, `landed` or `withdrawn`, the command
writes the request, prints `life — requested · <slug> · <verb> · <id>`, and applies nothing itself. It declares
an `owner-request` wait instead, and the next node tick's sweep applies the request under that wait's cadence
lease, so two nodes never close one build at once. A close still waiting on a unit holder waits again on the
build's mail, and the holder's ack wakes it. If a step fails, the next sweep tries the request again. Two kinds are given up, on a line
that says why: a request the remote no longer holds, and a `pause` or `resume` that you followed with a newer request.

**Attendance.** `attend` and `unattend` write one override on `refs/gov/attendance`: the value (`--value`, else
`announce`, and `unattended` for `unattend`) and its scope, read from `attendance.scope` when you write it:

- `session`: in force only for the session that wrote it, on that build.
- `build`: in force for every session working on that build.
- `repository`: in force for every build.

`python lifecycle.py attendance --build <slug>` prints the newest override in force, or the policy value of
`attendance` when none is. The breakpoints read their `attendance` value through it. A terminal belongs to no
session, so while `attendance.scope` reads `session`, `attend` and `unattend` typed there are refused, naming the
key: the record could never be in force.

**A run that waits for you.** Ask in chat to attend a build, and the session opens it held
([opening a build](open-build.md)). The hold prints one line for you. Copy it into any terminal, from any folder:

```text
python "C:/repo/.claude/worktrees/aFoo/tools/runtime/lifecycle.py" attend aFoo --value confirm-steps --repo "C:/repo/.claude/worktrees/aFoo"
```

The run goes on once your record is there, and only then. `unattend` in place of `attend`, with no `--value`, lets
it go on without you. The session learns of it from a command it leaves running in the background, the
`attendance --build <slug> --since <commit> --wait` line the hold prints beside yours. That command reads this
clone's copy every 15 seconds and asks the remote every 5 minutes (both PINNED). It says once what does not answer
and goes on, and gives up after `flow.wait-ceiling` hours. If somebody rewrote the ref of your records since the hold, no
later record can end it, so it stops with exit 2 and prints the way out. If the session was closed meanwhile, ask any session to resume the build.

**Confirming a pause.** Under `confirm-steps` and `confirm-acts` the build stops at each gate the value adds, and
the refusal prints your line, with one `--confirm <item tag>` for each gate. It writes the value in force again with
the tags you confirm and the commit the build stands at. A tag that no gate is held at is refused, naming the ones
that are. Only this record releases such a gate, and only in the run it was given in.
Some pauses come late. A run that goes straight from its opening into building asks you to confirm the design at the
close, and under `confirm-acts` the acts before the close go on and are confirmed there together. Nothing lands before
your confirmation where the session heeds the close (TOOL-aProppedDoor-12).

- `attendance --build <slug> --confirms` lists the confirmations, newest first: `confirm · <tag> · <commit> · <record>`.
- `attendance --build <slug> --adds ask-live` exits 0 while you attend under a value that lets a session ask you.
- `--cached` on any of these reads fetches nothing.

**Questions while you attend.** A session with a run in progress may not ask you a question. The guard that refuses it
allows one while you attend the build under a value that adds `ask-live`, and once this node saw the run land. It
answers both without starting the driver.

**Witnesses.** `python lifecycle.py witness <slug> item.life.request` answers whether the build holds a request.
`python lifecycle.py witness <slug> item.life.close` answers whether its close is recorded with no lease of it
still live. Both exit 0 when witnessed and 1 when not.

## Session bindings: every start, the card's delivery and each compaction

Every session start writes the session's **binding**, `<git-common-dir>/gov/session-bindings/<session id>.md`,
a node-local record that is never committed. The `session-binding` pack runs on every SessionStart source,
`startup`, `resume`, `clear`, `compact` and `fork`, <!-- usage: hook:session-binding e1217929 --> and it
never blocks a start: a binding that cannot be written says so on stderr and the session goes ahead.

```text
session: 5e1d…
owner: yes
build: dWellOiledMachine
act: none
node: a
started-utc: 2026-10-26T20:01:07Z
after: none
source: compact
transcript: C:/Users/…/5e1d….jsonl
bound-utc: 2026-10-26T22:40:51Z

## delivery
delivered — compact · 3911 · 2026-10-26T22:40:52Z
```

- `owner` is `yes` for a session you started, or the act id when the launcher set `GOV_ACT=<act>`; an
  act session gets no card, since its work order carries every fact.
- `owner: machine` binds a session whose launch sets `GOV_SESSION_KIND`, to any value, and no `GOV_ACT`,
  with `act: none`: a machine launcher started it. The unattended kit's resume tick exports
  `GOV_SESSION_KIND=machine` before its `claude -p --resume`, and an act launch carries
  `GOV_SESSION_KIND=act`. Only a session with neither variable binds `owner: yes`. A `machine` session
  is read as yours in four places: `misses` lists its missed card replays, it loads the set
  `memory.default-load` names, its commits carry `Gov-*` trailers, and the session node gives it your
  harness. It still keeps a kickoff card, because the orientation gate exempts an act session alone.
- The limit: a headless session started by hand, outside every launcher, binds `owner: yes`,
  since the person who starts it is the owner; so does a launcher added without the marker.
- `build` is set when the card's `## route` names a build (`--card --append`), and a replay at a
  compaction or a resume then prints that build's current card, even where the session's own card names
  no route.
- `after` is the session a `resume` or `fork` continues, read from the transcript's first line, or `none`.
- `started-utc` is written once; `source`, `transcript` and `bound-utc` on every start.

The record's one writer is `session_binding.py` in the runtime kit, with the verbs `bind`, `set <sid>
<key> <value>`, `put-section <sid> <name>`, `path <sid>`, `read <sid>`, `misses [--since <utc>]` and
`precompact`. Each write holds the record's lock, so two hooks writing at once never lose each other's
write. A session id outside `[A-Za-z0-9._-]`, or one carrying `..`, is refused and nothing is written.

**A card is never silently undelivered.** When the card hook cannot deliver, because the card is over its
cap, the session id is refused or the home is unwritable, it prints `card — not delivered · <reason>` and
the `now —` line, exits 0, and records `not delivered — <reason>` in the binding's `## delivery`. A
delivered card records `delivered — <source> · <bytes> · <utc>`. Run by hand with `--session`, the same
commands still exit 2. To list the starts that got no card, run `session_binding.py misses` from the
runtime kit's folder: one `card miss — <sid> · <source> · <bound-utc> · <why>` line per `resume`,
`compact` or `fork` start of yours with no delivery within 60 seconds (`hook never ran`) or a
`not delivered` line, then `card misses — <n>`.

**The card's cap** is the smaller of `CARD_CAP_BYTES` (8192 unless set) and the measured
`reattach-cap-bytes` row of the session harness's capability table. The shipped row is `unmeasured`, so
the cap is `CARD_CAP_BYTES` alone until the conformance fixture measures it; the card's `cap —` line says
which figure holds, and an over-cap refusal names it.

**Each compaction is checkpointed and journaled.** The `precompact` pack runs before every compaction.
<!-- usage: hook:precompact 3b6edd35 --> Where the tree holds tracked changes it records them as a
`git stash create` commit under the local ref `refs/gov/checkpoints/<sid>/<n>`, never pushed, and as a
`checkpoint — <sha12> · <k> path(s) · <utc>` line in the binding's `## checkpoint`. It moves neither
the tree, the index nor any branch, and commits nothing. To get the work back, run
`git stash apply <sha>` with the checkpoint's sha. Then it writes one `compaction` line to the runtime
journal with the session, the build, the item in flight and the trigger, `auto` or `manual`.

**What a summary keeps.** The playbook's entry-files scope writes a `# Compact instructions` section
under root `CLAUDE.md`'s imports, made of the instruction units with `scope = ["unit.compact-instructions"]`;
the harness re-reads that file after a compaction. With no such unit the pointer is its imports alone.
The runtime kit's keep-list unit is proposed to the owner and is not yet in the
runtime kit's manifest.

## The card at a kickoff

The `/session-kickoff` skill points here for what the SessionStart hook has already put in context, so
it consumes it rather than recomputing it.

- **What the hook prints:** the card; the set `memory.default-load` names under its `load —` line; and a
  closing `next —` line. When the `next` verb does not answer within 10 seconds that line reads
  `next — none · unanswered · next verb did not answer in 10s`.
- **With a card in context:** `RESUME.md` is the call. Take the already-oriented path, Step 2b's
  `## pockets` repair and Step 5's resume act. A `card — not delivered` line is a miss that
  `session_binding.py misses` lists.

## The session node: `runs-in`, `after`, the live inbox and the card's `sessions —` line

A session is a node of its own, derived from the bindings and never written into the tag index. Run
`python <runtime kit>/session_node.py show <session id>` to see one:

```text
session — 6c1f0b8e-… · node a · build fx · owner act
runs-in — act-0a1b2c3d4e5f
after — 2b9d4e11-…
commit — 1a2b3c4d
```

- **Its sources** are the session's binding (its `node`, `build`, `owner` and `after`), every act record
  whose `Session` field names it, and every commit whose `Gov-Session` trailer names it, or its digest
  under `trace.identity` `salted`.
- **Two edges join it.** `runs-in` goes from an act to the session it ran in (the binding's `act`, an act
  record's `Session`) and from a commit to its session (the `Gov-Session` trailer). `after` goes from a
  session to the one it resumed or forked from (the binding's `after`).
- **Two native-id classes name them.** `act` (an id `act-` and twelve hex digits) and `session` (a
  lowercase UUID) are rows of the playbook kit's `namespaces.toml`, so an edge naming either resolves:
  the `act` class's members are the `refs/gov/bindings/<act>` this clone holds, and the `session` class's
  are this machine's session bindings and the sessions that the `Gov-Session` trailers of the commits `HEAD`
  reaches name. So a session another machine ran resolves here once a commit naming it is in your history.
- **`show act-<12 hex>`** answers the session the act ran in where a binding on this machine names it.
  An act bound on another machine, its binding reading `node b`, answers `not-local: node b`; one whose
  binding is malformed, or that only an act record names, answers `not-local: node unknown`; and an id
  nothing names answers `unresolved`, exit 1. Where the remote declares a landing branch this clone cannot
  follow, no binding was fetched, so an act not bound here is refused with that reason, exit 2.

**The live inbox.** After `--mail post`, `--mail ack` or an answer writes its message, the ring reads the
message's recipient and posts the one line `mail — <id> · <ref>` into each session on this machine bound
to it, through that session's harness: yours takes `runtime.owner-harness`, an act's its role's
`roles.harness.<role>`, else `runtime.act-harness`.
It posts only where the harness's measured `live-inbox` row reads:

- `yes`: the line goes through the adapter's `[inbox]` argv, and the ring prints
  `ring — posted <n> · <harness> live-inbox reads yes`;
- `no`: nothing is posted, `ring — none · <harness> live-inbox reads no`;
- `unmeasured`: nothing is posted, `ring — none · <harness> live-inbox reads unmeasured`. Claude Code's row
  reads `unmeasured` until the conformance fixture measures it, so no Claude Code session is posted to yet.

A recipient no session is bound to prints `ring — none · no live session bound to <to>`. The ring never
changes the post's exit, and the mailbox is always written first.

**The card's `sessions —` line.** The orientation card's `## pointers` section lists the build's sessions,
`sessions — <first 8 of the id> <status> · …`, each with the status its harness's `[sessions]` listing
reports (`claude agents --json` for Claude Code), `unlisted` where the listing does not name it,
`sessions — none` where no binding names the build, and `sessions — skipped: <why>` when the listing
fails. A stale binding still lists its session; its status shows whether it is alive. A card whose section
lacks the line fails `--card --check`, naming `sessions`.

## Workspaces: `build.worktree`, the commit queue and the sweep

The runtime kit gives each unit of a build a **workspace**, a git worktree it allocates and records, and
reclaims only what it allocated. Everything it makes sits under one gov-owned root, `<worktree root>/gov/`,
so a worktree you made by hand beside it is never touched:

```text
<root>/gov/<build>/_build                    the build's one worktree, on the branch gov/<build>/_build
<root>/gov/<build>/<unit>                    a unit's own worktree, on the branch gov/<build>/<unit>
<root>/gov/<build>/<name>.scratch/<agent>/   one agent's scratch directory, outside every tree
<git-common-dir>/gov/workspaces/<build>/<unit>.toml   the workspace record: build, unit, path, branch,
                                                      lease, allocated-utc; node-local, never committed
```

The worktree root is this node's own, the first of these that is set:

1. `worktree_root` under `[nodes.<tag>]` in `.governance/deploy.toml`, for this node's tag in the fleet
   registry, `fleet.toml`;
2. `worktree_root` under `[answers]` in the same file, one root for every node;
3. `<primary tree>/.claude/worktrees`.

`GOV_NODE` names the node's tag outright; where it is unset, the tag is the registry row of the user in
`USERNAME`, else `USER`. A user or tag the registry does not hold, or a node none of the three variables
names, has every allocation refused with `workspace — refused · worktree root unread · <why>`. To see the
answer for a user, run:

<!-- run: no — needs the reader's own primary tree and user, placeholders the shell reads as redirects -->
```bash
python <prefix>/playbook/render_playbook.py --target <primary tree> --answers worktree_root --user <user>
```

`build.worktree` picks the shape:

- `shared` (the default): every unit works in `_build`.
- `per-unit`: each unit gets its own worktree, on a new branch started at the build branch's tip, never
  at the default branch's.
- `parallel-only`: `per-unit` for a unit that shares its `order` with another unit holding a live lease,
  `shared` otherwise.

```toml
[build]
worktree = "per-unit"
```

An allocation is refused, with one `workspace — refused · <why>` line, when the key cannot be read, when the
workspace's `core.hooksPath` differs from the primary tree's, or when a fresh tree is not clean, line
endings included: `workspace — refused · fresh tree dirty · <n> path(s)`, and that tree is removed.

**The build branch's start.** Where this node has no build branch, it starts at the remote's copy of it,
else at the default branch's tip. It never starts at whatever you have checked out, unless the repository has no
remote and no default branch is named. Two refusals say so:

- `workspace — refused · remote · <why>`: the remote cannot be chosen, for example two remotes and no
  `GOV_REMOTE`. `integrate_unit` refuses the same way, with `integrate — refused · <unit> · remote · <why>`.
- `workspace — refused · build branch start · no <remote>/gov/<build>/_build, and <why>`: no start names a
  commit. Where the remote's default branch is unknown, run `git remote set-head <remote> -a`, or export
  `GOV_DEFAULT_BRANCH`.

**One commit at a time.** `enqueue_commit` in `commit_queue.py` commits only the paths it is given, as
`git commit --only`, under the act's committer (`gov-act`, `<act>@gov-act.invalid`). Calls for one build take
turns in arrival order, a ticket each under `<git-common-dir>/gov/commit-queue/<build>.tickets/`, so two
passes sharing `_build` never meet git's `index.lock`. The queue never touches the lander's
`push-main-active`; when it pushes is `build.push`'s, below.

**Merged before release.** `integrate_unit` merges a unit branch into the build branch in `_build`,
fetching it from the remote when another node pushed it. It is refused while a unit with a smaller `order`
holds a finished branch not yet merged, and for a unit branch that changes a shared record: a
`DECISIONS.md` or `BACKLOG.md`, a path under `.unattended.conf`'s `SHARED_RECORDS`, or a
`GENERATED_INDEXES` index together with its generator. A lease release asks `check_unit_integrated` first,
and is refused with `release — refused · <unit branch> holds <n> commit(s) <build branch> lacks` until the
merge reaches the build branch it reads, the fetched one on another node.

**The sweep.** `sweep_workspaces` reaps a directory under `gov/` that no record names, or whose records'
leases read `released`, `stale` or `terminal`; a worktree only when it is also clean and merged into the
build branch. `_build` belongs to the whole build, so it is kept while the build's lease holds it:
`sweep — kept <path> · the build lease reads <verdict>`, or `unread` where the lease cannot be read.
The sweep prints one `sweep — reaped <path> · <why>` or `sweep — kept <path> · <why>` line per
candidate. branch-reconcile reports a worktree a workspace record names as `keep (a leased workspace)`.

To see every case run, use `python workspace.py --fixture` from the runtime kit's folder.

## The build push: `build.push`

The commit queue pushes the build's branch before the landing, so a session taking the build over on another
node reads the returns already made. `write_return_commit` in `commit_queue.py` commits a role return's paths
at its item witness, one commit per return, pushes when `build.push` says the event is due, and ends with the
`next —` line. `build.push` takes one of four values:

| `build.push` | item witness | pass commit | transition | landing |
|---|---|---|---|---|
| `every-item` | push | push | no | push |
| `every-pass` (the default, in every preset) | no | push | no | push |
| `every-transition` | no | no | push | push |
| `at-landing` | no | no | no | push |

```toml
[build]
push = "every-item"
```

Every value pushes at the landing, so the branch is on the remote before the lander reads it. A pass commit
is an item's witness, which is why `every-item` pushes there too. Where the key cannot be read, the default
applies and one `build.push — NOTE · <why>` line says so.

Each push prints `build push — <branch> <sha8> · <event>`, or `build push — not pushed: <why>`. It pushes the
branch the workspace has checked out, the build branch in `_build`, to the remote your
`GOV_REMOTE`/branch/only-remote ladder names.

**The push goes through the build's fence.** Where your project declares `.unattended.conf`, each push first
asks the unattended driver for the fence, `--lease fence build <build>`, once. A fence line sends the branch and
the lease beat in one `git push --atomic` under `--force-with-lease=<lease ref>:<tip read>`, so a session whose
lease another took over since that read lands nothing. `fence — none` (leases off, or no lease on the remote)
pushes the branch alone, as does a project with no `.unattended.conf`. Any other answer pushes nothing and
prints `build push — not pushed: lease refused · <the driver's line>`. The lander fences its landing the same
way, and carries the `landed` notice to each dependent build in that same atomic push.

**No lander lock is taken.** The push reads and writes nothing of the lander's: not `push-main-active`, not
any lock, and it waits on none, so a pass push finishes while a landing on another node runs its bar.

**Which bar runs.** The pre-push hook's non-default path, never the full merge bar: the branch bar
`GOV_BRANCH_GATE_CMD` where your `.githooks/gate-env.sh` declares one (its `pushes.log` line reads
`decision=branch-gated`), else none (`decision=skip-nondefault`). The hook clears its `pre-push-refusal`,
`pre-push-bar` and `pre-push-allow` verdict files only on a push carrying the default branch, so a build push
from the lander's own clone leaves them as they were.

A failed push leaves the commit where it is; the next due push carries it.

**The record door judges the beat.** Before the fenced push, `gov_record.py door` judges the beat as a
coordination write, under `GOV_DOOR_VERB=build.push`: its `session` must be your session's
(`CLAUDE_CODE_SESSION_ID`, its binding read through `session_binding.py`). A refusal pushes nothing and prints
`build push — not pushed: door — refused · <ref> · <reason>`. The lander judges its fence and its landed notice
the same way, under `land`. The door's limit: a process outside the door that holds push rights to the remote
is not stopped, and the verb and the binding file are your node's to forge; the git server is the floor.
The verbs guide's door section lists the reasons.

**The node writer: a write with no session.** The resume tick's `--beat` and the supervisor run with no
`CLAUDE_CODE_SESSION_ID`. The door judges such a write as the node writer's: the driver hands it `--node <tag>`,
your node's fleet tag, and the door admits the write only for records naming that tag and either no session or
the session of the run this host holds, read from the build's `RUN.md` where its `host:` is this host. A node with
no fleet row gets no `--node`, and its sessionless write is refused `no-session`. The limit: a process on this host
that unsets its session id writes as the node writer, for this node's records and the hosted run's session only,
the reach the claim table's `mine` row already grants the tick.

Mail needs one thing more: a sender declared by name. The tick sets `GOV_MAIL_SENDER=node` on each process it
starts that posts mail, which are the owner-item decision, the session-stop report, the waits sweep, the
`restarts` item and the supervisor, and the driver then posts as your node. A post with neither a session id
nor that declaration prints `mail — not written: no session id` and exits 2, and a session id always wins over the declaration. To tell the
two apart, read the `ref` column of `unattended.sh --mail read <who>`: a ref ending in `/absent`, such as
`refs/gov/mail/dFoo/a/absent`, is the node's, its record reading `from-session: absent`; any other ending is the
session that wrote it. The tick never passes the declaration to a session it resumes.

**Closing a build's leases: `--quiesce`, then `--unlease`.** `unattended.sh --quiesce <slug>` is the build-lease
holder's wait before a close: it asks each live unit lease's holder to stop, waits for each answer or the act
ceiling, and writes one `quiesce` record naming the unit leases it judged. It exits 3 while any holder is still
waiting, so re-run it. <!-- usage: verb:unattended.sh:--quiesce d2fedf56 -->
`unattended.sh --unlease <slug>` is the close itself, under `GOV_DOOR_VERB=life.unlease`. It marks each live unit
lease `withdrawn`, which the door admits only where the newest quiesce record names that lease. It copies the
build's mail into records, deletes the build's mail refs, then releases the build lease. It is for a build that ends
without landing: one that landed is closed by [`--deploy unlease`](deploy.md#run-the-deploy-steps), which does the same
and lands the copies first. On a build that is closed already it prints `already closed` and changes nothing. Run by anyone
but the build-lease holder, either verb is refused. <!-- usage: verb:unattended.sh:--unlease 27389b90 -->

**What a successor reads.** On another node, fetch `refs/heads/<branch>`: `next.py` and the card's
`## pointers` are derived from that branch's commits, so the `next —` line names the first unit with no
witness on it, and the closing review over `<base>..<branch>` sees every pushed return.

## Unit holders: `build.unit-holders`, the offer and the holder's branch

The build's driver, the session holding its build lease, can hand one unit to another session or node at
placement. `build.unit-holders` says whether it may:

| `build.unit-holders` | offer to another session or node | that holder's unit-lease write | its branch at integration |
|---|---|---|---|
| `any-session` (the default) | written | admitted | both checks below |
| `driver-only` (the `strict` preset) | refused `driver-only` | refused `driver-only` by the record door | none reaches it |

```toml
[build]
unit-holders = "driver-only"
```

**Who may offer.** Only the driver: `python <this kit>/unit_holder.py offer <slug> <unit> --to <fleet tag>[/<session>]`
first asks whether your session holds the build lease, through the loop kit's lease class, and anything but `mine`
prints `offer refused — not the driver · <slug>` and writes nothing. Under `driver-only` every target but the driver
itself prints `offer refused — driver-only · <slug>/unit/<unit> · <target>`, exit 1, before any write. Otherwise the
offer is the unattended driver's `--lease offer unit`, and the named node or session acquires the unit lease with
`--lease acquire unit <slug> <unit>`. Where the key cannot be read, it reads `driver-only` with one
`unit holders — NOTE · <why>` line. Under `driver-only` the record door also refuses a unit-lease write whose session
does not hold the build lease, `door — refused · <ref> · driver-only`, so skipping the offer verb acquires nothing.

**The holder's branch and push.** A held unit works in its own per-unit worktree on `gov/<slug>/<unit>`, whatever
`build.worktree` says. Its returns are committed there through the commit queue and pushed as `build.push` says.
A unit branch is fenced on its own unit lease, `--lease fence unit <slug> <unit>`, since its holder may hold no
build lease: a holder whose unit lease another node took over pushes nothing and prints `build push — not
pushed: lease refused`, and `fence — none` (leases off, or no unit lease on the remote) pushes the branch
alone. The build branch `_build` stays fenced on the build lease.

**How decisions reach the driver.** The holder registers each decision with
`unattended.sh --register decision <slug> <item> <fork> <file>`. When the driver integrates the unit, it merges the
branch, the returns riding it, and prints `holder decision — <unit> · <key>` for each register written by the unit
lease's holder and for each `Decided:` trailer the merge brought in, before its next transition.

**The driver alone runs transitions.** Integration refuses a unit branch carrying a `Gov-Transition:` trailer,
`integrate — refused · holder-transition · <sha8>`, and one carrying a `Pass:` that names another unit,
`integrate — refused · holder-scope · <sha8>`. Neither merges: rewrite the unit branch without that commit and
integrate again.

## Discovery and the pick: what a node claims next

Each tick, after it has looked after its own leases, `resume-tick.sh` asks the pick what this node should claim
next, and claims the first row it can. This runs only when `RUN_CLAIMS` is `on`. You can ask the same question by
hand:

```text
python <this kit>/pick.py next --repo <root>
pick — plan priority: stand-in
pick — set aside · fxPick/TOOL-fxPick-2 · harness
pick — gyPick/build · released · offer -
pick — gyPick/TOOL-gyPick-4 · fresh · offer -
```

**What is claimable.** Discovery reads this repository's own leases, through the driver's `--claims`, and every
build's units, through the index's `gen_build_index.py --units`. A row is one of these:

- a unit whose spec is `SPECCED` or `INPROGRESS` and has no lease, which is `fresh`;
- a unit lease or build lease released as a hand-over, which is `released`;
- a lease whose holder stopped beating past `leases.expiry-hours`, which is `expired`.

A lease that is `landed`, `aborted` or `withdrawn` is never a row, and neither is its unit. A live or held lease
leaves its unit out too. A whole build is left out when its loop state is `parked`, or when a parent it depends on
still holds it back. That comes from the loop kit's `position.py <slug> --json`, read once per build and bounded at
600 seconds; a build whose position does not read contributes nothing.

**The three filters.** First, a row is set aside, and printed `pick — set aside · <slug>/<unit> · <why>`, when
some role its work needs cannot run on this node:

- `harness`: none of the role's harnesses, `roles.harness.<role>`, is a `[[harness]]` in your node profile;
- `model`: no harness you have gives the role a model;
- `hardware`: the role declares `hardware: cpus=<n>, memory-gb=<n>` in its role file and your profile's
  `[hardware]` holds less.

The roles are those of every workflow from `build` on in the loop's order, so a node that can start a unit
but not run its closing review does not take it. Second, a unit a recorded stream plan names waits until every
lower-order unit of its stream is closed or leased. Third, the order below.

**The order.** Plan priority comes first. Until Plan's ranking lands, every build has the same priority, so the
pick prints `pick — plan priority: stand-in`. Released and expired leases come next, oldest first. Fresh units
follow, ordered by their build's `opened:` date and then their `order`.

**The spread start.** Two nodes reading the same list would both claim its head. So the fresh units that share the
head's priority are rotated by a number from your fleet tag: the first eight hex digits of its SHA-256, modulo how
many there are. Node `a` and node `b` start at different units. Released work is not rotated, so it is still
taken oldest first.

**What an offer may do.** A row whose `offer` names your node, or your node and a session, moves to the front. An
offer only reorders. It never brings back a row the filters set aside. A `released` row prints the offer its lease
holds, and every other row prints `offer -`. A unit offered to node `b` reads:

```text
pick — fxPick/TOOL-fxPick-2 · released · offer b
```

A row offered to another node stays in your list. While that offer is open, your claim on it is refused `offered`
and the tick tries the next row.

**The claim.** The tick claims the first row with `--lease acquire`, or `--lease take-over` for an `expired` row,
and prints the lease line, such as `lease — gyPick/build · take · epoch 2`. If the claim is refused, because
another node won it first, the tick tries the next row. `--dry-run` prints `pick — would acquire ...` and claims
nothing. Your profile must read: an absent or invalid profile prints `pick — refused · profile <state>` and the
tick claims nothing.

## Commit keys: the `Gov-*` trailers, `trace.identity` and `commits.edge-check`

Every commit made under a binding names it in four trailers, written in this order beside `Pass:` and
before the attribution trailer:

```text
Gov-Act: act-0a1b2c3d4e5f
Gov-Unit: TOOL-x-3
Gov-Item: item.fx.unit@TOOL-x-3#0a1b2c3d
Gov-Session: 6c1f0b8e-2a7d-4f43-9e0b-1d2c3b4a5f60
```

`Gov-Act` names the act, `Gov-Item` its item instance key and `Gov-Unit` the unit in that key; each is
written only where the binding names it. Your own commits carry no `Gov-Act`: a commit with neither an act
trailer nor an act committer (`<act>@gov-act.invalid`) is the owner's. `python commit_keys.py trailers`, from
the runtime kit's folder, prints the lines for the binding you run under; `--act <act>` prints an act's.

Three places write them, all through that one command:

- the **commit queue**, `enqueue_commit`, on every act commit;
- the **lander**, `push-main.sh`, into the prepared merge, and in the attended landing into the reconcile
  merge and its `mint:`, `steps:` and `regen:` commits; with no binding it prints
  `push-main: no binding to take Gov-* trailers from (<why>)` and writes none;
- **`.githooks/prepare-commit-msg`**, in your own session (its binding reads `owner: yes`, or `machine`): it appends what
  is missing and never touches a message that already carries a `Gov-*` trailer, a merge or a squash. For a squash the same
  hook writes the trailers of the squashed commits again, and none of these four: see
  [Squashed commits](deploy.md#squashed-commits).

`trace.identity` decides `Gov-Session` (never set by a preset):

- `act-only`: no `Gov-Session`.
- `session` (the default): the harness session id.
- `salted`: 64 hex, the HMAC-SHA256 of the session id under this node's salt, the same value the act
  binding's `digest:` and the act record's `Session` carry. `python commit_keys.py digest <session>` prints it.

**Where the salt lives.** In the node's credential store, never in a file, as the secret reference
`node_salt`: the Windows Credential Manager target `gov:node_salt`, libsecret's `service gov name node_salt`
on a Linux desktop, or, where `runtime.secret-home` is `env-injected`, the variable `GOV_SECRET_NODE_SALT`
your service manager sets. A salt stored under the old names, the `gov-node-salt` target or libsecret's
`service gov key node-salt`, is not read at a salted use: the upgrade step `runtime/node-salt-to-secret-ref`
copies it to `node_salt` and keeps the old entry. Under `env-injected` it cannot write, and tells you to set
`GOV_SECRET_NODE_SALT` to `GOV_NODE_SALT`'s value. The first
salted use writes 32 random bytes into an empty store. With no store reachable it stops with
`commit keys — salted needs a node salt: <why>`.

`commits.edge-check` decides where the keys are checked:

- `push-leg` (the default): the leg `commit keys name their act`, `python commit_keys.py --check`, over
  `<current default>..HEAD`. An act-made commit whose `Gov-Act` is missing, malformed or names no binding is
  red, and so is a `Gov-Session` that breaks `trace.identity`: `gov-session-under-act-only`, `no-gov-session`
  or `raw-or-foreign-digest`.
- `commit-msg` (strict's value): the same leg, and `.githooks/commit-msg` refuses such a commit when it is made.
- `off`: neither runs; each prints `commit keys — off (commits.edge-check: off)`.

```toml
[trace]
identity = "salted"

[commits]
edge-check = "commit-msg"
```

To see every case run, use `python commit_keys.py --selftest` from the runtime kit's folder.

## Tracing a key: `gov trace`, `gov why` and `trace.rows`

Two read-only verbs answer "what happened to this?" and "why did it happen?" from the tracked records,
the commits, the journal and the transcripts. Run them from the runtime kit's folder, or as `gov trace`
and `gov why`:

```text
python trace.py trace <key>
python trace.py why <key>
```

A key is any one of:

- an act id, `act-` and 12 hex digits;
- a harness session id;
- a commit sha;
- a record id, such as `TOOL-x-3`;
- an item instance key, such as `item.fx.unit@TOOL-x-3#0a1b2c3d`.

A key that starts with `-`, holds a space or runs past 256 characters is refused with
`trace — refused · … is no key`.

**`trace <key>`** prints one row per event, oldest first:

```text
<utc> · <source> · <kind> · <subject> · <detail>
```

The sources are the records that name the key in a header edge (`Caused-by`, `Made-by`, `Serves`) or in
an act record's `Act`, `Session`, `Cause` or `Transcript` field; the act's pending record on this node;
the commits whose `Gov-Act:` or `Gov-Session:` trailer names the key or its act; the journal lines keyed
`act=` or `session=` for it; and the act's transcript. A key nothing names prints
`trace — none · no record names <key>`.

**Every row is filled.** No row prints with an empty cell. Two words stand in where a value cannot be read:

- `not-local: node <x>`: the transcript lives on node `x`, not on this one.
- `pruned`: the journal line is older than the `runtime.journal` window, so its fields are not shown.

**`trace.rows`** bounds how many rows a trace prints. The newest rows are kept, and the cut is said on a
line ahead of them: `trace — <n> earlier row(s) beyond trace.rows <k>`.

- `60`: the newest 60 rows.
- `120` (the default): the newest 120 rows.
- `all`: every row, never cut.

```toml
[trace]
rows = "all"
```

A value the policy kit cannot read gives 120, with one `trace — NOTE · …` line naming why.

**`why <key>`** walks upward from the key, one record per hop: the act, the act's item instance key
(`Cause`), its work order, the unit's spec, and the ask the spec's status line `closes` or `advances`. It
prints one `why — <hop> · <id> · <source>` line per hop and stops when a record names no cause or a key
repeats. A hop that no tracked file and no pending record holds ends the chain with
`why — end · <id> · no record`.

### The health and stall logs, folded into the journal

The health log and the stall log are now journal lines, read with the same verb as every other producer
file:

```text
python journal.py read [--producer <p>] [--class <c>] [--key <k=v>]… [--since <epoch>] [--last <n>]
```

- **The health log** is `runlog/health.log` under the git common dir, the `health` producer. Each
  self-heal is one line:
  `v=1 t=<epoch> p=health ev=once class=<event> source=<source> act=<act> detail=<detail>`. The line
  carries `session=<id>` instead of `act=` outside an act, or `session=none` where neither is known. The
  orientation card's `health —` line reads it through `journal.py read --producer health`.
- **The stall log** is a `class=stall` line in `runlog/runtime.log`, keyed `session=`, `slug=` and
  `error=`. `unattended.sh --liveness <slug>` prints the slug's newest one as `last-stall:`. The old
  sidecar `<git-dir>/unattended/stall.<slug>.log` is read by nothing, and you may delete it.

**The old health log's move.** At its start, before any leg, every bar run moves a node's old
`<git common dir>/health.log` to `<git common dir>/runlog/health.v0.log`, unchanged. It moves nothing
when `health.v0.log` already exists. The moved lines are kept but no reader opens them. To reverse the
move, run this from the repository:

```text
mv "$(git rev-parse --git-common-dir)/runlog/health.v0.log" "$(git rev-parse --git-common-dir)/health.log"
```

Reverse it only together with the change that made the move: while that change is in place, the next bar
run moves the file again.

## The memory mirror: `memory.mirror` and `point.memory-mirrors`

Nodes building one repository at once see each other's records only after a fetch. A memory mirror is a store
every node writes its change feed to as it happens, so another node can read a mail message, a published card
or a landed record before it fetches. Git stays the store of record: a node uses a mirror's answer only where
its own clone lacks that answer's commit, and no verdict ever reads the mirror.

**`memory.mirror`** names the mirror. `none`, the default, turns it off: nothing is sent and no read asks it.
Any other value must be an adapter registered at the point `point.memory-mirrors` in the runtime kit's
`points.toml`; the policy kit refuses a name no adapter row registers. One adapter ships, `stand-in`, a local
store for testing and for a hosted adapter to conform to:

```toml
[memory]
mirror = "stand-in"
```

**The adapter protocol.** An adapter row's `run` is an argv that reads one JSON request per line on stdin and
writes one JSON answer per line, for five verbs: `put` (one change-feed event and its payload: the commit
message for a `refs/gov/*` event, or the record's `path` and base64 `bytes` for a record event), `get <ref
prefix>`, `scan <path prefix>`, `dump` and `reset`. The stand-in keeps its store in the directory
`GOV_MIRROR_DIR` names, else `<git common dir>/gov/mirror-standin/`; two clones pointed at one directory share
it, as two nodes share a hosted store.

**Sending.** `python mirror.py relay` sends every feed event after the last one it sent. Once it has run under
a registered mirror it records itself in `<git common dir>/gov/mirror.relay`, and from then on every feed append
starts it at once, so a mail post, a card publish or a landing reaches the mirror without waiting. The node
tick runs it once more each tick, to catch up after a crash. Each payload is secret-scanned first: one holding a
token-shaped value is never sent, and the relay prints `mirror — withheld · <ref or path> · token-shape`.

**The four reads that consult it**, each only for what your clone lacks:

- `gov_record.py show <id>`: a record your index does not know, printed with a last line
  `· via mirror <path>@<commit8>`;
- `gov_record.py find --build <slug>`: one more row per record the mirror holds under that build, ending
  `· via mirror`, inside the 40-row cap unless `--all` is given;
- `unattended.sh --mail notice <slug>`: each message addressed to the build, shown as
  `<id> (via mirror: <subject>)`;
- `manifest-check.sh --card --lookup --build <slug> --session <sid>`: a card published elsewhere, its line
  reading `read the mirror · via mirror`.

When the mirror is `none`, or its adapter cannot start, fails or takes more than 5 seconds, each read prints
what your clone holds and one ` · mirror absent (<why>)` line on stderr.

**What never reads it.** `next.py`, `--plan`, `--status`, `--claims`, every gate and every transition answer
from git alone. `python mirror.py --check-readers` reds any other file that reads the mirror.

**Checking and repairing the store.** `python mirror.py check` compares the store with your feed, printing
`missing` or `extra` per ref and commit or per record path, and exits 1 on any difference. `python mirror.py
rebuild` empties the store and sends the whole feed again. To see each acceptance case run, use
`python mirror.py --fixture` from the runtime kit's folder.

## Visual capture: the `visual.capture` command and the `browser` row

A page you build can be checked in a browser by a command whose result a re-run repeats, instead of a look
recorded as prose. The `visual.capture` command serves the tree of one commit, opens each page at each viewport
in a headless browser, and returns what it saw: a screenshot, the console and the answer of each probe you name.

```
python visual_capture.py run --sha <sha> --root <repo> --page <path> --viewport 1440x900 --viewport 375x812 \
    --probe "fits=document.documentElement.scrollWidth <= window.innerWidth"
```

It extracts the tree at `<sha>` with `git archive` into a scratch folder, so your working tree and its
uncommitted edits are never what is served, and serves it on `127.0.0.1` only. Each page's address carries
`?v=<first 8 of the sha>` and the browser's cache is off, so a page regenerated between two runs is never read
stale. A probe is a JavaScript expression evaluated in the page; it passes when it returns `true`.

It prints one JSON object: the commit, the browser and its version, and per page and viewport the screenshot's
hash, the console entries with their level, each probe's value and the scan verdict. Its exit codes:

- `0`: every probe returned `true` and no console entry is an error;
- `1`: a probe returned anything else, or a console entry is an error;
- `2`: the tree could not be served, a page never loaded within 60 seconds, or the browser failed, named in
  the result's `error`;
- `3`: no browser was found, printed as `visual — unrunnable · no browser`.

**The browser.** gov installs none. `GOV_BROWSER` names one; otherwise the first existing path in the
`browsers` list of the `visual-capture` row in the runtime kit's `points.toml` is used: Chrome, Chromium and the
Playwright headless shell first, then Edge. It must be Chromium-family, since `visual-capture.js` drives it over
the DevTools protocol with node's built-in WebSocket. A managed browser whose policy disallows remote debugging
fails at once with exit 2 naming that policy.

**Where screenshots are kept.** Each page's text and console pass the secret scan first. A page carrying a
token-shaped value keeps no screenshot: its `screenshot` is `null`, `scan` reads `hit <class>`, and the console
text in the result is redacted. A clean screenshot is written once to `<git common dir>/gov/captures/<sha256>.png`,
named by the hash of its bytes, on this machine only and never committed. Nothing prunes that folder.

**The `browser` row.** Each harness adapter's capability table carries a `browser` row, measured by the
conformance fixture rather than claimed: an act session on that harness runs the visual capture over the
fixture page, and the row reads `yes` when the result shows six abilities in order (a served page, a navigation,
a set viewport, a screenshot hash, the page's console entry and a probe's value), `no · <first missing>`
otherwise, and `unmeasured` when no such session ran. `python conformance.py run --live --write` measures it;
`run --replay <record>` derives it from a recorded case.

To see each acceptance case run, use `python visual_capture.py --fixture` from the runtime kit's folder, and add
`--live` on a machine with a browser.

## The unattended kit dissolved: the four hook packs, `driver.sh`, the tick and its HELD restart

The unattended kit's hooks and its tick are this kit's (TOOL-dWellOiledMachine-28). `/unattended` itself stays
a skill over the unattended kit's driver, `unattended.sh`, until the build that retires it.

**The four packs.** `gate-guard.js`, `stop-guard.js`, `stall-recorder.js` and `mail-notice.js`, with the
`run-lease.js` module they share, live in the runtime kit's folder. Each fragment names `{kit}/runtime/` and the
owner `runtime`, and `settings-merge.py` renders all four into `.claude/hook-packs.json`, behind the one
`dispatch.js` entry of `PreToolUse`, `PostToolUse`, `Stop` and `StopFailure`. `check-wiring.sh` grades them.
The stop guard refuses a run's turn end at most `STOP_GUARD_BLOCKS` times between two commits, six by default, so
each new commit starts the count again and a session that commits nothing is let out.

**`driver.sh`.** A pack reaches the unattended kit's driver only through `driver.sh` beside it.
`bash driver.sh --dir` prints the unattended kit's folder, read from the install receipt first, then found
beside this kit or beside its parent, and otherwise exits 2 naming the three places it looked.
`bash driver.sh <verb> <args>` runs `unattended.sh <verb> <args>` in that folder from your working directory.
The stop guard asks `driver.sh --liveness <slug>`, and the mail notice starts `driver.sh --mail notice <slug>`
in the background.

**The tick.** `resume-tick.sh` is now in this kit's folder. The unattended kit keeps a forwarder at its old
path, `resume-tick.sh` beside `unattended.sh`, which runs this kit's tick with every argument, so a
`gov-resume-tick` task you registered at the old path keeps working. Register a new node at this kit's path:
the lines are in the runtime kit's README. The forwarder is deleted when `install.deprecation-window` closes
over the upgrade step `runtime/resume-tick-to-runtime`.

**The HELD restart.** `unattended.sh --hold` records `resume-owed: <name> · fire <utc>`, or `none · <why>`,
and prints `the node tick launches it`. On each tick, a HELD run is handled like this:

- `none · <why>` prints `skip · HELD · no restart owed (<why>)`;
- a fire instant still ahead prints `skip · HELD · fire <utc>`;
- a fire instant that has passed launches one fresh session in the run's worktree, its prompt the three
  lines `unattended.sh --restart-prompt <slug>` prints, and prints
  `restart · HELD · fire <utc> passed · attempt <n> · out <path>`.

Each hold is restarted once. The tick writes the attempt line `held <held-at>` into the slug's
`resume.<slug>.log` before it launches, and a second tick over the same `held-at` prints
`skip · HELD · restart launched <pid> at <utc>`. `RESUME_ATTEMPTS` caps these lines as it caps a stalled
run's resumes. `--dry-run` prints the row and launches nothing.

**The restart prompt.** `unattended.sh --restart-prompt <slug>` prints the three lines a restart is launched
with: the build and the worktree to work in, the Skill's Resume section with `--resume <slug> --scheduled
<held-at>`, and what to do when the driver refuses. It reads only the slug, the worktree and the record's
`held-at`, never the hold's reason. A record that is not HELD, or carries no `held-at`, prints nothing on
stdout and names why on stderr, and the tick, reading no prompt, prints `launch failed` and launches nothing. <!-- usage: verb:unattended.sh:--restart-prompt fb43cdb9 -->

**`RESUME_SCHEDULE` retired.** The five keys `RESUME_SCHEDULE`, `RESUME_SCHEDULE_CREATE`,
`RESUME_SCHEDULE_DELETE`, `RESUME_SCHEDULE_DELAY` and `RESUME_SCHEDULE_LIMIT` are gone, and no agent files a
durable restart task any more. A `probe` hold fires the driver's `HOLD_FIRE_DELAY_SECONDS` after it was taken,
and a run at the driver's `HOLD_STREAK_LIMIT` holds with no progress stops owing restarts. Both are fixed in
`unattended.sh` and no longer a conf key. To opt out of every
restart, do not register `gov-resume-tick`. A conf that still sets one of the keys is ignored.

**`/unattended` is a client of `run`.** After preflight and kickoff, the skill's slug path ends with
`run <slug>` (`python <prefix>/runtime/run.py <slug>`), which hands the build to the node's supervisor. The
supervisor drives every pass, and the session watches with `unattended.sh --status <slug>`. Where the `run —`
line reads `this session drives`, no supervisor started and the session goes on itself, from the `next.py`
command the line ends with.

**The upgrade steps.** Three steps carry an existing install across. All three run
`govkit/steps/unattended_dissolve.py`, and each has a `down` that restores its files byte-identical:

- `runtime/unattended-hooks-to-packs` takes out every settings entry and pack row naming a hook under
  `<prefix>/unattended/` and wires the four runtime packs;
- `runtime/resume-tick-to-runtime` writes nothing, and its witness checks that the forwarder's `--dry-run`
  equals the tick's;
- `unattended/resume-schedule-retired` removes the five keys and their comments from `.unattended.conf`. It
  prints one line per held run naming the durable tasks an agent may have filed, which sit in your harness's
  scheduler and must be deleted by hand.

The two `runtime/` steps carry `needs-kit = "unattended"`: `update` owes them only where your receipt
claims both this kit and the unattended kit, and leaves them out of the walk everywhere else. Hook entries left
in your settings by an unattended kit you dropped are not looked for.

A fourth step, `runtime/node-salt-to-secret-ref` (`govkit/steps/node_salt.py`), carries a node salt stored
under the old names to the secret reference `node_salt`, printing `upgrade — node_salt carried from the old
store name`. It keeps the old entry, so its `down` writes nothing, and it never prints the salt.
