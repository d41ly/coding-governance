"""remote_userinfo — the CANONICAL `remote_userinfo_py` block (DEPL-dShippedRelease-64 S1): whether a remote's address
holds a user name, a token or a password ahead of a host.

This lib dir ships nothing and a kit imports no sibling kit, so the block between the markers travels INLINE,
byte-identical, in the run-gates kit's `receipt_fields.py`, whose `check_release_field` reads an adopter's receipt with
no gov checkout beside it. The `[[inline]]` row of `kit.toml` beside this file names the block, and `inline_blocks.py`
writes the copy and reds one that drifts. A carrier imports `re` itself.

The deployer grades an address by `test_credential_bearing` of its `upgrade_steps.py` before it writes one. This block is a
copy of that rule for the far side of the kit boundary, and reuses nothing of it at run time. What keeps the two agreed is
one table, `PUBLIC_REMOTE_PLANTS` of the deployer's selftest, whose `check_remote_shapes` reads each row through the
predicate, the strip and this block and names a row they disagree on (DEPL-dShippedRelease-98). A shape outside that table
can still part them, so a change to one end is a change to both and a row there.

NOT SEEN, because it reads as an address with no secret in it: a password whose text before its first `/` is digits or
nothing, `https://user:12/x@host`, which is a port and a path; a token as the user with a `/` in it, `https://a/b@host`; and
the scp form with no second `:`, `user:<secret>@host/path`.
"""
import re


# >>> remote_userinfo_py -- canonical copy: remote_userinfo.py in the gov lib dir (byte-identical; gated)
#: `<scheme>://<userinfo>@`, the userinfo to the last `@` before the first `/` and whatever `@` opens it, anywhere in the
#: text, so an address inside another's query is read too.
REMOTE_USERINFO_RE = re.compile(r"(?i)\b([a-z][a-z0-9+.-]*)://@*([^/\s@][^/\s]*)@")
#: A password the pattern above stops short of: one holding a raw `/`, where what stands between the `:` and that `/` is no
#: port and an `@` follows, a host in `[...]` left out; and `user:<secret>@host:`, the scp form, at the text's start.
REMOTE_PASSWORD_RE = re.compile(r"(?i)\b[a-z][a-z0-9+.-]*://(?:[^/\s]*@)?(?!\[[^\]/\s]*\])[^/\s@:]*:(?![0-9]*/)[^/\s@]*/\S*@"
                                r"|^[^/\s:]*:(?!//)\S*@[^/\s:@]+:")


def test_remote_userinfo(url) -> bool:
    """Whether `url` holds a user name, a token or a password ahead of a host. Over https a bare user may be a token, so it
    answers True. An ssh address names its user, so a bare one there answers False, and one with a `:` in it True."""
    return bool(REMOTE_PASSWORD_RE.search(url)) or any(
        m.group(1).lower() not in ("ssh", "git+ssh", "ssh+git") or ":" in m.group(2) for m in REMOTE_USERINFO_RE.finditer(url))
# <<< remote_userinfo_py
