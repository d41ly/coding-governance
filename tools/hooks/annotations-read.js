#!/usr/bin/env node
/**
 * annotations-read — a `PostToolUse` hook on Read, Grep, Bash and PowerShell that pushes the code notes
 * of the files a call read into the session's context, when `annotations.grammar` is `pushed-at-read`.
 *
 * Contract: the spec for TOOL-dLinkedLibrary-7 under the dLinkedLibrary build folder, S3.
 *
 * WHAT IT READS. A Read's `file_path` and a Grep's `path`, a Grep with none reading its working directory,
 * kept where it exists under the repository's toplevel, the toplevel itself as `.` (TOOL-dLinkedLibrary-52
 * S50). A Bash or PowerShell command is handed whole to the lookup's `--command`, whose reads are the
 * runlog kit's one definition of a shell read, `runlog.py read-paths` (S51). A command's output is never read.
 *
 * WHAT IT PUSHES. The memory-tree kit's `annotations.sh lookup --path <path>... --json`, or
 * `lookup --command <command> --json` run in the call's working directory, run through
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
const { buildComparablePath, buildNativePath, resolveToplevel, resolveCommonDir, resolveKitDir, readPolicyValue } = require('./scratch-guard.js')

/** The launcher run's bound, PINNED by TOOL-dLinkedLibrary-7 S3. */
const ANNOTATIONS_READ_BOUND_MS = 4000
/** The pushed context's cap in UTF-8 bytes, PINNED by TOOL-dLinkedLibrary-7 S3. */
const CONTEXT_MAX_BYTES = 2048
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
      { stdio: ["ignore", "pipe", "pipe"], timeout: 20000, windowsHide: true, encoding: "utf8" });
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
  const g = cp.spawnSync("git", ["--exec-path"], { stdio: ["ignore", "pipe", "pipe"], timeout: 20000, windowsHide: true, encoding: "utf8" });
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

/** The shell command `data`'s call runs, or null for a Read or a Grep: its reads are the lookup's to derive. */
function readShellCommand(data) {
  const command = (data.tool_input || {}).command
  if (data.tool_name === 'Read' || data.tool_name === 'Grep' || typeof command !== 'string') return null
  // ponytail: runlog's reader splits words as a POSIX shell does, where `\` escapes; a PowerShell path's `\` is a
  // separator, so it is handed over as `/`, which a quoted PowerShell string holding a `\` loses
  return data.tool_name === 'PowerShell' ? command.replace(/\\/g, '/') : command
}

/** The repo-relative, forward-slashed path a Read or a Grep read under `top`, existing, or none. A Grep with no
 * `path` reads its working directory, and a read of the toplevel itself is `.` (TOOL-dLinkedLibrary-52 S50). */
function readCallPaths(data, top) {
  const input = data.tool_input || {}
  const cwd = data.cwd || process.cwd()
  const word = data.tool_name === 'Read' ? input.file_path : data.tool_name === 'Grep' ? (input.path || '.') : null
  if (typeof word !== 'string' || !word) return []
  const abs = path.resolve(cwd, buildNativePath(word))
  const key = buildComparablePath(abs), topKey = buildComparablePath(top)
  if ((key !== topKey && !key.startsWith(topKey + '/')) || !fs.existsSync(abs)) return []
  const rel = path.relative(top, abs).split(path.sep).join('/') || '.'
  return rel.startsWith('..') ? [] : [rel]
}

/** True where `p`, a pushed list's line, covers the note path `noted`: itself, a directory above it, or `.`. */
function checkCovered(p, noted) {
  return p === '.' || p === noted || noted.startsWith(p + '/')
}

/** One lookup row as the push prints it, the lookup's text row less its source. */
function renderNoteRow(r) {
  const refs = r.refs && r.refs.length ? ` · refs ${r.refs.join(',')}` : ''
  return `${r.path} · line ${r.line} · ${(r.tags || []).join(',')} · ${r.definition} → ${r.target}${refs}`
}

/** The lookup's rows for `args`, run in `cwd`, or null where the kit, a bash or the bounded run fails. */
function runLookup(cwd, args) {
  const launcher = path.join(resolveKitDir('memory-tree', 'annotations.sh', __dirname), 'annotations.sh').split(path.sep).join('/')
  const bash = scanBash({ script: launcher }).found
  if (!bash) return null
  const env = Object.fromEntries(Object.entries(process.env).filter(([k]) => !GIT_LOCATION_VARS.has(k.toUpperCase())))
  const r = spawnSync(bash, [launcher, 'lookup', ...args, '--json'],
    { cwd, env, encoding: 'utf8', timeout: ANNOTATIONS_READ_BOUND_MS, windowsHide: true, stdio: ['ignore', 'pipe', 'ignore'] })
  if (r.error || r.status !== 0) return null
  const rows = JSON.parse(r.stdout)
  return Array.isArray(rows) ? rows : null
}

function main() {
  const data = JSON.parse(fs.readFileSync(0, 'utf8'))
  const cwd = data.cwd || process.cwd()
  const hit = resolveToplevel(cwd)
  if (!hit) return
  const top = hit.toplevel
  const command = readShellCommand(data)
  let paths = command === null ? readCallPaths(data, top) : []
  if (command === null ? !paths.length : !command.trim()) return
  if (readPolicyValue('annotations.grammar', top).value !== 'pushed-at-read') return
  const sid = String(data.session_id || '')
  const common = resolveCommonDir(hit)
  if (!SESSION_ID_SHAPE.test(sid) || !common) return
  const list = path.join(common, 'annotations', `pushed-${sid}.txt`)
  let pushed = []
  try { pushed = fs.readFileSync(list, 'utf8').split(/\r?\n/).filter(Boolean) } catch { pushed = [] }
  paths = paths.filter((p) => !pushed.includes(p))
  if (command === null && !paths.length) return
  // TOOL-dLinkedLibrary-52 S51: a shell call's reads are runlog's one definition, which the lookup runs
  const got = command === null ? runLookup(top, paths.flatMap((p) => ['--path', p])) : runLookup(cwd, ['--command', command])
  const rows = got && (command === null ? got : got.filter((r) => !pushed.some((p) => checkCovered(p, r.path))))
  if (!rows || !rows.length) return
  if (command !== null) paths = [...new Set(rows.map((r) => r.path))]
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
  const done = paths.filter((p) => emitted.some((e) => checkCovered(p, e)))
  process.stdout.write(JSON.stringify({ hookSpecificOutput: { hookEventName: 'PostToolUse', additionalContext: context } }) + '\n')
  fs.mkdirSync(path.dirname(list), { recursive: true })
  fs.appendFileSync(list, done.map((p) => p + '\n').join(''), 'utf8')
}

try { main() } catch { /* a throw is silence: the read it follows is never held up */ }
process.exitCode = 0
