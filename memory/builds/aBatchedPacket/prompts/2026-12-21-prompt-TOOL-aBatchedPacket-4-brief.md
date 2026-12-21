# Brief — aBatchedPacket: unit 4, the owner's re-pin through the door

**Serves:** research TOOL-aBatchedPacket-4
**Caused-by:** TOOL-aBatchedPacket-4

## The prompt

> Make `python tools/chain-packet.py --repin <instrument>` fast, so that it writes byte-identical packets and leaves the instrument unchanged.

The prompt came from the session that started this one, relaying the owner's report that the dClosedLoop packet re-pin is very slow.

## The brief

### Goal
`tools/chain-packet.py --repin <instrument>` runs the packet instrument's own `main` in-process with the door's two reads installed, as `--write` and `--check` already do, so the owner's re-pin stops paying one `carries.py --report` child per chain build and its history walk. Every packet it writes is the instrument's own bytes, and no instrument byte moves.

### Items
1. Route `--repin` through the in-process door: the door's shortcut modes gain `--repin`, so the coverage report read and the batched parent-spec read are installed for it, under the same blob binding and the same fallback.
2. The build-independent reads `read_tree` and `read_asks(chain)` are read once per process. They already are: both carry `functools.lru_cache` in the instrument at the pinned blob, and the door's `packet` reliance comment names them. The spec states that, and adds `cmd_repin`'s per-build `derive_sources` call to the `packet` role's reliance points; no new memo is built.
3. The owner check is untouched: `cmd_repin` still calls `derive_caller(os.environ, sys.stdin.isatty(), …)` and `read_confirmation` on the console the door runs on, because the door calls the instrument's own `main` in the same process. Nothing stubs it outside `--fixture`.
4. The door's docstring and the suite header's "does not check" text move `--repin` from the child route to the in-process route.
5. Write one spec, `memory/builds/aBatchedPacket/spec/2026-12-21-spec-TOOL-aBatchedPacket-4.md`, Tier-1, status SPECCED, rev-1, node a, base `7ed4584d26`, streams tooling, order 3, in the shape `memory/TEMPLATE-SPEC.md` states for Tier 1, with unit 1's spec as the worked example. Every line stating a figure with a unit carries PINNED or a commit sha.

### Acceptance
- In a scratch clone at one commit with no chain run live, the instrument's `--repin deviations.py` and the door's `--repin deviations.py` write the same 22 packets: `cmp` over each pair exits 0.
- The door's `--repin` prints no `chain-packet: shortcuts off` line and spawns no `carries.py --report` child.
- `python tools/chain-packet.py --parity <slug>` prints identical for three chain builds.
- `python tools/chain-packet.py --fixture --plant pin --control repin` exits 0.
- `git diff --quiet 7ed4584d26 HEAD -- memory/builds/dClosedLoop/build/` exits 0.
- Wall time and process count, instrument against door, measured and pinned.

### Gates
The door's `--parity` and the cmp above, run by the main loop. The door's suite is an owner-opt-in slow suite: its run is owed, not run, unless the owner grants it. The bar runs at the push boundary through `bash tools/push-main.sh`.

### Non-goals
- Any byte under `memory/builds/dClosedLoop/build/`: the instrument's blob is pinned in every chain packet, and moving it owes another owner re-pin.
- Any change to `derive_caller`, `read_confirmation`, `scan_live_run` or how the door treats stdin, the environment or the console.
- A new memo, cache or stored state in the door.
- A new suite arm: `--repin`'s only shortcut-touched input is `derive_sources`, which `--parity` and the suite's arms CP3 to CP9 already grade.

### Limitations
- Inside a live (HELD) chain run only the owner at a console may run `--repin`. Two chain runs are HELD in this tree, so every agent-run `--repin` happens in a scratch clone whose chain `RUN.md` files are removed.

### Reuse
- `tools/chain-packet.py#set_reads` and `FAST_MODES`, the seam `--write` and `--check` already use.
- Unit 1's spec §3 hands this off: "Routing it through the shortcuts is a separate ask with its own proof."

## Drawn from the session

> Today `tools/chain-packet.py` routes `--repin` to the dClosedLoop packet instrument [...] as a child process, without its shortcuts.
— agent, the starting session's task, 2026-12-21

## Owner confirmation

not asked — the session was started by another session, whose task names the unit, its proof and its landing
