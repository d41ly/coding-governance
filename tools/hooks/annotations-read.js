#!/usr/bin/env node
/**
 * annotations-read — a `PostToolUse` hook on Read, Grep, Bash and PowerShell that pushes the code notes
 * of the files a call read into the session's context, when `annotations.grammar` is `pushed-at-read`.
 *
 * Contract: the spec for TOOL-dLinkedLibrary-7 under the dLinkedLibrary build folder, S3.
 *
 * WHAT IT READS. A Read's `file_path`, a Grep's `path`, and the path words of each shell read a Bash or
 * PowerShell command makes: `grep`, `rg`, `sed -n`, `cat`, `head`, `tail`, `git grep`,
 * `git show <rev>:<path>`, `Get-Content` and `Select-String`, its words after the pattern that open with
 * no `-`. A `cd <dir>` re-roots the commands after it and `git -C <dir>` its own. A path is kept where it
 * exists under the repository's toplevel; the repository itself is not a read of code. A command's
 * output is never read.
 *
 * WHAT IT PUSHES. The memory-tree kit's `annotations.sh lookup --path <path>... --json`, run through
 * the bash the inline `resolve_bash_js` block finds and bounded by ANNOTATIONS_READ_BOUND_MS, as one
 * `additionalContext` of at most CONTEXT_MAX_BYTES, shallowest path first; a path pushed once in a
 * session is listed under the git common dir and never pushed again in it.
 *
 * IT NEVER BLOCKS. Any other value, a refused or absent policy read, an absent kit, no bash, a timeout
 * or a throw prints nothing and exits 0. Every reader is scratch-guard's, required beside this file as
 * format-guard.js requires it; no sibling kit is required here.
 */
'use strict'
const fs = require('fs')
const path = require('path')
const { spawnSync } = require('child_process')
const { scanCommandHeads, buildComparablePath, buildNativePath, resolveToplevel, resolveCommonDir, resolveKitDir, readPolicyValue } = require('./scratch-guard.js')

/** The launcher run's bound, PINNED by TOOL-dLinkedLibrary-7 S3. */
const ANNOTATIONS_READ_BOUND_MS = 4000
/** The pushed context's cap in UTF-8 bytes, PINNED by TOOL-dLinkedLibrary-7 S3. */
const CONTEXT_MAX_BYTES = 2048
/** The shell heads that read a file, and those whose first plain word is a pattern. */
const READ_HEADS = ['grep', 'rg', 'sed', 'cat', 'head', 'tail', 'get-content', 'select-string']
const PATTERN_HEADS = ['grep', 'rg', 'sed', 'select-string']
/** The options whose next word is the pattern, so no plain word is one. */
const PATTERN_OPTIONS = ['-e', '--regexp', '-pattern']
const SESSION_ID_SHAPE = /^[A-Za-z0-9][A-Za-z0-9._-]*$/
/** The location variables git exports to a hook, dropped as policy-mirror.js drops them. */
const GIT_LOCATION_VARS = new Set(['GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_OBJECT_DIRECTORY',
  'GIT_ALTERNATE_OBJECT_DIRECTORIES', 'GIT_COMMON_DIR', 'GIT_NAMESPACE', 'GIT_PREFIX'])

// >>> resolve_bash_js -- canonical copy: resolve_bash.js in the gov lib dir (byte-identical; gated)
// `{found, tried, refusal}`: resolve_bash.py's `scan_bash`, the same candidates, walk and acceptance.
// GOV_BASH first, and when set nothing after it is tried; then Git's own `bin/bash.exe`, the third
// parent of `git --exec-path`; then each PATH directory's `bash.exe` and `bash`, a System32 or
// WindowsApps launcher reported and never run. A candidate passes when one run prints `uname -s` as
// its first line and exits 0, `test -f` on `script` included when one is given; on a `windows` host
// the answer must start MINGW or MSYS, so WSL's launcher is refused under any name. Past GOV_BASH every
// candidate is run and reported once; `found` is the first that passed, or "" with `refusal` naming
// every `tried` line. The bare name `bash` is never returned, and nothing is memoised here. On a
// `posix` host the hosting file is judged first: WSL running it from a Windows checkout under `/mnt/`
// returns no `found`, an empty `tried` and the wrong-shell refusal, before any candidate is tried.
// `wrongShellAt` is resolve_bash.py's `wrong_shell_at` and the shell block `refuse_wrong_shell`'s:
// true when `wsl` is set and the path sits under a single-letter `/mnt/<drive>/` (TOOL-dWitnessedBar-27).
function wrongShellAt(path, wsl) {
  return Boolean(wsl) && /^\/mnt\/[a-z]\//.test(String(path));
}
function scanBash({ script = "", host = "" } = {}) {
  const cp = require("child_process"), fs = require("fs"), path = require("path");
  const hostRule = host || (process.platform === "win32" ? "windows" : "posix");
  if (hostRule === "posix") {
    const here = path.resolve(__filename);
    const wsl = Boolean(process.env.WSL_DISTRO_NAME) || fs.existsSync("/proc/sys/fs/binfmt_misc/WSLInterop");
    if (wrongShellAt(here, wsl)) return { found: "", tried: [], refusal: "WSL is running " + here +
      " from a Windows checkout under /mnt/; run it with Git's bash (C:/Program Files/Git/bin/bash.exe)" };
  }
  const tried = [], seen = new Set();
  const runProbe = (cand) => {
    const r = cp.spawnSync(cand, ["-c", 'uname -s && { [ -z "$1" ] || test -f "$1"; }', "_", String(script)],
      { stdio: ["ignore", "pipe", "pipe"], timeout: 20000, windowsHide: true });
    if (r.error || r.status === null) return "did not run";
    const u = (r.stdout || Buffer.alloc(0)).toString("utf8").replace(/\0/g, "").split("\n")[0].trim();
    if (!u) return "did not run";
    if (hostRule === "windows" && !u.startsWith("MINGW") && !u.startsWith("MSYS")) return "answered " + u;
    return r.status === 0 ? "runs" : "cannot see " + String(script);
  };
  const checkCandidate = (cand) => {
    const key = hostRule === "windows" ? cand.toLowerCase() : cand;
    if (seen.has(key)) return false;
    seen.add(key);
    const low = cand.toLowerCase();
    const why = low.includes("/system32/") || low.includes("/windowsapps/") ? "a launcher" : runProbe(cand);
    tried.push(cand + ": " + why);
    return why === "runs";
  };
  const checkFile = (p) => { try { return fs.statSync(p).isFile(); } catch (_e) { return false; } };
  const gov = process.env.GOV_BASH || "";
  if (gov) {
    const why = runProbe(gov);
    tried.push(gov + ": " + why);
    if (why === "runs") return { found: gov, tried, refusal: "" };
    return { found: "", tried, refusal: "GOV_BASH is set to '" + gov + "' and " + why + ", so nothing after it is tried: " +
      "an override that is set and unusable is refused, never a fall-through" };
  }
  const g = cp.spawnSync("git", ["--exec-path"], { stdio: ["ignore", "pipe", "pipe"], timeout: 20000, windowsHide: true });
  const ex = !g.error && g.status === 0 ? (g.stdout || Buffer.alloc(0)).toString("utf8").trim().replace(/\\/g, "/") : "";
  let found = "";
  if (!ex) {
    tried.push("git --exec-path: did not run");
  } else {
    const cand = ex.replace(/\/+$/, "").split("/").slice(0, -3).join("/") + "/bin/bash.exe";
    if (!checkFile(cand)) tried.push(cand + ": absent");
    else if (checkCandidate(cand)) found = cand;
  }
  for (const d of (process.env.PATH || "").split(path.delimiter)) {
    for (const name of ["bash.exe", "bash"]) {
      const cand = (d.replace(/[/\\]+$/, "") + "/" + name).replace(/\\/g, "/");
      if (d && checkFile(cand) && checkCandidate(cand)) found = found || cand;
    }
  }
  if (found) return { found, tried, refusal: "" };
  return { found: "", tried, refusal: "no bash runs" + (script ? " that can see " + String(script) : "") + ": " +
    tried.join("; ") + "; set GOV_BASH to Git's bash" };
}
// <<< resolve_bash_js

/** `[{ root, word }]`: the path words of each shell read in `command`, each with the directory it resolves against. */
function scanShellPaths(command, tool, cwd) {
  const out = []
  let root = cwd
  for (const e of scanCommandHeads(command, 0, { tool })) {
    if (!e.argv || !e.head) continue
    const head = e.head.replace(/\\/g, '/').split('/').pop().replace(/\.exe$/i, '').toLowerCase()
    let words = e.argv.slice(1)
    let at = root
    let pattern = PATTERN_HEADS.includes(head)
    if (head === 'cd') {
      if (words[0]) root = path.resolve(root, buildNativePath(words[0]))
      continue
    }
    if (head === 'git') {
      while (words[0] === '-C' && words.length > 1) {
        at = path.resolve(at, buildNativePath(words[1]))
        words = words.slice(2)
      }
      if (words[0] === 'show') {
        const hit = resolveToplevel(at)
        for (const w of words.slice(1)) {
          const m = /^[^-][^:]*:(.+)$/.exec(w)
          if (m && hit) out.push({ root: hit.toplevel, word: m[1] })
        }
        continue
      }
      if (words[0] !== 'grep') continue
      words = words.slice(1)
      pattern = true
    } else if (!READ_HEADS.includes(head) || (head === 'sed' && !words.some((w) => /^-[A-Za-z]*n[A-Za-z]*$/.test(w)))) {
      continue
    }
    const named = words.findIndex((w) => PATTERN_OPTIONS.includes(w.toLowerCase()))
    if (named >= 0) {
      words = words.filter((_w, i) => i !== named + 1)
      pattern = false
    }
    const plain = words.filter((w) => !w.startsWith('-'))
    for (const word of pattern ? plain.slice(1) : plain) out.push({ root: at, word })
  }
  return out
}

/** The repo-relative, forward-slashed paths `data`'s call read under `top`, each existing, none twice. */
function readCallPaths(data, top) {
  const input = data.tool_input || {}
  const cwd = data.cwd || process.cwd()
  const words = data.tool_name === 'Read' ? [{ root: cwd, word: input.file_path }]
    : data.tool_name === 'Grep' ? [{ root: cwd, word: input.path }]
      : typeof input.command === 'string' ? scanShellPaths(input.command, data.tool_name, cwd) : []
  const topKey = buildComparablePath(top)
  const out = []
  for (const { root, word } of words) {
    if (typeof word !== 'string' || !word) continue
    const abs = path.resolve(root, buildNativePath(word))
    if (!buildComparablePath(abs).startsWith(topKey + '/') || !fs.existsSync(abs)) continue
    const rel = path.relative(top, abs).split(path.sep).join('/')
    if (rel && !rel.startsWith('..') && !out.includes(rel)) out.push(rel)
  }
  return out
}

/** One lookup row as the push prints it, the lookup's text row less its source. */
function renderNoteRow(r) {
  const refs = r.refs && r.refs.length ? ` · refs ${r.refs.join(',')}` : ''
  return `${r.path} · line ${r.line} · ${(r.tags || []).join(',')} · ${r.definition} → ${r.target}${refs}`
}

/** The lookup's rows for `paths`, or null where the kit, a bash or the bounded run fails. */
function runLookup(top, paths) {
  const launcher = path.join(resolveKitDir('memory-tree', 'annotations.sh', __dirname), 'annotations.sh').split(path.sep).join('/')
  const bash = scanBash({ script: launcher }).found
  if (!bash) return null
  const env = Object.fromEntries(Object.entries(process.env).filter(([k]) => !GIT_LOCATION_VARS.has(k.toUpperCase())))
  const r = spawnSync(bash, [launcher, 'lookup', ...paths.flatMap((p) => ['--path', p]), '--json'],
    { cwd: top, env, encoding: 'utf8', timeout: ANNOTATIONS_READ_BOUND_MS, windowsHide: true, stdio: ['ignore', 'pipe', 'ignore'] })
  if (r.error || r.status !== 0) return null
  const rows = JSON.parse(r.stdout)
  return Array.isArray(rows) ? rows : null
}

function main() {
  const data = JSON.parse(fs.readFileSync(0, 'utf8'))
  const hit = resolveToplevel(data.cwd || process.cwd())
  if (!hit) return
  const top = hit.toplevel
  let paths = readCallPaths(data, top)
  if (!paths.length || readPolicyValue('annotations.grammar', top).value !== 'pushed-at-read') return
  const sid = String(data.session_id || '')
  const common = resolveCommonDir(hit)
  if (!SESSION_ID_SHAPE.test(sid) || !common) return
  const list = path.join(common, 'annotations', `pushed-${sid}.txt`)
  let pushed = []
  try { pushed = fs.readFileSync(list, 'utf8').split(/\r?\n/) } catch { pushed = [] }
  paths = paths.filter((p) => !pushed.includes(p))
  if (!paths.length) return
  const rows = runLookup(top, paths)
  if (!rows || !rows.length) return
  const measureDepth = (p) => p.split('/').length
  rows.sort((a, b) => measureDepth(a.path) - measureDepth(b.path) || (a.path < b.path ? -1 : a.path > b.path ? 1 : 0) || a.line - b.line)
  let context = 'annotations · the code notes of what this call read:'
  const emitted = []
  for (const r of rows) {
    const next = `${context}\n${renderNoteRow(r)}`
    if (Buffer.byteLength(next, 'utf8') > CONTEXT_MAX_BYTES) break
    context = next
    emitted.push(r.path)
  }
  if (!emitted.length) return
  const done = paths.filter((p) => emitted.some((e) => e === p || e.startsWith(p + '/')))
  process.stdout.write(JSON.stringify({ hookSpecificOutput: { hookEventName: 'PostToolUse', additionalContext: context } }) + '\n')
  fs.mkdirSync(path.dirname(list), { recursive: true })
  fs.appendFileSync(list, done.map((p) => p + '\n').join(''))
}

try { main() } catch { /* a throw is silence: the read it follows is never held up */ }
process.exitCode = 0
