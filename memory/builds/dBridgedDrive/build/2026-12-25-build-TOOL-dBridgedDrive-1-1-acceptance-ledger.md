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

**Evidences:** TOOL-dBridgedDrive-1

- AC1 — `python tools/runtime/spend.py --fixture` — no line holds `is on mount`, and 6 of 7 cases pass. The one that
  fails is the cap case, whose fix is `dWaggedTail`'s. At the base four cases fail, each printing the mount
  error.
- AC2 — `derive_rel_path` — it answers `a/b`, `.` and `../x`. For a real path on `Z:`, and under a `relpath` that raises,
  it answers the absolute path with forward slashes. With the `try` taken out, the `Z:` row raises.
- AC3 — `edge` — the caller probe without `real` raises there and at `region` alone, an `EdgeError` and an `OSError`, each
  naming the path outside. `command` prints `[]`, `convert` 1 and `next` 2, and the nine listed rows print the absolute
  path. At the base every row prints the mount error.
- AC4 — `scan_bare_calls` — over the tree it finds no hit, 20 marked calls, 21 guarded and 8 in the block. Over the base's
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
- AC10 — `tools/gate-legs.json` — OWED to the main loop, since the role guard refuses a leg's argv to the builder. The row is
  rendered there. The same census, called through `scan_bare_calls` over the tree, finds no hit.
- AC11 — `git grep -c "portability (a relative path across drives)"` — it counts the name in the six files listed. The
  manifest row holds `"subject": "repo"` and `"chunk": "product"`, and the pin row reads `repo` and `product`.
