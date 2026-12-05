**Serves:** journal TOOL-dWellOiledMachine-36
**Caused-by:** TOOL-dWellOiledMachine-36

# Brief: dWellOiledMachine's build run revises spec 36 past the divergence its builder handed back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 36's builder, dispatched at `2968fc365` (run `wf_7212a2f1-c2d`), returned spec 36 rev-7 as a divergence and
committed nothing. Its findings hold at this base:

- `tools/policy/policy.py#check_value` refuses an enum's `registry` members, so `policy.py get` exits 2 on a pinned
  `runtime.binary` path and on `runtime.owner-harness = "codex"`. AC6's pinned case and AC7's codex case cannot be
  observed through the policy read. Unit 55's S7 registry arm admits only a `registry` that is a `point.` tag.
- `claude --version` on node a prints 2.1.332 and `node --version` prints v24.22.3, and AC2's permission line keeps
  a role pass off the plan. So no pass captures the claude-code 2.1.292 record that AC1 and the New arm replay.
- `tools/roles/spawn-guard.fragment.json` and `tools/workflows/spec-audit-optin.fragment.json` declare no
  `interpreter`, so they run under node, and S8's kit list misses them.
- S8's preflight refusal adds a `fail` branch to `tools/unattended/unattended.sh`. The `harness arms (fail branches
  armed or pinned)` leg reds on that branch unless `tools/unattended/unattended.test.sh` arms it, and `AGENTS.md`, a
  render of the deploy answer, is not in Files touched.

Revise spec 36 so a builder can build it from its own text.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-36.md`.

1. S5, S6, AC6 and AC7 resolve by the build method's fork rule,
   `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, with deny by default kept and no
   policy-kit change.
   - `resolve_binary(adapter, value=None)` and `resolve_owner_harness(value=None)` take the key's value as an
     argument. When it is None they read it through `policy.py get`, and an exit 2 takes the default with one
     `NOTE` line naming why, as S5 already states for `runtime.binary`. S6 states the same for
     `runtime.owner-harness`.
   - AC6's pinned-path case and AC7's codex case hand the resolver the value directly.
   - S5 and S6 state that a pinned path and a named harness reach the resolver through policy only once a registry
     admits them. Add a hands-off edge to `TOOL-dWellOiledMachine-55`, whose registry arm admits a `point.` tag,
     naming the catalogue row `runtime.owner-harness` and `tools/runtime/harness.py#POINT`.
   - Record the fork in section 8 as a RESOLVED open question, in the form spec 14's F5 uses, naming this brief by
     its file stem.
2. S3, AC1 and AC2: the claude-code record is composed `synthetic`, marked so in its directory's `source` file,
   from the spike's recorded cases under `tools/runtime/fixtures/spike/`, at the version they recorded. It stays so
   until AC2's live run replaces it. AC2 names no pinned version: it records the version the PATH binary reports at
   that run. Re-state AC1's version to match the synthetic record, and correct §4 Evidence to the CLI and node
   versions at this base, keeping F1's floor where it still holds.
3. S8 and AC9: add `tools/roles/kit.toml` and `tools/workflows/kit.toml` to S8's list and to Files touched,
   after confirming against the tree that every kit shipping a fragment with no `interpreter` is listed.
4. Files touched gains `AGENTS.md`, the charter render of `toolchain_notes`, and `tools/unattended/unattended.test.sh`,
   which arms S8's new preflight `fail` branch. Section 7's leg line gains `harness arms (fail branches armed or
   pinned)` and any other leg whose guard a path this item adds trips. Change nothing else on that line.
5. Bump `rev-7` to `rev-8` once, leave the status word as it is (the main loop owns it), and add one revision-log
   line naming the sections moved and this brief by its file stem.
6. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 36 reads rev-8. S5 and S6 take the value as an argument, and AC6 and AC7 hand it directly. Section 8 holds the
RESOLVED fork, and Edges hold the hands-off to unit 55. The claude-code record is synthetic from the spike's cases,
and AC2 pins no version. S8 lists the roles and workflows kits. Files touched names `AGENTS.md` and
`unattended.test.sh`. The leg line names `harness arms (fail branches armed or pinned)`. Section 9 ends with the
rev-8 line, and both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No other spec. No policy-kit or catalogue change. No status word moved, no unit added, retired or
superseded. No change to S1, S2, S4, S7 or S9 beyond what items 1 to 4 state.

### Limitations

Write only spec 36. Commit nothing: the main loop commits, then dispatches unit 36 again.

### Reuse

Spec 14 rev-7's F5, the form of a fork resolved inside the spec, and spec 55's S7, the registry arm the hands-off
edge names.
