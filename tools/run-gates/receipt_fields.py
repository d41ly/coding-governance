"""receipt_fields.py — where an install came from, as its receipt says it (DEPL-dShippedRelease-25).

A receipt at schema 5 or above records three facts about its source. `install_from` is the marker: `release-tag`,
the install came from a release tag of the kits; `any-commit`, from a commit with none; `source`, the receipt is
the kits' own repository's. `release` is that tag, or null. `source_remote` is the public address of the
repository the kits came from, `.` for the kits' own, or null where no address could be recorded.

`read_receipt_release` is the one reader of the three, and `check_release_field` says why a receipt's own three
cannot all be true. The deployer grades an address by `test_public_remote` before it writes one, so the writer and
this reader cannot disagree about which address may stand.

WHAT IT DOES NOT CHECK: that the tag exists, or that the address answers. An adopter's bar has neither to ask. A
secret passes where the address reads as one with none in it: `https://user:12/x@host`, whose password reads as a port and a
path, `https://a/b@host`, and `user:<secret>@host/path`, with no second `:`.
"""
import re

#: The schema that carries the fields: below it there is nothing to read or to grade.
FIELDS_SCHEMA = 5
INSTALL_SOURCES = ("release-tag", "any-commit", "source")
#: What the kits' own repository records as its address.
OWN_REMOTE = "."
#: `https://`, `ssh://` by any of the three names git reads for it, or `[user@]host:path` with a host of two characters
#: or more, since `C:/x` is a drive.
PUBLIC_REMOTE_RE = re.compile(r"(?i)(?:https|ssh|git\+ssh|ssh\+git)://[^\s/]+(?:/\S*)?|(?:[^\s/:@]+@)?[^\s/:@]{2,}:(?!//)\S+")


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


def test_receipt_fields(receipt) -> bool:
    """Whether `receipt` is at a schema that carries the fields."""
    schema = receipt.get("schema") if isinstance(receipt, dict) else None
    return isinstance(schema, int) and not isinstance(schema, bool) and schema >= FIELDS_SCHEMA


def read_receipt_release(receipt) -> tuple:
    """`(release, source_remote, install_from)` of `receipt`, and `(None, None, "any-commit")` below schema 5,
    where the receipt names no release and no address."""
    if not test_receipt_fields(receipt):
        return None, None, "any-commit"
    return receipt.get("release"), receipt.get("source_remote"), receipt.get("install_from")


def test_public_remote(value) -> bool:
    """Whether `value` is an address a receipt may carry into another repository: `https`, `ssh` or the scp form,
    never a path on somebody's disk."""
    return isinstance(value, str) and PUBLIC_REMOTE_RE.fullmatch(value) is not None


def check_release_field(receipt) -> str:
    """Why the three fields of a receipt at schema 5 or above cannot stand, or `""`. Below it, `""`: the caller asks
    `test_receipt_fields` first and says that nothing was graded."""
    if not test_receipt_fields(receipt):
        return ""
    release, remote, came_from = read_receipt_release(receipt)
    if came_from not in INSTALL_SOURCES:
        return f"install_from is {came_from!r}, which is none of {', '.join(INSTALL_SOURCES)}"
    if came_from == "release-tag" and not (isinstance(release, str) and release):
        return "install_from is release-tag, and the receipt names no release"
    if came_from != "release-tag" and release is not None:
        return f"install_from is {came_from}, and the receipt names the release {release!r}"
    if remote is None or (came_from == "source" and remote == OWN_REMOTE):
        return ""
    if not test_public_remote(remote):
        return "source_remote is no https, ssh or scp address, so it may be a path on somebody's disk"
    # Never the value: the line is printed into a log.
    if test_remote_userinfo(remote):
        return "source_remote holds a user name, a token or a password ahead of a host"
    return ""
