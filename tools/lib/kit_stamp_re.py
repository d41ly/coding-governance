# kit_stamp_re.py — the CANONICAL `kit_stamp_re` block (TOOL-dLinkedLibrary-107 S2): the two shapes of a
# kit version stamp, a `gov:kit <id>@` marker and a `KIT_<NAME>_VERSION =` assignment, each matched with
# `search`. This lib dir ships nothing and a kit imports no sibling kit, so the block between the markers
# travels INLINE, byte-identical, in the drift-audit kit's `drift_report.py`, whose escape-ratio stamp
# patterns open with it, and in the memory-tree kit's `annotations.py`, whose budget arm leaves a stamp
# line out of a touched block and out of a long block's anchor; the `kit_stamp_re` row of the resolver
# test's PARITY_ROWS reds a copy that drifts. A carrier imports `re` itself.
import re


# >>> kit_stamp_re -- canonical copy: kit_stamp_re.py in the gov lib dir (byte-identical; gated)
KIT_STAMP_RES = (re.compile(r"gov:kit [A-Za-z0-9_.-]+@"), re.compile(r"\bKIT_[A-Z0-9_]+_VERSION\s*="))
# <<< kit_stamp_re
