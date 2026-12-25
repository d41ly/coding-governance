**Serves:** log TOOL-dBridgedDrive-1
**Caused-by:** TOOL-dBridgedDrive-1

# Acceptance ledger — TOOL-dBridgedDrive-1, a path spelled relative to a root answers across two drives

Node `d`, 2026-12-25, the worktree on `C:` and the temp folder on `D:`. Observed by the builder over `7f2f11e52c` and
this pass's changes, before its commit. The base is `0561beeb0b`, read from a clone on `D:`, except for AC1, whose base
run was this worktree before the first edit. A builder runs no gate, so AC10 is the main loop's.

The arms this unit adds to `tools/lib/resolve-python.test.sh` were run from a scratch file holding their own lines, never by
running the suite. All 16 pass. Against the base's callers and a block with its `try` taken out, the arms of part 2u red;
against a census whose pattern matches nothing, 11 of the 12 plants of part 3e red, the twelfth holding no call at all. The
new row of `PARITY_ROWS` reds on one byte changed in the copy of `tools/runtime/launch.py`, in a scratch clone.

The fix pass of the closing review's round 1 ran the same day over `a6c8aa7a8a` and its own changes. The arms of parts
2u and 3e, cut from the suite's own lines into a scratch file again, are 22 now and all pass. "The reviewed code" below is
a scratch clone at `f8b48c9747`, with only the new arms brought in:

- H1: the new plant `outside-kit` of `gov_tag.py --fixture` exits 1 over the reviewed `tag_index.py`, where the kit
  inside resolves `practice.portable` to nothing after an outside kit built first, and exits 0 here, where it resolves.
  It builds first with an absolute kit path and then with a `..`-led one. The digests and conf keys `--gc` derives equal the ones
  the inside build writes, and with the kit path left out of `read_live_versions` alone the plant exits 1.
- M1: over the reviewed `rel_path.py` three plants red: the block without its `try`, the block edited around its `try`,
  and the two markers around a bare call. Here each exits 1 as owed, and the real block exits 0 in a `.py` and a `.sh`.
- M2: the row `census` of part 2u reds over the reviewed code, which answers two hits, and answers `OSError` here.
  Imported through a real junction on `D:` to this worktree, `scan_bare_calls` raises the same error.
- M3: with either half of its outside test removed in the scratch clone, each of `annotations.py`,
  `convert_registry.py`, `edge_grammar.py`, `gov_tag.py`, `region.py`, `rel_path.py` and `next.py` reds. With the `..`
  half removed, only the row under the `..`-led `relpath` moves. The adopter's lines red without `..`, and without `../*`.
- The classes: `gotchas.py --write`, run a second time, leaves `memory/gotchas/INDEX.md` unchanged.

Owed to the main loop: the leg `portability (a relative path across drives)` red and green, the whole resolver suite, the
leg that runs the rows of `adopt-playbook.sh`, and the bar.

**Evidences:** TOOL-dBridgedDrive-1

- AC1 — `python tools/runtime/spend.py --fixture` — no line holds `is on mount`, and 6 of 7 cases pass. The one that
  fails is the cap case, whose fix is `dWaggedTail`'s. At the base four cases fail, each printing the mount
  error.
- AC2 — `derive_rel_path` — it answers `a/b`, `.` and `../x`. For a real path on `Z:`, and under a `relpath` that raises,
  it answers the absolute path with forward slashes. With the `try` taken out, the `Z:` row raises.
- AC3 — `edge` — the caller probe without `real` raises there and at `region` alone, an `EdgeError` and an `OSError`, each
  naming the path outside. `command` prints `[]`, `convert` 1 and `next` 2, and the nine listed rows print the absolute
  path. At the base every row prints the mount error. Part 2u holds the refusing rows under a `..`-led answer too.
- AC4 — `scan_bare_calls` — over the tree it finds no hit, 20 marked calls, 21 guarded and 8 in the block, each block's
  text the canonical one, and the same after the fix pass. Over the base's
  files it finds every call of section 4's table. The plants print what the criterion says, the bare one by file and line with
  exit 1.
- AC5 — `git grep -l "^# >>> derive_rel_path"` — with `:!memory` it lists the canonical and the seven carriers, and the eight
  blocks are one text. With no pathspec it lists the spec too, as the unit's deviation record says.
- AC6 — `convert` — the caller probe with `real`, over a clone of the base and a clone of this pass with its scratch
  directory on the same drive, prints the same rows but that one: 0 at the base, and 1 here with a refusal that names the
  home.
- AC7 — `run_gc` — handed the absolute kit path, it raises `TagError` naming it and never reaches `load_index`; at the base
  it reaches it. The adopter's lines from `KIT_REL=` print the refusal and exit 2 with no traceback, and without the
  raising `relpath` they give `tools/drift-audit`.
- AC8 — `grep -c "gov:one-root" tools/memory-tree/gen_build_index.py` — it prints 3 after `shims.py --write`, and
  `tools/memory-tree/marker-words.toml` holds one row whose word is `one-root`.
- AC9 — `grep -n "outside the repository" help/tags.md` — it prints two lines, one on `--gc` and one on `--parse`.
- AC10 — `tools/gate-legs.json` — its row's argv, run by the main loop in a scratch clone, exits 0 over the tree and 1
  with a bare call appended to `tools/runtime/spend.py`, naming that file and line. It also exits 1 with one byte
  changed in the block `tools/runtime/launch.py` carries.
- AC11 — `git grep -c "portability (a relative path across drives)"` — it counts the name in the six files listed. The
  manifest row holds `"subject": "repo"` and `"chunk": "product"`, and the pin row reads `repo` and `product`.
- seen-red — `portability (a relative path across drives)` — red `a01a755b28` — green `a01a755b28` — one byte changed in the block `tools/runtime/launch.py` carries, and, over 65ad04c7b2, a bare call appended to `tools/runtime/spend.py`
- seen-red — `python resolver (behaviour + inline parity + idiom ban)` — red `65ad04c7b2` — green `65ad04c7b2` — the tools of f8b48c9747 under part 2u and part 3e: the census row and three plants red; the arms' own lines run alone, the suite itself not run
- seen-red — `python resolver (behaviour + inline parity + idiom ban)` — red `65ad04c7b2` — green `65ad04c7b2` — the two-dot half of the outside test taken out of `convert_registry.py`; the arms' own lines run alone, the suite itself not run
- seen-red — `python resolver (behaviour + inline parity + idiom ban)` — red `f8b48c9747` — green `f8b48c9747` — the block with its `try` taken out, the callers of the base, one byte changed in a carried block, and a census pattern that matches nothing; the arms' own lines run alone, the suite itself not run
- seen-red — `playbook render selftest` — red `a01a755b28` — green `a01a755b28` — the `tree_built` delete of `remove_dead_versions` taken out, and, over 65ad04c7b2, the `tag_index.py` of f8b48c9747; the plant `outside-kit` run alone
