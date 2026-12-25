# TOOL-aBusyIdler-2 — the policy reader keeps each successful read for the life of its process

**Status:** CLOSED · rev-5 · 2026-12-25 · node a · Tier-1 · base c98353bda3 · streams tooling · order 4

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aBusyIdler-2-research-spawn-guard.md](../build/2026-12-23-build-TOOL-aBusyIdler-2-research-spawn-guard.md) | research | — |
| [2026-12-24-build-TOOL-aBusyIdler-1-research-stage-1-report.md](../build/2026-12-24-build-TOOL-aBusyIdler-1-research-stage-1-report.md) | research | TOOL-aBusyIdler-1 TOOL-aBusyIdler-3 TOOL-aBusyIdler-4 TOOL-aBusyIdler-5 |
| [2026-12-24-build-TOOL-aBusyIdler-2-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-aBusyIdler-2-1-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-aBusyIdler-2-deviation-1.md](../build/2026-12-24-build-TOOL-aBusyIdler-2-deviation-1.md) | deviation | — |
| [2026-12-24-build-TOOL-aBusyIdler-2-widen-1.md](../build/2026-12-24-build-TOOL-aBusyIdler-2-widen-1.md) | widen | — |
| [2026-12-24-build-TOOL-aBusyIdler-2-widen-2.md](../build/2026-12-24-build-TOOL-aBusyIdler-2-widen-2.md) | widen | — |
| [2026-12-24-build-TOOL-aBusyIdler-2-widen-3.md](../build/2026-12-24-build-TOOL-aBusyIdler-2-widen-3.md) | widen | — |
| [2026-12-25-build-TOOL-aBusyIdler-1-agent-ledger.md](../build/2026-12-25-build-TOOL-aBusyIdler-1-agent-ledger.md) | log | TOOL-aBusyIdler-1 TOOL-aBusyIdler-3 TOOL-aBusyIdler-4 TOOL-aBusyIdler-5 |
| [2026-12-25-build-TOOL-aBusyIdler-2-2-acceptance-ledger.md](../build/2026-12-25-build-TOOL-aBusyIdler-2-2-acceptance-ledger.md) | log | — |
| [2026-12-25-build-TOOL-aBusyIdler-2-3-acceptance-ledger.md](../build/2026-12-25-build-TOOL-aBusyIdler-2-3-acceptance-ledger.md) | log | — |
| [2026-12-25-build-TOOL-aBusyIdler-2-deviation-2.md](../build/2026-12-25-build-TOOL-aBusyIdler-2-deviation-2.md) | deviation | — |
| [2026-12-25-build-TOOL-aBusyIdler-2-deviation-3.md](../build/2026-12-25-build-TOOL-aBusyIdler-2-deviation-3.md) | deviation | — |
| [2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aBusyIdler-1-brief.md) | research | TOOL-aBusyIdler-1 TOOL-aBusyIdler-3 TOOL-aBusyIdler-4 TOOL-aBusyIdler-5 |
| [2026-12-23-prompt-TOOL-aBusyIdler-2-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aBusyIdler-2-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aBusyIdler-2-2-researcher.md](../prompts/2026-12-23-prompt-TOOL-aBusyIdler-2-2-researcher.md) | log | — |
| [2026-12-24-prompt-TOOL-aBusyIdler-2-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aBusyIdler-2-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aBusyIdler-2-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-aBusyIdler-2-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aBusyIdler-2-3-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aBusyIdler-2-3-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aBusyIdler-2-4-builder.md](../prompts/2026-12-24-prompt-TOOL-aBusyIdler-2-4-builder.md) | log | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-2-1-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-2-1-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-2-2-builder.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-2-2-builder.md) | log | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-2-3-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-2-3-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-2-4-spec-writer.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-2-4-spec-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-2-5-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-2-5-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-2-6-builder.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-2-6-builder.md) | log | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-2-fix-brief-2.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-2-fix-brief-2.md) | research | — |
| [2026-12-25-prompt-TOOL-aBusyIdler-2-fix-brief.md](../prompts/2026-12-25-prompt-TOOL-aBusyIdler-2-fix-brief.md) | research | — |
| [2026-12-24-review-TOOL-aBusyIdler-2-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-aBusyIdler-2-diff-review-round1.md) | diff-review | — |
| [2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round1.md](../reviews/2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round1.md) | diff-review | TOOL-aBusyIdler-1 TOOL-aBusyIdler-4 |
| [2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round2.md](../reviews/2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round2.md) | diff-review | TOOL-aBusyIdler-1 TOOL-aBusyIdler-4 |

<!-- /gen:spec-records -->

## 1. Goal

One spawn-guard run reads two policy keys and asks git and the shim the same questions twice. This unit
makes `tools/policy/policy-mirror.js` keep each successful answer in the process's memory. The guard then
starts 8 children for an admitted `Agent` call, where it starts 13 at the base (PINNED 2026-12-24).

## 2. Scope (IN)

- **S1** — `readCheckout`, `readLandedRevision` and `readMirrorAt` in `tools/policy/policy-mirror.js` are
  each answered once per process for the same arguments, through one helper, `readOnce`. Another build has
  already built the landed part, so F1 decides what is left to do for it. Observed by AC1, AC2 and AC3.
- **S2** — A failed read is never kept, so the next read asks again. That covers a directory in no
  repository, a refusing shim, a mirror that is absent or does not parse, and a failed read of the blob
  ids. Observed by AC2 and AC3.
- **S3** — Every value, source, reason and refusal text stays as it is. Observed by AC2.
- **S4** — The case `mirror-landed-once` in `tools/policy/check_policy.py` also counts the checkout and
  mirror reads. Observed by AC3.
- **S5** — The reader's header and `tools/policy/README.md` say what is kept, for how long, and that a
  refusal is not. Observed by AC4.

## 3. Non-goals (OUT)

- A value stored across processes, on disk or in the environment.
- A copy of the remote ladder in JavaScript. It is candidate 3 of the research record and the named
  follow-up if overruns continue after this unit.
- Killing the child that outlives a refused pack. `tools/runtime/dispatch.js#readVerdict` kills only the
  pack's own process at the budget, and the shim or git child runs on. It was seen and is not fixed here.
- A raised hook budget, a timeout that passes, or a dropped rule or refusal.
- Keeping an answer of `policy-shim.sh get`, or a way to clear what is kept. No caller needs either.
- An edit of a caller, or a hand edit of `KIT_POLICY_VERSION`, which the lander mints.

## 4. Design

### Current code

| Fact | Where |
|---|---|
| One read asks for the checkout twice, for `repo` and for the kit's own directory | `tools/policy/policy-mirror.js#readPolicy` |
| It then starts the shim for the landed revision | `tools/policy/policy-mirror.js#readLandedRevision` |
| It then starts `git cat-file` twice, for the mirror and for the blob ids | `tools/policy/policy-mirror.js#readMirrorAt` |
| The bash that runs the shim is already found once per process | `tools/policy/policy-mirror.js#resolveBash` |
| Rule 6 of the guard reads `prompts.author` | `tools/roles/spawn-guard.js#resolvePromptsAuthor` |
| Rule 7 reads `runtime.agents-in-flight` in the same process | `tools/roles/spawn-guard.js#checkSettingsInForce` |

### What another build has already built

TOOL-aSharedAnswer-1 keeps the landed revision alone, in a `Map` named `LANDED`. It sits on
`branch/gallant-panini-883ffb` at `74490a2a3a`, reviewed, and is not on `main` (observed 2026-12-24). The
research record was written before it and does not name it. Its non-goals leave out the checkout and the
mirror. So the two units touch the same three files, and this one removes the last four of the five starts.

### The change

`readOnce` replaces `LANDED`, so the reader holds one way of keeping an answer and not three:

```js
const KEPT = new Map();
// One answer per key for the life of the process. What `checkKept` refuses is returned and not kept, and a throw keeps nothing.
function readOnce(key, read, checkKept = Boolean) {
  if (KEPT.has(key)) return KEPT.get(key);
  const got = read();
  if (checkKept(got)) KEPT.set(key, got);
  return got;
}
```

| Read | Key, after a word naming the read | Kept when |
|---|---|---|
| `readCheckout(dir)` | `path.resolve(dir)` | it is not null |
| `readLandedRevision(top)` | `path.resolve(top)` | the shim exits 0 and prints a revision |
| `readMirrorAt(top, landed, kitRel)` | `path.resolve(top)`, `landed`, `kitRel` | the mirror parsed and the id read exited 0 |

The parts of a key are joined with a NUL, which no path holds. `readMirrorAt` returns one more field,
`whole`, true when the mirror parsed and `git cat-file --batch-check` exited 0. The call in `readPolicy`
passes `(r) => r.whole` as `checkKept`. The other two use the default.

The key holds the checkout's top and not its git common dir. The shim's ladder can read the current
branch, so two worktrees of one repository may have different landed revisions. That sentence stays in a
comment inside `readLandedRevision`. No comment goes directly above that function, because
`memory/project/code-purpose-pending.txt` lists it as having none.

### Why a kept answer cannot loosen a rule

- **A stale mirror stays stale.** `readPolicy` compares the blob ids on every read. What is kept is the
  content of one commit, which never changes.
- **A refusal is asked again.** A failed id read looks like a stale mirror, so keeping one would hold a
  wrong verdict for the rest of the process. `whole` is what prevents it.
- **Nothing outlives a call.** Each caller of `readPolicy` or `readLandedRevision` found under `tools/` is
  a hook, a check or a forwarder that answers once and exits: `tools/hooks/scratch-guard.js`,
  `tools/roles/spawn-guard.js`, `tools/runtime/dispatch.js`, `tools/workflows/script-views.js` and the
  template in `tools/govkit/shims.py`.

A landing between two reads of one process is no longer seen by the second one. The call is judged at one
revision, where today it can straddle two. The next process sees the new revision.

A kept mirror hands out the same parsed value twice. Each key these callers read holds a string or a
number. A later caller that changes a list in place would change it for the rest of its own process.

### Measurement

A draft of this change ran in a scratch directory over one admitted `Agent` payload, sent to
`tools/roles/spawn-guard.js`. The three readers took turns, on a busy node (PINNED 2026-12-24).

| Reader | Child starts | Of them the landed shim | Guard's time in three runs |
|---|---|---|---|
| the base | 13 | 2 | 10.4, 14.7 and 17.6 s |
| with TOOL-aSharedAnswer-1 | 12 | 1 | 8.1, 8.7 and 10.6 s |
| this unit | 8 | 1 | 5.4, 8.0 and 8.5 s |

All nine runs exited 0. The four starts that only this unit removes took 1.4 to 1.7 s (PINNED 2026-12-24)
together. At the research's 3.7 `Agent` or `Workflow` calls per unit, the shares are:

| Share | Time per unit |
|---|---|
| the whole change against the base, by the research's medians | 0.16 min (PINNED 2026-12-23) |
| this unit's own part, once TOOL-aSharedAnswer-1 has landed | 0.1 min (DERIVED from the 1.4 to 1.7 s) |

So most of the saving belongs to the other build. This unit may also avoid some overruns, which was not
measured.

### What scratch-guard gains

`tools/hooks/scratch-guard.js` reads through the same reader in `readOpenReds`, `readPolicyValue` and
`checkDriverRead`. The first row was traced. The others are DERIVED by reading the code.

| Call | Starts at the base | After this unit |
|---|---|---|
| a `Read`, `Grep` or `Glob` of the main loop, which reads `driver.reads` alone | 8 | 8 |
| a refused product write while a red leg from an older commit is open | 9 | 8 |
| a write or commit at `item — none` that reaches the red-fix lane | 13 or 14 | 8 |

A plain read therefore gains nothing. The `Read` refused on 2026-12-24 because scratch-guard overran its
budget would be refused again under the same load. Only a cheaper landed read, candidate 3, helps there.

### The instruments

`starts-trace.js` counts what the guard starts. It is loaded with
`NODE_OPTIONS="--require <path>/starts-trace.js"`, and `TRACE_OUT` names its output:

```js
const cp = require("child_process"), fs = require("fs"), real = cp.spawnSync;
cp.spawnSync = (cmd, args, opts) => {
  const from = Date.now(), r = real(cmd, args, opts);
  fs.appendFileSync(process.env.TRACE_OUT, `${Date.now() - from}\t${cmd} ${(args || []).join(" ")}\n`);
  return r;
};
```

`read-once-probe.js` reads two keys in one process, in six states. It runs from the top of a checkout whose
landed mirror is fresh. Answers go to stdout and start counts to stderr:

```js
const cp = require("child_process"), path = require("path"), real = cp.spawnSync;
const reader = path.resolve("tools/policy/policy-mirror.js"), repo = process.cwd();
const KIND = { "rev-parse": "checkout", landed: "landed", blob: "mirror", "--batch-check": "ids" };
let plant = () => null, starts = {};
cp.spawnSync = (cmd, args, opts) => {
  const kind = KIND[args[0]] || KIND[args[1]];
  if (!kind) return real(cmd, args, opts);
  starts[kind] = (starts[kind] || 0) + 1;
  return plant(kind, starts[kind], () => real(cmd, args, opts)) || real(cmd, args, opts);
};
const fail = (want, status, stderr) => (kind, n) => kind === want && n === 1 ? { status, signal: null, stdout: "", stderr } : null;
const CASES = {
  "fresh": () => null,
  "stale": (kind, _n, run) => { if (kind !== "ids") return null; const r = run(); return { ...r, stdout: r.stdout.replace(/^\S+/, "0".repeat(40)) }; },
  "no checkout": fail("checkout", 128, ""),
  "shim refuses": fail("landed", 2, "policy: refused · planted"),
  "no mirror": fail("mirror", 128, ""),
  "no ids": fail("ids", 128, ""),
};
for (const [name, p] of Object.entries(CASES)) {
  plant = p; starts = {}; delete require.cache[reader];
  const { readPolicy } = require(reader);
  for (const key of ["prompts.author", "runtime.agents-in-flight"]) {
    try { const h = readPolicy(key, { repo }); console.log(`${name} · ${key} · ${JSON.stringify(h.value)} · ${h.source} · ${h.reason}`); }
    catch (e) { console.log(`${name} · ${key} · refused · ${e.message}`); }
  }
  console.error(`${name} · starts ${["checkout", "landed", "mirror", "ids"].map((k) => `${k} ${starts[k] || 0}`).join(" · ")}`);
}
```

The builder keeps both files in the session scratchpad. They are not committed.

### The case

`mirror-landed-once` already wraps `spawnSync` and counts the `landed` starts per top. It gains five
things, and its name stays:

1. The wrapper counts the `rev-parse`, `cat-file blob` and `cat-file --batch-check` starts over the
   repository. It counts a `rev-parse` in any directory but the three tops for the kit's own directory.
2. It answers the first `--batch-check` over the repository with exit 128 and no output.
3. The script reads a third key, `prompts.author`, over the repository, whose mirror is stale throughout.
4. The wrapper counts the clone's `cat-file blob` and `cat-file --batch-check` starts apart from the
   repository's, and answers the clone's id reads with exit 0.
5. The script reads a second key over the clone, whose landed revision carries no mirror.

Over the repository the first read then fails and is not kept, the second is kept, and the third starts
nothing. The repository and the kit's directory each have one `rev-parse` start, and the two `cat-file`
forms have two each over the repository. The check that both reasons open with `mirror stale at` now covers
all three. The function's docstring and the README's sentence on the case say so.

Over the clone neither read is kept, because the mirror is absent, and the case asserts two starts of each
`cat-file` form there. The exit 0 is planted because the reader's kit lies outside the clone, and git
refuses such a path with exit 128. That failure alone would keep the counts at two on a reader whose
`whole` no longer asks that the mirror parsed. The docstring says this too.

No arm stages a landing during the process, or a checkout read that fails once. AC2 observes the second.

### Files touched (estimate)

- `tools/policy/policy-mirror.js`
- `tools/policy/check_policy.py`
- `tools/policy/README.md`
- `memory/map/generated/symbols.json`

The last is generated. It is rendered again because `readOnce` is a new function. The branch of
`dFurnishedOrders` changes none of these files under `tools/policy/` (observed 2026-12-24 at `f29319a858`),
so this unit need not wait for it.

### Alternatives rejected

- **A second and a third `Map` beside `LANDED`.** That is one rule written three times.
- **Keeping the whole answer of `readPolicy` per key.** The guard reads two different keys, so it saves
  nothing.
- **Keeping the verdict fresh or stale.** It would keep a failed id read as a stale mirror.

## 5. Acceptance criteria

- **AC1** — When one admitted `Agent` payload is sent to `node tools/roles/spawn-guard.js` under
  `starts-trace.js`, the trace holds 8 starts with the built reader, one to a line, and one of them ends in
  `policy-shim.sh landed`. The same payload over the reader of `c98353bda3` gives 13 starts, and two end so.
  Every run exits 0, and the ledger records the guard's time in three alternating pairs.
  Red when: a read is not kept, or rules 6 and 7 spell one root as two keys.
  fixture: a scratch worktree at the base holds the old reader and then the built one, and
  `CLAUDE_PROJECT_DIR` names it. The payload carries a handoff already rendered under this build's
  `prompts/`, its pointer text as `prompt` and its name as `description`.
  figure: the counts are PINNED here. The times are DERIVED, with no threshold, since the load moves them.
- **AC2** — When `node <scratchpad>/read-once-probe.js` runs from the worktree's top before the edit and
  after it, `diff` of the two stdouts prints nothing. After the edit stderr reads as the table says.
  Red when: a failure is kept or an answer is not. A draft that kept every answer changed three lines of
  stdout, and one that ignored `whole` changed two (observed 2026-12-24).
  cost: about one minute a run on a busy node.
  figure: the counts are PINNED here, each for two key reads.

  | State | checkout | landed | mirror | ids |
  |---|---|---|---|---|
  | fresh | 2 | 1 | 1 | 1 |
  | stale | 2 | 1 | 1 | 1 |
  | no checkout | 3 | 1 | 1 | 1 |
  | shim refuses | 2 | 2 | 1 | 1 |
  | no mirror | 2 | 1 | 2 | 2 |
  | no ids | 2 | 1 | 2 | 2 |

- **AC3** — When `python tools/policy/check_policy.py --fixture mirror-landed-once` runs, it exits 0. Its
  lines show one `rev-parse` start for the repository and one for the kit's directory, and two starts of
  each `cat-file` form over the repository. The lines TOOL-aSharedAnswer-1 wrote stay right.
  Red when: a read is asked three times, or the planted failure is kept and the count is one. The builder
  writes the case first and sees the four count lines over the repository and the kit's directory WRONG on
  the unedited reader, and the two over the clone WRONG on a reader whose `whole` is `ids.status === 0`.
  cost: one to five minutes for this one case on a busy node.
- **AC4** — When `grep -c "TOOL-aBusyIdler-2" tools/policy/policy-mirror.js tools/policy/README.md` runs,
  each file prints at least 1. `grep -c "Each read spawns git" tools/policy/policy-mirror.js` prints 0,
  where the base prints 1. `grep -c "const LANDED" tools/policy/policy-mirror.js` prints 0.
  Red when: the header still describes a start on every read, or two ways of keeping an answer remain.
- **AC5** — When `git diff --name-only <the unit's base> -- .claude tools/hooks tools/roles tools/runtime`
  runs, it prints nothing.
  Red when: a budget, a timeout, a rule or a caller was edited.

## 6. Gates

The bar runs once, at the close. No pass runs a suite.

`policy check` · `policy fixtures` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `code record` · `recall floor` · `recall floor arms` · `spawn-guard self-test` · `scratch-guard self-test` · `runtime selftest`

New arm: tools/policy/check_policy.py · covers AC3 · the extended `mirror-landed-once` under two readers: the one before the edit, the four count lines over the repository and the kit's directory WRONG, and one whose `whole` is `ids.status === 0`, the two count lines over the clone WRONG · none

The two lines over the clone hold on the reader before the edit, since it keeps no mirror read.

The mirror cases of `policy fixtures` hold the stale, absent and refusing answers. The two guard self-tests
and `runtime selftest` hold the rules that read through this file. These suites are slow, so their runs are
owed until the owner types `slow suites:`. AC1 to AC3 observe the change directly.

## 7. Open questions

- **F1 — what does this unit build, now that TOOL-aSharedAnswer-1 has built the landed part?**
  (a) Wait until TOOL-aSharedAnswer-1 is on `main`, then build on top of it: `readOnce` takes the place of
  its `LANDED`, and the checkout and the mirror join. The guard goes from 12 starts to 8.
  (b) Build all three reads from the present base. Both builds then edit the same functions and the same
  case, so whichever lands second has a conflict to settle. The case has to be written here in full.
  (c) Close this unit as WONTDO with TOOL-aSharedAnswer-1 as its successor. The guard stays at 12 starts,
  and about 1.4 to 1.7 s (PINNED 2026-12-24) per `Agent` call is given up.
  Recommendation: (a), and last in the ranking of this build. The change is about 15 lines (DERIVED from the
  draft) and adds little risk, but the larger half of the saving is already built elsewhere. If (b) is
  picked, S4 writes the case as the spec of TOOL-aSharedAnswer-1 describes it, and then extends it.
  RESOLVED (owner, 2026-12-24): (a). The unit is built once TOOL-aSharedAnswer-1 is on `main`.

## 8. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-24 · section 9 · the recall query's answer, which came after the draft was returned.
- rev-3 · 2026-12-24 · section 7, F1 · the owner picked (a) by answering that all units are built.
- rev-4 · 2026-12-24 · section 4 · the measurement row of TOOL-aSharedAnswer-1 no longer opens with its id, which the id check read as a claim.
- rev-5 · 2026-12-25 · section 4, The case, section 5, AC3, and section 6, the New arm line · item M1 of round 1
  of this unit's diff review: no committed test noticed an absent mirror that starts being kept. Folds
  `2026-12-25-build-TOOL-aBusyIdler-2-deviation-2` and `2026-12-25-build-TOOL-aBusyIdler-2-deviation-3`.

## 9. Reuse audit

The seam is the once-per-process answer of `tools/policy/policy-mirror.js#resolveBash`, which
TOOL-aSharedAnswer-1 repeats for the landed revision. This unit adds two more kept reads, so it takes the
shape out into one helper. The case extends `tools/policy/check_policy.py#run_mirror_landed`. No reuse scout
record names this unit.

TOOL-aKindredCheckout-1 set aside asking git once for the reader's own checkout, because one call was small
beside a fresh read. It gave no other reason against it.

`gotchas.py --for-paths` over the touched files selects these classes, among others:

- `fixture-passes-by-finding-nothing` — the planted failure of AC3 needs a count of two, so neither a reader
  that keeps nothing nor one that keeps failures passes.
- `comment-claims-a-check-the-case-does-not-run` — section 4 names what the case leaves out.
- `two-answers-to-one-question` — one helper holds the rule for all three reads.

The recall query with the terms below gave 40 hits. The first is TOOL-aKindredCheckout-1. Of the others, those
whose text could bear on a kept answer were searched, and none rules against one. TOOL-dLightToll-6 is the
nearest precedent. Its hook keeps the landed grammar answer in a file between processes, under a key made of
the files it was read from, and its S4 keeps nothing from a refused or absent read, as S2 does here. That
hook only adds context to a read. This reader also serves guards that refuse, so nothing is stored on disk.

Recall terms used: policy-mirror readPolicy readCheckout readLandedRevision readMirrorAt once per process memo cache spawn-guard budget stale mirror refusal policy-shim
