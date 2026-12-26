"""witness_readers.py — the reader of each armed item's witness, one table (TOOL-dIndexedDesign-1 S7).

A READER is `reader(repo, slug) -> (held, inputs)`: `held` a bool, whether the witness holds for build `slug` in
the repository at `repo`, and `inputs` the witnessing commits, newest first. `position.py#derive_position_into`
reads three kinds of item itself and asks this table for every other. A build arms its item in one landing: its
entry here, and its `[[stand-in]]` row out of `loop.toml`. An entry beside a kept row, or naming no declared item,
is refused.

WHAT THIS DOES NOT CHECK: that a reader's answer is true, that a stand-in row's owner landed, or that an item with
neither an entry nor a row is armed, which reads `unread`."""

#: `{item tag: reader}`, empty until a build arms an item outside the engine's three kinds.
WITNESS_READERS = {}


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
