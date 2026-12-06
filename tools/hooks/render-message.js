/**
 * render-message — a hook's message text, read from the `messages.json` its kit ships and filled with
 * the values the hook passes (TOOL-dWellOiledMachine-21 S5). The text itself is instruction units,
 * rendered into each kit's table by `python <prefix>/playbook/render_playbook.py --render-scope
 * messages`; a hook holds no message text, only the key and the slot values.
 *
 * renderRefusal ends the text with the rule line the dispatcher swaps for the declared refusal line;
 * renderMessage, for a context text, never does. A missing table, key or declared slot still returns
 * a text naming the key and why, and a refusal still ends with its rule line, so a missing render
 * never turns a refusal into an admit. The one module: every kit loads this file through its
 * `resolveKitDir` port and passes its own directory for its table (the spec's section 8 F4, F8).
 *
 * WHAT THIS DOES NOT CHECK: that a key names a rule the pack declares (check-wiring.sh's packs arm), or
 * that a slot value is a single line.
 */
'use strict'

const fs = require('fs')
const path = require('path')

const TABLE = 'messages.json'
const tables = new Map()

// The fill: `{name}` where `declared` holds `name`, in one pass, so a filled value is never read again.
// Every other brace span, `{{...}}` included, is left as it is (the spec's section 8 F13). The render of
// record copies this block into each harness script's prompt region.
// >>> fillSlots
function renderSlots(text, declared, slots) {
  const miss = declared.find((n) => slots == null || slots[n] === undefined || slots[n] === null)
  if (miss !== undefined) throw new Error(`slot ${miss} has no value`)
  return text.replace(/\{\{[^{}]*\}\}|\{([a-z-]+)\}/g, (span, name) => (name && declared.includes(name) ? String(slots[name]) : span))
}
// <<< fillSlots

/** The table in `dir`, read once per run; an unreadable one is remembered as its reason. */
function readTable(dir) {
  const at = path.resolve(dir, TABLE)
  if (!tables.has(at)) {
    let got
    try {
      const data = JSON.parse(fs.readFileSync(at, 'utf8'))
      got = data && data.schema === 1 && data.messages && typeof data.messages === 'object' ? data.messages : `${TABLE} unreadable`
    } catch (e) {
      got = e && e.code === 'ENOENT' ? `no ${TABLE}` : `${TABLE} unreadable`
    }
    tables.set(at, got)
  }
  const got = tables.get(at)
  if (typeof got === 'string') throw new Error(got)
  return got
}

function renderText(key, slots, dir) {
  const m = readTable(dir)[key]
  if (!m || typeof m.text !== 'string' || !Array.isArray(m.slots)) throw new Error(`${TABLE} holds no such key`)
  return renderSlots(m.text, m.slots, slots)
}

/** A context text: the message under `key`, or `message <key> unavailable (<why>)`. */
function renderMessage(key, slots, dir) {
  try {
    return renderText(key, slots, dir)
  } catch (e) {
    return `message ${key} unavailable (${e.message})`
  }
}

/** A refusal: the message under `key`, `hooks.<pack>.<rule>[.<site>]`, then the line `rule — <rule>`. */
function renderRefusal(key, slots, dir) {
  const [, pack, rule] = String(key).split('.')
  let text
  try {
    text = renderText(key, slots, dir)
  } catch (e) {
    text = `BLOCKED by ${pack}: message ${key} unavailable (${e.message})`
  }
  return `${text}\nrule — ${rule}\n`
}

module.exports = { renderRefusal, renderMessage, renderSlots, TABLE }
