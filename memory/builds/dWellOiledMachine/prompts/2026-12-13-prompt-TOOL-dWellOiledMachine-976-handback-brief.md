**Serves:** journal TOOL-dWellOiledMachine-976
**Caused-by:** TOOL-dWellOiledMachine-74

# Brief: dWellOiledMachine's build run adopts unit 74's handed-back test arm as TOOL-dWellOiledMachine-976

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 74's builder committed the input print at `9d2e17da8` (run wf_f1f3a320-add) and handed back part of its AC2 as a
patch: the `New arm:` case in `tools/workflows/tier2-review.test.sh` and the label-print strip in the fake-agent
runners of that suite and `tools/workflows/unattended-build.test.sh`. Check 49 refuses that write as a fix pass on
unit 74, since a red check's own files change only through a new unit. This build adopts it as
TOOL-dWellOiledMachine-976 (by `doc.build-method#m10-if-the-run-is-unattended`; its `--rescope add` row is in
`RUN.md`). Without it the existing DM8 AC5 kept-return case reds, because it keys by the bare label.

### Items

1. Write spec TOOL-dWellOiledMachine-976, ordered 32, a micro-spec: the change is mechanical and its design is unit
   74's, CLOSED at rev-5.
   - Files touched: `tools/workflows/tier2-review.test.sh` and `tools/workflows/unattended-build.test.sh`, nothing else.
   - Scope: the patch below, applied as it stands: both runners strip a trailing ` #<8 hex>` before they key a stage;
     the DM8 AC5 kept-return case keys by the spawned label and its print; the new DM74 AC2 case shows a return under
     another print, or the bare label, spawns exactly once; the expected count rises from 2 to 3.
   - Acceptance: each criterion carries a command a pass runs without a suite, such as a `grep` over each runner for
     the strip, `git apply --check` of the patch at the spec's base, or the node probe of the extracted case that
     unit 74's builder ran.
   - Gates: a `New arm:` line for the DM74 AC2 case in `tier2-review.test.sh`, observed RED at the close against unit
     8's label-only read and GREEN against HEAD. The legs §7 names are those the two suites' files trip, from
     `tools/gate-legs.json` and the spec-token checker.
   - Record in §9 and §10 that the design is TOOL-dWellOiledMachine-74's and that this unit carries its handed-back part.
2. Edges: `consumes-from` TOOL-dWellOiledMachine-74, which is CLOSED; spec 74 is frozen and gains no reciprocal edge.

### Acceptance

Spec TOOL-dWellOiledMachine-976 exists, READY to build, with every criterion carrying its command and §7 naming every
leg its files trip. `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh
--only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No code.
- No edit to spec 74, which is CLOSED.
- No other test file and no harness change.

### The patch

The builder's patch, kept here so the spec and its builder read it from a committed record:

Amended 2026-12-13 by the main loop: the unattended-build hunk's comment reads `every spawn label`, not `every spawn's label`, because that runner sits inside a single-quoted `node -e` string, where the apostrophe ended the string and `bash -n` failed at line 399 (TOOL-dWellOiledMachine-976's second pass, run wf_fe2218fc-d2e).

````diff
--- a/tools/workflows/tier2-review.test.sh	2026-12-13 14:19:18.794933300 +0200
+++ b/tools/workflows/tier2-review.test.sh	2026-12-13 14:19:39.459831300 +0200
@@ -706,7 +706,9 @@
   const agent = async (prompt, opts) => {
     // TOOL-aOrientedCast-27 - a label is `<slug> · <scope> · <stage>`: the whole one is kept as `full`,
     // and `label` is the stage after its last ` · `, which every stub and stage read keys on as before.
-    const full = (opts && opts.label) || '(unlabelled)'
+    // TOOL-dWellOiledMachine-74 - every spawn's label ends in ` #<input print>`; the runner reads the label the
+    // print joins, so each stub and stage read keys on it as before.
+    const full = ((opts && opts.label) || '(unlabelled)').replace(/ #[0-9a-f]{8}$/, '')
     const label = full.split(' · ').pop()
     // TOOL-aOrientedCast-10 - the effort each spawn asked for, and whether its options carry the key at all.
     trace.push({ label: label, full: full, prompt: String(prompt), schema: opts && opts.schema, agentType: opts && opts.agentType,
@@ -4193,28 +4195,37 @@
 const label = 'tBFix · A-tBFix-1 · build'
 async function runUnit(extra, answer) {
   let spawned = 0
-  const agent = async () => { spawned++; return answer }
+  const labels = []
+  const agent = async (prompt, opts) => { spawned++; labels.push(opts && opts.label); return answer }
   try {
     const r = await new AsyncFunction('args', 'log', 'agent', 'phase', 'parallel', src)(Object.assign({}, base, extra), () => {}, agent, () => {}, null)
-    return { r: r, spawned: spawned }
-  } catch (e) { return { threw: e.message, spawned: spawned } }
+    return { r: r, spawned: spawned, labels: labels }
+  } catch (e) { return { threw: e.message, spawned: spawned, labels: labels } }
 }
 ;(async () => {
   const dead = await runUnit({}, null)
   const okDead = dead.r && dead.r.exit === 'deferred-platform' && dead.r.why === 'deferred-platform' &&
     dead.r.committed === false && dead.r.key === label && JSON.stringify(dead.r.pending) === JSON.stringify([label])
   console.log((okDead ? 'ok   ' : 'FAIL ') + 'DM8 AC5 a null agent() returns the deferral, why deferred-platform -> ' + JSON.stringify(dead.r || dead.threw))
+  // TOOL-dWellOiledMachine-74 AC2 - the spawn's label is the unit label and the print of the args it was given:
+  // a return kept under that one label is the result, and one kept under the same label and another print is not.
+  const keyed = String(dead.labels[0] || '')
+  const print = (/^tBFix · A-tBFix-1 · build #([0-9a-f]{8})$/.exec(keyed) || [])[1] || ''
   const keptReturn = { committed: true, sha: 'abcdef1', why: '', summary: 'kept' }
-  const kept = await runUnit({ returns: { [label]: keptReturn } }, { committed: false, why: 'spawned' })
-  const okKept = kept.spawned === 0 && kept.r && kept.r.committed === true && kept.r.sha === 'abcdef1' && kept.r.summary === 'kept'
-  console.log((okKept ? 'ok   ' : 'FAIL ') + 'DM8 AC5 a return kept under the unit label spawns no agent and is the result -> spawned ' + kept.spawned)
+  const kept = await runUnit({ returns: { [keyed]: keptReturn } }, { committed: false, why: 'spawned' })
+  const okKept = !!print && kept.spawned === 0 && kept.r && kept.r.committed === true && kept.r.sha === 'abcdef1' && kept.r.summary === 'kept'
+  console.log((okKept ? 'ok   ' : 'FAIL ') + 'DM8 AC5 / DM74 AC2 a return kept under the unit label and its input print spawns no agent and is the result -> ' + keyed + ', spawned ' + kept.spawned)
+  const other = (print === '00000000' ? '11111111' : '00000000')
+  const moved = await runUnit({ returns: { [label + ' #' + other]: keptReturn, [label]: keptReturn } }, { committed: false, why: 'spawned' })
+  const okMoved = !!print && moved.spawned === 1 && moved.labels[0] === label + ' #' + print && moved.r && moved.r.why === 'spawned'
+  console.log((okMoved ? 'ok   ' : 'FAIL ') + 'DM74 AC2 a return kept under the unit label and another print, or none, spawns exactly once, its label ending in the print -> ' + JSON.stringify(moved.labels))
 })()
 JSEOF
 unit_out=$(node "$TMP/run-unit.js" "$ROOT/$UNIT_FILE")
 printf '%s\n' "$unit_out"
 unit_ok=$(printf '%s\n' "$unit_out" | grep -c '^ok ')
-if [ "$unit_ok" != 2 ]; then
-  echo "FAIL the unit harness's DM8 arms passed $unit_ok of 2"
+if [ "$unit_ok" != 3 ]; then
+  echo "FAIL the unit harness's DM8 and DM74 arms passed $unit_ok of 3"
   rc=1
 fi
 n=$((n + unit_ok))
--- a/tools/workflows/unattended-build.test.sh	2026-12-13 14:19:18.795932600 +0200
+++ b/tools/workflows/unattended-build.test.sh	2026-12-13 14:19:24.076556100 +0200
@@ -394,7 +394,9 @@
       // `label:` line before its `agent:` line; every other line and the returns lookup key on the
       // stage after its last ` · `, so a read names the stage and the `label:` line tells two spawns of
       // one stage apart. A returns key spelling a whole label answers that one spawn, before any prefix.
-      const full = (opts && opts.label) || "(unlabelled)"
+      // TOOL-dWellOiledMachine-74 - every spawn label ends in ` #<input print>`; the trace keys on the label
+      // the print joins, so every read of a `label:` or `agent:` line reads what it read before.
+      const full = ((opts && opts.label) || "(unlabelled)").replace(/ #[0-9a-f]{8}$/, "")
       const label = full.split(" · ").pop()
       trace.push("label:" + full)
       trace.push("agent:" + label)
````
