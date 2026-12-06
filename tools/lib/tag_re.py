# tag_re.py — the CANONICAL `tag_re` block (TOOL-dLinkedLibrary-4 S2): the tag grammar's segment, its
# dotted tag and the tag's byte ceiling. This lib dir ships nothing and a kit imports no sibling kit, so
# the block between the markers travels INLINE, byte-identical, in the playbook kit's `tag_index.py`,
# which defined it first, and in the memory-tree kit's `annotations.py`, which grades a note's tags by
# it; the `tag_re` row of the resolver test's PARITY_ROWS reds a copy that drifts. A carrier imports
# `re` itself.
import re


# >>> tag_re -- canonical copy: tag_re.py in the gov lib dir (byte-identical; gated)
TAG_MAX_BYTES = 64
SEG = r"[a-z0-9][a-z0-9-]*"
TAG_RE = re.compile(rf"{SEG}(?:\.{SEG})+")
# <<< tag_re
