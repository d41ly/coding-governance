"""witness_readers.py — the reader of each armed item's witness, one table (TOOL-dIndexedDesign-1 S7).

A READER is `reader(repo, slug) -> (held, inputs)`: `held` a bool, whether the witness holds for build `slug` in
the repository at `repo`, and `inputs` the witnessing commits, newest first. `position.py#derive_position_into`
reads three kinds of item itself and asks this table for every other. A build arms its item in one landing: its
entry here, and its `[[stand-in]]` row out of `loop.toml`. An entry beside a kept row, or naming no declared item,
is refused.

WHAT THIS DOES NOT CHECK: that a reader's answer is true, that a stand-in row's owner landed, or that an item with
neither an entry nor a row is armed, which reads `unread`."""
import subprocess
import sys


def read_record_commits(repo, paths):
    """The last commit that changed each of `paths`, newest first and each named once; a path no commit holds names none."""
    from loop_witness import read_git
    dated = {read_git(repo, "log", "-1", "--format=%ct %H", "--", path)[1] for path in paths} - {""}
    return [sha for _when, sha in sorted(((int(when), sha) for when, sha in map(str.split, dated)), reverse=True)]


def read_decompose_witness(repo, slug):
    """`item.design.decompose`'s reader (TOOL-dIndexedDesign-8 S11): held where the build holds a committed record bound
    `feature-design` and `design_lib.py --decompose <slug>`, run in `repo`, exits 0, its inputs the last commit that
    changed each such record, newest first. A record the memory-tree kit refuses to read, or a check that does not
    return in its bound, holds nothing."""
    from loop_lib import read_memory_tree
    from loop_witness import read_clean_env
    home = read_memory_tree("design_lib.py")
    from design_lib import DesignRefusal, read_feature_designs
    try:
        paths = sorted({d["path"] for d in read_feature_designs(repo, slug).values()})
    except DesignRefusal:
        return False, []
    commits = read_record_commits(repo, paths)
    if not commits:
        return False, []
    try:
        said = subprocess.run([sys.executable, str(home / "design_lib.py"), "--decompose", slug], cwd=str(repo),
                              capture_output=True, stdin=subprocess.DEVNULL, timeout=120,
                              env=read_clean_env(PYTHONIOENCODING="utf-8"))
    except subprocess.TimeoutExpired:
        return False, []
    if said.returncode != 0:
        return False, []
    return True, commits


def read_reentry_witness(repo, slug):
    """`item.design.reentry`'s reader (TOOL-dIndexedDesign-20 S10): held where the build holds a committed record bound
    `diff`, its inputs the last commit that changed each, newest first. A record the memory-tree kit refuses to read
    holds nothing, which is every `diff` record until TOOL-dIndexedDesign-34 types the kind."""
    from loop_lib import read_memory_tree
    read_memory_tree("design_lib.py")
    from design_lib import DesignRefusal, read_kind_records
    try:
        held = read_kind_records(repo, ("diff",), slug).get(slug, {}).get("diff", [])
    except DesignRefusal:
        return False, []
    commits = read_record_commits(repo, [path for path, _ids, _text in held])
    return bool(commits), commits


#: `{item tag: reader}`, one entry per item its owning build has armed outside the engine's three kinds.
WITNESS_READERS = {"item.design.decompose": read_decompose_witness, "item.design.reentry": read_reentry_witness}


def read_item_witness(repo, slug, tag, readers):
    """`(held, inputs)` of the item `tag` by its entry in `readers`; `(None, [])` where none names it."""
    return readers[tag](repo, slug) if tag in readers else (None, [])


def check_witness_readers(readers, stand_ins, items):
    """ValueError naming the first entry of `readers` whose tag a row of `stand_ins`, the `[[stand-in]]` rows
    `loop_table.read_stand_ins` gives, still holds, or whose tag is none of `items`, the declared item tags."""
    owners = {r.get("item"): r.get("owner") for r in stand_ins}
    for tag in readers:
        if tag in owners:
            raise ValueError("the witness reader of %s stands beside its [[stand-in]] row, owner %s: delete the row in "
                             "the landing that adds the reader" % (tag, owners[tag]))
        if tag not in items:
            raise ValueError("the witness reader of %s names no declared item" % tag)
