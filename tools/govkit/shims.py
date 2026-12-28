#!/usr/bin/env python3
"""shims.py — forwarders for a moved command, hook path or module import (TOOL-dSafePassage-6), or for a
flag of a script that stays, a `verb` row's block inside that script (TOOL-dTotalRecall-20).

    python <this kit>/shims.py --write | --check
    python <this kit>/shims.py --fixture --plant <sh|js|py|module> [--mode warn|journal|unset|bogus]
    python <this kit>/shims.py --fixture --plant window --window <0|1|2|4> --releases <n> [--unlanded]
                              --expect held|allowed
    python <this kit>/shims.py --fixture --plant window-prefix-id | window-comment-id | parity-edit
    python <this kit>/shims.py --fixture --plant missing-target --lang js

`shims.toml` beside this file declares one `[[shim]]` row per moved surface. `--write` renders each
open row's forwarder at its `from` path from one template per language, `--check` compares each with
its render and asserts each closed row's file is absent. A `verb` row's forwarder is a block between
`# >>> gov:shim <id>` and `# <<< gov:shim <id>` inside its `from` script, above its `def main(` line:
`--write` replaces or inserts it, `--check` compares it and refuses it once the row is closed, and
the script's dispatch calls its `run_shim_<slug>(argv)` for the flag. A forwarder reads the adopter's
`install.on-shim-call` through the policy kit's reader for its language, at the landed revision, in
the repository the call runs in: `warn` (the default, and every failed read) prints one stderr line
and journals the call, `journal` journals it silently; neither ever blocks the forward. The journal is
`git rev-parse --git-path govkit/shim-calls.jsonl`, one JSON object per call, never its arguments.

`check_shim_windows` refuses a row set `closed = true` before `install.deprecation-window` releases
have been cut since the commit that landed it on the default branch, and holds every row while no
release exists: `read_releases` answers the commits of the release tags `kit_release.py` reads
(DEPL-dShippedRelease-3). `govkit selfcheck` arm 11 runs both checks.

Every plant prints its observations and exits by one contract (TOOL-dSafePassage-26 S9): 0 when
each matched its case, the window plant's verdict included, which `--expect` names.

Exit 0 clean · 1 a finding, or a fixture observation that missed its case · 2 cannot run or observe.
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import posixpath
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import textwrap
import tomllib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import govkit  # noqa: E402 — the deployer's own tool-root, token and policy readers, as matrix.py imports it

# The marker-region factory (TOOL-dLinkedLibrary-43 S3), INLINED byte-identically from the canonical
# copy named on its marker line and gated by the resolve-python self-test's parity table: a `verb`
# row's block is read through `scan_pair`.
# >>> region_py -- canonical copy: region.py in the gov lib dir (byte-identical; gated)
import collections


class RegionError(ValueError):
    """A marker region refused. `rule` is `absent`, `malformed`, `count`, `order`, `nesting`,
    `orphan`, `unclosed`, `crossed`, `mismatched` or `body`; the message names the marker and the rule, and a
    reader with a fallback for an absent region keeps it by catching the `absent` rule."""

    def __init__(self, message, rule):
        super().__init__(message)
        self.rule = rule


class Span(collections.namedtuple("Span", "family name open close depth")):
    """One span of a marker family: the family's index in the list given, its name, the 0-based
    open and close line indexes, and its depth, 1 for an outermost span."""
    __slots__ = ()


def check_marker_line(line, mark, labelled=False):
    """True when `line`, ONE trailing CR stripped, is the marker `mark`: equal to it, or, `labelled`,
    `mark`, one space and any text. One CR, never all of them: awk's `sub(/\\r$/, "")` removes one."""
    line = line[:-1] if line.endswith("\r") else line
    return line == mark or (labelled and line.startswith(mark + " "))


def scan_pair(lines, open_mark, close_mark, labelled=False):
    """`(o, c)`, the 0-based indexes of the one open and the one close marker line of `lines`, the
    close after the open; RegionError naming the marker and the rule otherwise."""
    found = {open_mark: [], close_mark: []}
    for i, line in enumerate(lines):
        hit = [m for m in found if check_marker_line(line, m, labelled)]
        if hit:
            found[hit[0]].append(i)
            continue
        bare = line[:-1] if line.endswith("\r") else line
        for m in found:
            if bare.startswith(m):
                raise RegionError("line %d: %r begins with the marker %r and is not it, so it is a "
                                  "malformed marker" % (i + 1, bare, m), "malformed")
    opens, closes = found[open_mark], found[close_mark]
    if not opens and not closes:
        raise RegionError("no %r / %r marker pair" % (open_mark, close_mark), "absent")
    if len(opens) != 1 or len(closes) != 1:
        raise RegionError("%d %r and %d %r marker line(s), where a pair is exactly one of each"
                          % (len(opens), open_mark, len(closes), close_mark), "count")
    if closes[0] < opens[0]:
        raise RegionError("the %r marker at line %d precedes its open %r at line %d"
                          % (close_mark, closes[0] + 1, open_mark, opens[0] + 1), "order")
    return opens[0], closes[0]


def read_region(text, open_mark, close_mark, labelled=False):
    """The lines of `text` between its one marker pair, as split on newline; RegionError otherwise."""
    lines = text.split("\n")
    o, c = scan_pair(lines, open_mark, close_mark, labelled)
    return lines[o + 1:c]


def set_region(text, open_mark, close_mark, body, labelled=False):
    """`text` with `body` written between its one marker pair, both marker lines and every byte
    outside them kept; RegionError, before any write, otherwise. `body` is the text from the open
    line's newline to the close line: `""` writes no line, and a body not ending in a newline gets one.
    A body line that begins with either marker, the prefix `scan_pair` reads as a marker or a MALFORMED
    one, is refused under the rule `body`, naming it, since the write would leave a pair no later read
    accepts."""
    lines = text.split("\n")
    o, c = scan_pair(lines, open_mark, close_mark, labelled)
    for i, line in enumerate(body.split("\n")):
        for m in (open_mark, close_mark):
            if line.startswith(m):
                raise RegionError("body line %d: %r begins with the marker %r, so the written region would "
                                  "hold a marker line" % (i + 1, line, m), "body")
    if body and not body.endswith("\n"):
        body += "\n"
    return "\n".join(lines[:o + 1]) + "\n" + body + "\n".join(lines[c:])


def scan_regions(text, open_mark, close_mark, labelled=False):
    """`[(o, c), ...]`, every pair of a repeated, non-nested region in file order; RegionError on a
    malformed marker, an open inside another, a close with none open, or an open never closed."""
    pairs, at = [], None
    for i, line in enumerate(text.split("\n")):
        bare = line[:-1] if line.endswith("\r") else line
        if check_marker_line(line, open_mark, labelled):
            if at is not None:
                raise RegionError("line %d: %r opens inside another, opened at line %d"
                                  % (i + 1, open_mark, at + 1), "nesting")
            at = i
        elif check_marker_line(line, close_mark, labelled):
            if at is None:
                raise RegionError("line %d: %r closes with none open" % (i + 1, close_mark), "orphan")
            pairs.append((at, i))
            at = None
        elif bare.startswith(open_mark) or bare.startswith(close_mark):
            raise RegionError("line %d: %r begins with a marker and is not one, so it is a malformed "
                              "marker" % (i + 1, bare), "malformed")
    if at is not None:
        raise RegionError("line %d: %r is never closed" % (at + 1, open_mark), "unclosed")
    return pairs


def scan_family(text, families):
    """`[Span, ...]` in file order: every span of the marker families given, each family
    `(open_lead, close_lead, tail)`, a marker being its lead, a name of `[A-Za-z0-9_.-]`, then `tail`
    exactly, or with `tail` None nothing or a space and any text. Spans nest by depth across every
    family; RegionError on a malformed marker, an orphan close, an unclosed open, a crossed pair and a
    close naming another name."""
    allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_.-")
    stack, spans = [], []
    for i, line in enumerate(text.split("\n")):
        bare = line[:-1] if line.endswith("\r") else line
        for f, (open_lead, close_lead, tail) in enumerate(families):
            closing = bare.startswith(close_lead)
            if not closing and not bare.startswith(open_lead):
                continue
            rest = bare[len(close_lead if closing else open_lead):]
            n = 0
            while n < len(rest) and rest[n] in allowed:
                n += 1
            name, after = rest[:n], rest[n:]
            if tail is None:
                bad = after != "" and not after.startswith(" ")
            else:
                bad = after != tail
            if not name or bad:
                raise RegionError("line %d: %r begins with the marker %r and is not one, so it is a "
                                  "malformed marker" % (i + 1, bare, close_lead if closing else open_lead),
                                  "malformed")
            if not closing:
                stack.append((f, name, i))
            elif not stack:
                raise RegionError("line %d: %r closes with none open, an orphan close" % (i + 1, bare),
                                  "orphan")
            elif stack[-1][:2] != (f, name):
                held = [s for s in stack if s[:2] == (f, name)]
                if held:
                    raise RegionError("line %d: %r closes across %r opened at line %d, a crossed pair"
                                      % (i + 1, bare, families[stack[-1][0]][0] + stack[-1][1],
                                         stack[-1][2] + 1), "crossed")
                raise RegionError("line %d: %r closes, but the open one is %r at line %d, a close "
                                  "naming another name" % (i + 1, bare, families[stack[-1][0]][0]
                                                           + stack[-1][1], stack[-1][2] + 1),
                                  "mismatched")
            else:
                f0, name0, at = stack.pop()
                spans.append(Span(f0, name0, at, i, len(stack) + 1))
            break
    if stack:
        f, name, at = stack[-1]
        raise RegionError("line %d: %r is never closed, an unclosed open"
                          % (at + 1, families[f][0] + name), "unclosed")
    return sorted(spans, key=lambda s: s.open)
# <<< region_py

SHIMS_NAME = "shims.toml"
KINDS = ("command", "hook", "module", "verb")
LANGS = {".sh": "sh", ".js": "js", ".py": "py"}
MARKER = "gov:shim"
JOURNAL = "govkit/shim-calls.jsonl"
# A path segment: no quote, space, `$` or backslash can reach a rendered forwarder.
SEGMENT = re.compile(r"[A-Za-z0-9_][A-Za-z0-9._-]*")
# TOOL-dTotalRecall-20 S3: a `verb` row's words after its script path, each a flag or a bare word, so
# no quote or space reaches the rendered block; and its slug, which names the block's function.
VERB_WORD = re.compile(r"-{0,2}[a-z][a-z0-9-]*")
VERB_SLUG = re.compile(r"[a-z][a-z0-9-]*")
NO_RELEASE = "no release has been cut: no gov/v<date>.<n> tag is on the default branch"
# The location variables a hook exports: the fixture's git reads the scratch repository it names.
GIT_LOCATION_VARS = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
                     "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR", "GIT_NAMESPACE", "GIT_PREFIX")


def read_shim_rows(root, troot: str | None = None) -> list[dict]:
    """-> every `[[shim]]` row of `root`'s `shims.toml`, validated, its `from` and `to` resolved
    through `{prefix}` to repo-relative paths and `policy` set to the policy kit's directory there.
    A malformed row, a duplicate id or an unreadable file is a Refusal: the declaration is the one
    write boundary every forwarder's bytes pass through. Where `troot` is given, `{prefix}` resolves
    against it rather than the root's own tool root, for a reader comparing the rows with an install
    at another prefix (TOOL-dSafePassage-87 S11); the file is still found at the root's own.

    A `verb` row (TOOL-dTotalRecall-20 S3) spells a flag of a script that stays: its `from` and `to`
    split on spaces into a `.py` path, which `from` and `to` keep for every reader comparing paths,
    and its words, kept as `from-words` (exactly one flag) and `to-words`."""
    root = pathlib.Path(root)
    path = govkit.resolve_tool_path(root, govkit.GOVKIT_DIR.name, SHIMS_NAME)
    try:
        doc = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
        raise govkit.Refusal(f"shims: cannot read {path.as_posix()}: {exc}") from None
    troot = govkit.derive_tool_root(root) if troot is None else troot
    rows, seen = [], set()
    for n, raw in enumerate(doc.get("shim") or [], 1):
        where = f"{SHIMS_NAME} row {n}"
        if not isinstance(raw, dict) or set(raw) != {"id", "kind", "from", "to", "closed"}:
            raise govkit.Refusal(f"shims: {where} must hold exactly id, kind, from, to and closed")
        if not isinstance(raw["id"], str) or not all(SEGMENT.fullmatch(s) for s in raw["id"].split("/")):
            raise govkit.Refusal(f"shims: {where} id {raw['id']!r} is not an <entry>/<slug> id")
        if raw["id"] in seen:
            raise govkit.Refusal(f"shims: {where} repeats the id {raw['id']}")
        seen.add(raw["id"])
        if raw["kind"] not in KINDS:
            raise govkit.Refusal(f"shims: {where} kind {raw['kind']!r} is none of {', '.join(KINDS)}")
        if not isinstance(raw["closed"], bool):
            raise govkit.Refusal(f"shims: {where} closed must be true or false")
        row = dict(raw)
        for k in ("from", "to"):
            spelled = raw[k] if isinstance(raw[k], str) else ""
            if raw["kind"] == "verb":
                spelled, *words = spelled.split(" ")
                if not all(VERB_WORD.fullmatch(w) for w in words):
                    raise govkit.Refusal(f"shims: {where} {k} {raw[k]!r} holds a word outside -{{0,2}}[a-z][a-z0-9-]*")
                row[f"{k}-words"] = words
            rel = govkit.resolve_prefix_token(spelled, troot)
            if not rel or not all(SEGMENT.fullmatch(s) for s in rel.split("/")):
                raise govkit.Refusal(f"shims: {where} {k} {raw[k]!r} is not a relative path inside the tree")
            row[k] = rel
        ext = posixpath.splitext(row["from"])[1]
        if ext not in LANGS or posixpath.splitext(row["to"])[1] != ext or row["from"] == row["to"]:
            raise govkit.Refusal(f"shims: {where} from and to must be two .sh, .js or .py paths of one language")
        if raw["kind"] in ("module", "verb") and ext != ".py":
            raise govkit.Refusal(f"shims: {where} is a {raw['kind']} row, so its paths end in .py")
        if raw["kind"] == "verb":
            flag = row["from-words"]
            if len(flag) != 1 or not flag[0].startswith("-"):
                raise govkit.Refusal(f"shims: {where} is a verb row, so its from names its script and exactly one flag")
            if not VERB_SLUG.fullmatch(raw["id"].split("/")[-1]):
                raise govkit.Refusal(f"shims: {where} is a verb row, so its id's slug is [a-z][a-z0-9-]*, "
                                     f"the name of its block's function")
        row["lang"] = LANGS[ext]
        row["policy"] = govkit.resolve_prefix_token("{prefix}/policy", troot)
        rows.append(row)
    return rows


SH_TEMPLATE = r"""#!/usr/bin/env bash
# @MARKER@ — rendered by shims.py from shims.toml; edit the row, never this file.
# @FROM@ moved to @TO@: this forwarder is held until install.deprecation-window closes it.
case "${BASH_SOURCE[0]}" in */*) _shim_here=${BASH_SOURCE[0]%/*} ;; *) _shim_here=. ;; esac
_shim_mode=warn _shim_why=@WHY@
if _shim_out=$(bash "$_shim_here/@POLICY@/policy-shim.sh" get install.on-shim-call </dev/null 2>/dev/null); then
  case "$_shim_out" in
    *'"value": "journal"}') _shim_mode=journal _shim_why="" ;;
    *'"value": "warn"}') _shim_why="" ;;
  esac
fi
[ "$_shim_mode" = journal ] || printf '%s%s\n' @MOVED@ "$_shim_why" >&2
_shim_log=$(git rev-parse --is-inside-work-tree --git-path @JOURNAL@ </dev/null 2>/dev/null) || _shim_log=""
case "$_shim_log" in
  true$'\n'?*)
    _shim_log=${_shim_log#true$'\n'}
    { mkdir -p "${_shim_log%/*}" && printf '%s%s%s%s%s\n' @J1@ "$(date -u +%Y-%m-%dT%H:%M:%SZ)" @J2@ "$_shim_mode" '"}' >>"$_shim_log"; } 2>/dev/null ;;
  *) printf '%s\n' @NOGIT@ >&2 ;;
esac
exec bash "$_shim_here/@TO_REL@" "$@"
"""

JS_TEMPLATE = r"""#!/usr/bin/env node
// @MARKER@ — rendered by shims.py from shims.toml; edit the row, never this file.
// @FROM@ moved to @TO@: this forwarder is held until install.deprecation-window closes it.
"use strict";
const fs = require("fs");
const path = require("path");
const { spawnSync } = require("child_process");
let mode = "warn";
let why = @WHY@;
try {
  const hit = require(path.join(__dirname, @POLICY@, "policy-mirror.js")).readPolicy("install.on-shim-call", { repo: process.cwd() });
  if (hit.value === "journal" || hit.value === "warn") [mode, why] = [hit.value, ""];  // census: kept alias-compare homonym: the shim install.on-shim-call mode
} catch (_e) {
  // a read that fails reads warn, and the line says so; it never blocks the forward
}
if (mode !== "journal") process.stderr.write(@MOVED@ + why + "\n");  // census: kept alias-compare homonym: the shim install.on-shim-call mode
const g = spawnSync("git", ["rev-parse", "--is-inside-work-tree", "--git-path", @JOURNAL@], { encoding: "utf8", stdio: ["ignore", "pipe", "ignore"], windowsHide: true });
const lines = g.status === 0 ? g.stdout.split(/\r?\n/) : [];
if (lines[0] === "true" && lines[1]) {
  try {
    fs.mkdirSync(path.dirname(lines[1]), { recursive: true });
    const utc = new Date().toISOString().replace(/\.\d+Z$/, "Z");
    fs.appendFileSync(lines[1], JSON.stringify({ utc, shim: @ID@, from: @FROM_Q@, to: @TO_Q@, mode }) + "\n");
  } catch (_e) {
    // a journal that cannot be written never blocks the forward
  }
} else process.stderr.write(@NOGIT@ + "\n");
// The child's outcome, mapped in full (TOOL-dSafePassage-26 S34): a target that never started is 127
// with its error printed, a missing target file among them; a signal is 128 plus its number.
const target = path.join(__dirname, @TO_REL@);
const r = fs.existsSync(target)
  ? spawnSync(process.execPath, [target, ...process.argv.slice(2)], { stdio: "inherit" })
  : { error: new Error(`ENOENT: no target at ${target}`) };
if (r.error) {
  process.stderr.write(@NOSTART@ + r.error.message + "\n");
  process.exit(127);
}
if (r.signal) process.exit(128 + (require("os").constants.signals[r.signal] || 0));
process.exit(r.status);
"""

# The `py` prelude's parts, held once for the `py` template and the `verb` block (TOOL-dTotalRecall-20
# S3): its imports and its directory line, indented four spaces inside a `verb` block, and its body,
# the stderr line under `warn` and the journal line under both, already a function's body in either.
PY_IMPORTS = r"""import json as _shim_json
import os as _shim_os
import subprocess as _shim_sp
import sys as _shim_sys
import time as _shim_time
"""

PY_HERE = r"""_SHIM_HERE = _shim_os.path.dirname(_shim_os.path.abspath(__file__))
"""

PY_PRELUDE_BODY = r"""    # a read that fails reads warn, and the line says so; neither branch blocks the forward
    mode, why = "warn", @WHY@
    try:
        p = _shim_sp.run([_shim_sys.executable, _shim_os.path.join(_SHIM_HERE, @POLICY@, "policy.py"), "get", @KEY@],
                         stdin=_shim_sp.DEVNULL, capture_output=True, text=True)
        if p.returncode == 0 and p.stdout.strip() in ("warn", "journal"):  # census: kept alias-compare homonym: the shim install.on-shim-call mode
            mode, why = p.stdout.strip(), ""
    except OSError:
        pass
    if mode != "journal":  # census: kept alias-compare homonym: the shim install.on-shim-call mode
        print(@MOVED@ + why, file=_shim_sys.stderr)
    try:
        g = _shim_sp.run(["git", "rev-parse", "--is-inside-work-tree", "--git-path", @JOURNAL@],
                         stdin=_shim_sp.DEVNULL, capture_output=True, text=True)
        lines = g.stdout.splitlines() if g.returncode == 0 else []
    except OSError:
        lines = []
    if lines[:1] == ["true"] and len(lines) > 1:
        line = {"utc": _shim_time.strftime("%Y-%m-%dT%H:%M:%SZ", _shim_time.gmtime()), "shim": @ID@,
                "from": @FROM_Q@, "to": @TO_Q@, "mode": mode}
        try:
            _shim_os.makedirs(_shim_os.path.dirname(lines[1]) or ".", exist_ok=True)
            with open(lines[1], "a", encoding="utf-8", newline="\n") as f:
                f.write(_shim_json.dumps(line) + "\n")
        except OSError:
            pass
    else:
        print(@NOGIT@, file=_shim_sys.stderr)
"""

PY_PRELUDE = (r"""# @MARKER@ — rendered by shims.py from shims.toml; edit the row, never this file.
# @FROM@ moved to @TO@: this forwarder is held until install.deprecation-window closes it.
""" + PY_IMPORTS + "\n" + PY_HERE + "\n\ndef _run_shim_prelude():\n" + PY_PRELUDE_BODY + r"""

_run_shim_prelude()
_SHIM_TARGET = _shim_os.path.join(_SHIM_HERE, @TO_REL@)
""")

# A `verb` row's paths as its block names them in its line and journal: its own directory relative to
# the enclosing checkout, DERIVED at the call as tree_lib.py#kit_rel derives it, never spelled, because
# the block sits inside a shipped script and an adopter installs it at its own prefix. A block outside
# any checkout names its directory's base name. Its header comment spells the row's paths through the
# drained `{prefix}/` token for the same reason.
PY_VERB_NAMES = r"""    _shim_rel = _shim_os.path.basename(_SHIM_HERE)
    _shim_anc = _SHIM_HERE
    while True:
        if _shim_os.path.exists(_shim_os.path.join(_shim_anc, ".git")):
            _shim_rel = _shim_os.path.relpath(_SHIM_HERE, _shim_anc).replace(_shim_os.sep, "/")  # gov:one-root — a walk up its own ancestors
            break
        _shim_up = _shim_os.path.dirname(_shim_anc)
        if _shim_up == _shim_anc:
            break
        _shim_anc = _shim_up
    _shim_src = _shim_rel + "/" + @FROM_TAIL@
    _shim_dst = _shim_os.path.normpath(_shim_rel + "/" + @TO_TAIL@).replace(_shim_os.sep, "/") + @TO_WORDS_TAIL@
"""

# A `verb` row's block, placed above its script's `def main(` line: one function, so no statement of
# it runs at import and two blocks in one script share no name. Its forward runs the `to` script as
# `__main__` under its own path, its words and the caller's arguments, so the call exits as it does.
PY_VERB_BLOCK = (r"""# >>> @MARKER@
# @FROM@ moved to @TO@: this forwarder is held until install.deprecation-window closes it.
# Rendered by shims.py from shims.toml; edit the row, never this block.
def run_shim_@SLUG@(argv):
""" + textwrap.indent(PY_IMPORTS + "import runpy as _shim_runpy\n", "    ") + "\n"
    + textwrap.indent(PY_HERE, "    ") + PY_VERB_NAMES + PY_PRELUDE_BODY + r"""    _SHIM_TARGET = _shim_os.path.join(_SHIM_HERE, @TO_REL@)
    _shim_sys.argv = [_SHIM_TARGET, @TO_WORDS@*argv]
    _shim_runpy.run_path(_SHIM_TARGET, run_name="__main__")
    return 0
# <<< @MARKER@
""")

PY_COMMAND_TAIL = r"""import runpy as _shim_runpy

_shim_sys.argv[0] = _SHIM_TARGET
_shim_sys.path[0] = _shim_os.path.dirname(_SHIM_TARGET)
_shim_runpy.run_path(_SHIM_TARGET, run_name="__main__")
"""

PY_MODULE_TAIL = r"""import importlib.util as _shim_iu

_shim_sys.path.insert(0, _shim_os.path.dirname(_SHIM_TARGET))
_shim_spec = _shim_iu.spec_from_file_location(__name__, _SHIM_TARGET)
_shim_mod = _shim_iu.module_from_spec(_shim_spec)
_shim_spec.loader.exec_module(_shim_mod)
_shim_sys.modules[__name__] = _shim_mod
"""


def render_shim(row: dict) -> str:
    """The forwarder `row` renders: its language's template with its marker line, its target and the
    policy kit spelled relative to the forwarder's own directory, so it works at any install prefix,
    and every literal quoted for its language. A `verb` row renders its block, the `py` prelude inside
    one function, its lines and journal naming each path with its words (TOOL-dTotalRecall-20 S3)."""
    here = posixpath.dirname(row["from"]) or "."
    to_rel = posixpath.relpath(row["to"], here)
    policy_rel = posixpath.relpath(row["policy"], here)
    src = " ".join([row["from"], *row.get("from-words", [])])
    dst = " ".join([row["to"], *row.get("to-words", [])])
    moved = (f"gov: {src} has moved to {dst}; this forwarder is held only until "
             f"its deprecation window closes")
    why = " (the policy could not be read, so this reads warn)"
    nogit = f"gov: shim {row['id']} journaled nothing: the call runs outside a git work tree"
    if row["lang"] == "sh":
        q = shlex.quote
        j1 = '{"utc": "'
        j2 = ('", "shim": ' + json.dumps(row["id"]) + ', "from": ' + json.dumps(row["from"])
              + ', "to": ' + json.dumps(row["to"]) + ', "mode": "')
        subs = {"@WHY@": q(why), "@POLICY@": policy_rel, "@MOVED@": q(moved), "@JOURNAL@": JOURNAL,
                "@J1@": q(j1), "@J2@": q(j2), "@NOGIT@": q(nogit), "@TO_REL@": to_rel}
        text = SH_TEMPLATE
    else:
        q = json.dumps
        subs = {"@WHY@": q(why), "@POLICY@": q(policy_rel), "@MOVED@": q(moved), "@JOURNAL@": q(JOURNAL),
                "@NOGIT@": q(nogit), "@TO_REL@": q(to_rel), "@ID@": q(row["id"]),
                "@FROM_Q@": q(src), "@TO_Q@": q(dst), "@KEY@": q("install.on-shim-call"),
                "@NOSTART@": q(f"gov: shim {row['id']} could not start its target: ")}
        if row["lang"] == "js":
            text = JS_TEMPLATE
        elif row["kind"] == "verb":
            text = PY_VERB_BLOCK
            moved_q = ('"gov: " + _shim_src + " has moved to " + _shim_dst + '
                       + q("; this forwarder is held only until its deprecation window closes"))
            subs |= {"@SLUG@": row["id"].split("/")[-1].replace("-", "_"),
                     "@TO_WORDS@": "".join(q(w) + ", " for w in row["to-words"]),
                     "@FROM_TAIL@": q(" ".join([posixpath.basename(row["from"]), *row["from-words"]])),
                     "@TO_TAIL@": q(to_rel),
                     "@TO_WORDS_TAIL@": q("".join(" " + w for w in row["to-words"])),
                     "@MOVED@": moved_q, "@FROM_Q@": "_shim_src", "@TO_Q@": "_shim_dst"}
            src = " ".join(["{prefix}/" + posixpath.relpath(row["from"], posixpath.dirname(posixpath.dirname(row["from"]))),
                            *row["from-words"]])
            dst = " ".join(["{prefix}/" + posixpath.relpath(row["to"], posixpath.dirname(posixpath.dirname(row["to"]))),
                            *row["to-words"]])
        else:
            text = PY_PRELUDE + (PY_MODULE_TAIL if row["kind"] == "module" else PY_COMMAND_TAIL)
    subs |= {"@MARKER@": f"{MARKER} {row['id']}", "@FROM@": src, "@TO@": dst}
    for k, v in subs.items():
        text = text.replace(k, v)
    return text


def extract_shim_block(text: str, shim_id: str) -> tuple[int, int] | None:
    """The span of the `verb` row `shim_id`'s block in a script's `text`, its open line through its close
    line's newline, or None where no line is its open marker. A malformed pair is `scan_pair`'s
    RegionError, naming the rule."""
    lines = text.split("\n")
    open_mark, close_mark = f"# >>> {MARKER} {shim_id}", f"# <<< {MARKER} {shim_id}"
    if not any(check_marker_line(line, open_mark) for line in lines):
        return None
    o, c = scan_pair(lines, open_mark, close_mark)
    start = sum(len(line) + 1 for line in lines[:o])
    return start, min(start + sum(len(line) + 1 for line in lines[o:c + 1]), len(text))


def write_shims(root) -> list[str]:
    """Render every open row's forwarder at its `from` path, LF, and return the paths written. A `verb`
    row's block replaces its present block between its markers, or is inserted above the script's
    `def main(` line; a script holding no such line, or an opened block never closed, is a Refusal."""
    root = pathlib.Path(root)
    wrote = []
    for row in read_shim_rows(root):
        if row["closed"]:
            continue
        dest = root / row["from"]
        text = render_shim(row)
        if row["kind"] == "verb":
            try:
                script = dest.read_bytes().decode("utf-8")
            except (OSError, UnicodeDecodeError) as exc:
                raise govkit.Refusal(f"shims: {row['id']}: cannot read {row['from']}: {exc}") from None
            try:
                hit = extract_shim_block(script, row["id"])
            except RegionError as exc:
                raise govkit.Refusal(f"shims: {row['id']}: {row['from']} holds a malformed block, "
                                     f"rule {exc.rule}: {exc}") from None
            at = re.search(r"^def main\(", script, re.M)
            if hit is None and at is None:
                raise govkit.Refusal(f"shims: {row['id']}: {row['from']} has no `def main(` line to place its block above")
            new = (script[:hit[0]] + text + script[hit[1]:] if hit
                   else script[:at.start()] + text + "\n\n" + script[at.start():])
            if new != script:
                dest.write_bytes(new.encode("utf-8"))
                wrote.append(row["from"])
            continue
        if not dest.is_file() or dest.read_bytes() != text.encode("utf-8"):
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(text.encode("utf-8"))
            wrote.append(row["from"])
    return wrote


def check_shim_parity(root) -> tuple[int, list[str]]:
    """-> (rows graded, findings): an open row whose forwarder is absent or differs from its render,
    and a closed row whose file is still present. A `verb` row's script stays, so its BLOCK is graded:
    absent or differing from its render while the row is open, still present once it is closed."""
    root = pathlib.Path(root)
    rows = read_shim_rows(root)
    findings = []
    for row in rows:
        dest = root / row["from"]
        if row["kind"] == "verb":
            script = dest.read_bytes().decode("utf-8", "replace") if dest.is_file() else ""
            opened = re.search(rf"^# >>> {re.escape(MARKER)} {re.escape(row['id'])}$", script, re.M)
            try:
                hit = extract_shim_block(script, row["id"])
            except RegionError as exc:
                findings.append(f"shims: {row['id']}'s block in {row['from']} is malformed, rule {exc.rule}: {exc}")
                continue
            if row["closed"]:
                if opened:
                    findings.append(f"shims: {row['id']} is closed and its block in {row['from']} is still present")
            elif hit is None:
                findings.append(f"shims: {row['id']} has no block in {row['from']}; run shims.py --write")
            elif script[hit[0]:hit[1]] != render_shim(row):
                findings.append(f"shims: {row['id']}'s block in {row['from']} differs from its render; "
                                f"a forwarder is never edited by hand, run shims.py --write")
            continue
        if row["closed"]:
            if dest.exists():
                findings.append(f"shims: {row['id']} is closed and {row['from']} is still present")
        elif not dest.is_file():
            findings.append(f"shims: {row['id']} has no forwarder at {row['from']}; run shims.py --write")
        elif dest.read_bytes() != render_shim(row).encode("utf-8"):
            findings.append(f"shims: {row['id']}'s forwarder {row['from']} differs from its render; "
                            f"a forwarder is never edited by hand, run shims.py --write")
    return len(rows), findings


def read_releases(root) -> list[str]:
    """The release commits cut in `root`, oldest first: the `sha` column of `kit_release.py`'s one tag
    reader, loaded here since that module's cases load this one. None where no release tag is here
    (NO_RELEASE says why)."""
    import kit_release
    return [row["sha"] for row in kit_release.read_release_tags(root)]


def run_git(root, *args: str) -> subprocess.CompletedProcess:
    env = {k: v for k, v in os.environ.items() if k not in GIT_LOCATION_VARS}
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, env=env)


def resolve_shim_landing(root, shim_id: str) -> str:
    """The oldest commit on the default branch's first-parent history whose `shims.toml` carries the
    row `shim_id`, or "" when no landed commit does. The default branch is the remote ladder's,
    the remote's ref first and the local branch after it, `main` where the ladder names none.

    The landing is the step rows' one derivation (TOOL-dSafePassage-26 S16): the first first-parent
    blob holding a `[[shim]]` row with exactly that id, never a substring search, so an id another
    id begins with, or one a comment spells first, lands at its own row."""
    remote, branch, _observed, refusal = govkit.resolve_remote(root)
    if refusal:
        return ""
    branch = branch or "main"
    tr = govkit.derive_tool_root(root)
    rel = "/".join([*([tr] if tr else []), govkit.GOVKIT_DIR.name, SHIMS_NAME])
    for ref in ([f"refs/remotes/{remote}/{branch}"] if remote else []) + [f"refs/heads/{branch}"]:
        if run_git(root, "rev-parse", "--verify", "-q", f"{ref}^{{commit}}").returncode != 0:
            continue
        try:
            hit = govkit.upgrade_steps.derive_introduced(root, ref, [rel], "shim", [shim_id])
        except govkit.Refusal:
            return ""
        return hit[shim_id][0] if shim_id in hit else ""
    return ""


def derive_shim_window(landing: str, releases: list[str], window: int, root) -> tuple[bool, int]:
    """-> (may close, releases since): a row landed at `landing` may close when at least one release
    has been cut and at least `window` of `releases` descend from `landing`, a release at the landing
    commit included. A row on no landed commit is held. `root` is the repository git asks."""
    since = sum(run_git(root, "merge-base", "--is-ancestor", landing, r).returncode == 0
                for r in releases) if landing else 0
    return bool(landing and releases) and since >= window, since


def check_shim_windows(root, releases=None) -> list[str]:
    """One refusal line per `closed = true` row its window does not yet allow. A refused read of
    `install.deprecation-window`, or no policy kit, holds every closed row."""
    rows = [r for r in read_shim_rows(root) if r["closed"]]
    if not rows:
        return []
    why = ""
    if releases is None:
        try:
            releases, why = read_releases(root), NO_RELEASE
        except govkit.Refusal as exc:
            return [f"shims: {r['id']} is closed and held: the releases could not be read: {exc}" for r in rows]
    try:
        window = int(govkit.read_policy_value("install.deprecation-window", root)[0])
    except (LookupError, govkit.Refusal, ValueError, TypeError) as exc:
        return [f"shims: {r['id']} is closed and held: install.deprecation-window could not be read: {exc}"
                for r in rows]
    out = []
    for r in rows:
        landing = resolve_shim_landing(root, r["id"])
        allowed, since = derive_shim_window(landing, releases, window, root)
        if allowed:
            continue
        out.append(f"shims: {r['id']} is closed and held: landed at {landing[:8] or 'no default-branch commit'}, "
                   f"{since} release(s) cut since of {len(releases)}, window {window}"
                   + (f" ({why})" if why and not releases else ""))
    return out


# ------------------------------------------------------------------------------------- the fixture
TARGETS = {
    "sh": 'printf "args:"; for a in "$@"; do printf " [%s]" "$a"; done; printf "\\n"\n'
          'printf "stdin: [%s]\\n" "$(cat)"\nexit 3\n',
    "js": 'const input = require("fs").readFileSync(0, "utf8");\n'
          'console.log("args:" + process.argv.slice(2).map((a) => ` [${a}]`).join(""));\n'
          'console.log(`stdin: [${input}]`);\nprocess.exit(3);\n',
    "py": 'import sys\nimport sib\nprint("args:" + "".join(f" [{a}]" for a in sys.argv[1:]))\n'
          'print(f"stdin: [{sys.stdin.read()}]")\nsys.exit(sib.CODE)\n',
    "module": 'import sys\nimport sib\nNAME = "newmod"\n\n\ndef main(argv):\n'
              '    print("args:" + "".join(f" [{a}]" for a in argv))\n'
              '    print(f"stdin: [{sys.stdin.read()}]")\n    return sib.CODE\n',
}
# The py targets import this sibling by bare name, as a moved module's own imports do (S35).
SIBLING = "CODE = 3\n"
# The scratch tree's install prefix and the two kit directories it lays out, each named once so
# every fixture path is joined from names (TOOL-dSafePassage-82 S3).
FIXTURE_PREFIX = "tools"
FIXTURE_GOVKIT = "govkit"
FIXTURE_POLICY = "policy"
CALLER = ('import os\nimport sys\n\nimport oldmod\n\n'
          'print("names: " + oldmod.NAME + " " + os.path.basename(oldmod.__file__))\n'
          'sys.exit(oldmod.main(sys.argv[1:]))\n')


def build_scratch(t: pathlib.Path) -> None:
    run_git(t, "init", "-q", "-b", "main")
    run_git(t, "config", "commit.gpgsign", "false")
    run_git(t, "config", "user.email", "shims@fixture.invalid")
    run_git(t, "config", "user.name", "shims fixture")
    run_git(t, "config", "core.autocrlf", "false")
    (t / FIXTURE_PREFIX / FIXTURE_GOVKIT).mkdir(parents=True)
    (t / FIXTURE_PREFIX / FIXTURE_GOVKIT / govkit.REGISTRY_NAME).write_text("", encoding="utf-8")


def run_commit(t: pathlib.Path, msg: str) -> str:
    run_git(t, "add", "-A")
    run_git(t, "-c", "core.hooksPath=/dev/null", "commit", "-qm", msg)
    return run_git(t, "rev-parse", "HEAD").stdout.strip()


def write_policy(t: pathlib.Path, body: str) -> None:
    (t / ".governance").mkdir(exist_ok=True)
    (t / ".governance" / "policy.toml").write_text(body, encoding="utf-8", newline="\n")


def run_forward_plant(t: pathlib.Path, lang: str, mode: str) -> int:
    ext = ".py" if lang == "module" else f".{lang}"
    stem_old, stem_new = ("oldmod", "newmod") if lang == "module" else ("old", "new")
    row = {"id": f"fixture/moved-{lang}", "kind": "module" if lang == "module" else "command",
           "from": f"tools/demo/{stem_old}{ext}", "to": f"tools/moved/{stem_new}{ext}", "closed": False,
           "lang": "py" if lang == "module" else lang, "policy": f"{FIXTURE_PREFIX}/{FIXTURE_POLICY}"}
    kit = pathlib.Path(govkit.resolve_kit_dir("policy", "policy.py", govkit.GOVKIT_DIR))
    shutil.copytree(kit, t / FIXTURE_PREFIX / FIXTURE_POLICY,
                    ignore=shutil.ignore_patterns("__pycache__", "*.test.sh", *govkit.derive_withheld_names(kit)))
    files = [(row["to"], TARGETS[lang]), (row["from"], render_shim(row))]
    if lang in ("py", "module"):
        files.append((posixpath.join(posixpath.dirname(row["to"]), "sib.py"), SIBLING))
    for rel, text in files:
        (t / rel).parent.mkdir(parents=True, exist_ok=True)
        (t / rel).write_bytes(text.encode("utf-8"))
    if lang == "module":
        (t / FIXTURE_PREFIX / "demo" / "caller.py").write_bytes(CALLER.encode("utf-8"))
    if mode != "unset":
        write_policy(t, f'[install]\non-shim-call = "{mode}"\n')
    run_commit(t, f"a moved surface, mode {mode}")
    mirror = subprocess.run([sys.executable, str(t / FIXTURE_PREFIX / FIXTURE_POLICY / "policy.py"), "mirror", "--write"],
                            cwd=t, capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL)
    if mirror.returncode == 0:
        run_commit(t, "the policy mirror")
    rendered = render_shim(row).splitlines()
    to_spelled = posixpath.relpath(row["to"], posixpath.dirname(row["from"]))
    first = {"sh": "#!/usr/bin/env bash", "js": "#!/usr/bin/env node"}.get(
        row["lang"], f"# {MARKER} {row['id']} — rendered by shims.py from shims.toml; edit the row, never this file.")
    marker = next((ln.split(MARKER, 1)[1].split()[0] for ln in rendered if MARKER in ln), "none")
    body = render_shim(row)
    obs = [("first line", rendered[0], first), ("marker", f"{MARKER} {marker}", f"{MARKER} {row['id']}"),
           ("target", to_spelled, "../moved/" + posixpath.basename(row["to"])),
           ("target spelled relative to the forwarder", str(to_spelled in body and not posixpath.isabs(to_spelled)
                                                          and "{prefix}" not in body and t.as_posix() not in body), "True")]
    if lang == "sh":
        argv = [govkit.resolve_bash(), row["from"]]
    elif lang == "js":
        node = shutil.which("node")
        if not node:
            print("shims fixture: cannot observe: node not found on PATH")
            return 2
        argv = [node, row["from"]]
    else:
        argv = [sys.executable, "tools/demo/caller.py" if lang == "module" else row["from"]]
    env = {k: v for k, v in os.environ.items() if k not in GIT_LOCATION_VARS}
    p = subprocess.run([*argv, "a", "b c"], cwd=t, input="in", capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env=env)
    out = p.stdout.splitlines()
    err = [ln for ln in p.stderr.splitlines() if ln.strip()]
    jpath = t / run_git(t, "rev-parse", "--git-path", JOURNAL).stdout.strip()
    jlines = jpath.read_text(encoding="utf-8").splitlines() if jpath.is_file() else []
    expect_err = "none" if mode == "journal" else (  # census: kept alias-compare homonym: the shim install.on-shim-call mode
        f"gov: {row['from']} has moved to {row['to']}; this forwarder is held only until its deprecation "
        f"window closes" + (" (the policy could not be read, so this reads warn)" if mode == "bogus" else ""))
    obs += [("exit", str(p.returncode), "3"),
            ("args", next((ln for ln in out if ln.startswith("args:")), "none"), "args: [a] [b c]"),
            ("stdin", next((ln for ln in out if ln.startswith("stdin:")), "none"), "stdin: [in]"),
            ("stderr", " | ".join(err) or "none", expect_err),
            ("journal", f"{len(jlines)} line(s)", "1 line(s)")]
    if lang == "module":
        obs.append(("names", next((ln for ln in out if ln.startswith("names:")), "none"), "names: newmod newmod.py"))
    try:
        entry = json.loads(jlines[0]) if jlines else {}
    except ValueError:
        entry = {}
    want_mode = "journal" if mode == "journal" else "warn"  # census: kept alias-compare homonym: the shim install.on-shim-call mode
    obs.append(("journal line", " ".join(f"{k}={entry[k]}" for k in sorted(entry) if k != "utc") or "none",
                f"from={row['from']} mode={want_mode} shim={row['id']} to={row['to']}"))
    obs.append(("journal keys", ",".join(entry) or "none", "utc,shim,from,to,mode"))
    obs.append(("journal carries no argument", str(bool(jlines) and "b c" not in jlines[0] and '"a"' not in jlines[0]), "True"))
    return print_observations(f"plant {lang} · mode {mode}", obs)


def print_observations(case: str, obs: list[tuple[str, str, str]]) -> int:
    print(f"shims fixture: {case}")
    bad = 0
    for name, seen, want in obs:
        ok = seen == want
        bad += not ok
        print(f"  {name}: {seen} · expects {want} · {'ok' if ok else 'MISS'}")
    print(f"shims fixture: {len(obs) - bad} of {len(obs)} observation(s) matched")
    return 1 if bad else 0


def run_window_plant(t: pathlib.Path, window: int, n: int, unlanded: bool, expect: str) -> int:
    write_policy(t, f"[install]\ndeprecation-window = {window}\n")
    run_commit(t, f"window {window}")
    decl = t / FIXTURE_PREFIX / FIXTURE_GOVKIT / SHIMS_NAME
    row = ('[[shim]]\nid = "fixture/moved"\nkind = "command"\nfrom = "{prefix}/demo/old.sh"\n'
           'to = "{prefix}/demo/new.sh"\nclosed = false\n')
    decl.write_text("" if unlanded else row, encoding="utf-8", newline="\n")
    run_commit(t, "the row lands")
    releases = []
    for i in range(n):
        (t / "release.txt").write_text(f"{i}\n", encoding="utf-8")
        releases.append(run_commit(t, f"release {i + 1}"))
    decl.write_text(row.replace("closed = false", "closed = true"), encoding="utf-8", newline="\n")
    found = check_shim_windows(t, releases)
    for line in found:
        print(f"  {line}")
    return print_observations(f"plant window · window {window} · {n} release(s)"
                              f"{' · unlanded' if unlanded else ''}",
                              [("the closed row", "held" if found else "allowed", expect)])


def run_window_id_plant(t: pathlib.Path, plant: str) -> int:
    """`window-prefix-id`: a row whose id begins another row's lands after it. `window-comment-id`:
    the id is spelled in the file's header comment a commit before its row lands. Each id must
    resolve to the commit that landed its own row (S17)."""
    decl = t / FIXTURE_PREFIX / FIXTURE_GOVKIT / SHIMS_NAME
    row = ('[[shim]]\nid = "{id}"\nkind = "command"\nfrom = "{{prefix}}/demo/{f}.sh"\n'
           'to = "{{prefix}}/demo/new-{f}.sh"\nclosed = false\n')
    if plant == "window-prefix-id":
        decl.write_text(row.format(id="fixture/moved-on", f="a"), encoding="utf-8", newline="\n")
        first = run_commit(t, "the longer id lands")
        decl.write_text(row.format(id="fixture/moved-on", f="a") + "\n" + row.format(id="fixture/moved", f="b"),
                        encoding="utf-8", newline="\n")
        want = {"fixture/moved-on": first, "fixture/moved": run_commit(t, "the id it begins with lands")}
    else:
        head = '# "fixture/moved" lands in the next commit\n'
        decl.write_text(head, encoding="utf-8", newline="\n")
        run_commit(t, "a comment spells the id")
        decl.write_text(head + row.format(id="fixture/moved", f="b"), encoding="utf-8", newline="\n")
        want = {"fixture/moved": run_commit(t, "the row lands")}
    return print_observations(f"plant {plant}", [(f"{i} lands at", resolve_shim_landing(t, i) or "none", c)
                                                for i, c in want.items()])


def run_missing_target_plant(t: pathlib.Path, lang: str) -> int:
    """A `js` forwarder whose target was never written exits 127 printing the error (S34)."""
    node = shutil.which("node")
    if not node:
        print("shims fixture: cannot observe: node not found on PATH")
        return 2
    row = {"id": f"fixture/moved-{lang}", "kind": "command", "from": f"tools/demo/old.{lang}",
           "to": f"tools/moved/new.{lang}", "closed": False, "lang": lang, "policy": f"{FIXTURE_PREFIX}/{FIXTURE_POLICY}"}
    (t / FIXTURE_PREFIX / "demo").mkdir(parents=True, exist_ok=True)
    (t / row["from"]).write_bytes(render_shim(row).encode("utf-8"))
    env = {k: v for k, v in os.environ.items() if k not in GIT_LOCATION_VARS}
    p = subprocess.run([node, row["from"]], cwd=t, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", env=env, stdin=subprocess.DEVNULL)
    said = any("could not start its target" in ln for ln in p.stderr.splitlines())
    return print_observations(f"plant missing-target · lang {lang}", [
        ("exit", str(p.returncode), "127"), ("the error printed", str(said), "True")])


def run_parity_plant(t: pathlib.Path) -> int:
    (t / FIXTURE_PREFIX / FIXTURE_GOVKIT / SHIMS_NAME).write_text(
        '[[shim]]\nid = "fixture/moved"\nkind = "command"\nfrom = "{prefix}/demo/old.sh"\n'
        'to = "{prefix}/demo/new.sh"\nclosed = false\n', encoding="utf-8", newline="\n")
    write_shims(t)
    before = check_shim_parity(t)[1]
    with open(t / FIXTURE_PREFIX / "demo" / "old.sh", "a", encoding="utf-8", newline="\n") as f:
        f.write("echo edited by hand\n")
    after = check_shim_parity(t)[1]
    return print_observations("plant parity-edit", [
        ("--check exit on the render", str(int(bool(before))), "0"),
        ("--check exit on a forwarder edited by hand", str(int(bool(after))), "1"),
        ("its finding", (after or ["none"])[0].split(";")[0], "shims: fixture/moved's forwarder tools/demo/old.sh differs from its render")])


def run_fixture(plant: str, mode: str, window: int, releases: int, unlanded: bool,
                expect: str | None = None, lang: str = "js") -> int:
    # The scratch repository has no remote: a policy read there refuses when the calling shell sets
    # either of these (class fixture-inherits-ambient-machine-state), so the fixture drops both.
    for k in ("GOV_REMOTE", "GOV_DEFAULT_BRANCH"):
        os.environ.pop(k, None)
    t = pathlib.Path(tempfile.mkdtemp(prefix="shim-"))
    try:
        build_scratch(t)
        if plant == "window":
            return run_window_plant(t, window, releases, unlanded, expect)
        if plant in ("window-prefix-id", "window-comment-id"):
            return run_window_id_plant(t, plant)
        if plant == "missing-target":
            return run_missing_target_plant(t, lang)
        if plant == "parity-edit":
            return run_parity_plant(t)
        return run_forward_plant(t, plant, mode)
    except (govkit.Refusal, LookupError, OSError) as exc:
        print(f"shims fixture: cannot observe: {exc}")
        return 2
    finally:
        import step_gate  # noqa: E402, PLC0415  its scratch remover: git's objects are read-only on Windows
        try:
            step_gate.remove_scratch_tree(t)
        except OSError:
            pass


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="shims.py")
    verb = ap.add_mutually_exclusive_group(required=True)
    verb.add_argument("--write", action="store_true")
    verb.add_argument("--check", action="store_true")
    verb.add_argument("--fixture", action="store_true")
    ap.add_argument("--plant", choices=("sh", "js", "py", "module", "window", "window-prefix-id",
                                        "window-comment-id", "missing-target", "parity-edit"))
    ap.add_argument("--mode", choices=("warn", "journal", "unset", "bogus"), default="warn")
    ap.add_argument("--window", type=int, choices=(0, 1, 2, 4), default=2)
    ap.add_argument("--releases", type=int, default=0)
    ap.add_argument("--unlanded", action="store_true")
    ap.add_argument("--expect", choices=("held", "allowed"))
    ap.add_argument("--lang", choices=("js",), default="js")
    args = ap.parse_args(argv)
    if args.fixture:
        if not args.plant:
            ap.error("--fixture needs --plant")
        if (args.plant == "window") != bool(args.expect):
            ap.error("--expect held|allowed goes with --plant window, and only with it")
        return run_fixture(args.plant, args.mode, args.window, args.releases, args.unlanded,
                           args.expect, args.lang)
    root = govkit.repo_root()
    try:
        if args.write:
            for rel in write_shims(root):
                print(f"shims: wrote {rel}")
        n, findings = check_shim_parity(root)
    except govkit.Refusal as exc:
        print(exc)
        return 2
    for f in findings:
        print(f)
    print(f"shims: {n} row(s) graded · {len(findings)} finding(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    raise SystemExit(main(sys.argv[1:]))
