// returns-block.js — the canonical gov_returns_js block (TOOL-dWellOiledMachine-8 S5).
//
// A workflow script imports nothing, so each harness carries the block below inline, byte for byte: the
// review harness and the build harness, their renders, and the unit harness. The `gov_returns_js` row of
// the shared parity table in resolve-python.test.sh derives that population from the opening marker line,
// refuses an empty one and names each copy that differs from this one (TOOL-dWellOiledMachine-79 S29).
//
// WHAT IT DOES NOT CHECK: that a harness asks `readKeptReturn` before each of its `agent()` calls; the
// harness's own suite holds that.
// >>> gov_returns_js — canonical copy: returns-block.js in the runtime kit (byte-identical; gated)
// The one deferral shape a harness returns when an agent came back with nothing, and the return a fresh
// relaunch hands back under `args.returns`, keyed by the agent's label, so only the sites with none spawn.
// TOOL-dWellOiledMachine-74 - THE KEY IS THE LABEL AND THE INPUT: every spawn passes `renderKeptLabel(label,
// print)` as its label, the print being `deriveInputPrint` of the prompt and options it spawns with, so a
// return kept for one input is never handed to a spawn of the same label whose input moved.
function renderDeferral(key, pending, durable) {
  return { exit: 'deferred-platform', key: key, pending: pending, durable: durable }
}
function readKeptReturn(a, label, inputPrint) {
  const kept = a && a.returns && typeof a.returns === 'object' && !Array.isArray(a.returns) ? a.returns : null
  const site = renderKeptLabel(label, inputPrint)
  return kept && Object.prototype.hasOwnProperty.call(kept, site) ? kept[site] : undefined
}
function renderKeptLabel(label, inputPrint) {
  // TOOL-dWellOiledMachine-90 S17: the print is a segment before the stage, so the stage stays the last one.
  const s = String(label).split(' · ')
  return s.slice(0, -1).concat('#' + inputPrint, s.slice(-1)).join(' · ')
}
// The 8-hex print of one spawn's input: its prompt and every option but the label the print joins.
function deriveInputPrint(prompt, opts) {
  const rest = Object.assign({}, opts)
  delete rest.label
  return deriveFnv1a(renderCanonical([prompt, rest]))
}
// FNV-1a over UTF-16 code units, with `Math.imul` because the script runtime refuses the clock and
// randomness and nothing else.
function deriveFnv1a(text) {
  let h = 0x811c9dc5
  for (let i = 0; i < text.length; i++) {
    h ^= text.charCodeAt(i)
    h = Math.imul(h, 0x01000193)
  }
  return (h >>> 0).toString(16).padStart(8, '0')
}
// Canonical JSON: object keys sorted at every depth, so two callers handing the same values in a
// different key order get one fingerprint.
function renderCanonical(v) {
  if (Array.isArray(v)) return '[' + v.map(renderCanonical).join(',') + ']'
  if (v && typeof v === 'object')
    return '{' + Object.keys(v).sort().map((k) => JSON.stringify(k) + ':' + renderCanonical(v[k])).join(',') + '}'
  return v === undefined ? 'null' : JSON.stringify(v)
}
// <<< gov_returns_js
