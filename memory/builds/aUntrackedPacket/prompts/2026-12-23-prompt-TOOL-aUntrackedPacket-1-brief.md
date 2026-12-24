# Brief — aUntrackedPacket: the chain packet leaves the commits, and the re-pin leaves the console

**Serves:** research TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aUntrackedPacket-1

## The prompt

> Stop committing the chain packet. It is still generated.
> Keep the departures report and the re-pin. They should still run but should NEVER wait on owner or require me to manually type in a command.
> Start all fixes that can run in parallel, dont wait

## The brief

### Goal
The chain packet is generated where it is read and no commit holds it. An agent completes the departures report and a
re-pin inside a live chain run with no owner turn, and a re-pin that changes content is caught and recorded.

### Items
1. The chain packet is still generated and is no longer committed, and nothing that reads it breaks.
2. The departures report and the re-pin still run, and neither waits for the owner or a command the owner types.
3. The typed `yes` is replaced by a check a machine can make, so what the refusal protected stays protected.

### Acceptance
- In a scratch clone holding a live chain run, an agent shell completes the departures report and a byte-identical re-pin.
- In the same clone a re-pin that changes content is not silently accepted: it is caught, and its record says what changed.
- No chain packet is tracked, and one written by the instrument cannot be staged by an ordinary `git add`.

### Gates
`memory hygiene` · `spec tokens (a spec's own names resolve)` · the legs guarded by the files the unit touches, then the full bar once at the end.

### Non-goals
- The speed of the packet or of the departures report, which is already fixed on main.
- Any change to what the packet's fields hold, but for its lines that name the re-pin as the owner's; or to what the departures report lists.
- Any real re-pin in this repository's live chain, and any landing.

### Limitations
- `tools/check-spec-tokens.py` and `tools/unattended/unattended.sh` belong to other sessions of this day, so a line there stays small and is reported.
- Other builds' folders are not edited, but for the removal of their tracked packets, which the ruling requires, and the packet and opening instruments in dClosedLoop's folder, which the ask names.

### Reuse
The door `tools/chain-packet.py` and the packet instrument it runs, whose `render_packet` already gives a packet's path and bytes without writing them.

## Drawn from the session

> They should still run but should NEVER wait on owner or require me to manually type in a command.
— owner, 2026-12-22, quoted in the group order of 2026-12-23

## Owner confirmation

Asked: the group order names nine sessions, each building one group of the open asks of aCountedHours, this one TOOL-aCountedHours-18.
Answer: Start all fixes that can run in parallel, dont wait
