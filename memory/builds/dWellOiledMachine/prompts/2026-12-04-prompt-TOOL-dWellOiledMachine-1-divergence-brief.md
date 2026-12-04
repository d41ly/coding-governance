**Serves:** journal TOOL-dWellOiledMachine-1
**Caused-by:** TOOL-dWellOiledMachine-1

# Brief: dWellOiledMachine's build run revises unit 1's spec on the builder's divergence

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

The builder of TOOL-dWellOiledMachine-1 (run `wf_76d82a27-488`) handed back a divergence: two claims of the spec no
longer hold against the tree. Revise the spec so it is buildable as written, and the builder can be dispatched again.

### Items

Revise `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-1.md`, and no other spec.

1. **Where the `runtime selftest` leg lives.** §2 S1 makes `selftest.py` and `fixtures/` `project-owned`, while §4
   Inventory and Files touched put the leg in as a `[[gate_leg]]` row of `tools/runtime/kit.toml`. govkit's selfcheck
   7j3 (`tools/govkit/govkit.py`, the arm "NO [[gate_leg]] RUNS A PATH ITS OWN DESCRIPTOR WITHHOLDS",
   DEPL-aRepatriatedFork-14 S4) reds a descriptor leg naming a withheld path. Resolve by M3: the tree's precedent is
   `runlog selftest` and `memory-recall kit selftest`, each an `[[exempt_leg]]` row in `tools/govkit/registry.toml`
   with a `why`, tag `leg.gov.<kit>-selftest` and `subject = "kit"`. Read those rows and whether that row admits
   `enforces`; keep owner-resolved F4's `principle.p36` wherever the leg's row carries it. Fold the choice into S1,
   §4 Inventory, Files touched and §7's `New arm:` line as needed, recorded as a resolved fork in §8 with its rung.
2. **`leg_factory.py` exists.** §4 Files touched says `leg_factory.py` is not in the tree and a hand edit stands in.
   `tools/run-gates/leg_factory.py` is in the tree, with `new` and `--write`; its `--write` renders
   `tools/gate-legs.json`. Drop the hand-edit fallback, and add every path the leg's landing writes
   (`tools/gate-legs.json` included) to Files touched.
3. **Line citations.** Re-cite the drifted anchors by symbol or current line: `run_live_session`
   (`tools/policy/check_policy.py@0c8610c6:6777`, bypass flag `:6782`), `cmd_get` (`tools/policy/policy.py@82f06a99:1984`), the
   `runtime.spawn-backend` row (`tools/policy/catalogue.toml@0b5d861a:465-468`), `resolve_kit_dir`
   (`tools/lib/resolve_kit_dir.py@00b26e94:18`), and §8 F2's binary version note where it names one (PATH `claude` is 2.1.332).
4. Leave every `**Carries:**` line and quoted clause token byte-identical, the status word INPROGRESS, and every owner
   resolution as it stands. Nothing parks: a fork resolves by M3 and the README's rungs; a rung 5 or 6 choice cites its
   ruling (ER:240, ER:388, ER:328) and carries `widens:` and `relaxes:`.
5. Bump to `rev-6` and add one revision-log line naming this brief,
   `2026-12-04-prompt-TOOL-dWellOiledMachine-1-divergence-brief`.
6. Run `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12
   --spec <path>`, and leave both printing no hit.

### Acceptance

`bash tools/unattended/unattended.sh --plan dWellOiledMachine --paths` grades unit 1 READY; the token checker and
hygiene check 12 print no hit; §4 Files touched names every path the pass writes, so the main loop can re-declare its
dispatch from it.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and hygiene check 12. No merge bar or suite: the bar runs once, at the
close.

### Non-goals

No code. No spec beyond unit 1. No owner resolution re-opened; no status word moves; no unit is added or retired.

### Limitations

Write only the one spec file. Commit nothing: the main loop commits the pass.

### Reuse

The `[[exempt_leg]]` rows of `tools/govkit/registry.toml` for `runlog selftest` and `memory-recall kit selftest`, and
`tools/run-gates/leg_factory.py`.
