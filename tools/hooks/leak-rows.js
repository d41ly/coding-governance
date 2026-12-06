#!/usr/bin/env node
/**
 * leak-rows — the two Bash idioms that must leave a process behind them, read as text
 * (TOOL-aTetheredBrood-4). gov:kit agent-cap@1.59 — ships inside the hooks kit entry.
 *
 * R1, a process substitution whose command does not end by itself: a `tail` with a follow option and
 * neither `--pid` nor an enclosing `timeout` inside the substitution; a `sleep` that is the
 * substitution's only command; an endless `while true`, `while :` or `until false` holding no
 * `break`, `exit` or `return`. `yes` is not a row: a writer whose reader has gone is ended by its
 * next write. R2, a `tail` with a follow option and neither `--pid` nor an enclosing `timeout`,
 * anywhere in the command, behind `coproc` and `setsid` as well.
 *
 * Quoted text, heredoc bodies and comments are not commands, but the body of a command substitution
 * bash runs inside them is one: a `$(...)` or a backtick pair inside double quotes or in the body of a
 * heredoc whose delimiter is unquoted, and an unquoted backtick pair. The body of a `bash -c` or `sh -c` is
 * one, two levels deep; a `timeout` around it excuses R2 inside it and never R1. What a head is, what
 * a comment is and what a follow option is are `scratch-guard.js`'s three functions, never re-stated
 * here: every question about a head is asked of `scanCommandHeads`.
 *
 * `scratch-guard.js#main` calls `checkLeak` on every Bash payload, PASSING the three functions,
 * because it runs `main` before it assigns `module.exports` and a `require` of it made then answers
 * an empty object. `node leak-rows.js --scan <file>...` runs the same predicate over shell files: one
 * `<file>:<line>: <row> <text>` per hit, exit 0 clean, 1 a hit, 2 no file named or one that does not
 * read.
 *
 * WHAT IT DOES NOT SEE: an idiom built at run time, inside `eval`, inside a script the command runs,
 * in the body of a heredoc fed to a shell, in the lines after a `<<` inside an arithmetic, which the
 * view still reads as a heredoc, or in text an apostrophe in a comment makes the view or the
 * substitution walk misread, in both directions. It is hygiene and not containment.
 */
'use strict'

/** The longest command text a refusal repeats. */
const SHOWN_TEXT_CAP = 200

/** The quoted-text view with comments blanked, length kept; the expression is scanCommandHeads' own. */
function buildLeakView(text, sg) {
  return sg.buildCommandView(text).replace(/(^|[\s;&|()<>])#[^\n]*/g, (w, p) => p + ' '.repeat(w.length - p.length))
}

/** The segments of <text> as scanCommandHeads splits them, `{ text, view, at }`, the blank ones dropped. */
function scanSegments(text, sg) {
  const out = []
  for (const m of buildLeakView(text, sg).matchAll(/[^;|&()\n]+/g)) {
    if (m[0].trim()) out.push({ text: text.slice(m.index, m.index + m[0].length), view: m[0], at: m.index })
  }
  return out
}

/**
 * Whether the segment <text> opens with `timeout`. Each unquoted `timeout` word is renamed in turn,
 * and it opened the segment when the rename is what scanCommandHeads then answers as a head: the
 * assignments, reserved words and prefix words before it are stepped by the one walk that knows them.
 */
function checkTimed(text, sg) {
  for (const m of buildLeakView(text, sg).matchAll(/(?<!\S)timeout(?!\S)/g)) {
    const renamed = text.slice(0, m.index) + 'timeouX' + text.slice(m.index + 7)
    if (sg.scanCommandHeads(renamed, 0, { reserved: true }).some((c) => c.head === 'timeouX')) return true
  }
  return false
}

/** Words whose quotes were dropped, as text the view reads the same way. */
function renderWords(words) {
  return words.map((w) => (/^[\w./:=,+%@{}!-]+$/.test(w) ? w : w.includes("'") ? `"${w.replace(/"/g, ' ')}"` : `'${w}'`)).join(' ')
}

/**
 * The simple commands of one segment and of a `-c` body it holds, `{ c, text, timed }`: c as
 * scanCommandHeads answers it with `coproc` and `setsid` stepped (and a coproc's name before a `{`),
 * text the command as written, timed whether a `timeout` encloses it inside the segment.
 */
function scanSimple(segText, sg, timed = false) {
  const t = timed || checkTimed(segText, sg)
  const out = []
  for (const c of sg.scanCommandHeads(segText, 0, { reserved: true })) {
    const inner = t || checkTimed(c.text, sg)
    const word = (/(?:^|[\\/])(coproc|setsid)$/.exec(c.head) || [])[1]
    if (!word) { out.push({ c, text: c.text, timed: inner }); continue }
    let rest = c.argv.slice(1)
    if (word === 'coproc' && rest[1] === '{') rest = rest.slice(1)
    while (word === 'setsid' && rest[0] && rest[0].startsWith('-')) rest = rest.slice(1)
    for (const r of scanSimple(renderWords(rest), sg, inner)) out.push({ ...r, text: c.text })
  }
  return out
}

/** Whether <s> of scanSimple is a following `tail` with neither `--pid` nor a `timeout`: P1 decides the first half. */
function checkFollow(s, sg) {
  if (s.timed) return false
  const p = sg.checkPollWait(s.c.text)
  return !!p && /^P1\b/.test(p.row) && !p.c.argv.some((w) => w === '--pid' || w.startsWith('--pid='))
}

/**
 * The `-c` bodies of one segment, `{ text, at }`, at being the body's offset in the segment. A quoted
 * word is one when a marker put in its place is what scanCommandHeads reads as a command of its own.
 * An escaped quote inside a double-quoted body loses its backslash to a space, so the offsets hold.
 */
function extractShellBodies(seg, sg) {
  const out = []
  if (!/\b(?:ba)?sh\b/.test(seg.view) || !/(?<!\S)-[A-Za-z]*c/.test(seg.view)) return out
  for (const m of seg.view.matchAll(/(?<!\S)(["'])[^"']*\1(?!\S)/g)) {
    const from = m.index + 1
    const to = m.index + m[0].length - 1
    if (to <= from) continue
    const marked = seg.text.slice(0, from) + 'leakmarkX' + seg.text.slice(to)
    if (!scanSimple(marked, sg).some((s) => s.text === 'leakmarkX' || s.c.text === 'leakmarkX')) continue
    const body = seg.text.slice(from, to)
    out.push({ text: m[1] === '"' ? body.replace(/\\"/g, ' "') : body, at: from })
  }
  return out
}

/** Whether <text> is one simple command and nothing else, a `-c` body being read the same way. */
function checkLone(text, sg) {
  const segs = scanSegments(text, sg).filter((s) => s.view.trim() !== '}')
  return segs.length === 1 && extractShellBodies(segs[0], sg).every((b) => checkLone(b.text, sg))
}

/** The first endless loop of <cmds>, simple commands in order, that holds no break, exit or return before its `done`. */
function scanEndlessLoop(cmds) {
  const checkOpener = (c) => c.reserved.includes('while') || c.reserved.includes('until') || c.head === 'for' || c.head === 'select'
  return cmds.find(({ c, timed }, i) => {
    const word = c.reserved[c.reserved.length - 1]
    if (timed || !((word === 'while' && (c.head === 'true' || c.head === ':')) || (word === 'until' && c.head === 'false'))) return false
    for (let k = i + 1, depth = 1; k < cmds.length && depth > 0; k++) {
      const n = cmds[k].c
      if (['break', 'exit', 'return'].includes(n.head)) return false
      if (n.head === 'done') depth--
      else if (checkOpener(n)) depth++
    }
    return true
  })
}

/** Row R1 over <text>: one hit per process substitution of its view, `{ row, text, at }`. */
function scanSubstitutions(text, sg) {
  const view = buildLeakView(text, sg)
  const out = []
  for (const m of view.matchAll(/[<>]\(/g)) {
    const from = m.index + 2
    let to = from
    for (let depth = 1; to < view.length; to++) {
      if (view[to] === '(') depth++
      else if (view[to] === ')' && --depth === 0) break
    }
    if (to >= view.length) continue
    const body = text.slice(from, to)
    const cmds = scanSegments(body, sg).flatMap((s) => scanSimple(s.text, sg))
    const hit = cmds.find((s) => checkFollow(s, sg)) ||
      (checkLone(body, sg) ? cmds.find((s) => /(?:^|[\\/])sleep(?:\.exe)?$/.test(s.c.head)) : null) ||
      scanEndlessLoop(cmds)
    if (hit) out.push({ row: 'R1', text: hit.text, at: m.index })
  }
  return out
}

/**
 * The bodies of the command substitutions bash runs and the view hides, `[{ text, at }]`, at being
 * the body's offset in <text>: a `$(...)` or a backtick pair inside double quotes or inside the body
 * of a heredoc whose delimiter is unquoted, and an unquoted backtick pair. An unquoted `$(` is the
 * segments' to read, and the walk goes through it. Single quotes, comments and the bodies of quoted
 * heredocs are skipped; the heredoc spans are `scratch-guard.js#readHeredocBodies`'. A body found is
 * not walked here: its own scan finds what it holds. An unterminated one ends at the end of <text>,
 * or of the heredoc body it opened in, which a level opened there neither re-enters nor walks past.
 */
function scanExpansions(text, sg) {
  // A span is pushed only from a `<<` the walk meets unquoted: one in a comment or a quote opens nothing,
  // and neither does one in an arithmetic, where it is a shift, so no quoted opener's span hides a later one.
  const spans = []
  const out = []
  const scanBacktick = (i, found, end) => {
    let j = i + 1
    while (j < end && text[j] !== '`') j += text[j] === '\\' ? 2 : 1
    if (found) found.push({ text: text.slice(i + 1, Math.min(j, end)), at: i + 1 })
    return j + 1
  }
  // A double-quoted run from <i> to its quote, or a heredoc body to <end> when <quote> is ''.
  const scanQuoted = (i, end, quote, found) => {
    while (i < end) {
      if (text[i] === '\\') i += 2
      else if (text[i] === quote) return i + 1
      else if (text[i] === '$' && text[i + 1] === '(') {
        const to = scanCode(i + 2, null, true, end)
        if (found) found.push({ text: text.slice(i + 2, to), at: i + 2 })
        i = to + 1
      } else if (text[i] === '`') i = scanBacktick(i, found, end)
      else i++
    }
    return end
  }
  // Unquoted text from <i>: answers the `)` closing the level open at <i> when <closes>.
  // ponytail: recursive, so a nesting thousands deep throws, which the hook reads as no hit.
  function scanCode(i, found, closes, end = text.length) {
    const start = i
    let depth = 0
    let arith = null // the depth a `((` opened at, while it is open: a `<<` inside it is a shift
    while (i < end) {
      const ch = text[i]
      const span = spans.find((s) => i >= s.from && i < s.to && !(start >= s.from && start < s.to))
      if (span) i = span.quoted ? span.to : scanQuoted(i, span.to, '', found)
      else if (ch === '\\') i += 2
      else if (ch === "'") i = (text.indexOf("'", i + 1) + 1) || text.length
      else if (ch === '"') i = scanQuoted(i + 1, text.length, '"', found)
      else if (ch === '`') i = scanBacktick(i, found, end)
      else if (ch === '#' && (i === 0 || /[\s;&|()<>]/.test(text[i - 1]))) i = (text.indexOf('\n', i) + 1) || text.length
      else if (ch === ')' && closes && depth === 0) return i
      else {
        if (ch === '(' && text[i - 1] === '(' && arith === null) arith = depth
        if (ch === '<' && text[i + 1] === '<' && text[i - 1] !== '<' && arith === null) {
          const s = sg.readHeredocBodies(text.slice(i))[0]
          if (s && s.open === 0) spans.push({ from: s.from + i, to: s.to + i, quoted: s.quoted })
        }
        depth += ch === '(' ? 1 : ch === ')' ? -1 : 0
        if (depth === arith) arith = null
        i++
      }
    }
    return end
  }
  scanCode(0, out, false)
  return out
}

/**
 * Every hit of <text>. <depth> is the `-c` level, 0 to 2, and <timed> whether a `timeout` encloses
 * the level. A body's heads were read by the scan of the segment holding it, so a level below the
 * first adds R1, and R2 for a segment holding a body of its own alone. A substitution's body is a
 * level of its own at the same depth whose heads no segment read: a `timeout` before the command does
 * not enclose it, since bash expands it first.
 */
function scanLevel(text, sg, depth, timed, base, unread = false) {
  const out = scanSubstitutions(text, sg).map((h) => ({ ...h, at: base + h.at }))
  for (const e of scanExpansions(text, sg)) out.push(...scanLevel(e.text, sg, depth, timed, base + e.at, true))
  for (const seg of scanSegments(text, sg)) {
    const bodies = depth < 2 ? extractShellBodies(seg, sg) : []
    const t = timed || checkTimed(seg.text, sg)
    if (!t && (depth === 0 || unread || bodies.length)) {
      for (const s of scanSimple(seg.text, sg)) {
        if (checkFollow(s, sg)) out.push({ row: 'R2', text: s.text, at: base + seg.at + Math.max(0, seg.text.indexOf(s.text)) })
      }
    }
    for (const b of bodies) out.push(...scanLevel(b.text, sg, depth + 1, t, base + seg.at + b.at))
  }
  return out
}

/**
 * Every hit of <cmd>, `[{ row, text, at }]` in the order of the text, at being the hit's offset. A hit
 * whose row and offset repeat an earlier one is dropped: a body the view misreads is also a segment.
 */
function scanLeaks(cmd, sg = require('./scratch-guard.js')) {
  const seen = new Set()
  return scanLevel(cmd, sg, 0, false, 0).filter((h) => !seen.has(`${h.row}@${h.at}`) && seen.add(`${h.row}@${h.at}`))
    .sort((a, b) => a.at - b.at)
}

/** The command that runs the installed `wait.py`, or null: the resolver <sg> carries, scratch-guard.js's. */
function resolveWaitCommand(sg) {
  try {
    const find = sg.resolveKitDir
    return `python "${require('path').join(find('process-monitor', 'wait.py', __dirname), 'wait.py').replace(/\\/g, '/')}" --bound <seconds>`
  } catch {
    return null
  }
}

/**
 * The refusal, its rule line in it: rendered from the hooks kit's `messages.json` through the `loadMessages` <sg>
 * carries, scratch-guard.js's (TOOL-dWellOiledMachine-964 S5), the row its key and the wait its value.
 */
function renderLeakDeny(hit, sg) {
  const { renderRefusal, renderMessage } = sg.loadMessages()
  const shown = hit.text.length > SHOWN_TEXT_CAP ? `${hit.text.slice(0, SHOWN_TEXT_CAP)}...` : hit.text
  const wait = resolveWaitCommand(sg)
  const instead = !wait ? renderMessage('hooks.scratch-guard.process-leak.no-wait', {}, __dirname)
    : renderMessage('hooks.scratch-guard.process-leak.wait', {
      waits: [`${wait} --exists <file>`, `${wait} --matches <file> <regex>`, `${wait} -- <command that exits 0 when it is time>`].map((w) => `  ${w}`).join('\n'),
    }, __dirname) + (hit.row === 'R2' ? '\n' + renderMessage('hooks.scratch-guard.process-leak.tails', {}, __dirname) : '')
  const slots = { text: `\`${shown}\``, instead }
  return hit.row === 'R1' ? renderRefusal('hooks.scratch-guard.process-leak.r1', slots, __dirname)
    : renderRefusal('hooks.scratch-guard.process-leak.r2', slots, __dirname)
}

/** Null, or the first hit of <cmd> as `{ row, text, instead }`, R1 before R2 whatever their order in the text. */
function checkLeak(cmd, sg = require('./scratch-guard.js')) {
  const hits = scanLeaks(cmd, sg)
  const hit = hits.find((h) => h.row === 'R1') || hits[0]
  return hit ? { row: hit.row, text: hit.text, instead: renderLeakDeny(hit, sg) } : null
}

/** `--scan`: prints each hit of <files> and answers the exit code. */
function scanLeakFiles(files) {
  if (files.length === 0) {
    process.stderr.write('leak-rows: --scan names no file\n')
    return 2
  }
  let code = 0
  for (const file of files) {
    let text
    try {
      text = require('fs').readFileSync(file, 'utf8')
    } catch (e) {
      process.stderr.write(`leak-rows: ${file} does not read (${e.code || e.message})\n`)
      code = 2
      continue
    }
    for (const h of scanLeaks(text)) {
      process.stdout.write(`${file}:${text.slice(0, h.at).split('\n').length}: ${h.row} ${h.text}\n`)
      if (code === 0) code = 1
    }
  }
  return code
}

module.exports = { checkLeak, scanLeaks, scanLeakFiles, scanExpansions }
if (require.main === module) {
  if (process.argv[2] === '--scan') process.exitCode = scanLeakFiles(process.argv.slice(3))
  else {
    process.stderr.write('usage: node leak-rows.js --scan <file>...\n')
    process.exitCode = 2
  }
}
