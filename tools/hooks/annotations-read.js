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
const crypto = require('crypto')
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
/** The environment each git and bash of this hook runs under, less those. */
const GIT_ENV = Object.fromEntries(Object.entries(process.env).filter(([k]) => !GIT_LOCATION_VARS.has(k.toUpperCase())))
/** The variables the remote ladder, git's config and git's search for a repository read (TOOL-dLightToll-6). */
const GRAMMAR_KEY_VARS = /^(GOV_.*|GIT_.*|HOME|HOMEDRIVE|HOMEPATH|USERPROFILE|XDG_CONFIG_HOME)$/
/** How long a started item stands for the read it announces, PINNED by TOOL-aSparedStart-2 F1. It exceeds the
 * pack's budget, since its age counts from the start of a run that may use all of it. */
const GRAMMAR_HOLD_MS = 300000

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
  const r = spawnSync(bash, [launcher, 'lookup', ...args, '--json'],
    { cwd, env: GIT_ENV, encoding: 'utf8', timeout: ANNOTATIONS_READ_BOUND_MS, windowsHide: true, stdio: ['ignore', 'pipe', 'ignore'] })
  if (r.error || r.status !== 0) return null
  const rows = JSON.parse(r.stdout)
  return Array.isArray(rows) ? rows : null
}

/** The git config files in force in `top`, absolute, sorted and once each, and `local`, true where that config names
 * no remote, so the landed revision is a local branch's. git lists a remote for any `remote.<name>.<variable>` whose
 * name does not start with `/`. Git alone knows where its system file sits and what an include names, so this asks
 * it, once per read; a throw where it does not answer. */
function readConfigFiles(top) {
  const r = spawnSync('git', ['config', '--list', '--show-origin', '--name-only', '-z'],
    { cwd: top, env: GIT_ENV, encoding: 'utf8', timeout: ANNOTATIONS_READ_BOUND_MS, windowsHide: true, stdio: ['ignore', 'pipe', 'ignore'] })
  if (r.error || r.status !== 0) throw new Error('git config gave no answer')
  const words = r.stdout.split('\0')
  const named = words.filter((w) => w.startsWith('file:')).map((w) => path.resolve(top, buildNativePath(w.slice(5))))
  return { files: [...new Set(named)].sort(), local: !words.some((w) => /^remote\.[^/].*\./.test(w)) }
}

/** True where `e` says nothing is there to read; any other failure throws on. */
function checkAbsent(e) {
  if (['ENOENT', 'ENOTDIR', 'EISDIR'].includes(e.code)) return true
  throw e
}

/** The refs that can name the landed revision, as sorted `[name, value]` pairs, loose or packed (TOOL-aSparedStart-2):
 * under every remote its `HEAD`, the branch that names, and `GOV_DEFAULT_BRANCH` or `main`; `landing`, the refs
 * `readLandingRefs` answered; that local branch where `local`; and `refs/replace` whole. The names match by suffix with letter case folded, because one ref too many
 * costs a read and one too few serves a stale answer. The loose files are read before `packed-refs`, so a
 * `git pack-refs` between the two leaves the value in one of them. It throws, which is no key, on a symbolic ref
 * other than a `HEAD`, and where no branch is held, bar a reftable clone, whose refs are in neither place. */
function readLandedRefs(common, local, landing) {
  const branch = process.env.GOV_DEFAULT_BRANCH || 'main'
  /** A ref name with its letter case folded. */
  const deriveFoldedName = (name) => name.toLowerCase()
  /** True where `name` is a `HEAD`, whose symbolic value is expected. */
  const checkHead = (name) => deriveFoldedName(name).endsWith('/head')
  /** One file of the common dir as text, or null where it is absent. */
  const readText = (name) => { try { return fs.readFileSync(path.join(common, name), 'utf8').trim() } catch (e) { return checkAbsent(e) && null } }
  /** The names below one folder of refs, its own folders among them, which read as absent. */
  const readNames = (dir) => {
    try { return fs.readdirSync(path.join(common, dir), { recursive: true }).map((n) => `${dir}/${n.split(path.sep).join('/')}`) } catch (e) { return checkAbsent(e) && [] }
  }
  const loose = [...readNames('refs/remotes'), ...readNames('refs/replace')]
  if (local) loose.push(`refs/heads/${branch}`)
  const refs = new Map(), targets = new Set(landing.map(deriveFoldedName))
  for (const name of loose.filter((n) => n.startsWith('refs/remotes/') && checkHead(n))) {
    const value = readText(name)
    if (value === null) continue
    refs.set(name, value)
    const target = process.env.GOV_DEFAULT_BRANCH ? null : /^ref:\s*(refs\/remotes\/.+)$/.exec(value)
    if (target) targets.add(deriveFoldedName(target[1]))
  }
  /** True where `name` can name the landed revision. */
  const checkHeld = (name) => {
    const f = deriveFoldedName(name)
    return f.startsWith('refs/replace/') || targets.has(f) || (f.startsWith('refs/remotes/') && f.endsWith(deriveFoldedName(`/${branch}`))) ||
      (local && f === deriveFoldedName(`refs/heads/${branch}`))
  }
  for (const name of loose.filter((n) => checkHeld(n) && !refs.has(n))) {
    const value = readText(name)
    if (value === null) continue
    if (value.startsWith('ref:')) throw new Error(`${name} is a symbolic ref`)
    refs.set(name, value)
  }
  for (const line of (readText('packed-refs') || '').split('\n')) {
    const m = /^([0-9a-f]{40,}) (refs\/.+)$/.exec(line)
    if (m && checkHeld(m[2]) && !refs.has(m[2])) refs.set(m[2], m[1])
  }
  const named = [...refs.keys()].some((n) => !n.startsWith('refs/replace/') && !checkHead(n))
  if (!named && readText('reftable/tables.list') === null) throw new Error('no ref here can name the landed revision')
  return [...refs].sort()
}

/** The tracking refs of the landing branches declared here: for each remote whose `HEAD` is a symbolic ref, the one
 * `.governance/landing-branch` names at the branch it names, which the ladder reads the policy at (TOOL-aNamedLanding-1).
 * None under `GOV_DEFAULT_BRANCH`, which the ladder takes first. The text is not judged: the ladder refuses a bad one,
 * and a refused read is not kept. A throw where git does not run. */
function readLandingRefs(top, common, local) {
  if (process.env.GOV_DEFAULT_BRANCH) return []
  const found = []
  for (const [name, value] of readLandedRefs(common, local, [])) {
    const target = /^ref:\s*(refs\/remotes\/.+)$/.exec(value)
    if (!target) continue
    const r = spawnSync('git', ['cat-file', 'blob', `${target[1]}:.governance/landing-branch`],
      { cwd: top, env: GIT_ENV, encoding: 'utf8', timeout: ANNOTATIONS_READ_BOUND_MS, windowsHide: true, stdio: ['ignore', 'pipe', 'ignore'] })
    if (r.error || r.status === null) throw new Error('git gave no answer')
    if (r.status === 0) found.push(name.slice(0, -'HEAD'.length) + r.stdout.trim())
  }
  return found
}

/** The variables of GRAMMAR_KEY_VARS this process carries, less git's location ones, as sorted `[NAME, value]` pairs:
 * a part of the kept answer's key, and of its file's name. */
function readGrammarVars() {
  return Object.entries(process.env).map(([k, v]) => [k.toUpperCase(), v])
    .filter(([k]) => GRAMMAR_KEY_VARS.test(k) && !GIT_LOCATION_VARS.has(k)).sort()
}

/** The sha1 of every input the landed `annotations.grammar` is read from, `files` and `local` being
 * `readConfigFiles`' answer and `landing` `readLandingRefs`': what chooses the landed commit, the refs that can name it, and the policy kit's own
 * files. The commit's content cannot move under its sha, so it is no input. It throws, which is no key, where no
 * policy kit is installed, where an input cannot be read, and where `readLandedRefs` throws. */
function deriveGrammarKey(hit, common, files, local, landing) {
  const env = process.env
  const top = hit.toplevel
  const hash = crypto.createHash('sha1')
  /** Adds one file: its path, its length or `absent`, and its bytes. */
  const addFile = (file) => {
    let bytes = null
    try { bytes = fs.readFileSync(file) } catch (e) { checkAbsent(e) }
    hash.update(JSON.stringify([file, bytes ? bytes.length : 'absent']))
    if (bytes) hash.update(bytes)
  }
  /** Adds each file of `dir` in name order, and with `deep` those of its folders too. */
  const addFolder = (dir, deep) => {
    let entries = []
    try { entries = fs.readdirSync(dir, { withFileTypes: true }) } catch (e) { checkAbsent(e) }
    for (const e of entries.sort((a, b) => (a.name < b.name ? -1 : 1))) {
      if (!e.isDirectory()) addFile(path.join(dir, e.name))
      else if (deep) addFolder(path.join(dir, e.name), deep)
    }
  }
  hash.update(JSON.stringify([top, readGrammarVars(), files, local, readLandedRefs(common, local, landing)]))
  const gitDir = hit.isFile ? path.resolve(top, /gitdir:\s*(.+)/.exec(fs.readFileSync(hit.gitPath, 'utf8'))[1].trim()) : hit.gitPath
  // a config file git did not name, because it was absent at the read, is an input the day it is created
  const homes = [env.HOME, env.USERPROFILE].filter(Boolean).flatMap((h) => [`${h}/.gitconfig`, `${h}/.config/git/config`])
  const named = [...homes, env.XDG_CONFIG_HOME && `${env.XDG_CONFIG_HOME}/git/config`, env.GIT_CONFIG_GLOBAL, env.GIT_CONFIG_SYSTEM]
  for (const f of [...files, ...named.filter(Boolean).map((p) => path.resolve(top, buildNativePath(p)))]) addFile(f)
  for (const f of ['HEAD', 'config.worktree', 'reftable/tables.list']) addFile(path.join(gitDir, f))
  for (const f of ['config', 'reftable/tables.list']) addFile(path.join(common, f))
  for (const d of ['remotes', 'branches']) addFolder(path.join(common, d), true)
  addFolder(resolveKitDir('policy', 'policy-mirror.js', __dirname), false)
  return hash.digest('hex')
}

/** Writes `item` as the kept grammar file, whole: beside it first and then by rename. The text it wrote, or an empty
 * string where that failed, which leaves the file as it was. */
function writeGrammarItem(file, item) {
  const temp = `${file}.${process.pid}`, text = JSON.stringify(item) + '\n'
  try {
    fs.mkdirSync(path.dirname(file), { recursive: true })
    fs.writeFileSync(temp, text, 'utf8')
    fs.renameSync(temp, file)
    return text
  } catch {
    try { fs.rmSync(temp, { force: true }) } catch { /* a stray temporary file answers nothing */ }
    return ''
  }
}

/** The landed `annotations.grammar` of `hit`'s worktree, or undefined where the policy read is refused, absent or
 * begun by another call: the answer kept in the common dir's `gov/` folder where its key still matches, else the
 * policy's own, then kept (TOOL-dLightToll-6). `gov/` is a home every branch's record-kinds registers. A started item
 * is written before the first process starts, so a run killed at its budget costs one call: one with a matching key
 * and under GRAMMAR_HOLD_MS old is silence (TOOL-aSparedStart-2), and its key leaves out the config files and the
 * landing refs only git can name. A torn, misshapen, foreign or expired item is a miss. A refused or absent read leaves its started item.
 * A sound value that cannot be kept, with no key, a moved key or a failed write, removes it, since that read is
 * over, but only while the file still holds that very item: another call may have put its own there since, and
 * `pid` tells two calls of one millisecond apart. One file per worktree, HEAD being an input, and per environment,
 * so that no call replaces the item of one whose `readGrammarVars` differ. */
function readGrammar(hit, common) {
  const id = crypto.createHash('sha1').update(JSON.stringify([hit.toplevel, readGrammarVars()])).digest('hex').slice(0, 16)
  const file = path.join(common, 'gov', `annotations-grammar-${id}.json`)
  /** True where `v` is a value a file may keep. */
  const checkValue = (v) => typeof v === 'string' && v !== ''
  try {
    const kept = JSON.parse(fs.readFileSync(file, 'utf8'))
    if (kept.files.every((f) => typeof f === 'string') && kept.key === deriveGrammarKey(hit, common, kept.files, kept.local, kept.landing)) {
      if (checkValue(kept.value)) return kept.value
      const age = typeof kept.started === 'number' ? Date.now() - kept.started : -1
      if (age >= 0 && age < GRAMMAR_HOLD_MS) return undefined
    }
  } catch { /* a miss: the policy answers */ }
  let begun = ''
  try {
    begun = writeGrammarItem(file, { key: deriveGrammarKey(hit, common, [], true, []), files: [], local: true, landing: [], pid: process.pid, started: Date.now() })
  } catch { /* no key, so no call can be told that this read began */ }
  let config = null, bare = '', key = ''
  /** The key of `config` over the landing refs `landing`. */
  const deriveKey = (landing) => deriveGrammarKey(hit, common, config.files, config.local, landing)
  try {
    config = readConfigFiles(hit.toplevel)
    bare = deriveKey([])   // taken before the declaration is read, so a default branch that moves under that read shows
    config.landing = readLandingRefs(hit.toplevel, common, config.local)
    key = deriveKey(config.landing)
  } catch { key = '' }
  const value = readPolicyValue('annotations.grammar', hit.toplevel).value
  if (!checkValue(value)) return value
  let written = ''
  try {
    if (key !== '' && deriveKey([]) === bare && deriveKey(config.landing) === key) written = writeGrammarItem(file, { key, ...config, value })
  } catch { /* an input went unreadable during the read: nothing is kept */ }
  try { if (!written && begun && fs.readFileSync(file, 'utf8') === begun) fs.rmSync(file, { force: true }) } catch { /* gone, or held open by another call: then it stands until its hold ends */ }
  return value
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
  const sid = String(data.session_id || '')
  const common = resolveCommonDir(hit)
  if (!SESSION_ID_SHAPE.test(sid) || !common || readGrammar(hit, common) !== 'pushed-at-read') return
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
