"""remote_userinfo — the CANONICAL `remote_userinfo_py` block (DEPL-dShippedRelease-64 S1): whether a remote's address
holds a user name, a token or a password ahead of a host.

This lib dir ships nothing and a kit imports no sibling kit, so the block between the markers travels INLINE,
byte-identical, in the run-gates kit's `receipt_fields.py`, whose `check_release_field` reads an adopter's receipt with
no gov checkout beside it. The `[[inline]]` row of `kit.toml` beside this file names the block, and `inline_blocks.py`
writes the copy and reds one that drifts. A carrier imports `re` itself.

The deployer grades an address by `test_credential_bearing` of its `upgrade_steps.py` before it writes one. This block
matches the same userinfo and exempts the same ssh schemes. The two differ over a password under an ssh scheme: that
predicate refuses it and this block does not, so a carrier tests for a password beside it.
"""
import re


# >>> remote_userinfo_py -- canonical copy: remote_userinfo.py in the gov lib dir (byte-identical; gated)
#: `<scheme>://<userinfo>@`, anywhere in the text, so an address inside another's query is read too.
REMOTE_USERINFO_RE = re.compile(r"(?i)\b([a-z][a-z0-9+.-]*)://[^/\s@]+@")


def test_remote_userinfo(url) -> bool:
    """Whether `url` holds a `<scheme>://` address with a userinfo under a scheme that is no ssh one: over https a bare
    user may be a token. An ssh address names its user, so it answers False, and a password in one is not seen here."""
    return any(m.group(1).lower() not in ("ssh", "git+ssh", "ssh+git") for m in REMOTE_USERINFO_RE.finditer(url))
# <<< remote_userinfo_py
