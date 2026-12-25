# TOOL-dBridgedDrive-1 — a path spelled relative to a root answers when the two sit on different drives

**Status:** CLOSED · rev-3 · 2026-12-25 · node d · Tier-2 · base 0561beeb0b · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-25-build-TOOL-dBridgedDrive-1-1-acceptance-ledger.md](../build/2026-12-25-build-TOOL-dBridgedDrive-1-1-acceptance-ledger.md) | log | — |
| [2026-12-25-build-TOOL-dBridgedDrive-1-agent-ledger.md](../build/2026-12-25-build-TOOL-dBridgedDrive-1-agent-ledger.md) | log | — |
| [2026-12-25-build-TOOL-dBridgedDrive-1-deviation-1.md](../build/2026-12-25-build-TOOL-dBridgedDrive-1-deviation-1.md) | deviation | — |
| [2026-12-25-build-TOOL-dBridgedDrive-1-deviation-2.md](../build/2026-12-25-build-TOOL-dBridgedDrive-1-deviation-2.md) | deviation | — |
| [2026-12-25-build-TOOL-dBridgedDrive-1-deviation-3.md](../build/2026-12-25-build-TOOL-dBridgedDrive-1-deviation-3.md) | deviation | — |
| [2026-12-25-build-TOOL-dBridgedDrive-1-deviation-4.md](../build/2026-12-25-build-TOOL-dBridgedDrive-1-deviation-4.md) | deviation | — |
| [2026-12-25-build-TOOL-dBridgedDrive-1-red-fix-1.md](../build/2026-12-25-build-TOOL-dBridgedDrive-1-red-fix-1.md) | red-fix | — |
| [2026-12-25-build-TOOL-dBridgedDrive-1-role-metrics.tsv](../build/2026-12-25-build-TOOL-dBridgedDrive-1-role-metrics.tsv) | journal | — |
| [2026-12-25-build-TOOL-dBridgedDrive-1-widen-1.md](../build/2026-12-25-build-TOOL-dBridgedDrive-1-widen-1.md) | widen | — |
| [2026-12-25-build-TOOL-dBridgedDrive-1-widen-2.md](../build/2026-12-25-build-TOOL-dBridgedDrive-1-widen-2.md) | widen | — |
| [2026-12-25-prompt-TOOL-dBridgedDrive-1-1-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-dBridgedDrive-1-1-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dBridgedDrive-1-2-spec-writer.md](../prompts/2026-12-25-prompt-TOOL-dBridgedDrive-1-2-spec-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dBridgedDrive-1-3-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-dBridgedDrive-1-3-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dBridgedDrive-1-4-builder.md](../prompts/2026-12-25-prompt-TOOL-dBridgedDrive-1-4-builder.md) | log | — |
| [2026-12-25-prompt-TOOL-dBridgedDrive-1-5-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-dBridgedDrive-1-5-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dBridgedDrive-1-6-builder.md](../prompts/2026-12-25-prompt-TOOL-dBridgedDrive-1-6-builder.md) | log | — |
| [2026-12-25-prompt-TOOL-dBridgedDrive-1-7-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-dBridgedDrive-1-7-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dBridgedDrive-1-8-spec-writer.md](../prompts/2026-12-25-prompt-TOOL-dBridgedDrive-1-8-spec-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-dBridgedDrive-1-brief.md](../prompts/2026-12-25-prompt-TOOL-dBridgedDrive-1-brief.md) | research | — |
| [2026-12-25-prompt-TOOL-dBridgedDrive-1-fix-round1.md](../prompts/2026-12-25-prompt-TOOL-dBridgedDrive-1-fix-round1.md) | research | — |
| [2026-12-25-prompt-TOOL-dBridgedDrive-1-fix-round2.md](../prompts/2026-12-25-prompt-TOOL-dBridgedDrive-1-fix-round2.md) | research | — |
| [2026-12-25-review-TOOL-dBridgedDrive-1-diff-review-round1.md](../reviews/2026-12-25-review-TOOL-dBridgedDrive-1-diff-review-round1.md) | diff-review | — |
| [2026-12-25-review-TOOL-dBridgedDrive-1-diff-review-round2.md](../reviews/2026-12-25-review-TOOL-dBridgedDrive-1-diff-review-round2.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

Every `os.path.relpath` call under `tools/` that can meet two Windows drives answers instead of raising,
through one carried block, and a check reds the next bare call. Today such a call ends in
`ValueError: path is on mount 'C:', start on mount 'D:'`, which fails four cases of `spend.py --fixture` on
node d for a reason that is not theirs.

## 2. Scope (IN)

- **S1** — A new file `tools/lib/rel_path.py` holds the canonical block `derive_rel_path`: the relative path,
  or the absolute one where none exists. Observed by AC2.
- **S2** — Seven files carry the block byte-identical, and `PARITY_ROWS` in
  `tools/lib/resolve-python.test.sh` gains its row. Observed by AC5.
- **S3** — `tools/playbook/tag_index.py#derive_context` takes the block, so `kit` and `registry` hold the
  absolute path across drives. Observed by AC1 and AC3.
- **S4** — The other calls that section 4 grades `two drives` take the block. Observed by AC3 and AC4.
- **S5** — Eight callers refuse or skip a path outside their root, where outside is absolute or `..`-led.
  Observed by AC3, AC6 and AC7, and for `scan_bare_calls` by part 2u of the suite alone.
- **S6** — The calls that section 4 grades `one root` keep their bare call and carry the line marker
  `gov:one-root — <reason>`, registered in `tools/memory-tree/marker-words.toml`. Observed by AC4 and AC8.
- **S7** — `rel_path.py --census` names every bare call by file and line, and exits 1 on any. The suite
  `tools/lib/resolve-python.test.sh` runs it over planted files alone. Observed by AC4.
- **S8** — `help/tags.md` says what `--gc` and `--parse` do for a kit or a file outside the repository.
  Observed by AC9.
- **S9** — A new leg, `portability (a relative path across drives)`, runs the census over the tree on every
  bar. It is the one home of that run. Observed by AC10 and AC11.

## 3. Non-goals (OUT)

- The calls that already sit in a `try` catching `ValueError`. They answer today and stay as they are, the
  ones whose answer equals the block's included.
- `posixpath.relpath`, which has no drives, and `Path.relative_to`, which raises on any path outside its root.
- The cap case of `spend.py --fixture`, which build `dWaggedTail` fixes.
- Anything under `tools/unattended/`, and landing on main.
- The one site `region.py --census` prints at the base, in `tools/memory-tree/gen_build_index.py`. It reds an
  arm of the held resolver suite, and it stood there before this build.
- Making a kit reached through a junction to another drive work as an installed kit. Its callers answer or
  refuse by name, as they do for a junction on the same drive.

### Edges

- **hands-off** external — the cap case of `spend.py --fixture`, to build `dWaggedTail`.

## 4. Design

### When two paths can meet two drives

A probe on node d decided the rule. A junction on `D:` was pointed at this `C:` worktree, and
`git rev-parse --show-toplevel` run inside it answered the `C:` path, while Python's `os.path.abspath`
kept the `D:` one. So `gov_tag.py show`, `next.py --check-commands` and `region.py --census`, started
through the junction, each ended in the mount error. `tools/lib/resolve_kit_dir.py#resolve_kit_dir`
keeps the junction's spelling on purpose, so that install shape is a supported one.

Two paths share a root **by construction** only in one of these cases:

1. One is cut from the other by path arithmetic in the same code: a walk up its ancestors, an `os.walk`,
   a glob, or a join of a relative name under it.
2. Both are repo-relative names.
3. The start is git's top level, asked from the path's own directory after `resolve()`. Both sides are then
   physical paths. `render_playbook.py --reference --check`, started through the junction, did not raise.

Any other pair can meet two drives: one side comes from the working directory, a command-line argument, an
environment variable, a text field, or an unresolved `__file__` beside git's answer.

### The block

The name is `derive_rel_path`. `python tools/lexicon/lexicon.py --suggest derive_rel_path --as py.function`
answers OK. Its home is `tools/lib/rel_path.py`, in the shape of `tools/lib/resolve_prefix_token.py`:

```python
# >>> derive_rel_path -- canonical copy: rel_path.py in the gov lib dir (byte-identical; gated)
def derive_rel_path(path, root):
    """<path> relative to <root>, joined with "/"; the absolute path where no relative one exists, as
    between two Windows drives.

    An answer that is absolute, or whose first segment is "..", names nothing under <root>: a caller that
    keeps only the paths under it tests both.
    """
    import os
    try:
        rel = os.path.relpath(path, root)
    except ValueError:
        rel = os.path.abspath(path)
    return rel.replace(os.sep, "/")
# <<< derive_rel_path
```

It carries no single quote, because the shell carrier holds it inside a single-quoted `-c` program. It
imports `os` itself, because `launch.py` does not. The absolute form is what three guarded callers already
answer: `derive_seed_prefix`, `render_seed_command` and `check_ledger_rows`.

### Carriers

One copy per kit; the kit's other modules import it.

| Kit | File that carries it | Who reaches it, and how |
|---|---|---|
| playbook | `tools/playbook/tag_index.py` | `gov_tag.py` and `edge_grammar.py` as `ti.derive_rel_path`; `render_playbook.py` imports it inside each function, as it does `resolve_prefix_token` |
| memory-tree | `tools/memory-tree/tree_lib.py` | `annotations.py` as `tree_lib.derive_rel_path`; `convert_registry.py` by import |
| loop | `tools/loop/loop_lib.py` | `stage_coverage.py`, on its `from loop_lib import` line |
| roles | `tools/roles/roles_lib.py` | `render_agents.py` and `handoff.py` as `lib.derive_rel_path` |
| run-gates | `tools/run-gates/pass_legs.py` | `leg_factory.py` through `load_pass_legs()`; `measure_legs.py` by an import inside `derive_kit_rel` |
| runtime | `tools/runtime/launch.py` | `next.py` as `launch.derive_rel_path` |
| drift-audit | `tools/drift-audit/adopt-drift-audit.sh` | its own `-c` program |

`pass_legs.py` carries the run-gates copy because the fixtures of `run-gates.test.sh` that run
`pass_shell.py` copy it and not `regen.py`. The import in `measure_legs.py` stays inside the function, since
one fixture copies that file without `pass_legs.py`.

`tools/lib/region.py` imports the canonical inside `scan_census`. The region-census part of the
suite copies `region.py` alone into a scratch tree, so it copies `rel_path.py` beside it from this unit on.

### The verdicts

The population is the search of 2026-12-25 over the 506 tracked `*.py` and `*.sh` files outside `memory/`
(PINNED at `0561beeb0b`; `rel_path.py --census` derives it again). It finds 65 lines that call `relpath`: 21
guarded, 1 a line the suite plants, and the 43 below. `two drives` takes the block. `one root` takes the marker.

| Call | Where its callers take the two paths | Verdict | Answer when the path is absolute |
|---|---|---|---|
| `tools/playbook/tag_index.py#derive_context`, both calls | registry: the kit's own directory, or a caller's; root: the repository read | two drives | `kit` and `registry` absolute; no kit file of that tree matches, as for a `..` path today; the conf key names the kit path |
| `tools/playbook/gov_tag.py#derive_kit_rel` | unresolved `__file__`; git's top level | two drives | absolute, and every `root / kit_rel` join still opens the kit's file; `run_gc` refuses |
| `tools/playbook/edge_grammar.py#resolve_site_root` | the `--parse` argument; git's top level | two drives | refused with `EdgeError` |
| `tools/playbook/render_playbook.py#write_charter_lock` | `--charter`, which may be absolute; `--target` | two drives | the lock row names the absolute path |
| `tools/playbook/render_playbook.py#check_charter_budget` | the same two | two drives | the load point is named absolute, with no cap declared |
| `tools/playbook/render_playbook.py#render_charter_envelope` | the same two | two drives | no registry row matches, so the text is unchanged |
| `tools/memory-tree/annotations.py#read_command_paths` | a word of the shell command; the root | two drives | skipped: the path is not under the root |
| `tools/memory-tree/convert_registry.py#main` | `--home` on the working directory; git's top level | two drives | refused, nothing written |
| `tools/loop/stage_coverage.py#read_stage_parts` | unresolved `__file__`; the map root, which `CODEBASE_MAP_ROOT` may set | two drives | the prefix is absolute, so a hook claim that spells `{prefix}` prints as stale |
| `tools/roles/render_agents.py#load_catalogue` | the `CHARTER` value, which may be absolute; the tree rendered into | two drives | the document is named absolute |
| `tools/roles/render_agents.py#derive_harness_paths` | git's top level of the kit; git's top level of the working directory | two drives | the harness is listed absolute |
| `tools/roles/render_agents.py#scan_misplaced_harnesses` | the same two | two drives | each found file is named absolute |
| `tools/roles/render_agents.py#resolve_gate_manifest` | the same two | two drives | the manifest is named absolute |
| `tools/roles/render_agents.py#derive_effort_index` | the same two | two drives | the key is absolute, equal to the one `derive_harness_paths` lists |
| `tools/roles/render_agents.py#run_mode` | the same two | two drives | the printed remedy names the absolute script |
| `tools/roles/handoff.py#print_agent_lines` | the `path=` field of a handoff's marker, any text; the root | two drives | the ledger line links the absolute path |
| `tools/run-gates/leg_factory.py#run_conform_adopter` | unresolved `__file__`; a root its self-test makes in the temp folder | two drives | the tool root is absolute, so git lists no descriptor or refuses |
| `tools/run-gates/measure_legs.py#derive_kit_rel` | unresolved `__file__`; git's top level of the working directory | two drives | the absolute kit directory, which its docstring already promises |
| `tools/run-gates/pass_legs.py#derive_scope_root` | the resolved kit; the working directory | two drives | absolute, and each entry script still opens |
| `tools/runtime/next.py#run_check_commands` | unresolved `__file__`; git's top level of the working directory | two drives | refused: this kit sits in no repository at the working directory |
| `tools/lib/region.py#scan_census` | unresolved `__file__`; git's top level of the working directory | two drives | refused, exit 2 |
| `tools/drift-audit/adopt-drift-audit.sh`, the `KIT_REL` line | the shell's `pwd`; git's top level | two drives | refused, exit 2, nothing rendered |
| `tools/branch-reconcile/branch_reconcile.py#build_rows` | taken only when `check_under` finds one path a prefix of the other | one root | — |
| `tools/govkit/shims.py`, the text `PY_VERB_NAMES` | a walk up from the script's directory | one root | — |
| `tools/memory-tree/gen_build_index.py#run_shim_new_build_to_record` | rendered from that text | one root | — |
| `tools/memory-tree/gen_build_index.py#run_shim_new_spec_to_record` | rendered from that text | one root | — |
| `tools/memory-tree/gen_build_index.py#render_spec_records` | two repo-relative names | one root | — |
| `tools/memory-tree/migrate_backlog.py#build_plan` | `collect` joins each unit's path onto the same root | one root | — |
| `tools/memory-tree/migrate_backlog.py#read_target_specs` | the same | one root | — |
| `tools/memory-tree/record_kinds.py#check_serves_aliases` | `resolve_kit_dir` started from the root's own absolute path | one root | — |
| `tools/memory-tree/record_kinds.py#read_chain_rows` | the same | one root | — |
| `tools/memory-tree/row_grammar.py#cmd_selftest` | a walk up from the kit directory | one root | — |
| `tools/memory-tree/door_fixture.py#check_namespace_coverage` | the resolved kit and its siblings; git's top level of that directory | one root | — |
| `tools/playbook/positional.py#read_list_registration` | every caller joins the list's path onto the root it passes | one root | — |
| `tools/playbook/render_playbook.py#read_message_sections` | `resolve_tree_engine_dir` joins it onto the target | one root | — |
| `tools/playbook/render_playbook.py#render_reference_pages` | the resolved engine; git's top level of that directory | one root | — |
| `tools/process-monitor/tether.py#read_script` | a walk up from the script | one root | — |
| `tools/run-gates/measure_legs.py#test_write_atomic_temp` | an `os.walk` of the kit directory | one root | — |
| `tools/run-gates/measure_legs.py#test_fixtures_withheld` | an `os.walk` of a folder under it | one root | — |
| `tools/run-gates/product_tests.py#derive_tool_rel` | its one reached caller, `run_check`, passes the walk up from the kit | one root | — |
| `tools/run-gates/regen.py#main` | a walk up from the kit directory | one root | — |
| `tools/runtime/lifecycle.py#run_snapshot` | a glob under the repository | one root | — |

Three verdicts differ from the brief's first reading: `positional.py`, `read_message_sections` and
`product_tests.py` have no caller that brings a second root.

The tag index's conf key holds the kit path beside `MEMORY_ROOT` and `CHARTER`. `derive_conf_key` of
`tag_index.py` takes it as `derive_context` spells it, relative or absolute, and `read_live_versions` passes the
kit path of `--gc` for each worktree. So the rows a kit outside the repository builds are served to that kit
alone, and the `--gc` of a kit inside collects them. Without it, an index such a kit built would be served to
every worktree as complete. The `outside-kit` plant of `gov_tag.py --fixture` holds this.

### The callers that test for outside

Seven are Python. Each tests one thing: the answer is absolute, or its first segment is `..`. In Python that is
`os.path.isabs(rel) or rel.split("/")[0] == ".."`.

| Caller | What it does with a path outside | On one drive today |
|---|---|---|
| `read_command_paths` | skips the word | skips it already |
| `run_check_commands` | its present refusal, exit 2 | refuses already |
| `run_gc` | raises `TagError`, before the index is opened, naming the kit path; nothing is collected | finds no registry, or refuses |
| `scan_census` | raises `OSError`, which `main` prints, exit 2 | git refuses the pathspec, exit 2 |
| `convert_registry.py#main` | raises `Refusal`, exit 1 | takes the outside home and may write it |
| `resolve_site_root` | raises `EdgeError`, exit 2 | prints `edges: green · 0 edge(s)` over a file it never matched |
| `scan_bare_calls` | over the tree, raises `OSError` where its own directory is outside the root; `main` prints it, exit 2 | new with this unit; through a junction it refuses there too |

`run_gc` must refuse. It joins the kit path onto every worktree, and an absolute path joined that way is
the same file each time. Every other worktree's versions would then read as dead and be deleted.

`scan_bare_calls` must refuse, since from outside the root it cannot name the suite it leaves out, and that
suite's planted lines would read as hits on a clean tree. Over named files it makes no such test.

The last is the shell caller. It replaces the `KIT_REL` line and the empty-value test under it with:

```bash
KIT_REL="$("$DA_PY" -c '
import sys
<the block>
print(derive_rel_path(sys.argv[1], sys.argv[2]))
' "$KIT_DIR" "$ROOT")"
case "$KIT_REL" in
  '' | .. | ../* | /* | [A-Za-z]:*) echo "drift-audit: the kit path '$KIT_REL' is not under $ROOT — refusing to render a Skill whose commands name it"; exit 2 ;;
esac
```

### The ban

`python tools/lib/rel_path.py --census [<file>...]` reads the tracked `*.py` and `*.sh` files outside
`memory/`, or the files named. It leaves out `tools/lib/resolve-python*`, as that suite's own bans do,
since it plants the banned line. A line that calls `relpath(` under any name but `posixpath` is a
hit, code held in a string included. Four things clear it, and each shows in the source being read:

- it is a comment line;
- it sits inside a `derive_rel_path` block, read through `scan_regions` of `region.py`, whose text between the
  markers, CR stripped, equals the block of `rel_path.py` itself;
- in a Python file, it sits in the body of a `try` with a handler for `ValueError`, `Exception` or everything;
- it carries `gov:one-root — <reason>`, with a reason that is not empty.

A call in any other marked block is a hit that says the block is not the canonical text, whatever else would
clear it.

A hit prints `<file>:<line>: <text>` and the exit is 1. A clean run exits 0 with one line that counts the
files, the guarded calls, the marked ones and those in the block. A run that reads no file, or finds no call at
all, exits 2, and so does a run over the tree where the module's own directory is outside the root.

The marker is how the ban tells the two kinds apart. It is an author's claim with its reason beside the
call, the form `gov:literal-python` already has in the resolver suite. A list kept beside the ban would be a
second source that drifts from the calls.

**What it does not check**, and the file's docstring says so: whether the block of `rel_path.py` itself is right,
which the table of AC2 grades; whether a marker's reason is true; what a
handler does with the error; a `try` in a calling function; a function defined inside a `try` and called
outside it; a call through an alias, such as `rp = os.path.relpath`; an inline script in a file of another
type; and whether a caller reads an absolute answer as outside.

### The leg

The resolver suite is a held leg, `subject = "kit"`, which no ordinary bar and no `GATE_FULL` bar runs. A ban
that ran over the tree only there would never run at a landing. So the run over the tree is a leg of its own,
and the suite keeps the planted cases, which prove that the ban can red.

The declaration goes into `tools/govkit/registry.toml`, after the row `portability (a bare shell name launched)`:

```toml
[[exempt_leg]]
name = "portability (a relative path across drives)"
why = "it runs the `--census` verb of the relative-path module, which lives in gov's `<prefix>/lib/` and ships nothing. It grades every call against the `derive_rel_path` block gov's kits carry and the `one-root` marker gov's calls carry; an adopter's own code need use neither, so a shipped leg would red every adopter that calls `relpath`. TOOL-dBridgedDrive-1 S9."
tag = "leg.gov.portability-a-relative-path-across-drives"
tests = ["feature.gate-lint"]
purpose = "catches a relative path that raises across two drives"
argv = ["python3", "{prefix}/lib/rel_path.py", "--census"]
chunk = "product"
subject = "repo"
ceiling = 300
pack = "portability"
enforces = ["practice.portable.paths"]
stage = ["step.test"]
```

It carries no guard. The census reads every tracked `*.py` and `*.sh` outside `memory/`, the hooks and skills
included, so no guard narrower than the tree would be true. The read is cheap: a probe that read those files and
parsed the ones spelling `relpath(` took 1.1 s on node d (PINNED 2026-12-25). The ceiling is the one its pack's other gov-only legs declare, a bound on a hang
and no cost verdict. The tag is what `derive_leg_tag` in `tools/run-gates/leg_factory.py` answers for the name.

What a new leg owes, each with what grades it:

| Owed | Written by | Graded by |
|---|---|---|
| the declaration above | hand | `leg_factory.py --conform`: name, subject, ceiling, purpose, `enforces` |
| the row in `tools/gate-legs.json` | `python tools/run-gates/leg_factory.py --write` | the same, its `fresh` arm |
| the row `repo`, `product` in `tools/govkit/subject-pins.tsv` | `python tools/govkit/govkit.py selfcheck --write` | the deployer's selfcheck, which also asks for one declaration per leg |
| the name in the `gate-legs` claims of `memory/map/features/gate-lint.md` | hand | the codebase map's coverage, both ways |
| `MAP.md`, `CARDS.md` and `inventories.json` under `memory/map/generated/` | the map's generator | the map's freshness check |
| a fresh `last-audit` in `memory/guides/SESSION-KICKOFF.md`, whose `watch:` line names the manifest | hand | the kickoff manifest check, at the commit |
| `stage = ["step.test"]` | in the declaration | the stage coverage leg |
| the pack's text in `tools/gate-lint/README.md`: three gov-only legs, no longer two, and the leg in the `paths` row | hand | nothing; the diff review reads it |

It owes no row in `selftest-budgets.txt`, which lists held legs, and none in `ceiling-evidence.txt`, where a leg
that has not run is reported and not failed. `pass_leg` is derived from the run log and never typed.

### Inventory

| Name | Kind | Cell or registry |
|---|---|---|
| `derive_rel_path` | function and block stem | `py.function` |
| `read_guarded_lines` | function of `rel_path.py` | `py.function` |
| `scan_bare_calls` | function of `rel_path.py` | `py.function` |
| `portability (a relative path across drives)` | leg | `tools/govkit/registry.toml` |
| `one-root` | marker word, kind `waiver`, reader `{prefix}/lib/rel_path.py` | `tools/memory-tree/marker-words.toml` |

### The caller probe

AC3 and AC6 run this from a scratch file, with the worktree and an empty scratch directory as arguments. A
third argument, `real`, leaves `relpath` as it is.

```python
import importlib, os, pathlib, subprocess, sys
repo, tmp = (pathlib.Path(a).absolute() for a in sys.argv[1:3])
tools = repo / "tools"
for k in ("lib", "loop", "memory-tree", "playbook", "roles", "run-gates", "runtime"):
    sys.path.insert(0, str(tools / k))
os.chdir(repo)
R, md = importlib.import_module, repo / "AGENTS.md"
flow = [{"driver": "workflow", "harness": "{prefix}/workflows/tier2-review.js"}]
def raise_mount(path, start=os.curdir):
    raise ValueError("path is on mount 'C:', start on mount 'Z:'")
def run_lock():
    rp, got, top = R("render_playbook"), [], tmp / "t"
    subprocess.run(["git", "init", "-q", str(top)], check=True)
    rp.load_units_module().write_lock_row = lambda *a, **k: got.append(a[1])
    rp.write_charter_lock(repo, top, top / "AGENTS.md")
    return got
rows = {
    "context": lambda: [R("tag_index").derive_context(repo, tools / "playbook/namespaces.toml")[k] for k in ("kit", "registry")],
    "gov_tag": lambda: R("gov_tag").derive_kit_rel(repo),
    "edge": lambda: R("edge_grammar").resolve_site_root(tools / "playbook/tag_index.py")[1],
    "envelope": lambda: R("render_playbook").render_charter_envelope(repo, md, "text\n"),
    "budget": lambda: R("render_playbook").check_charter_budget(repo, md, "text\n"),
    "lock": run_lock,
    "command": lambda: R("annotations").read_command_paths(str(repo), "cat README.md"),
    "convert": lambda: R("convert_registry").main(["convert", "--home", str(repo.parent / "docs-undocumented.txt")]),
    "stage": lambda: R("stage_coverage").read_stage_parts()["prefix"],
    "harness": lambda: R("render_agents").derive_harness_paths(flow, tools, repo),
    "misplaced": lambda: R("render_agents").scan_misplaced_harnesses(["tools/zz/unattended-build.js"], tools, repo),
    "manifest": lambda: R("render_agents").resolve_gate_manifest(tools, repo),
    "agents": lambda: R("render_agents").run_mode("check", tools / "roles", tools, repo),
    "conform": lambda: R("leg_factory").run_conform_adopter(repo)[0],
    "measure": lambda: R("measure_legs").derive_kit_rel(str(repo)),
    "scope": lambda: R("pass_legs").derive_scope_root(),
    "next": lambda: R("next").run_check_commands(None),
    "region": lambda: len(R("region").scan_census(str(repo))),
}
if sys.argv[3:] != ["real"]:
    os.path.relpath = raise_mount
for name, call in rows.items():
    try:
        print(name, "->", call())
    except Exception as e:
        print(name, "RAISED", type(e).__name__, e)
```

It does not call `handoff.py#print_agent_lines`, which needs a recorded session, nor `run_gc`, which writes
the node's index. AC4 observes the first, and AC7 the second.

### Files touched (estimate)

- `tools/lib/rel_path.py`, new
- `tools/lib/region.py`
- `tools/lib/resolve-python.test.sh`
- `tools/playbook/tag_index.py`, `tools/playbook/gov_tag.py`, `tools/playbook/edge_grammar.py`,
  `tools/playbook/render_playbook.py`, `tools/playbook/positional.py`
- `tools/memory-tree/tree_lib.py`, `tools/memory-tree/annotations.py`,
  `tools/memory-tree/convert_registry.py`, `tools/memory-tree/marker-words.toml`
- `tools/memory-tree/gen_build_index.py`, `tools/memory-tree/migrate_backlog.py`,
  `tools/memory-tree/record_kinds.py`, `tools/memory-tree/row_grammar.py`,
  `tools/memory-tree/door_fixture.py`: marker comments alone
- `tools/loop/loop_lib.py`, `tools/loop/stage_coverage.py`
- `tools/roles/roles_lib.py`, `tools/roles/render_agents.py`, `tools/roles/handoff.py`
- `tools/run-gates/pass_legs.py`, `tools/run-gates/leg_factory.py`, `tools/run-gates/measure_legs.py`,
  `tools/run-gates/product_tests.py`, `tools/run-gates/regen.py`
- `tools/runtime/launch.py`, `tools/runtime/next.py`, `tools/runtime/lifecycle.py`
- `tools/drift-audit/adopt-drift-audit.sh`
- `tools/govkit/shims.py`: the marker in `PY_VERB_NAMES`; `shims.py --write` renders the two forwarders again
- `tools/branch-reconcile/branch_reconcile.py`, `tools/process-monitor/tether.py`: marker comments alone
- `help/tags.md`
- `tools/govkit/registry.toml`, `tools/gate-legs.json`, `tools/govkit/subject-pins.tsv`
- `tools/gate-lint/README.md`
- `memory/map/features/gate-lint.md`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` stamp moved in the commit that stages the manifest
- `memory/project/shell-role.txt`, widened through `ratchet.py widen` for each shell file that grows, with
  its widen records
- `memory/map/generated/symbols.json`, `memory/map/generated/MAP.md`, `memory/map/generated/CARDS.md` and
  `memory/map/generated/inventories.json`, regenerated

### Bug classes

- `two-answers-to-one-question` — a second spelling of the derivation beside the block would drift from it.
- `fixture-passes-by-finding-nothing` — a census that reads no file, or finds no call, must not exit 0.
- `consumer-armed-against-a-stub-of-its-producer` — the arms replace `relpath` with one that raises,
  or that answers a `..`-led path, so one arm uses a real second drive letter where the host is Windows.
- `a-new-leg-trips-a-growing-set-of-meta-gates` — the unit adds a leg, and the table of section 4 is only the
  set known today; the full bar at the close is what enumerates it.
- `inline-marker-breaks-a-line-continuation` — a marker is appended to a line of a call that spans lines.

### Alternatives rejected

- **The shell walk `derive_self_rel` in the drift-audit adopter.** It never leaves the drive, and it would
  render where this design refuses. The brief gives every such caller the one block, and no criterion asks
  that adopter to work through a junction.
- **The block at every call, with no marker.** It would put a copy in three more kits and change twenty
  calls whose answer cannot change.
- **The run over the tree inside the resolver suite.** That leg is held, so the ban would never run at a landing.
- **`None` where no relative path exists.** Most callers join or print the answer, and each would need a
  branch.

## 5. Production-readiness checklist

- security — No new write surface. `convert_registry.py` now refuses a home outside the tree, where the
  absolute answer would otherwise have let it write one on another drive.
- perf / scale — One `try` per call. The census parses only the Python files that spell `relpath(`.
- error / empty / loading states — The tables of section 4 state each caller's answer. An empty census exits 2,
  and so does one over the tree from a module outside the root.
- observability — Each refusal names the path and the root.
- risks — The new leg runs on every bar, so an unmarked call that another build lands first reds this one at
  the merge; the remedy is the block or a marker with its reason. The resolver suite's DL43 arm is red at the
  base, for the site named in section 3. That leg is held, so it does not stop the bar from being green.
- testing — Direct probes here, and the new leg on the bar. The suite's new arms run at the close from the
  suite's own lines; its whole run is owed.
- migration — N/A: no stored shape changes. An adopter receives the copies with its next kit update.
- user docs — `help/tags.md`.

## 6. Acceptance criteria

- **AC1** — When `python tools/runtime/spend.py --fixture` runs from a worktree on `C:` with `TEMP` on `D:`, no
  line of its output holds `is on mount`. The cap case may still fail for its own reason.
  Red when: `derive_context` calls `os.path.relpath` bare; at the base four cases print the error.
  cost: 75 s on node d, PINNED 2026-12-25.
  fixture: node d, where the two folders sit on two drives.
- **AC2** — When `python -c` imports `derive_rel_path` from the canonical `rel_path.py`, it answers `a/b` for
  `<root>/a/b`, `.` for the root and `../x` for its sibling. With `os.path.relpath` replaced by one that raises
  `ValueError`, and on Windows for a real path on a second drive letter, it answers the absolute path with
  forward slashes.
  Red when: the `try` is taken out, and the last two rows raise.
- **AC3** — When the caller probe of section 4 runs without `real`, only `edge` and `region` print `RAISED`, an
  `EdgeError` and an `OSError` that each name the path outside; `command` prints `[]`, `convert` 1 and `next` 2;
  `context`, `gov_tag`, `lock`, `stage`, `harness`, `misplaced`, `manifest`, `measure` and `scope` print the
  absolute path; and no line holds `is on mount`.
  Red when: any one caller keeps its bare call; at the base every row prints `is on mount`.
  cost: about 35 s on node d, PINNED 2026-12-25 with the changed callers simulated.
- **AC4** — When `python -c` calls `scan_bare_calls` of `rel_path.py` over the tree, it finds no hit and 20 marked
  calls. `rel_path.py --census <file>` over a scratch file with one bare call exits 1 and prints that file and
  line. The same call is clean inside a `try` that catches `ValueError`, marked with a reason, or inside the
  block where the text between the markers, CR stripped, equals the block of `rel_path.py` itself. In any other
  marked block it is a hit that says the block is not the canonical text, whatever else would clear it. One
  marked with no reason is a hit. A bare call in a `.sh` file, and one inside a Python string, are hits.
  Red when: a caller of section 4 is left bare and unmarked, or an exemption clears more than its own line.
  figure: 20 is DERIVED from the census; the table of section 4 lists the same calls.
- **AC5** — When `git grep -l "^# >>> derive_rel_path" -- ':!memory'` runs, it lists the canonical and the seven
  carriers of section 4, and the text between the markers is the same in all eight. With no pathspec it lists
  this spec too, whose section 4 shows the block.
  Red when: a copy is edited alone, or a kit has none.
- **AC6** — When the caller probe runs with `real` in a worktree and a scratch directory on one drive, every row
  but `convert` prints what it prints at the base, and `convert` prints 1 with a refusal that names the home.
  Red when: a changed caller answers another path on one drive.
  fixture: at the base `convert` prints 0 for that home outside the tree.
- **AC7** — When `run_gc` of `tools/playbook/gov_tag.py` is called with the absolute kit path, and
  `load_index` is replaced by a function that raises `AssertionError`, it raises `TagError` naming that path.
  When the lines of `tools/drift-audit/adopt-drift-audit.sh` from `KIT_REL=` to the first `esac` run in
  `bash -c`, with `DA_PY`, `KIT_DIR` and `ROOT` set and a `sitecustomize.py` on `PYTHONPATH` whose `relpath`
  raises, they print the refusal and exit 2 with no traceback; without it `KIT_REL` is `tools/drift-audit`.
  Red when: either caller takes the absolute path as its own kit's place in the tree.
- **AC8** — When `grep -c "gov:one-root" tools/memory-tree/gen_build_index.py` runs after
  `python tools/govkit/shims.py --write`, it prints 3, and `tools/memory-tree/marker-words.toml` holds one row
  whose `word` is `one-root`.
  Red when: the forwarders are marked by hand and the next render drops the marker, or the word has no row.
- **AC9** — When `grep -n "outside the repository" help/tags.md` runs, it finds the sentence on `--gc` and the
  one on `--parse`.
  Red when: the refusals land and the page does not say them.
- **AC10** — When the argv of the row `portability (a relative path across drives)` in `tools/gate-legs.json` runs
  from the repository root, its `{prefix}` resolved, it exits 0. With one bare `os.path.relpath` call added to
  `tools/runtime/spend.py`, a tracked file, the same argv exits 1 and prints that file and line. The file is
  then restored.
  Red when: the argv names no tree run, or the census reads something other than the tracked files on disk.
  permission: the role guard refuses a leg's argv to the builder, so the main loop makes this observation.
- **AC11** — When `git grep -c "portability (a relative path across drives)"` runs over the tree, it counts the name
  in `tools/govkit/registry.toml`, `tools/gate-legs.json`, `tools/govkit/subject-pins.tsv`,
  `memory/map/features/gate-lint.md`, `memory/map/generated/MAP.md` and `memory/map/generated/inventories.json`;
  the manifest row holds `"subject": "repo"` and `"chunk": "product"`, and the pin row reads `repo` and `product`.
  Red when: one of them is missed, or a subject or chunk that holds the leg off the ordinary bar.

## 7. Gates

The bar runs once, at the close. The builder runs no suite. The resolver suite is held, and an agent
starts it only on the owner's typed `slow suites:` line. Its new arms are observed red and green from the
suite's own lines, and its whole run is named owed.

`python resolver (behaviour + inline parity + idiom ban)` · `lexicon naming predicates` · `memory hygiene` · `runtime bindings fixtures` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `branch-guard self-test` · `recall floor` · `recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `process-monitor census selftest` · `drift-audit selftest` · `spawn-guard self-test` · `branch-reconcile selftest` · `tier2-review self-test` · `unattended-build self-test` · `policy fixtures` · `annotations-read self-test` · `shell-hygiene selftest` · `adopt instructions selftest` · `run-gates gov canary` · `measure-legs selftest` · `run-gates canary` · `portability (a relative path across drives)`

This unit adds the last leg of that line, observed by AC10.

New arm: tools/lib/resolve-python.test.sh · covers AC5 · the `derive_rel_path` row of `PARITY_ROWS`, staged by one byte changed in a scratch copy · none
New arm: tools/lib/resolve-python.test.sh · covers AC2 · a new part 2u, the block over the table of AC2, its last row on a real second drive letter where the host is Windows, staged by the block with its `try` removed · none
New arm: tools/lib/resolve-python.test.sh · covers AC3 AC7 · part 2u again, the rows `context`, `command`, `convert`, `edge`, `next`, `region`, `census` and `run_gc`, once under a `relpath` that raises and once under one that answers a `..`-led path; the adopter's lines under one that raises, at `..` and at `../x`; a path inside the root as the positive control; staged at the base, where the rows raise the mount error and `run_gc` reaches the index, and by each half of each caller's test removed · none
New arm: tools/lib/resolve-python.test.sh · covers AC4 · a new part 3e, the census over each plant of AC4 and never over the tree, staged by the plants, among them the block with its `try` removed, the block edited around its `try`, and a bare call between the two markers alone · none
New arm: tools/playbook/adopt-playbook.sh · covers none · the row that runs the `outside-kit` plant of `gov_tag.py --fixture`, a kit outside the repository by an absolute path and by a `..`-led one, staged by the conf key without the kit path · none

The region-census part copies `rel_path.py` beside `region.py` in its scratch tree. That changes its fixture
and adds no arm. That suite's ceiling is not changed.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-25 · initial draft.
- rev-2 · 2026-12-25 · S7 S9 · §3 §4 §5 §7 · AC4 AC10 AC11 · the brief's new item 5: the run over the tree is a leg
  of its own on every bar, with all it owes, and the suite keeps the plants. The risk on the region census is
  corrected: it reds a held leg and not the bar.
- rev-3 · 2026-12-25 · S5 · §4 The verdicts, The callers that test for outside, The ban, Bug classes · §5 · AC4
  AC5 · §7 · folds four deviation records, each clause rewritten to the record's After:
  `2026-12-25-build-TOOL-dBridgedDrive-1-deviation-1` (AC5),
  `2026-12-25-build-TOOL-dBridgedDrive-1-deviation-2` (The verdicts, §7),
  `2026-12-25-build-TOOL-dBridgedDrive-1-deviation-3` (The ban, AC4, §7) and
  `2026-12-25-build-TOOL-dBridgedDrive-1-deviation-4` (S5, The callers that test for outside, The ban, Bug
  classes, §5, §7).

## 10. Reuse audit

No reuse scout record of this build names the unit, so the search was made here. No existing seam fits as it
stands, and the evidence is this:

- `tools/lib/legacy_ledger.py#derive_seed_prefix`, `tools/memory-tree/ratchet.py#render_seed_command` and
  `tools/memory-tree/annotations.py#check_ledger_rows` answer the absolute path across drives, but each is
  bound to its own kit's directory.
- `tools/run-gates/py_reads.py#derive_rel` answers `None`, and `tools/codebase-map/map_lib.py#relative_kit`
  answers the kit's bare name.
- `tools/lib/kit-rel.sh` holds `derive_self_rel`, a shell walk that places a file in its own repository and
  takes no second root.

The leg's precedent is `portability (the interpreter floor, run for real)`, a verb of a `tools/lib` module on an
`[[exempt_leg]]` row.

What the unit extends is the carried-block shape of `tools/lib/resolve_prefix_token.py`, the `PARITY_ROWS`
table, the `--census` shape of `tools/lib/region.py`, and the marker form of `gov:literal-python`, all read by
`tools/lib/resolve-python.test.sh`. The recall query returned the review
`2026-10-25-review-TOOL-dWitnessedBar-58-spec-audit-round1`, whose finding M5 already proposed a ban on the
bare call, and `TOOL-aRootedPrefix-1c`, which records that git's top level resolves a junction away.

Recall terms used: relpath cross-drive mount ValueError drive junction toplevel absolute parity inline copy ban
