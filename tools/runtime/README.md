# runtime — the one act launcher, and the spike that measured what it launches

<!-- gov:kit runtime@1.0 -->

The runtime kit starts a role agent for one act of the loop. It holds two things: `launch.py`, the
one launcher every act goes through, and `spike.py`, the platform spike that measured how a headless
act session behaves and wrote the measurements as capability rows the in-flight ledger and the
admission queue arm on. Contract: TOOL-dWellOiledMachine-1.

## The launcher

```python
argv, env, backend = launch_act(item, work_order, harness, env)
```

`launch_act` builds a launch and starts nothing; the caller runs the argv. The work order carries
`role`, `fan` (default 1), `schema` (a JSON Schema object), `text`, `script` for a Workflow act, and
`permissions`, the act's grant in the settings file's `permissions` shape (`allow`, `ask`), absent by
default. `claude-code` is the one harness it launches; any other is refused.

- **The backend** is `runtime.spawn-backend`, read at each launch by running the policy kit's
  `policy.py get runtime.spawn-backend` as a bounded subprocess in the repository. The policy kit is
  found by the inline `resolve_kit_dir` block, since a kit imports no sibling kit. An act whose
  `fan` exceeds 1 is `in-session` under every value.
  - `in-session`: the prompt names `script` and its args (the act's `item`, `role`, `text` and
    `schema`), and tells the session to wait for the Workflow's result before it answers through
    StructuredOutput. The role-typed `agent()` runs inside the act session.
  - `headless`: the prompt is the act's `text`, typed by `--agent <role>`.
- **The argv** is `claude -p <text> --output-format json --json-schema <schema JSON>`, plus `--agent
  <role>` under `headless`, plus ONE `--settings <JSON>` holding `{"permissions": <permissions>}`
  when the work order carries a grant, and none without one. That is the one grant source: an
  untrusted workspace ignores its `.claude/` settings' permissions, and of two `--settings` the binary
  keeps the last. The argv never carries `--dangerously-skip-permissions`,
  `--allow-dangerously-skip-permissions` or `--permission-mode`.
- **A refusal** raises `LaunchRefused`, its message `launch — refused · runtime.spawn-backend <value> ·
  <reason>`: a value the catalogue refuses (the reason is `get`'s stderr line), no policy kit found,
  or a `get` that overran its bound.

`build_headless_argv(prompt, output_format, schema=None, agent=None, settings=None)` is the argv
core. A caller in another kit reaches it through the verb, never by loading the module:

```bash
python <this kit>/launch.py argv --prompt <p> --output-format <format> [--settings <JSON>]
```

It prints the argv as one JSON array and spawns nothing. The policy kit's `check_policy.py --live`
is that caller: its sessions carry `LIVE_GRANT` as their one `--settings`.

## The spike

```bash
python <this kit>/spike.py --live [--write]
python <this kit>/spike.py --transcript <dir> [--write]
python <this kit>/spike.py --check [--catalogue <path>]
```

`--live` copies `fixtures/spike/repo/` (the role `spike-role`, a Workflow script running one
role-typed `agent()` with a schema, and capture hooks for SubagentStart, SubagentStop, PreToolUse and
PermissionRequest) into a scratch repository under the system temp directory, launches every case
through `launch_act` with its grant in the work order's `permissions`, and keeps one case directory
per case: `hooks.jsonl`, `stream.jsonl` (the session transcript the payloads' `transcript_path`
names), `result.json` and `case.toml`. `--transcript` decodes such directories offline, the same
way. Both print one `spike — <row> · <value>` line per row the cases read, and exit 0 when every row
is measured and holds, 1 naming each red case, 3 when a case could not be triggered (`NOT MEASURED`,
never a pass). `--write` writes the rows to `harnesses/claude-code.toml`. `--check` exits 1 naming
both values when `single-agent-backend` differs from the catalogue's `runtime.spawn-backend` default.

The rows: `subagent-start`, `subagent-stop`, `subagent-stop-owner-stopped`, `subagent-stop-stalled`,
`subagent-stop-killed`, `return-byte-match`, `schema-return`, `hook-hold-seconds`,
`hook-hold-timeout`, `permission-request` and `single-agent-backend`. Owner-stopped and stalled have
no trigger a program reaches, so a live run writes them `unmeasured` and exits 3.

## What it does not do

It runs no launch: the supervisor that does is a later unit. It keeps no act record, mints no act id
and grades no launch environment. The capability table's schema and reader, and re-measuring the rows
per binary, are later units too.

## Self-test

`python <this kit>/selftest.py` arms the decoder over the planted case directories under
`fixtures/spike/`, the launcher under each backend value in a scratch repository, `--check` over a
catalogue copy with a moved default, and the policy kit's live launcher under a recorder. It is
withheld from adopters (`project-owned`), and runs on gov's bar as the `runtime selftest` leg.
