// returns-block.js — the canonical gov_returns_js block (TOOL-dWellOiledMachine-8 S5).
//
// A workflow script imports nothing, so each harness carries the block below inline, byte for byte: the
// review harness and the build harness, their renders, and the unit harness. `returns.py --check-block`
// beside this file, the `runtime returns block parity` leg, derives that population from the opening
// marker line, refuses an empty one and names each copy that differs from this one.
//
// WHAT IT DOES NOT CHECK: that a harness asks `readKeptReturn` before each of its `agent()` calls; the
// harness's own suite holds that.
// >>> gov_returns_js — canonical copy: returns-block.js in the runtime kit (byte-identical; gated)
// The one deferral shape a harness returns when an agent came back with nothing, and the return a fresh
// relaunch hands back under `args.returns`, keyed by the agent's label, so only the sites with none spawn.
function renderDeferral(key, pending, durable) {
  return { exit: 'deferred-platform', key: key, pending: pending, durable: durable }
}
function readKeptReturn(a, label) {
  const kept = a && a.returns && typeof a.returns === 'object' && !Array.isArray(a.returns) ? a.returns : null
  return kept && Object.prototype.hasOwnProperty.call(kept, label) ? kept[label] : undefined
}
// <<< gov_returns_js
