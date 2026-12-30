"""path_key — the CANONICAL `path_key_py` block (DEPL-dShippedRelease-144 S16): one spelling of a path, for a compare.

This lib dir ships nothing and a kit imports no sibling kit, so the block between the markers travels INLINE,
byte-identical, in the run-log kit's `model.py`, which joins one path as two tools of two shells wrote it, and in the loop
kit's `deploy_items.py`, which strips the tree a review ran in off the path of its report. The `[[inline]]` row of `kit.toml`
beside this file names the block, and `inline_blocks.py` writes each copy and reds one that drifts. A carrier imports `os`
and `re` itself.

THE VALUE IS A KEY AND NEVER A PATH TO WRITE DOWN: on Windows it is lowercased whole. It asks no disk, so a short 8.3 name, a
link and a relative path each keep the key of their own text.
"""
import os
import re


# >>> path_key_py -- canonical copy: path_key.py in the gov lib dir (byte-identical; gated)
def derive_path_key(path, msys=True) -> str:
    """A path in one spelling, so two copies of one path compare equal (TOOL-dTotalRecall-53 S24 S33). Forward
    slashes, no trailing slash, the MSYS `/c/` form folded to `c:/` and the drive letter lowercased on every
    platform, as a transcript written on Windows reads the same anywhere; and on Windows, whose paths are
    case-blind, the whole path lowercased, not the drive letter alone. Without `msys` a `/c/` stays what it says, a
    folder of one letter at the root, for a caller whose paths are all of this platform (DEPL-dShippedRelease-144)."""
    s = str(path or "").replace("\\", "/").rstrip("/")
    m = re.match(r"/([A-Za-z])(/|$)", s) if msys else None
    if m:
        s = f"{m.group(1)}:{s[2:]}"
    if re.match(r"[A-Za-z]:", s):
        s = s[0].lower() + s[1:]
    return s.lower() if os.name == "nt" else s
# <<< path_key_py
