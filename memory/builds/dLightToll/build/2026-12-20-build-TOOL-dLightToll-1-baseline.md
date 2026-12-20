**Serves:** research TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6
**Caused-by:** TOOL-dLightToll-1

# dLightToll — the baseline, the prototype and its timings

Node d, 2026-12-20, at the base 5de5f342fe, with other sessions loading the machine. Every figure is one run unless a range is given.

## Where the time went, on the base

| What | Wall | Where it goes |
|---|---|---|
| `gen_build_index.py --check` | 47 to 52 s | chain spec history read 23 s and 9 s, roster scan 6 s, library views 4 s, path resolution 3 s (PINNED, node d, 2026-12-20) |
| `check-spec-tokens.py`, whole tree | 107 s | two live chain packets, rendered one after the other, 94 s under the profiler (PINNED, node d, 2026-12-20) |
| `check-spec-tokens.py --input-key` | 75 s | the same two packets, rendered again to key the dispatch cache (PINNED, node d, 2026-12-20) |
| `chain-packet.py --check dLinkedLibrary` | 36 s | 979 child processes, 835 of them one `git show` per revision (PINNED, node d, 2026-12-20) |
| `annotations-read.js`, one Bash call | 566 to 716 ms | finding a bash 150 ms, asking it for the landed revision 260 ms, three git calls 85 ms |

A dispatch therefore cost about 80 s where its cache hit and about 226 s where it missed, which is the spread `driver.log` shows. Per-spec grading was never the cost: the specs all grade in about half a second. (PINNED, node d, 2026-12-20)

## Why the whole corpus is needed, and where it is not

The checker's joins over waivers, size rows, hand-offs and the carries join read the whole corpus, and together cost under five seconds. The packet join is the rest, and a dispatch admits every hit outside its own build's folder, so only its own build's packet can change its verdict.

## The prototype, same tree, warm

| What | Wall | Against the base's output |
|---|---|---|
| `gen_build_index.py --check` | 9.7 s | clean over 3585 artifacts |
| `gen_build_index.py --write` after one README edit | 9.2 and 9.5 s | no unexpected file moved |
| `check-spec-tokens.py`, whole tree | 10.5 to 12.5 s | stdout byte-identical |
| `check-spec-tokens.py`, packets of one build with none live | 4.8 s | the packet line alone differs |
| `chain-packet.py --check dLinkedLibrary` | 6.9 s | green, its own byte compare |
| `--dispatch`, the one dGradedGrowth made at aa78e65014 replayed | 14.2 s on a miss, 10.4 s on a hit | admitted, the same rows |
| `annotations-read.js` | 65 to 68 ms kept, 455 ms read | a bare `node -e 0` is 56 ms |

Leg rows were filled for the prototype's own modules first. With none, `--check` took 47 s under the profiler. (PINNED, node d, 2026-12-20)

## The prototype

~~~diff
diff --git a/tools/chain-packet.py b/tools/chain-packet.py
index 5bfff35ca3..e8739e6891 100644
--- a/tools/chain-packet.py
+++ b/tools/chain-packet.py
@@ -65,6 +65,7 @@ records the leg skips under changed mode among them, is stated in the suite's he
 import hashlib
 import importlib.util
 import os
+import re
 import subprocess
 import sys
 import types
@@ -94,6 +95,8 @@ INSTRUMENT_BLOBS = {
     # (TOOL-dTrackedAtlas-18), so the rebound read answers no parent spec at this blob.
     "schedule": "6184e5717b5909ebff84695a6d317548b6ab2ff5",
 }
+SHOW_BLOB = re.compile(r"[0-9a-f]{40}:(?!\.\.?/)[^\r\n]+")
+SHOW_KEYS = {"capture_output", "text", "encoding", "errors", "env", "timeout"}
 FAST_MODES = ("--write", "--check", "--fixture")
 
 
@@ -201,7 +204,12 @@ def set_reads(packet, tree_lib):
             except Exception as e:      # whatever it is, the refusal must be the instrument's
                 print(f"chain-packet: the in-process report raised {type(e).__name__}, running "
                       "carries.py --report as the instrument does", file=sys.stderr)
+        if args == ASKS:
+            out, err = asks.communicate()
+            return subprocess.CompletedProcess(args, asks.returncode, out, err)
         return subprocess.run(args, *a, **k)
+    ASKS = [sys.executable, "tools/memory-tree/gen_build_index.py", "--asks", "--build", "dClosedLoop", "--json"]
+    asks = subprocess.Popen(ASKS, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", env=packet.UTF8)
 
     def read_git(*args, check=True):
         if len(args) == 5 and args[:3] == ("ls-tree", "-r", "--name-only"):
@@ -228,6 +236,28 @@ def set_reads(packet, tree_lib):
               "instrument's own git", file=sys.stderr)
         return
     schedule.git = read_git
+    history_store = load_module("history_store", Path(tree_lib.__file__).with_name("history_store.py"))
+    reader, real = history_store.BatchReader("."), subprocess.run
+
+    def run_show(args, *a, **k):
+        """`git -C <this repository> show <full sha>:<path>` of a blob, from the one batch process."""
+        if isinstance(args, list) and len(args) == 5 and args[:2] == ["git", "-C"] and args[3] == "show" \
+                and SHOW_BLOB.fullmatch(args[4]) and not a and k.get("capture_output") and k.get("text") \
+                and k.get("encoding") == "utf-8" and k.get("env") is None and not set(k) - SHOW_KEYS \
+                and os.path.samefile(args[2], "."):
+            got = reader.read_reply(args[4], False)
+            if got and got[0][1] == "blob":
+                text = got[1].decode("utf-8", k.get("errors") or "strict")
+                return subprocess.CompletedProcess(args, 0, text.replace("\r\n", "\n").replace("\r", "\n"), "")
+        if isinstance(args, list) and len(args) == 7 and args[:2] == ["git", "-C"] and args[3:6] == ["rev-parse", "--verify", "--quiet"] \
+                and re.fullmatch(r"[0-9a-f]{40}\^\{commit\}", args[6]) and k.get("capture_output") and k.get("env") is None \
+                and os.path.samefile(args[2], "."):
+            got = reader.read_info(args[6])
+            if got:
+                out = got[0] + "\n"
+                return subprocess.CompletedProcess(args, 0, *((out, "") if k.get("text") else (out.encode(), b"")))
+        return real(args, *a, **k)
+    subprocess.run = run_show
 
 
 def render_outcome(packet, slug):
diff --git a/tools/check-spec-tokens.py b/tools/check-spec-tokens.py
index 286a321390..fb18a8cbd7 100644
--- a/tools/check-spec-tokens.py
+++ b/tools/check-spec-tokens.py
@@ -306,6 +306,7 @@ check, so a forged entry can hide a finding from a cached run and never from the
 """
 import atexit
 import base64
+import concurrent.futures
 import datetime
 import functools
 import hashlib
@@ -1364,11 +1365,10 @@ def read_carries_specs(root, design, cutoff, files=None, conf=None, pre=None):
     same arguments, taken as read so the status pass runs once; None reads it here.
     """
     texts, statuses, skipped = pre or read_carries_texts(root, design, cutoff, files, conf)
-    history = load_design_lib().read_spec_revisions(pathlib.Path(root), list(texts))
+    history = load_design_lib().read_carried_tallies(pathlib.Path(root), list(texts))
     specs = {}
     for p, (build, text) in texts.items():
-        specs.setdefault(build, []).append((p, text, [after for _sha, _before, after in history.get(p, [])
-                                                      if after is not None]))
+        specs.setdefault(build, []).append((p, text, history[p]))
     return specs, statuses, skipped
 
 
@@ -1475,14 +1475,12 @@ def scan_carries(design, specs, exit_mode=False):
                     findings.append((path, "stale", cid, f"pins {cid}@{h}, and the clause's text in the view "
                                      f"hashes {cur} (a stale pin)"))
                 carriers.setdefault(("clause", cid), []).append((path, kind, h))
-            if revs:
-                seen = [{y["clause"] for y in dl.parse_binding_lines(r, path, strict=False)
-                         if y["kind"] == "carries" and y["clause"]} for r in revs]
+            if revs["n"]:
                 now = {x["clause"] for x in carried if x["clause"]}
                 released = {x["clause"] for x in bs if x["kind"] in CARRIES_RELEASES}
-                for cid in sorted(set().union(*seen) - now - released):
+                for cid in sorted({c for c, n in revs["ids"].items() if n} - now - released):
                     findings.append((path, "stopped", cid, f"stopped carrying {cid}, which "
-                                     f"{sum(cid in s for s in seen)} of the {len(revs)} revision(s) read carried, "
+                                     f"{revs['ids'][cid]} of the {revs['n']} revision(s) read carried, "
                                      "with no move, retirement or deferral recorded"))
     for (kind, ref), cs in sorted(carriers.items()):
         if kind != "clause":
@@ -1966,7 +1964,8 @@ def scan_live_packets(root, files):
         m = shape.fullmatch(f)
         if m:
             packets.setdefault(m.group(1), f)
-    hits, live, checked = [], 0, 0
+    only = os.environ.get("SPEC_TOKENS_PACKETS_OF", "")
+    live, runs = 0, []
     for slug, packet in packets.items():
         run_md = root / "memory" / "builds" / slug / "RUN.md"
         if not run_md.is_file():
@@ -1975,15 +1974,18 @@ def scan_live_packets(root, files):
         if not phases or phases[-1] in LIVE_EXCLUDED:
             continue
         live += 1
+        if only and slug != only:
+            continue
         door = HERE / PACKET_DOOR
-        cmd = [sys.executable, str(door) if door.is_file() else inst[0], "--check", slug]
-        p = subprocess.run(cmd, cwd=root, capture_output=True)
-        checked += 1
-        if p.returncode:
-            out = p.stdout.decode("utf-8", "replace").replace("\r\n", "\n").splitlines()
-            summary = out[0] if out else "(no output)"
-            hits.append((packet, "packet", slug, f"packet.py --check exited {p.returncode}: {summary}"))
-    return hits, live, checked
+        runs.append((slug, packet, [sys.executable, str(door) if door.is_file() else inst[0], "--check", slug]))
+    hits = []
+    with concurrent.futures.ThreadPoolExecutor(4) as pool:
+        for (slug, packet, _c), p in zip(runs, pool.map(lambda r: subprocess.run(r[2], cwd=root, capture_output=True), runs)):
+            if p.returncode:
+                out = p.stdout.decode("utf-8", "replace").replace("\r\n", "\n").splitlines()
+                summary = out[0] if out else "(no output)"
+                hits.append((packet, "packet", slug, f"packet.py --check exited {p.returncode}: {summary}"))
+    return hits, live, len(runs)
 
 
 def read_named_specs(root, args):
diff --git a/tools/drift-audit/drift_report.py b/tools/drift-audit/drift_report.py
index 578a6e65af..0a68e5c9d7 100644
--- a/tools/drift-audit/drift_report.py
+++ b/tools/drift-audit/drift_report.py
@@ -1022,6 +1022,8 @@ _NOTE_HEAD = re.compile(r"^[ \t]*(?:(?:#+|//+|/?\*+|--|;|<!--)[ \t]*)?gov:note[
 
 def signal_spec_status(ctx) -> dict:
     suspect, checked, unkeyed = [], 0, 0
+    from concurrent.futures import ThreadPoolExecutor
+    keyed, hits, pool = [], {}, ThreadPoolExecutor(8)
     # FLAT (memory-tree 1.5): `<memory_root>/builds/<slug>/spec/…`. This read
     # `{memory_root}/*/builds/…` — the discipline directory the flatten retired — and so matched 0
     # files while the flat form matched 39. The probe reported 0-of-0 DEAD PROBE, `--check` skipped
@@ -1036,6 +1038,10 @@ def signal_spec_status(ctx) -> dict:
             unkeyed += 1  # the probe cannot judge this spec. Counted, never guessed.
             continue
         checked += 1
+        keyed.append((p, m, own))
+        hits.setdefault(own.group(1), pool.submit(ctx.git.run, "grep", "-n", "-z", "-w", "-F", own.group(1), "--",
+                        *ctx.evidence_globs, *[f":(exclude){p}" for p in ctx.not_evidence]))
+    for p, m, own in keyed:
         # The ORACLE: a non-terminal spec whose OWN id is cited by tracked PRODUCT source describes
         # work that demonstrably shipped. Product source only — keying a record's truth on another
         # record is circular, and upstream an id CATALOG (a recall alias file) certified all 110.
@@ -1051,8 +1057,7 @@ def signal_spec_status(ctx) -> dict:
         # A NOTE IS A POINTER, NEVER EVIDENCE (TOOL-dLinkedLibrary-4 S1): `-n`, so each hit is a line,
         # and a file counts only where some hit line carries no `gov` note head line, so a note's
         # `refs=` naming this id never reads as "this unit shipped".
-        hit = ctx.git.run("grep", "-n", "-z", "-w", "-F", own.group(1), "--", *ctx.evidence_globs,
-                          *[f":(exclude){p}" for p in ctx.not_evidence])
+        hit = hits[own.group(1)].result()
         cited_in = []
         for row in hit.stdout.splitlines() if hit.returncode == 0 else []:
             path, _n, text = row.split("\0", 2) if row.count("\0") >= 2 else (row, "", row)
diff --git a/tools/hooks/annotations-read.js b/tools/hooks/annotations-read.js
index 06b1668607..e708540069 100644
--- a/tools/hooks/annotations-read.js
+++ b/tools/hooks/annotations-read.js
@@ -119,6 +119,56 @@ function readShellCommand(data) {
   return data.tool_name === 'PowerShell' ? command.replace(/\\/g, '/') : command
 }
 
+/** The sha1 of everything the landed `annotations.grammar` is read from: the variables and the git files the
+ * remote ladder reads, every ref the landed revision can be, and the policy reader's own two files. */
+function deriveGrammarKey(hit, common) {
+  const h = require('crypto').createHash('sha1')
+  const add = (p) => {
+    let b = null
+    try { b = fs.readFileSync(p) } catch { b = null }
+    h.update(`${p}\0${b === null ? 'absent' : b.length}\0`)
+    if (b) h.update(b)
+  }
+  const walk = (d) => {
+    let rows = []
+    try { rows = fs.readdirSync(d, { withFileTypes: true }) } catch { rows = [] }
+    for (const e of rows) e.isDirectory() ? walk(path.join(d, e.name)) : add(path.join(d, e.name))
+  }
+  const branch = process.env.GOV_DEFAULT_BRANCH || 'main'
+  for (const [k, v] of Object.entries(process.env).sort()) if (/^(GOV_|GIT_CONFIG|XDG_CONFIG_HOME$)/i.test(k)) h.update(`${k}=${v}\0`)
+  h.update(`${hit.toplevel}\0`)
+  const gitDir = hit.isFile ? path.resolve(hit.toplevel, /gitdir:\s*(.+)/.exec(fs.readFileSync(hit.gitPath, 'utf8'))[1].trim()) : hit.gitPath
+  for (const p of ['HEAD', 'config.worktree']) add(path.join(gitDir, p))
+  for (const p of ['config', 'packed-refs', 'reftable/tables.list', `refs/heads/${branch}`]) add(path.join(common, p))
+  walk(path.join(common, 'refs', 'remotes'))
+  add(path.join(require('os').homedir(), '.gitconfig'))
+  const kit = resolveKitDir('policy', 'policy-mirror.js', __dirname)
+  for (const p of ['policy-mirror.js', 'policy-shim.sh']) add(path.join(kit, p))
+  return h.digest('hex')
+}
+
+/** The landed `annotations.grammar`, from the store under the common dir where the key still matches, else read
+ * and stored. A refused or absent read stores nothing. */
+function readGrammar(hit, common) {
+  const file = path.join(common, 'annotations', 'grammar.json')
+  let key = ''
+  try { key = deriveGrammarKey(hit, common) } catch { key = '' }
+  try {
+    const kept = JSON.parse(fs.readFileSync(file, 'utf8'))
+    if (key && kept[key] && typeof kept[key] === 'string') return kept[key]
+  } catch { /* torn or absent: a miss */ }
+  const got = readPolicyValue('annotations.grammar', hit.toplevel).value
+  if (key && typeof got === 'string' && got) {
+    try {
+      fs.mkdirSync(path.dirname(file), { recursive: true })
+      const tmp = `${file}.${process.pid}`
+      fs.writeFileSync(tmp, JSON.stringify({ [key]: got }), 'utf8')
+      fs.renameSync(tmp, file)
+    } catch { /* unstored: the next call reads again */ }
+  }
+  return got
+}
+
 /** The repo-relative, forward-slashed path a Read or a Grep read under `top`, existing, or none. A Grep with no
  * `path` reads its working directory, and a read of the toplevel itself is `.` (TOOL-dLinkedLibrary-52 S50). */
 function readCallPaths(data, top) {
@@ -166,10 +216,9 @@ function main() {
   const command = readShellCommand(data)
   let paths = command === null ? readCallPaths(data, top) : []
   if (command === null ? !paths.length : !command.trim()) return
-  if (readPolicyValue('annotations.grammar', top).value !== 'pushed-at-read') return
   const sid = String(data.session_id || '')
   const common = resolveCommonDir(hit)
-  if (!SESSION_ID_SHAPE.test(sid) || !common) return
+  if (!SESSION_ID_SHAPE.test(sid) || !common || readGrammar(hit, common) !== 'pushed-at-read') return
   const list = path.join(common, 'annotations', `pushed-${sid}.txt`)
   let pushed = []
   try { pushed = fs.readFileSync(list, 'utf8').split(/\r?\n/).filter(Boolean) } catch { pushed = [] }
diff --git a/tools/memory-tree/design_lib.py b/tools/memory-tree/design_lib.py
index 0e8dae5812..bc666d0d16 100644
--- a/tools/memory-tree/design_lib.py
+++ b/tools/memory-tree/design_lib.py
@@ -754,6 +754,73 @@ def read_spec_revisions(root, paths, memory_root="memory"):
     return out
 
 
+#: revisions past the stored tally that make a run store a new one
+TALLY_STEP = 256
+
+
+def add_tally(tallies, root, revs):
+    """Fold `(path, blob, sign)` revisions into `tallies`, each blob read and parsed once."""
+    import history_store
+    blobs = read_blobs_by_id(root, {b for _p, b, _s in revs})
+    carried = {}
+    for path, blob, sign in revs:
+        text = blobs[blob]
+        if text is None:
+            continue
+        if blob not in carried:
+            carried[blob] = sorted({y["clause"] for y in parse_binding_lines(text, path, strict=False)
+                                    if y["kind"] == "carries" and y["clause"]}) if "**Carries:**" in text else []
+        row = tallies.setdefault(path, {"n": 0, "ids": {}})
+        row["n"] += sign
+        for cid in carried[blob]:
+            row["ids"][cid] = row["ids"].get(cid, 0) + sign
+
+
+def read_blobs_by_id(root, ids):
+    ids = sorted(ids)
+    data = read_git_output(root, ("cat-file", "--batch"), "".join(i + "\n" for i in ids).encode()) if ids else b""
+    at, out = 0, {}
+    for i in ids:
+        end = data.index(b"\n", at)
+        f = data[at:end].split(); at = end + 1
+        if f[1:2] == [b"missing"]:
+            out[i] = None; continue
+        size = int(f[2]); body = data[at:at+size]; at += size + 1
+        try: out[i] = body.decode("utf-8").replace("\r\n", "\n")
+        except UnicodeDecodeError: out[i] = None
+    return out
+
+
+def read_carried_tallies(root, paths, memory_root="memory"):
+    import history_store, json, time
+    here = pathlib.Path(__file__).resolve().parent
+    pathspec = f":(glob){memory_root}/builds/*/spec/**/*-spec-*.md"
+    store = history_store.resolve_store(root, "carried-clauses", [here / "design_lib.py", here / "tree_lib.py"])
+    store.scope = "shared"
+    head = read_git_output(root, ("rev-parse", "--verify", "HEAD^{commit}")).decode().strip()
+    tip = store.read_tip()
+    body = store.read([tip, pathspec]) if tip else None
+    tallies, span = {}, "HEAD"
+    if body is not None:
+        tallies, span = json.loads(body), f"{tip}...HEAD"
+    log = read_git_output(root, ("--no-replace-objects", "log", "-z", "--full-history", "--no-merges", "--no-renames",
+        "--raw", "--no-abbrev", "--left-right", "--format=%x1e%m%x1f", span, "--", pathspec))
+    revs = []
+    for rec in log.decode("utf-8", "surrogateescape").split("\x1e")[1:]:
+        mark, _, rest = rec.partition("\x1f")
+        cells = [c.strip("\n") for c in rest.split("\0")]
+        cells = [c for c in cells if c]
+        for meta, p in zip(cells[::2], cells[1::2]):
+            new = meta.split()[3]
+            if set(new) != {"0"}:
+                revs.append((p, new, -1 if mark == "<" else 1))
+    add_tally(tallies, root, revs)
+    if body is None or len(revs) > TALLY_STEP:
+        store.write([head, pathspec], json.dumps(tallies, sort_keys=True, separators=(",", ":")))
+        store.write_tip(head)
+    return {p: tallies.get(p, {"n": 0, "ids": {}}) for p in paths}
+
+
 def write_design_fixture(repo):
     """A fixture's own design, written as one commit through `repo.write_commit`, whose sha it returns:
     the builder TOOL-dTrueNorth-12 S3 gave the deviation fixture, moved here at its second instance, the
diff --git a/tools/memory-tree/gen_build_index.py b/tools/memory-tree/gen_build_index.py
index b4663d475d..b2a00e1efc 100644
--- a/tools/memory-tree/gen_build_index.py
+++ b/tools/memory-tree/gen_build_index.py
@@ -192,7 +192,7 @@ sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
 from tree_lib import (  # noqa: E402  the kit's shared helpers
     BIND_HEAD_LINES, BIND_RE, CR, GIT_ENV_LEAKS, HDR_RE, RECORD_KIND_TOKENS, RECORD_KINDS, SPEC_RECORDS_CLOSE,
     SPEC_RECORDS_OPEN, STATUS_TOKENS, TERMINAL, TYPED_RECORD_KINDS, UNBOUND_RE, RegionError, resolve_kind, set_region,
-    _expand_ids, _id_alternation, build_id_token_re, build_spec_path_re, check_marker_line,
+    build_roster_id_re, extract_roster_ids, read_rows_at, _expand_ids, _id_alternation, build_id_token_re, build_spec_path_re, check_marker_line,
     derive_constant_charges, kit_rel,
     parse_conf, parse_spec_h1, read_adding_commits, read_bindings, read_blobs_at, read_id_pins, read_policy_value,
     read_reuse_scouts, read_text, record_paths, scan_missing_citations, unfenced, unfenced_lines,
@@ -1182,8 +1182,8 @@ def rosters(root: str, tracked: list, m: str, families: set,
     republishes it forever, and every gate agrees, because a fresh render reproduces it exactly. That
     is the defect this change exists to remove, so it must not be reintroduced by the fix.
     """
-    id_re = build_roster_id_re(families)
     out: dict = {}
+    paths = []
     for p in tracked:
         if p == f"{m}/LIVE.md" or p.startswith(f"{m}/ledger/"):
             continue
@@ -1194,44 +1194,18 @@ def rosters(root: str, tracked: list, m: str, families: set,
         # corpus when the unconditional form was tried: 31 of 107 rosters changed.
         if skip_backlog and p.startswith(f"{m}/backlog/"):
             continue
-        text, _why = read_text_or_none(os.path.join(root, p))
-        if text is None:
-            # A roster is built from ids in PROSE, so a file that is not text cannot contribute one
-            # and skipping it changes no output. Verified by artifact equality, not by assertion.
-            continue
-        for i, slug in extract_roster_ids(text, id_re):
+        paths.append(p)
+    build_roster_id_re(families)
+    rows, _got = read_rows_at(root, paths, "roster-ids")
+    for p, row in rows.items():
+        for i in row.get("ids", ()):
+            slug = i.split("-")[1]
             if p == f"{m}/builds/{slug}/README.md":
                 continue
             out.setdefault(slug, set()).add(i)
     return {s: sorted(v, key=_roster_sort_key) for s, v in out.items()}
 
 
-def build_roster_id_re(families: set):
-    """The id pattern a roster is scanned with: `<FAMILY>-<slug>-<digits>` over the declared families.
-
-    ONE builder for `rosters()` and `check_staged_render()` (TOOL-aTrimmedHook-1), so the classifier
-    that decides whether a staged edit can move a roster and the renderer that builds one cannot read
-    two grammars. The sequence must be all DIGITS, for the reason `rosters()` gives.
-    """
-    fam = "|".join(sorted(re.escape(f) for f in families))
-    if not fam:
-        raise Problem("build-index: FAMILIES is empty, so no id can be recognised and every roster "
-                      "would render empty — which is also what a clean corpus looks like")
-    slug = read_slug_grammar(None).slug_class   # the slug grammar's class (TOOL-dTotalRecall-5 S7)
-    return re.compile(r"\b(?:" + fam + r")-((?:" + slug + r"))-\d+\b")
-
-
-def extract_roster_ids(text: str, id_re) -> list:
-    """`[(id, slug), ...]`: the ids one file's prose contributes to rosters, in text order.
-
-    A `missing:` id declares that it has no record (TOOL-aMendedFleet-26), so it is blanked first and
-    joins no roster. The per-file half of `rosters()`, factored out so `check_staged_render()` compares
-    exactly what the renderer would read (TOOL-aTrimmedHook-1).
-    """
-    _marked, text = scan_missing_citations(text, id_re)
-    return [(mm.group(0), mm.group(1)) for mm in id_re.finditer(text)]
-
-
 def check_index_input(rel: str, m: str, kit: str | None, carries: str | None = None) -> bool:
     """True when the renderer reads `rel` other than through its prose ids, or writes it.
 
@@ -2906,6 +2880,12 @@ def apply_region(readme_text: str, region: str, readme: str,
     contract the awk readers in the unattended kit hold. `region` is rendered with its own two marker
     lines, so the body written is the lines between them."""
     rendered = region.split("\n")
+    body = "".join(l + "\n" for l in rendered[1:-1])
+    if readme_text.count(mark_open) == 1 == readme_text.count(mark_close) and mark_open not in body \
+            and mark_close not in body:
+        o, c = f"\n{readme_text}".find(f"\n{mark_open}\n"), readme_text.find(f"\n{mark_close}\n")
+        if 0 <= o < c:
+            return readme_text[:o + len(mark_open) + 1] + body + readme_text[c + 1:]
     try:
         return set_region(readme_text, mark_open, mark_close, "".join(l + "\n" for l in rendered[1:-1]))
     except RegionError as e:
diff --git a/tools/memory-tree/id_grammar.py b/tools/memory-tree/id_grammar.py
index d5560e1d4a..42b54d57f4 100644
--- a/tools/memory-tree/id_grammar.py
+++ b/tools/memory-tree/id_grammar.py
@@ -26,6 +26,8 @@ which documents exist, so both enter `digest()`.
 from __future__ import annotations
 
 import fnmatch
+import functools
+import os
 import hashlib
 import importlib
 import pathlib
@@ -53,6 +55,7 @@ class ConfError(RuntimeError):
     """The project layer is missing or unusable. Always a refusal, never a default."""
 
 
+@functools.lru_cache(maxsize=None)
 def repo_root() -> pathlib.Path:
     """The adopting repo's root, anchored on THIS FILE rather than on the cwd.
 
@@ -329,6 +332,7 @@ def render_slug_record(words: tuple[int, int], style: str, date: str) -> str:
     return "words=%d-%d style=%s date=%s" % (words[0], words[1], style, date)
 
 
+@functools.lru_cache(maxsize=None)
 def load_sibling(name: str):
     """The memory-tree module `name` beside this file, imported on first call, never at this module's
     import (TOOL-dTotalRecall-54 S5). The one path guard every sibling reach in this module goes through."""
@@ -347,11 +351,11 @@ def read_slug_policy(root: pathlib.Path) -> tuple[str, str]:
     vals = dict(SLUG_DEFAULTS)
     key = "builds.slug-words"
     try:
-        vals[key] = tree_lib.read_policy_value("builds.slug-words", root)
-        key = "builds.slug-style"
-        vals[key] = tree_lib.read_policy_value("builds.slug-style", root)
-        key = "builds.slug-date"
-        vals[key] = tree_lib.read_policy_value("builds.slug-date", root)
+        from concurrent.futures import ThreadPoolExecutor
+        with ThreadPoolExecutor(3) as pool:
+            got = {k: pool.submit(tree_lib.read_policy_value, k, root) for k in SLUG_DEFAULTS}
+        for key in SLUG_DEFAULTS:
+            vals[key] = got[key].result()
     except LookupError:
         vals = dict(SLUG_DEFAULTS)
         why = "slug grammar: no policy kit, the defaults apply"
@@ -406,9 +410,13 @@ _slug_cache: dict[str, SlugGrammar] = {}
 
 def derive_slug_grammar(root=None) -> SlugGrammar:
     """The slug grammar of `root`, or with none the repo this file lives in, cached per process and root."""
+    asked = os.path.abspath(root) if root is not None else None
+    if asked in _slug_cache:
+        return _slug_cache[asked]
     base = pathlib.Path(root) if root is not None else repo_root()
     key = str(base.resolve())
     if key in _slug_cache:
+        _slug_cache[asked] = _slug_cache[key]
         return _slug_cache[key]
     node, memory_root = read_slug_node(base)
     record, fallback = read_slug_policy(base)
@@ -428,7 +436,7 @@ def derive_slug_grammar(root=None) -> SlugGrammar:
                                          *(render_slug_shape(r, "(") for r in recorded)]))
     g.BUILD_SLUG_RE = re.compile(r"^(?:" + g.slug_class + r")$")
     g.mint_re = re.compile(r"^" + render_slug_shape(g, "(?:") + r"$")
-    _slug_cache[key] = g
+    _slug_cache[key] = _slug_cache[asked] = g
     return g
 
 
diff --git a/tools/memory-tree/import_walk.py b/tools/memory-tree/import_walk.py
index f6e6250395..c88053a7e4 100644
--- a/tools/memory-tree/import_walk.py
+++ b/tools/memory-tree/import_walk.py
@@ -24,6 +24,7 @@ every closure-keyed cache reads (TOOL-dTotalRecall-43 S21).
 WHAT IT DOES NOT SEE: a module loaded by a computed name or path, and a shell invocation.
 """
 import ast
+import functools
 import hashlib
 import os
 import sys
@@ -55,6 +56,21 @@ def scan_imports(path):
     return rows
 
 
+@functools.lru_cache(maxsize=None)
+def scan_static_names(source, path):
+    """The first names of the static imports `source` holds: `scan_imports` less its dynamic rows, read
+    off the statements alone, since no expression holds an import statement."""
+    names, queue = [], [ast.parse(source, filename=path)]
+    for node in queue:
+        if isinstance(node, ast.Import):
+            names += [a.name.split(".")[0] for a in node.names]
+        elif isinstance(node, ast.ImportFrom) and not node.level and node.module:
+            names.append(node.module.split(".")[0])
+        for field in ("body", "handlers", "orelse", "finalbody", "cases"):
+            queue += getattr(node, field, ())
+    return tuple(dict.fromkeys(names))
+
+
 def derive_module_closure(path, dirs):
     """-> the sorted paths of `path` and of every module its static imports reach, each walked the same
     way: an import's first name `<n>` is the first `<dir>/<n>.py` among `dirs`, and one no dir holds, the
@@ -62,10 +78,10 @@ def derive_module_closure(path, dirs):
     start = os.path.normpath(path)
     seen, queue = {start}, [start]
     for mod in queue:
-        for name, _line, kind in scan_imports(mod):
-            if kind == "dynamic":
-                continue
-            first = name.split(".")[0] + ".py"
+        with open(mod, encoding="utf-8") as fh:
+            names = scan_static_names(fh.read(), mod)
+        for name in names:
+            first = name + ".py"
             hit = next((os.path.normpath(os.path.join(d, first)) for d in dirs
                         if os.path.isfile(os.path.join(d, first))), None)
             if hit and hit not in seen:
diff --git a/tools/memory-tree/tree_lib.py b/tools/memory-tree/tree_lib.py
index 960458c6c9..aed85c9bd3 100644
--- a/tools/memory-tree/tree_lib.py
+++ b/tools/memory-tree/tree_lib.py
@@ -1299,10 +1299,48 @@ def read_reuse_scouts(root, slug) -> list:
 #: the tag index's extractor spelling (S2). Each module is loaded from this kit's directory by a
 #: COMPUTED path in `load_leg_module`, never imported here, so the tag index's closure, which takes this
 #: file in, does not take the readers' modules in with it.
+def build_roster_id_re(families: set):
+    """The id pattern a roster is scanned with: `<FAMILY>-<slug>-<digits>` over the declared families.
+
+    ONE builder for `rosters()` and `check_staged_render()` (TOOL-aTrimmedHook-1), so the classifier
+    that decides whether a staged edit can move a roster and the renderer that builds one cannot read
+    two grammars. The sequence must be all DIGITS, for the reason `rosters()` gives.
+    """
+    fam = "|".join(sorted(re.escape(f) for f in families))
+    if not fam:
+        raise ValueError("build-index: FAMILIES is empty, so no id can be recognised and every roster "
+                      "would render empty — which is also what a clean corpus looks like")
+    slug = read_slug_class(None)   # the slug grammar's class (TOOL-dTotalRecall-5 S7)
+    return re.compile(r"\b(?:" + fam + r")-((?:" + slug + r"))-\d+\b")
+
+
+def extract_roster_ids(text: str, id_re) -> list:
+    """`[(id, slug), ...]`: the ids one file's prose contributes to rosters, in text order.
+
+    A `missing:` id declares that it has no record (TOOL-aMendedFleet-26), so it is blanked first and
+    joins no roster. The per-file half of `rosters()`, factored out so `check_staged_render()` compares
+    exactly what the renderer would read (TOOL-aTrimmedHook-1).
+    """
+    _marked, text = scan_missing_citations(text, id_re)
+    return [(mm.group(0), mm.group(1)) for mm in id_re.finditer(text)]
+
+
+def derive_roster_params(root):
+    conf = {"FAMILIES": ""}
+    parse_conf(read_text(os.path.join(root, ".memory-tree.conf")), conf)
+    id_re = build_roster_id_re({pair.split(":")[1] for pair in conf["FAMILIES"].split() if ":" in pair})
+    return id_re.pattern, id_re
+
+
+def extract_roster_row(text, id_re):
+    return {} if text is None else {"ids": sorted({i for i, _slug in extract_roster_ids(text, id_re)})}
+
+
 LEG_READERS = {
     "unfenced-head": ("tree_lib:extract_head_lines", None),
     "id-harvest": ("corpus_ids:extract_ids", "corpus_ids:derive_id_params"),
     "spec-head": ("design_lib:extract_spec_head", None),
+    "roster-ids": ("tree_lib:extract_roster_row", "tree_lib:derive_roster_params"),
 }
 LEG_TABLE = ("CREATE TABLE IF NOT EXISTS leg_row(blob TEXT, reader TEXT, version TEXT, payload TEXT, "
              "PRIMARY KEY (blob, reader, version))")
diff --git a/tools/unattended/unattended.sh b/tools/unattended/unattended.sh
index c66e403dc7..ea7125ceaf 100644
--- a/tools/unattended/unattended.sh
+++ b/tools/unattended/unattended.sh
@@ -19486,7 +19486,7 @@ init_spec_token_check() { # slug -> the decision in ST_STATE, and under `run` th
   # synchronous form, which prints that sentence where it always did.
   # ponytail: a wrapper killed with its group leaves no stamp, so its lock waits for the deadline; recording timeout's own pid would break it sooner.
   [ -z "$ST_OWN" ] || write_dir_lock_pid "$ST_LOCK" checker -
-  SPEC_TOKENS_INPUTS=$ST_IN SPEC_TOKENS_CACHE=$ST_CACHE SPEC_TOKENS_CACHE_NEXT=$ST_NEXT init_bounded "$ST_PY" "$SPEC_TOKENS_CLI" && ST_HANDLE=$RB_HANDLE
+  SPEC_TOKENS_PACKETS_OF=$1 SPEC_TOKENS_INPUTS=$ST_IN SPEC_TOKENS_CACHE=$ST_CACHE SPEC_TOKENS_CACHE_NEXT=$ST_NEXT init_bounded "$ST_PY" "$SPEC_TOKENS_CLI" && ST_HANDLE=$RB_HANDLE
   [ -z "$ST_OWN" ] || [ -z "$ST_HANDLE" ] || write_dir_lock_pid "$ST_LOCK" checker "${ST_HANDLE%% *}" "${ST_HANDLE#* * }/up.end"
   return 0
 }
@@ -19523,7 +19523,7 @@ run_spec_token_check() { # slug -> 0 admitted or skipped, 1 refused under check
   if [ -n "$_sth" ]; then
     read_bounded "$_sth"; _strc=$?
   else
-    SPEC_TOKENS_INPUTS=$_stin SPEC_TOKENS_CACHE=$_stcache SPEC_TOKENS_CACHE_NEXT=$_stnext run_bounded "$_stpy" "$SPEC_TOKENS_CLI"; _strc=$?
+    SPEC_TOKENS_PACKETS_OF=$slug SPEC_TOKENS_INPUTS=$_stin SPEC_TOKENS_CACHE=$_stcache SPEC_TOKENS_CACHE_NEXT=$_stnext run_bounded "$_stpy" "$SPEC_TOKENS_CLI"; _strc=$?
   fi
   if ! _stq=$(check_spec_token_hits "$slug" "$_strc" "$RB_OUT"); then
     fail 49 "--dispatch refuses: the declared spec-token checker reds over the live tree, so a live spec names a bar, a suite or a token that does not resolve and the unit would build against it ($SPEC_TOKENS_CLI exited $_strc in ${RB_TOOK}s): ${_stq//$'\n'/ }"
~~~
