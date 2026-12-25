# TOOL-dTaggedLuggage-1 — the role metrics file opens with its own Serves and Caused-by lines

**Status:** CLOSED · rev-2 · 2026-12-25 · node d · Tier-2 · base 0561beeb · streams tooling · order 1 · closes TOOL-dFurnishedOrders-125

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-25-build-TOOL-dTaggedLuggage-1-1-acceptance-ledger.md](../build/2026-12-25-build-TOOL-dTaggedLuggage-1-1-acceptance-ledger.md) | log | — |
| [2026-12-25-build-TOOL-dTaggedLuggage-1-agent-ledger.md](../build/2026-12-25-build-TOOL-dTaggedLuggage-1-agent-ledger.md) | log | — |
| [2026-12-25-build-TOOL-dTaggedLuggage-1-deviation-1.md](../build/2026-12-25-build-TOOL-dTaggedLuggage-1-deviation-1.md) | deviation | — |
| [2026-12-25-build-TOOL-dTaggedLuggage-1-role-metrics.tsv](../build/2026-12-25-build-TOOL-dTaggedLuggage-1-role-metrics.tsv) | log | — |
| [2026-12-25-build-TOOL-dTaggedLuggage-1-seen-red.md](../build/2026-12-25-build-TOOL-dTaggedLuggage-1-seen-red.md) | log | — |
| [2026-12-25-prompt-TOOL-dTaggedLuggage-1-1-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-dTaggedLuggage-1-1-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dTaggedLuggage-1-2-spec-writer.md](../prompts/2026-12-25-prompt-TOOL-dTaggedLuggage-1-2-spec-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dTaggedLuggage-1-3-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-dTaggedLuggage-1-3-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dTaggedLuggage-1-4-builder.md](../prompts/2026-12-25-prompt-TOOL-dTaggedLuggage-1-4-builder.md) | log | — |
| [2026-12-25-prompt-TOOL-dTaggedLuggage-1-5-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-dTaggedLuggage-1-5-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dTaggedLuggage-1-6-builder.md](../prompts/2026-12-25-prompt-TOOL-dTaggedLuggage-1-6-builder.md) | log | — |
| [2026-12-25-prompt-TOOL-dTaggedLuggage-1-7-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-dTaggedLuggage-1-7-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dTaggedLuggage-1-8-spec-writer.md](../prompts/2026-12-25-prompt-TOOL-dTaggedLuggage-1-8-spec-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dTaggedLuggage-1-brief.md](../prompts/2026-12-25-prompt-TOOL-dTaggedLuggage-1-brief.md) | research | — |
| [2026-12-25-prompt-TOOL-dTaggedLuggage-1-fix-brief.md](../prompts/2026-12-25-prompt-TOOL-dTaggedLuggage-1-fix-brief.md) | research | — |
| [2026-12-25-prompt-TOOL-dTaggedLuggage-1-fold.md](../prompts/2026-12-25-prompt-TOOL-dTaggedLuggage-1-fold.md) | research | — |
| [2026-12-25-review-TOOL-dTaggedLuggage-1-diff-review-round1.md](../reviews/2026-12-25-review-TOOL-dTaggedLuggage-1-diff-review-round1.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

`handoff.py agents --write` creates a dated `*-role-metrics.tsv` with no Serves line, so the build that
commits it reds check 21 of the memory hygiene gate. After this unit the writer states the file's
binding itself, in the comment-prefixed form the gate already reads, and the check keeps every record it
grades today.

## 2. Scope (IN)

- **S1** — `set_binding_lines(text, ids, prefix="")` is minted in `tools/roles/handoff.py`, above
  `tools/roles/handoff.py#write_agent_ledger`. It is the one place this kit's two per-build writers spell
  and re-derive a Serves and a Caused-by line. Observed by AC2 and AC3.
- **S2** — `tools/roles/handoff.py#write_role_metrics` opens the file with `# **Serves:** log <ids>` and
  `# **Caused-by:** <first id>`, the ids those `tools/roles/handoff.py#resolve_build_ledger` returns, then
  the column line and the rows. The Serves line is re-derived on every write. A file that lacks the lines
  gains them on its next write, a write that adds no row included. A `#` line is never read as a row.
  Observed by AC1 and AC2.
- **S3** — `write_agent_ledger` calls S1's function with no prefix, and every ledger it writes keeps its
  bytes. Observed by AC3.
- **S4** — Two arms hold the writer's half. Arm 30 of the render self-test, `check_metrics_file_arm`, is
  new and grades every state of §4's table. Arm 67 of the adopter self-test expects the two lines.
  Observed by AC4 for arm 67. Arm 30's red and green are the main loop's, on §7's `New arm:` line.
- **S5** — `tools/roles/README.md`, "The metrics", and `help/roles.md`, "The metrics file", say what the
  file opens with. Observed by AC5.

## 3. Non-goals (OUT)

- Check 21, `extract_graded_rows`, `RECORD_UNDATED_ARTIFACTS`, the grandfather registry and the bindings
  parse: no edit. The reader already admits the line (§4).
- An undated name for the file, or a Markdown metrics file.
- The metrics' columns, classes and counts, and the note a write returns.
- `tools/roles/handoff.py#print_agent_lines`: it still calls the writer only when a run holds a metric
  row, so a run that measured nothing leaves an older file as it is.
- The value ledger of dCalibratedLens, and the files and branch of build dRedeemedHarness.
- No kit version is minted: the lander mints it. No merge and no push without the owner's explicit ask.

### Edges

- **consumes-from** external — `tools/memory-tree/tree_lib.py#BIND_RE` and the prefix rule of TOOL-dTotalRecall-51, both landed: a comment marker may precede the Serves line, and the cause line wears the same one
- **hands-off** external — dCalibratedLens's value ledger, when it reads a metrics file, takes the column line as the first line that does not start with `#`

## 4. Design

### The shared function

```python
def set_binding_lines(text, ids, prefix=""):
    serves = "%s**Serves:** log %s" % (prefix, " ".join(ids))
    if not re.search(r"(?m)^%s\*\*Caused-by:\*\*" % re.escape(prefix), text):
        serves += "\n%s**Caused-by:** %s" % (prefix, ids[0])
    line = re.compile(r"(?m)^%s\*\*Serves:\*\*.*$" % re.escape(prefix))
    return line.sub(lambda _: serves, text, count=1) if line.search(text) else serves + "\n" + text
```

- The first Serves line is replaced where it stands. Where the text holds none, the line goes on top.
- A cause line already present is kept as it is, since a doubled key is a header the reader refuses. A
  missing one goes directly under the Serves line. This is the rule the ledger follows today
  (TOOL-dTotalRecall-36 S3), and its comment moves into this function's docstring.
- Both literals sit in one function, within the window `tools/memory-tree/record_causes.py`'s writer
  census allows between a Serves literal and its cause.

### The metrics writer

1. The file's non-blank lines are read, none where there is no file.
2. The leading lines that start with `#` are the head. The column line is the first line that does not
   start with `#`, and it must equal the tab-joined `METRIC_FIELDS`. Where that line is anything else,
   or there is none, the column line is put in at that place and every line stays.
3. A row is a line below the column line that does not start with `#`. Only a row's agent and class count
   as held. A `#` line below the column line is kept where it stands.
4. Each new row is added as today, once per agent and class.
5. The text is `set_binding_lines(head, ids, "# ")`, the column line and the body. Only the head is
   handed over, so no row can be read as a binding line.
6. The file is written when the text differs from what was read, and either the file exists or a row was
   added.

| Before the write | After it | The note |
|---|---|---|
| no file, one row | the two lines, the column line, the row | `1 row(s) added` |
| no file, no row | no file and no folder | `0 row(s) added` |
| this unit's own file, the same rows | not one byte moved | `0 row(s) added` |
| an earlier version's file, a held row | the two lines on top, every old line kept | `0 row(s) added` |
| the two lines typed by hand in this form | read as the writer's own | as the rows say |
| rows with no column line, or an empty file | the two lines and the column line on top, every row kept | as the rows say |
| the build has gained a unit, a held row | the Serves line names both, the cause line stays | `0 row(s) added` |
| a commented-out row above or below the column line | the comment kept, its agent and class not held | as the rows say |

The note's text does not change. So a write that only adds or re-derives the head reads `0 row(s)
added`, which is what an agent ledger's note already says when only its Serves line moved.

### The ledger writer

An existing ledger goes through `set_binding_lines(old, ids)`. A new one is composed as its title line, a
blank line, `set_binding_lines("", ids)`, a blank line and the `Generated by` paragraph, which are the
bytes of today. One case differs, and no tracked file is in it: a ledger whose Serves line was deleted by
hand gains both lines on top, where today it gains none.

### Why the reader needs no change

`BIND_RE` admits an optional `#`, `//` or `;` before `**Serves:**`, and `memory/HYGIENE.md`, "Record
bindings", says the marker is there so a non-markdown record can carry the line. The cutoff,
the grandfather registry and the undated exemption stay as they are, so no record leaves the check's
population. The Serves line names every
unit of the build, so the build index is re-rendered in the commit that adds the file, as it is for a
ledger.

### Arm 30, the fast one

`check_metrics_file_arm(state)` joins the calls at the end of `tools/roles/render_agents.py#run_selftest`,
the next free number after arm 29. It imports `handoff` as arms 23 and 28 do, builds
`builds/tFix/spec` and `builds/tFix/build` in a temporary directory, and calls `write_role_metrics` in
process. It needs no git and no session file. Its cases and expected bytes are those of AC2's probe, and
it spells the two lines itself and never calls `set_binding_lines`, so it shares nothing with what it
grades.

The render self-test runs by one command with no owner opt-in, which is why the writer's states live
there and not in the adopter suite. It is a kit self-test leg, so an ordinary bar still holds it; the main
loop runs the command itself.

Its docstring states what it does not check: that the memory hygiene gate accepts the lines, which is
AC1's, since a kit imports no sibling kit.

### Arm 67, the held one

Its `want` gains `"# **Serves:** log TOOL-tFix-1\n# **Caused-by:** TOOL-tFix-1\n" + ` before the
`"".join(`, on the same line, and its `rows` comment names the two lines. The suite adds no code line and
the comment block no line, since both are on shrink-only ledgers. No assertion is added, so
`FLOOR_ASSERTIONS` stays.

The suite opens with `check_suite_grant`, the owner's opt-in, and exits before any arm without it. So
the slice observed is the arm's own two Python programs, cut from the suite file as they stand: arm 9's
fixture writer, `A9_WRITE`, and arm 67's body. AC4 runs them over a scratch fixture. The grant is neither
cut nor bypassed, and the suite is not run (§8 F1).

### The two pages

- `tools/roles/README.md`: the sentence "After a header line, one tab-separated row reads" becomes: the
  file opens with `# **Serves:** log <ids>`, re-derived on every write, and `# **Caused-by:** <first id>`,
  then the column line, then the rows. Add that a `#` line is never a row, that a file without the two
  lines gains them on its next write, and that the build index is re-rendered with the file.
- `help/roles.md`: two sentences. The file opens with two `#` lines naming the units it serves, which the
  memory check reads, so commit it as written. Skip those two lines when you open it in a spreadsheet.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `set_binding_lines` | function, `handoff.py` | `py.function`, OK |
| `check_metrics_file_arm` | function, `render_agents.py` | `py.function`, OK |

### Migration

The map's symbol list is regenerated by `python tools/codebase-map/gen_map.py --write` in the unit's commit.
Nothing is migrated by hand. A file an earlier version wrote gains the lines on its next `--write` that holds a metric
row. No metrics file is tracked at base.

### Files touched (estimate)

- `tools/roles/handoff.py`
- `tools/roles/render_agents.py`
- `tools/roles/adopt-roles.test.sh`
- `tools/roles/README.md`
- `help/roles.md`
- `memory/map/generated/symbols.json` (regenerated: the two added functions stale it)
- `memory/builds/dTaggedLuggage/README.md` (the index generator's regions)
- `memory/builds/dTaggedLuggage/spec/2026-12-25-spec-TOOL-dTaggedLuggage-1.md` (its rendered `gen:spec-records` region alone)
- `memory/LIVE.md` (the index generator's live view)

The unit's acceptance ledger and seen-red record are added under the build's `build/` folder. No path
here is in the kickoff manifest's `watch:` line, so no re-stamp is owed.

### Bug classes

- `two-answers-to-one-question` — two writers spelling one binding rule is what S1 removes; a second copy in either brings it back
- `front-matter-key-matched-over-the-whole-file` — the binding pattern must read the head alone, never a row
- `consumer-armed-against-a-stub-of-its-producer` — both arms grade the writer's bytes and neither runs the gate, so AC1 joins the real pair
- `staged-break-runs-stale-bytecode` — each probe swaps one `handoff.py` for another, so each runs with `-B`

### Alternatives rejected

- **Exempt the name in check 21.** It narrows the check for a file that can carry the line.
- **A function that only renders the pair.** Each writer would then keep its own replace-or-insert rule,
  the half that can drift.
- **Find the column line by scanning for its text.** A row above it would be dropped or read as head.
- **Say "header added" in the note.** The brief keeps the note, and a caller that reads the count is
  unaffected.

## 5. Production-readiness checklist

- security — No new write path or input. The ids come from the build's own spec titles through the
  existing pattern, and a cell's tabs and line breaks are folded as today.
- perf / scale — One pass over a file already read whole. No process is started.
- error / empty / loading states — No build, no folder and no specced id still write nothing and say why.
  Two metrics files in one build still refuse. An empty file is completed (AC2).
- observability — The note is unchanged; the diff shows the head.
- risks — A metrics file whose Serves line is typed with no `# ` or another spacing is not recognised and
  gains a second line above it. The known hand-typed file uses the writer's form. A Serves line typed with
  another kind is set back to `log`.
- testing — AC1 to AC4 by probe; arm 30 red and green by its own command; the adopter self-test whole only
  on the owner's typed `slow suites:`, else named owed.
- migration — As §4 says.
- user docs — `help/roles.md` (S5).

## 6. Acceptance criteria

- **AC1** — When the probe below runs from the repository root, its `base` reading names the metrics file,
  its `unit` reading names nothing, and its `note` reading names the Markdown note alone, over the rows
  `gen_build_index.py --print-bindings` prints, which are check 21's only input. With `READ=check` it
  runs `check-memory-hygiene.sh --only 21` on the same three trees and prints `base rc 1`, `unit rc 0` and
  `note rc 1`, naming the same paths. `git status --porcelain` in the worktree reads the same before and
  after.
  Red when: the writer's lines are not the form the reader binds, or the note's record stops being graded.
  cost: about a minute for each reading (PINNED, measured 2026-12-25), for the clone and three parses.
  permission: a builder's gate list does not hold memory hygiene, so it takes the first reading and the
  main loop takes `READ=check`.

  ```sh
  R=$(git rev-parse --show-toplevel); T=$(mktemp -d); B=memory/builds/dUncutBrief/build
  mkdir "$T/base" && git -C "$R" archive 0561beeb tools | tar -x -C "$T/base"
  git clone -q --shared "$R" "$T/clone" && cd "$T/clone" || exit 2
  put() { rm -f $B/*-role-metrics.tsv; python -B -c 'import pathlib, sys
  sys.path.insert(0, sys.argv[1])
  import handoff
  handoff.write_role_metrics(pathlib.Path(".").resolve(), "memory", "dUncutBrief", [("gov-builder", "-", "-", "a1", "state", 3)])' "$1" || exit 2; }
  grade() { git add memory; case ${READ:-bindings} in
    check) bash tools/memory-tree/check-memory-hygiene.sh --only 21 2>/dev/null; echo "$1 rc $?" ;;
    *) echo "$1:"; python tools/memory-tree/gen_build_index.py --print-bindings | grep '^A' ;; esac; }
  put "$T/base/tools/roles"; grade base
  put "$R/tools/roles"; grade unit
  printf '# A note\n\nNo binding.\n' > $B/2026-12-25-build-TOOL-dUncutBrief-1-note.md; grade note
  cd "$R" && rm -rf "$T"
  ```

- **AC2** — When the probe below runs from the repository root with `python -B`, it prints `ok []`. Its
  eight cases are the states of §4's table, each compared on the file's exact bytes and the note's count.
  Red when: a line is missing, doubled or misplaced, a held row is added twice, a `#` line is read as a
  row, a rerun moves a byte, or a write with no row creates a file. At base it prints `red ['fresh',
  'older', 'no-columns', 'empty', 'grown', 'aside']`; `rerun` and `no-row` pass there and hold what must
  not change.

  ```sh
  python -B - <<'PROBE'
  import pathlib, sys, tempfile
  sys.path.insert(0, "tools/roles")
  import handoff
  serves, cause = "# **Serves:** log TOOL-tFix-1", "# **Caused-by:** TOOL-tFix-1"
  head, cols = serves + "\n" + cause + "\n", "\t".join(handoff.METRIC_FIELDS) + "\n"
  one, two = ("gov-builder", "-", "-", "a1", "state", 3), ("gov-builder", "-", "-", "a2", "state", 5)
  r1, r2 = ("\t".join(map(str, r)) + "\n" for r in (one, two))
  aside = "# gov-builder\t-\t-\ta1\tstate\t9\n"
  bad = []
  def run(case, before, rows, want, added, ids=(1,)):
      with tempfile.TemporaryDirectory() as tmp:
          root = pathlib.Path(tmp).resolve()
          spec, build = root / "memory/builds/tFix/spec", root / "memory/builds/tFix/build"
          spec.mkdir(parents=True)
          for n in ids:
              (spec / ("%d.md" % n)).write_text("# TOOL-tFix-%d — t\n" % n, encoding="utf-8")
          if before is not None:
              build.mkdir()
              (build / "2026-01-01-build-TOOL-tFix-1-role-metrics.tsv").write_bytes(before.encode())
          note = handoff.write_role_metrics(root, "memory", "tFix", rows)
          got = [p.read_bytes().decode() for p in build.glob("*")]
          if got != ([] if want is None else [want]) or not note.endswith("-role-metrics.tsv: %d row(s) added" % added):
              bad.append((case, got, note))
  run("fresh", None, [one], head + cols + r1, 1)
  run("rerun", head + cols + r1, [one], head + cols + r1, 0)
  run("older", cols + r1, [one], head + cols + r1, 0)
  run("no-columns", r1, [two], head + cols + r1 + r2, 1)
  run("empty", "", [one], head + cols + r1, 1)
  run("grown", head + cols + r1, [one], serves + " TOOL-tFix-2\n" + cause + "\n" + cols + r1, 0, (1, 2))
  run("aside", head + aside + cols + aside, [one], head + aside + cols + aside + r1, 1)
  run("no-row", None, [], None, 0)
  print("red" if bad else "ok", [case for case, *_ in bad])
  for row in bad:
      print(*row, sep="\n  ")
  PROBE
  ```

- **AC3** — When the probe below runs with `python -B`, it prints `ok`, the number of ledgers compared, `[]`
  and `True`: the writer of 0561beeb and this one give the same bytes and the same note for a new ledger
  and for each tracked `*-agent-ledger.md`, each with one line added and a Serves line re-derived.
  Red when: the shared function moves a ledger's byte, or is not there. At base it prints `red`, with
  `False` last.
  figure: the count is DERIVED, the tracked ledgers plus the new one.

  ```sh
  python -B - <<'PROBE'
  import pathlib, subprocess, sys, tempfile, types
  sys.path.insert(0, "tools/roles")
  import handoff
  base = types.ModuleType("base_handoff")
  base.__file__ = handoff.__file__
  code = subprocess.run(["git", "show", "0561beeb:tools/roles/handoff.py"], capture_output=True, check=True).stdout
  exec(compile(code, "base_handoff", "exec"), base.__dict__)
  held = subprocess.run(["git", "ls-files", "memory/builds/*-agent-ledger.md"], capture_output=True, text=True, check=True)
  texts = [None] + [pathlib.Path(p).read_bytes() for p in held.stdout.split()]
  line, bad = "- agent gov-builder — planted · run a1", []
  for at, text in enumerate(texts):
      got = []
      for mod in (base, handoff):
          with tempfile.TemporaryDirectory() as tmp:
              root = pathlib.Path(tmp).resolve()
              spec, build = root / "memory/builds/tFix/spec", root / "memory/builds/tFix/build"
              spec.mkdir(parents=True)
              for n in (1, 2):
                  (spec / ("%d.md" % n)).write_text("# TOOL-tFix-%d — t\n" % n, encoding="utf-8")
              if text is not None:
                  build.mkdir()
                  (build / "2026-01-01-build-TOOL-tFix-1-agent-ledger.md").write_bytes(text)
              note = mod.write_agent_ledger(root, "memory", "tFix", [line]).rsplit(": ", 1)[1]
              got.append((note, [p.read_bytes() for p in build.glob("*")]))
      bad += [] if got[0] == got[1] and got[0][1] else [at]
  shared = hasattr(handoff, "set_binding_lines")
  print("red" if bad or len(texts) < 2 or not shared else "ok", len(texts), bad, shared)
  PROBE
  ```

- **AC4** — When the probe below runs with `python -B`, it prints `held 1`, `rows 1`, `two 1` and
  `unread 1`: arm 67's own body over arm 9's own fixture, both read from the suite file. With `WRITER` set
  to a copy of the writer of 0561beeb it prints `rows 0` and the other three at 1.
  Red when: arm 67 still expects the bytes of the old writer, or the new writer's file differs from it.

  ```sh
  python -B - "${SUITE:-tools/roles/adopt-roles.test.sh}" "${WRITER:-tools/roles/handoff.py}" <<'PROBE'
  import pathlib, re, shutil, subprocess, sys, tempfile
  suite, writer = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"), pathlib.Path(sys.argv[2])
  plant = re.search(r"(?ms)^A9_WRITE='(.*?)'$", suite).group(1)
  arm = re.search(r"(?ms)^A67=\$\(\"\$PY\" -B -c '(.*?)' \"\$FX\"", suite).group(1)
  with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
      fx, sess = pathlib.Path(tmp) / "fx", pathlib.Path(tmp) / "s/projects/p/67676767-6767-4767-8767-676767676767.jsonl"
      fx.mkdir()
      tree = subprocess.run(["git", "archive", "HEAD", "AGENTS.md", ".memory-tree.conf", ".claude/roles.json", "tools/roles",
                             "tools/loop", "tools/memory-tree", "tools/playbook/layers.toml"], capture_output=True, check=True)
      subprocess.run(["tar", "-x", "-C", str(fx)], input=tree.stdout, check=True)
      subprocess.run(["git", "init", "-q", str(fx)], check=True)
      shutil.copy(writer, fx / "tools/roles/handoff.py")
      hrel = "memory/builds/tFix/prompts/2026-10-13-prompt-TOOL-tFix-1-1-builder.md"
      subprocess.run([sys.executable, "-B", "-c", plant, str(fx), str(sess), hrel], check=True)
      sys.exit(subprocess.run([sys.executable, "-B", "-c", arm, str(fx), str(fx / "tools/roles"), str(sess), hrel, "memory"]).returncode)
  PROBE
  ```

- **AC5** — When `grep -n 'Serves' tools/roles/README.md help/roles.md` runs, a hit in each file sits in the
  metrics paragraph §4 names, and both say that the file opens with the lines and is committed as written.
  Red when: either page still describes a file whose first line is the column line.

## 7. Gates

`roles catalogue` · `roles render wiring` · `roles render selftest` · `spec tokens (a spec's own names resolve)` · `writing practice (records and units)` · `memory hygiene` · `lexicon naming predicates` · `record causes (causes and orphans over the legacy population)` · `codebase-map coverage + freshness` · `code record` · `portability (shell lines only shrink)` · `docs` · `spawn-guard self-test` · `answered-calls self-test` · `unattended-build self-test` · `policy fixtures` · `recall floor` · `recall floor arms` · `roles adopter self-test`

The full bar runs once, at the push boundary. `roles adopter self-test` runs only on the owner's typed
`slow suites:`, else it is named owed. `spawn-guard self-test`, `answered-calls self-test`,
`unattended-build self-test` and `policy fixtures` are named because their guards hold
`tools/roles/handoff.py`; none of them reads the metrics file.

New arm: tools/roles/render_agents.py · covers AC2 · the self-test in a scratch clone at the unit with `handoff.py` put back to 0561beeb, where the six cases AC2 names fail; green with the unit's writer · none
New arm: tools/roles/adopt-roles.test.sh · covers AC4 · arm 67 as changed, its two programs run by AC4's probe with the writer of 0561beeb, where `rows` prints 0; green with the unit's writer · none, no assertion is added

## 8. Open questions

- **F1 — How is arm 67 observed, when its suite opens with the owner's grant?** The brief says by a slice,
  the suite's prologue plus the arm. The prologue holds `check_suite_grant`, which exits an agent's run
  with no typed `slow suites:`.
  - (a) Run the arm's own programs, cut from the suite file, over a scratch fixture, as AC4 does. It
    grades the arm's own text red and green, and leaves the whole suite named owed.
  - (b) Run the prologue plus the arm only once the owner has typed the opt-in, and name it owed until then.
  - Not admitted: a slice with the grant cut out, which takes away a guard the owner holds.
    TOOL-dGradedGrowth-5 F1 refused it for that reason.

  Recommendation: (a). It observes the arm now and needs nothing from the owner.
  RESOLVED (agent, 2026-12-25): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-25 · initial draft.
- rev-2 · 2026-12-25 · §4 Files touched (estimate) · folds `2026-12-25-build-TOOL-dTaggedLuggage-1-deviation-1`
  by the fold record `2026-12-25-prompt-TOOL-dTaggedLuggage-1-fold`: the list gains the two rendered files
  the build also moved, this spec's records region and the live view. No scope item, criterion or fork moves.

## 10. Reuse audit

No reuse scout record names this unit. The seam is `tools/roles/handoff.py#write_agent_ledger`, which
already writes and re-derives the pair with no prefix over the ids of
`tools/roles/handoff.py#resolve_build_ledger`, which both writers call. S1 lifts that rule out rather than
copying it. On the reader's side the seam is `tools/memory-tree/tree_lib.py#BIND_RE`, unchanged. No existing
seam fits a shared call across the two kits, since a kit imports no sibling kit, so the form is held by
AC1's join. Prior records: TOOL-dFurnishedOrders-10 S5 (the file), TOOL-dTotalRecall-36 S3 (the ledger's
cause line), TOOL-dTotalRecall-51 (the prefix), TOOL-aRepatriatedFork-10 S3 (the undated exemption).

The design was tried in a scratch clone on 2026-12-25, outside this worktree: AC1 in both readings, AC2,
AC3 and AC4 gave the red named above on the writer of 0561beeb and the green on §4's function.

Recall terms used: `python tools/memory-recall/query.py "how does a non-markdown build record such as the role metrics tsv carry its Serves line for check 21" --terms "role-metrics write_role_metrics agent-ledger Serves BIND_RE comment-prefix check-21 bindings undated-artifact tsv Caused-by"`
