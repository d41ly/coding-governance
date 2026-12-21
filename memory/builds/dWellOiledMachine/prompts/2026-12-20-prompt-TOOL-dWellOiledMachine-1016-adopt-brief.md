**Serves:** journal TOOL-dWellOiledMachine-1016
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 1016 — the reds two suites showed when the run reached VERIFYING

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

The main loop ran the gate-guard suite and the roles adopter suite at VERIFYING, over the merge of main. The same suites on
main at `4ee3c0113` pass each check named here, so every one is this build's own. One is a gap in a shipped guard, one is a
charter line over a limit, and the rest are tests that could never have passed as written.

### Items

1. Write spec 1016: order 107, Tier-2, base the HEAD you read, status SPECCED, `advances TOOL-dWellOiledMachine-62`, with
   the `**Derived:**` line its siblings carry. Every cause is found, so keep it as short as the template lets it be.
2. The guard's gap, in `tools/runtime/gate-guard.js`: `checkSuiteLeg` matches a manifest suite only where its argv holds a
   `DIRECT_CHECK_WORDS` member, so a suite the manifest runs as a bare script, such as
   `python {prefix}/runtime/waits_fixture.py` and `python {prefix}/memory-tree/door_fixture.py`, is let through inside a
   build pass. A leg over the bound whose argv holds no such member is a hit when the candidate spells its whole argv,
   the script alone where that is all of it. A longer spelling stays a miss, so a case name still passes. The hook's
   header and the function's comment say today that such a leg never matches: both change with it.
3. The same suite's parity arm, `check_parity` in `tools/runtime/gate-guard.test.sh`, grades a leg at or under the bound
   unless it holds a direct-check word, so `runtime hook-cap fixtures` reds though the hook rightly lets it by. A leg at or
   under the bound is skipped and printed, whatever its words. Add one planted arm each way for item 2.
4. The same suite calls `run_planted` in its two `DW966 AC4` arms above the line that defines it, so both arms print
   `command not found` and grade an older deny. The definition moves above its first call, below `ASK_HOOK`.
5. Arm 43 of `tools/roles/adopt-roles.test.sh`, cases `drawn` and `exhausted`: the fixture copies the loop and memory-tree
   kits and not the policy kit, which `budget.py draw` reads, so the draw refuses. The command is right: in a scratch
   repository with a commit and the three kits it draws once and answers `exhausted` the second time. The fixture gains
   the policy kit, and a commit if it has none at that point. Its case `nokit` keeps its verdict.
6. Arm 50 of the same suite: the spawn guard's refusal text is rendered from the roles kit's `messages.json` by the hooks
   kit's `render-message.js`, and the arm's pack copies neither, so the deny cannot name the fact key. The pack gains both,
   at the homes `resolveKitDir` probes.
7. Arm 32 of the same suite, cases `ac3a` and `ac3b`: the `toolchain_notes` answer in `.governance/deploy.toml` grew by its
   node clause, each role's static block carries that charter line, and with no policy kit four roles refuse over their
   ceilings. The answer is cut to no more bytes than main's, keeping its three facts: the resolver runs each candidate, the
   MS-Store stub is why, and node's floor is the one `tools/runtime/kit.toml` declares. The charter and the role files are
   re-rendered by their own writers. No ceiling is raised.
8. List in Files touched every file the repair writes, the renders included.

### Acceptance

- Spec 1016 is written with status SPECCED, and names for each item the check, the cause, the fix and a direct command that
  observes it without running either suite.
- `python tools/check-spec-tokens.py --spec <path>` and
  `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec written. No code is written, and no self-test suite runs.

### Non-goals

- Arms 31 and 36 of the roles suite and the four mail cases of the position suite, which main fails the same way.
- No edit to `tools/` or `.governance/` in this pass.
- No raised ceiling and no new exemption.

### Limitations

Write only spec 1016 under `memory/builds/dWellOiledMachine/spec/`, dated 2026-12-20. Open no table row and no bullet of it
with an ask id of another build. Pin every figure on its line. Do not commit: the main loop commits it with its records.

### Reuse

Spec 1015 for the form.
