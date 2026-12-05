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

A launch carries its grant as one `--settings` holding the work order's `permissions`, and nothing
else: a scratch or untrusted workspace ignores the permission rules in its own `.claude/` settings,
and of two `--settings` the binary keeps the last. A work order with no `permissions` is granted
nothing. A launch never carries `--dangerously-skip-permissions` or `--permission-mode`.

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
directory of case directories; `spike.py --check` exits 1 when the catalogue's default and the
`single-agent-backend` row disagree. A fresh measurement, `spike.py --live --write`, needs a logged-in
`claude` and the live API, and takes about forty minutes. A row it could not trigger is written
`unmeasured`, and the run then exits 3 rather than 0.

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
