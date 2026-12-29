"""remote_probe — the CANONICAL `remote_probe_py` block (DEPL-dShippedRelease-7 S1): what a remote advertises under some
refs, read within a bound and with no fetch, and the kits' release tags among them.

This lib dir ships nothing and a kit imports no sibling kit, so the block between the markers travels INLINE,
byte-identical: in the deployer's engine and its `kit_release.py`, and in the run-gates kit's `check_currency.py`, which
counts the releases an adopter is behind with no gov checkout beside it. The `[[inline]]` row of `kit.toml` beside this
file names the block, and `inline_blocks.py` writes each copy and reds one that drifts. A carrier imports `os` and `re`
itself and binds `run_bounded`, the `run_bounded_py` block's function, so a remote that hangs cannot outlast the bound.

The deployer's own tag reader, `read_release_tags`, reads a clone and refuses a tag off the default branch's first-parent
line. An advertisement holds no line, so `derive_release_rows` cannot ask that.
"""
import os
import re

from run_bounded import run_bounded


# >>> remote_probe_py -- canonical copy: remote_probe.py in the gov lib dir (byte-identical; gated)
#: A release tag of the kits, `gov/v<ISO date>.<number>`, the date in UTC.
RELEASE_TAG_RE = re.compile(r"gov/v(\d{4}-\d{2}-\d{2})\.(\d+)")


def read_remote_refs(remote, *patterns, symref=False, cwd=None, timeout=20):
    """`(rows, "")`, what `remote` advertises under `patterns` as `(sha, ref)` pairs, or `(None, why)` where it did not
    answer: a remote that holds none of them answers `[]`, so the two are never one reading. With `symref` a symbolic ref
    adds its own pair, `("ref: <the ref it names>", ref)`. One `git ls-remote` from `cwd`, at most `timeout` seconds, that
    fetches nothing and asks nobody for a credential. `why` completes a sentence whose subject is the remote and never
    spells the remote nor what git said of it, since either may hold a secret."""
    held = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR", "GIT_PREFIX", "GIT_OBJECT_DIRECTORY")
    env = {**{k: v for k, v in os.environ.items() if k not in held}, "GIT_TERMINAL_PROMPT": "0", "GCM_INTERACTIVE": "never"}
    argv = ["git", "ls-remote", *(["--symref"] if symref else []), "--", str(remote), *patterns]
    try:
        status, out, _err = run_bounded(argv, None if cwd is None else str(cwd), timeout, env=env)
    except OSError as exc:
        return None, f"did not answer ({type(exc).__name__})"
    if status != 0:
        return None, f"did not answer ({f'nothing within {timeout} s' if status == 'TIMEOUT' else f'exit {status}'})"
    pairs = (ln.split("\t") for ln in out.splitlines())
    return [(p[0], p[1].strip()) for p in pairs if len(p) == 2 and re.fullmatch(r"[0-9a-f]{40,64}|ref: \S+", p[0])], ""


def derive_release_rows(rows):
    """The release tags among `read_remote_refs`' `rows` as `{tag, sha, date, n}`, `sha` the commit each tags, by date and
    then number. A lightweight tag advertises no peeled `<ref>^{}` pair and is left out, and so is one with no real date."""
    import datetime
    found = []
    for sha, ref in rows:
        hit = RELEASE_TAG_RE.fullmatch(ref.removeprefix("refs/tags/").removesuffix("^{}")) if ref.endswith("^{}") else None
        try:
            if hit and datetime.date.fromisoformat(hit[1]):
                found.append({"tag": hit[0], "sha": sha, "date": hit[1], "n": int(hit[2])})
        except ValueError:
            continue
    return sorted(found, key=lambda r: (r["date"], r["n"]))
# <<< remote_probe_py
