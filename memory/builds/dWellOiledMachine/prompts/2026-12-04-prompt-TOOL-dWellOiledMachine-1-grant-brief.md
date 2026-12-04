**Serves:** journal TOOL-dWellOiledMachine-1
**Caused-by:** TOOL-dWellOiledMachine-1

# Brief: dWellOiledMachine's build run revises unit 1's spec for how a launch grants its fixture's permissions

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

The builder of TOOL-dWellOiledMachine-1 (run `wf_29fb1389-cbb`) handed back a third divergence, observed live on
`claude` 2.1.332: a workspace nobody trusted ignores `permissions.allow` from `.claude/settings.json` and
`.claude/settings.local.json` (`Ignoring 4 permissions.allow entries ... this workspace has not been trusted`), and every
fixture repository under `%TEMP%` is untrusted. So the spike's Workflow call and marked call are refused, and S7's
replacement for `bypassPermissions` grants nothing. The same launch with `--settings '{"permissions":{"allow":[...]}}'`
on the argv ran the Workflow and returned `structured_output`. Revise the spec so the grant comes from a source the
binary honours, and so the spec is buildable as written.

### Items

Revise `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-1.md`, and no other spec.

1. **The grant source.** State in S2, §4 "The launch" and AC5/AC6 how a launch carries its permissions: for example
   `launch_act` emitting `--settings <json-or-file>` from a work-order field or an argument, or `--allowedTools`.
   TOOL-dWellOiledMachine-10 S7 later has `launch_act` pass the permission baseline as `--settings <file>`, through the
   hands-off edge this spec already declares: read it, and choose a shape unit 10 extends rather than replaces (probe on
   the build node whether two `--settings` sources compose, and cite the observation). Keep deny-by-default: the argv
   never carries a permission-skipping flag, and the grant names only what the act needs.
2. **The spike's grant.** In S4 and §4 "The cases the live arm triggers", the Workflow call, each hold case's marked
   call and the ask-rule case's `permissions.ask` come from that source, never from the fixture's
   `.claude/settings.json`.
3. **S7's grant.** In S7, §5 security and AC10, name the grant `run_live_session` carries in place of
   `bypassPermissions`, covering every call `--live`'s scenarios make (the stamp script's Bash call, Workflow and Agent;
   read `run_live` and its scenarios for the full list), and make AC10's argv equality include it, or have the verb
   print it.
4. **The builder's two notes.** The fixture role `spike-role` lists no `tools:` line, or one including
   `StructuredOutput`: a Bash-only list removed StructuredOutput under `--agent` and `structured_output` came back null.
   The in-session act's prompt tells the session to wait for the Workflow's result before its StructuredOutput call.
5. Before returning, re-read S2, S4, S7 and §6 against the binary's `claude --help` on 2.1.332 and the `run_live` code,
   and fold any other claim that no longer holds, so the next builder meets no further defect it could have been told.
6. Leave every `**Carries:**` line and quoted clause token byte-identical, the status word INPROGRESS, and every owner
   resolution as it stands. Nothing parks: a fork resolves by M3 and the README's rungs; a rung 5 or 6 choice cites its
   ruling (ER:240, ER:388, ER:328) and carries `widens:` and `relaxes:`.
7. Bump to `rev-8` and add one revision-log line naming this brief, `2026-12-04-prompt-TOOL-dWellOiledMachine-1-grant-brief`.
   Keep added prose tight.
8. Run `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12
   --spec <path>`, and leave both printing no hit.

### Acceptance

`bash tools/unattended/unattended.sh --plan dWellOiledMachine --paths` grades unit 1 READY; the token checker and
hygiene check 12 print no hit; §4 Files touched names every path the pass writes.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and hygiene check 12. No merge bar or suite: the bar runs once, at the
close.

### Non-goals

No code. No spec beyond unit 1. No owner resolution re-opened; no status word moves; no unit is added or retired.

### Limitations

Write only the one spec file. Commit nothing: the main loop commits the pass. A live probe of `claude` runs only in a
scratch repository under `%TEMP%/<short-name>`, removed after.

### Reuse

TOOL-dWellOiledMachine-10 S7's `--settings <file>` baseline, and `run_live` in `tools/policy/check_policy.py`.
