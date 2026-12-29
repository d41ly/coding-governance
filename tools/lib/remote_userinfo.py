"""remote_userinfo — the CANONICAL `remote_userinfo_py` block (DEPL-dShippedRelease-64 S1): whether a remote's address
holds a user name, a token or a password ahead of a host.

This lib dir ships nothing and a kit imports no sibling kit, so the block between the markers travels INLINE,
byte-identical, in the run-gates kit's `receipt_fields.py`, whose `check_release_field` reads an adopter's receipt with
no gov checkout beside it. The `[[inline]]` row of `kit.toml` beside this file names the block, and `inline_blocks.py`
writes the copy and reds one that drifts. A carrier imports `re` itself.

The deployer grades an address by `test_credential_bearing` of its `upgrade_steps.py` before it writes one. This block
matches the same userinfo and exempts the same bare user under the same ssh schemes (DEPL-dShippedRelease-97 S1), so the
two answer alike, and a change to one is a change to both. Neither sees a userinfo that opens with `@`, one that holds a
slash, or what follows the first `@` of an ssh one, so a carrier that must see a password there tests for it beside this.
"""
import re


# >>> remote_userinfo_py -- canonical copy: remote_userinfo.py in the gov lib dir (byte-identical; gated)
#: `<scheme>://<userinfo>@`, anywhere in the text, so an address inside another's query is read too.
REMOTE_USERINFO_RE = re.compile(r"(?i)\b([a-z][a-z0-9+.-]*)://([^/\s@]+)@")


def test_remote_userinfo(url) -> bool:
    """Whether `url` holds a `<scheme>://` address with a userinfo: over https a bare user may be a token. An ssh address
    names its user, so a bare one there answers False, and one with a `:` in it, which is a password, answers True."""
    return any(m.group(1).lower() not in ("ssh", "git+ssh", "ssh+git") or ":" in m.group(2)
               for m in REMOTE_USERINFO_RE.finditer(url))
# <<< remote_userinfo_py
