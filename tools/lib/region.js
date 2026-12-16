'use strict'
// region.js — the marker-region factory's JavaScript twin (TOOL-dLinkedLibrary-18 S4).
//
// The canonical copy. `<prefix>/lib/` is gov-internal and ships nothing, so a hook that reads a marker
// region carries the `region_js` block inline, byte-identical, and `<prefix>/lib/resolve-python.test.sh`'s
// parity table reds a copy that drifts. The contract is `region.py`'s, beside this file: a marker line IS
// the marker after one trailing CR is stripped, a line that begins with it and is not it is malformed,
// and a pair is exactly one open and one close, the close after the open.

// >>> region_js
/**
 * The lines of `text` between its one `openMark` / `closeMark` pair, as split on newline, or
 * `{ error }` naming the marker and the rule broken.
 */
function readMarkerRegion(text, openMark, closeMark) {
  const lines = String(text).split('\n')
  const found = { open: [], close: [] }
  for (let i = 0; i < lines.length; i++) {
    const bare = lines[i].endsWith('\r') ? lines[i].slice(0, -1) : lines[i]
    if (bare === openMark) found.open.push(i)
    else if (bare === closeMark) found.close.push(i)
    else if (bare.startsWith(openMark) || bare.startsWith(closeMark)) {
      return { error: `line ${i + 1}: ${JSON.stringify(bare)} begins with a marker and is not one, so it is a malformed marker` }
    }
  }
  if (!found.open.length && !found.close.length) return { error: `no ${openMark} / ${closeMark} marker pair` }
  if (found.open.length !== 1 || found.close.length !== 1) {
    return { error: `${found.open.length} ${openMark} and ${found.close.length} ${closeMark} marker line(s), where a pair is exactly one of each` }
  }
  if (found.close[0] < found.open[0]) {
    return { error: `the ${closeMark} marker at line ${found.close[0] + 1} precedes its open ${openMark} at line ${found.open[0] + 1}` }
  }
  return lines.slice(found.open[0] + 1, found.close[0])
}
// <<< region_js

module.exports = { readMarkerRegion }
