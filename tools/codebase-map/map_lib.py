"""codebase-map kit — the portable engine (project-agnostic).

The self-verifying codebase map: per-feature DOSSIER files whose machine-readable claims are
CI-verified against live code inventories, a shrink-only BASELINE, deterministic GENERATED
artifacts with a byte-compare freshness gate, and a path->feature DIGEST for git ranges.

Two claim planes (the load-bearing design decision, learned the hard way):
- KEYED CLAIMS (the ratchet plane): dossiers claim EXACT KEYS from machine-enumerable
  inventories. The coverage gate operates ONLY here, both directions: a new unclaimed key
  fails, and a claim naming a dead key fails too — the map cannot rot into fiction.
- PATH GLOBS (the digest plane): used only by map_diff attribution; overlap legal, misses land
  in an explicit UNMAPPED bucket, NEVER gated.

This module is identical across repos. Project specifics live in TWO sibling files the adopting
repo owns: `.codebase-map.conf` at the repo root (paths) and `<kit-dir>/map_extractors.py`
(the EXTRACTORS dict — what is enumerable in THIS project). Everything here is stdlib-only,
at the interpreter floor python-floor.txt in gov's lib dir declares (tomllib).

The kit DIRECTORY is named `codebase-map` by convention (the gate resolves it by that name), but
its PREFIX under the repo root is free: `<repo-root>/codebase-map/` and
`<repo-root>/<prefix>/codebase-map/` are both supported — see repo_root/resolve_root.

Portability rules baked in (each was a review finding once — do not relax):
- every extractor FAILS CLOSED: a missing artifact or unexpected tree shape raises MapError,
  never returns a smaller inventory (the green-by-absence class);
- every path-derived key is POSIX-normalized (os.walk yields backslashes on Windows while CI
  renders on Linux — unnormalized keys flap the freshness gate per-platform);
- byte-compares are LF-normalized (CRLF checkouts);
- glob matching uses fnmatchcase (fnmatch normcases on Windows — attribution would diverge
  between platforms);
- file-kind inventories match EXTENSION SETS, not one literal filename (a `route.tsx` variant
  silently vanishing is the recurring "glob that skips a file class" bug).
"""

from __future__ import annotations

import ast
import json
import os
import subprocess
import sys
import re
import tomllib
from dataclasses import dataclass, field
from fnmatch import fnmatchcase
from pathlib import Path

# THE IDENTIFIER LEXER LIVES IN THIS KIT'S `extract_code.py`, the shared block the lexicon kit carries
# byte-identical too (TOOL-dTotalRecall-13 S6), found through the directory this module loads from,
# which every importer holds on `sys.path`; a reader loading this file by path (the docs leg's class
# readers) holds no such entry, so the directory is put there first. Imported BY NAME, so
# `map_lib.<name>` still resolves.
_KIT_DIR = str(Path(os.path.abspath(__file__)).parent)
if _KIT_DIR not in sys.path:
    sys.path.insert(0, _KIT_DIR)
from extract_code import (DEFINITION_CARRYING_EXTS, _DATA_EXTS, _IDENT_TOKEN_RE,  # noqa: F401
                          _LEX_PROFILES, _PROFILE_C, _PROFILE_PY, _PROFILE_SH, _PY_PREFIX_CHARS,
                          _TRIPLE_QUOTES, _identifier_tokens)

#: gov:kit codebase-map@1.47 — engine identity. Bump on any engine/render change; mirrored into the
#: generated artifacts as `codebase-map@<v>` so the deployer can grep the installed version.
KIT_CODEBASE_MAP_VERSION = "1.47"

#: The per-repo conf, at the adopting repo's ROOT. Also the MARKER resolve_root walks up for: a
#: repo that has adopted the kit has this file, and the kit needs no other declaration of where
#: the root is (a KIT_DIR key would be a second copy of what the filesystem already answers).
CONF_NAME = ".codebase-map.conf"

STATUS_VALUES = frozenset({"shipped", "shipped-dark", "building", "deferred"})

#: The forward reuse-menu heading, the one `## ` heading a dossier keeps (TOOL-dLinkedLibrary-19 S4):
#: its prose moved to a record its `Prose:` line names. Its presence is a GRACED check
#: (affordance_offenders) that skips dossiers on a shrink-only affordance-exempt list. Under it:
#: `seam:` paragraphs, or a single `none` paragraph (read_affordance_paragraphs, parse_affordance).
AFFORDANCE_HEADING = "## Reuse affordance"

#: Permissive default: PREFIX-anything id (override with a project grammar in map_extractors —
#: and if the project documents an id era as forward-only, keep the regex open there; a
#: validator hardcoding today's enum of node letters/prefixes blocks tomorrow's valid id.
DEFAULT_DECISION_ID_RE = re.compile(r"^[A-Z][A-Z0-9]{1,11}-[A-Za-z0-9][A-Za-z0-9-]*$")

_TOML_FENCE_RE = re.compile(r"^```toml[ \t]*\r?$(.*?)^```[ \t]*\r?$", re.MULTILINE | re.DOTALL)


class MapError(RuntimeError):
    """A codebase-map contract violation (malformed dossier, missing artifact, shape drift)."""


# ======================================================================================
# Repo root + conf
# ======================================================================================


def resolve_root(kit_dir: Path) -> Path:
    """The adopting repo's root, as a PURE function of where the kit dir sits — so the selftest
    can drive both install shapes without copying this module around.

    Walk UP from ``kit_dir`` and return the nearest ancestor holding ``CONF_NAME``; stop after the
    ancestor holding ``.git``; otherwise fall back to ``kit_dir``'s parent. That fallback IS the
    kit's original convention (a kit dir at ``<repo-root>/codebase-map/`` makes the parent the
    root), so a root-installed adopter with a conf and one without both resolve exactly as before.
    The walk is what makes a PREFIXED install work: at ``<repo-root>/<prefix>/codebase-map/`` the
    parent is ``<prefix>/`` and every derived path was wrong by one segment.

    The ``.git`` stop is not decoration. Worktrees are commonly kept INSIDE the primary tree (this
    repo puts them under ``.claude/worktrees/``), so an unbounded walk from a worktree's kit dir
    reaches the PRIMARY tree's conf and resolves MAP_ROOT into a different checkout. ``.git`` is a
    FILE in a worktree and a directory in a primary tree, so one ``exists()`` covers both, and the
    conf is tested BEFORE it so an adopted root that also holds ``.git`` still wins.

    Pure path math on ``abspath``, never ``resolve()``: a symlinked/junctioned kit dir must anchor
    to the ADOPTING repo, not to the link target's parent (the gate's walk-up and the adopter both
    accept that layout — this must agree with them). That guarantee is also why the root is not
    taken from ``git rev-parse --show-toplevel``, which resolves the junction away."""
    kit_dir = Path(os.path.abspath(kit_dir))
    for ancestor in kit_dir.parents:
        if (ancestor / CONF_NAME).is_file():
            return ancestor
        if (ancestor / ".git").exists():
            break
    return kit_dir.parent


def repo_root() -> Path:
    """The adopting repo's root for THIS installed copy of the kit. ``CODEBASE_MAP_ROOT``
    overrides (tests, exotic layouts); otherwise ``resolve_root`` of this file's own directory."""
    override = os.environ.get("CODEBASE_MAP_ROOT")
    if override:
        return Path(os.path.abspath(override))
    return resolve_root(kit_dir())


def kit_dir() -> Path:
    """THIS installed copy of the kit — the directory holding this module."""
    return Path(os.path.abspath(__file__)).parent


def relative_kit(kit: Path, root: Path) -> str:
    """``kit`` as a POSIX path relative to ``root`` — how a HUMAN must spell the kit from the repo
    root, which is how every remedy line and usage line in this kit must spell it.

    Pure, so the selftest can drive every install shape. POSIX because these strings land in
    generated artifacts that are byte-compared across a Windows and a Linux render. Falls back to
    the kit dir's NAME when it is not under ``root`` — that happens under a ``CODEBASE_MAP_ROOT``
    pointed at a fixture tree, and a stable fallback keeps those renders deterministic instead of
    embedding an absolute temp path."""
    try:
        return Path(os.path.abspath(kit)).relative_to(Path(os.path.abspath(root))).as_posix()
    except ValueError:
        return Path(kit).name


def kit_rel(root: Path | None = None) -> str:
    """This install's kit dir, relative to the repo root (e.g. ``codebase-map`` or
    ``<prefix>/codebase-map``)."""
    return relative_kit(kit_dir(), root or repo_root())


def regen_cmd(root: Path | None = None) -> str:
    """The regen command line, spelled for THIS install's prefix. Every remedy that tells a human
    to re-render must go through here: a remedy naming a path that does not exist is a dead end at
    exactly the moment someone is stuck, and the kit's whole convention is that its prefix is free."""
    return f"python {kit_rel(root)}/gen_map.py --write"


def require_adopted_root() -> Path:
    """The repo root, ASSERTED to carry the conf — for the entrypoints that read only committed
    artifacts and therefore have no project layer to fail closed for them (map_diff, dossier_move).

    Resolution answers WHERE the root is; this answers WHETHER anything was adopted there. They are
    deliberately separate: the library layer stays fail-open (a thin corpus is a thin shortlist, by
    design), while a CLI refuses. Without this, a mis-rooted lookup prints `corpus: 0 symbols` and
    `no seam fits` at exit 0, and a mis-rooted range digest reports every file UNMAPPED — both
    read as real answers derived from a real population. That is the green-by-absence class
    the whole kit exists to prevent, so the kit must not ship it."""
    root = repo_root()
    if (root / CONF_NAME).is_file():
        return root
    override = os.environ.get("CODEBASE_MAP_ROOT")
    kit_dir = Path(os.path.abspath(__file__)).parent
    raise MapError(
        f"no {CONF_NAME} at the resolved repo root — refusing to answer from an empty corpus.\n"
        f"  resolved root: {root}\n"
        f"  kit dir:       {kit_dir}\n"
        f"  root came from: {'CODEBASE_MAP_ROOT=' + override if override else 'the walk up from the kit dir'}\n"
        f"If this repo has adopted the kit, {CONF_NAME} belongs at its ROOT (the kit dir may live at\n"
        f"any prefix under it). If it has not, run the adopter: <kit-dir>/adopt-codebase-map.sh --scaffold."
    )


def load_conf(root: Path | None = None, name: str = CONF_NAME) -> dict[str, str]:
    """Parse ``.codebase-map.conf`` (plain KEY=VALUE shell assignments, ``#`` comments) —
    the same one-conf-both-worlds format the memory-tree kit uses, readable by bash AND here.
    ``name`` reads another conf of that grammar, as the house index reads ``.memory-tree.conf``'s
    LEG_MANIFEST and MEMORY_ROOT (TOOL-dLinkedLibrary-2 S2)."""
    path = (root or repo_root()) / name
    conf: dict[str, str] = {"MAP_ROOT": "memory/map"}
    if not path.is_file():
        return conf
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip().removeprefix("export ").strip()
        # TOOL-aRepatriatedFork-38 rev-3 (the closing review's C4): whitespace right after `=`
        # ends the assignment, so `K=   # note` is empty in bash, not the word `#`.
        if value[:1].isspace():
            conf[key] = ""
            continue
        value = value.strip()
        # match bash sourcing semantics for the restricted grammar the conf documents:
        # quoted values keep everything inside the quotes; unquoted values end at whitespace
        # (so an inline " # comment" can't leak into the value and diverge from bash)
        # TOOL-aRepatriatedFork-38: a quoted value ends at its MATCHING quote, whatever follows it.
        # Testing the first and last characters read `K="a b"  # note` as `"a`.
        close = value.find(value[0], 1) if value[:1] in {'"', "'"} else -1
        if close >= 0:
            value = value[1:close]
        else:
            value = value.split()[0] if value.split() else ""
        conf[key] = value
    return conf


def map_root(root: Path | None = None) -> Path:
    base = root or repo_root()
    return base / load_conf(base)["MAP_ROOT"]


# ======================================================================================
# Extractor helpers (the building blocks map_extractors.py composes)
# ======================================================================================


def no_subdirs(directory: Path, inventory: str, *, allow: frozenset[str] = frozenset({"__pycache__"})) -> None:
    """Fail-closed guard for deliberately-flat inventories: a future subdirectory must break
    the gate loudly, never escape a non-recursive walk silently."""
    if not directory.is_dir():
        raise MapError(f"{inventory}: expected directory missing: {directory}")
    unexpected = sorted(p.name for p in directory.iterdir() if p.is_dir() and p.name not in allow)
    if unexpected:
        raise MapError(
            f"{inventory}: unexpected subdirectories {unexpected} under {directory} — this "
            "inventory walks flat; extend the extractor before nesting the tree"
        )


def glob_inventory(directory: Path, pattern: str, inventory: str, *, exclude: frozenset[str] = frozenset(), flat: bool = True) -> list[str]:
    """Filenames matching ``pattern`` directly under ``directory`` (flat=True guards against
    nesting). Keys are bare filenames."""
    if flat:
        no_subdirs(directory, inventory)
    elif not directory.is_dir():
        raise MapError(f"{inventory}: expected directory missing: {directory}")
    return sorted(p.name for p in directory.glob(pattern) if p.name not in exclude)


def walk_file_keys(base: Path, filenames: frozenset[str], inventory: str, *, skip_top: frozenset[str] = frozenset()) -> list[str]:
    """POSIX-relative file paths for every file in ``filenames`` anywhere under ``base``.
    Pass the FULL extension set for a file kind (e.g. route.{ts,tsx,js,jsx}), never one
    literal name."""
    if not base.is_dir():
        raise MapError(f"{inventory}: expected directory missing: {base}")
    keys: list[str] = []
    for dirpath, dirnames, files in os.walk(base):
        rel = Path(dirpath).relative_to(base).as_posix()
        top = rel.split("/", 1)[0]
        if top in skip_top:
            dirnames[:] = []
            continue
        for name in files:
            if name in filenames:
                keys.append(name if rel == "." else f"{rel}/{name}")
    return sorted(keys)


def walk_dir_keys(base: Path, filenames: frozenset[str], inventory: str, *, root_key: str = "root") -> list[str]:
    """POSIX-relative DIRECTORY keys for every dir under ``base`` containing one of
    ``filenames`` (the screens-style inventory: the dir is the unit, e.g. Next.js pages)."""
    if not base.is_dir():
        raise MapError(f"{inventory}: expected directory missing: {base}")
    keys: list[str] = []
    for dirpath, _dirnames, files in os.walk(base):
        if filenames & set(files):
            rel = Path(dirpath).relative_to(base).as_posix()
            keys.append(root_key if rel == "." else rel)
    return sorted(keys)


def module_inventory(package_path: Path, inventory: str, *, prefix: str = "") -> list[str]:
    """Python module names directly under a package dir (flat; a subpackage fails loud)."""
    no_subdirs(package_path, inventory)
    return sorted(
        f"{prefix}{p.stem}" for p in package_path.glob("*.py") if p.stem != "__init__"
    )


def json_artifact_inventory(path: Path, inventory: str, extract) -> list[str]:
    """Keys from a generated JSON artifact — read DIRECTLY and fail-closed (runtime loaders
    are often fail-open by design; a coverage gate must not be)."""
    if not path.is_file():
        raise MapError(f"{inventory}: generated artifact missing: {path} (regenerate it)")
    try:
        keys = list(extract(json.loads(path.read_text(encoding="utf-8"))))
    except (json.JSONDecodeError, KeyError, TypeError) as exc:
        raise MapError(f"{inventory}: malformed {path}: {exc}") from exc
    if not keys:
        raise MapError(f"{inventory}: empty inventory from {path}")
    return sorted(keys)


# ======================================================================================
# Symbol-tier extractors (the SYMBOL recall tier — feed render_symbols_json only)
# ======================================================================================
#
# These build the reuse recall index: every reusable symbol as {id, kind, file}. Unlike the
# keyed inventories they are NEVER a ratchet (a new symbol must never fail CI), so they render
# to symbols.json only. Same fail-closed law as every extractor: a real parser where one is
# available (python_symbols uses ast), and a raise-on-unmatched enumeration floor elsewhere
# (enumerate_exports) — NEVER a regex that silently skips export forms it forgot (the
# green-by-absence hole: export default / re-exports / type / decorated classes).

#: kind vocabulary for a symbol row. Frozen — render_symbols_json rejects any other kind.
SYMBOL_KINDS = frozenset({"function", "class", "component", "const-export"})

_SKIP_DIRS = frozenset({"__pycache__", "node_modules", ".git", ".venv"})


def python_symbols(
    base: Path,
    layer: str,
    *,
    root: Path | None = None,
    skip_dirs: frozenset[str] = _SKIP_DIRS,
) -> list[dict[str, str]]:
    """SYMBOL extractor for a Python layer, real-parser-backed (the F1a case). Every PUBLIC
    module-level ``def``/``async def`` -> function and ``class`` -> class under ``base``, plus
    statically-listed ``__all__`` names not already captured -> const-export. ``file`` is
    POSIX-relative to ``root`` (repo root by default) so a reference scan can open it.

    Fail-closed: an ``ast`` SyntaxError raises MapError (never a smaller index). Decorated and
    async defs are captured natively — the case a hand-rolled regex drops, and the whole reason
    to prefer a real parser. Leading-underscore names are private by Python convention (skipped)
    and only module-body nodes count (a def nested in a class/try is not a top-level seam)."""
    root = root or repo_root()
    if not base.is_dir():
        raise MapError(f"{layer}: expected directory missing: {base}")
    out: list[dict[str, str]] = []
    for dirpath, dirnames, files in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in skip_dirs]
        for name in sorted(files):
            if not name.endswith(".py"):
                continue
            path = Path(dirpath) / name
            rel = path.relative_to(root).as_posix()
            try:
                mod = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            except SyntaxError as exc:
                raise MapError(f"{layer}: python parse error in {rel}: {exc}") from exc
            captured: set[str] = set()
            for node in mod.body:
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and not node.name.startswith("_"):
                    out.append({"id": node.name, "kind": "function", "file": rel})
                    captured.add(node.name)
                elif isinstance(node, ast.ClassDef) and not node.name.startswith("_"):
                    out.append({"id": node.name, "kind": "class", "file": rel})
                    captured.add(node.name)
            for exported in _static_all(mod):
                if exported not in captured and not exported.startswith("_"):
                    out.append({"id": exported, "kind": "const-export", "file": rel})
    return out


def _static_all(mod: ast.Module) -> list[str]:
    """``__all__`` entries when it is a plain list/tuple of string literals; [] otherwise.
    A dynamically-built ``__all__`` (concatenation, star-unpack) augments nothing — the
    def/class capture still stands (a documented recall floor, never a silent shrink)."""
    for node in mod.body:
        if isinstance(node, ast.Assign):
            targets = node.targets
        elif isinstance(node, ast.AnnAssign):
            targets = [node.target]
        else:
            continue
        if not any(isinstance(t, ast.Name) and t.id == "__all__" for t in targets):
            continue
        value = node.value
        if isinstance(value, (ast.List, ast.Tuple)):
            names = [e.value for e in value.elts if isinstance(e, ast.Constant) and isinstance(e.value, str)]
            if len(names) == len(value.elts):  # every element a string literal, else give up
                return names
        return []
    return []


#: Default JS/TS ``export`` rule set for enumerate_exports — the common floor. (regex, kind);
#: kind None = a recognized form with no runtime seam to index (types) or no name to recall by
#: (barrel re-exports, anonymous default). Order matters: default/async forms precede the bare
#: forms. Deliberately does NOT cover every TS form (e.g. `export abstract class`, `export
#: declare …`): an uncovered `export` RAISES, forcing the adopter to add a rule or use tsc,
#: rather than silently dropping the symbol. Extend it, or map a PascalCase const to
#: "component", in the project's map_extractors.py.
_JS_ID = r"(?P<id>[A-Za-z_$][\w$]*)"
JS_EXPORT_RULES: tuple[tuple[re.Pattern[str], str | None], ...] = (
    (re.compile(rf"export\s+default\s+async\s+function\s*\*?\s*{_JS_ID}"), "function"),
    (re.compile(rf"export\s+default\s+function\s*\*?\s*{_JS_ID}"), "function"),
    (re.compile(r"export\s+default\s+class\s+extends\b"), None),   # anonymous default class extending
    (re.compile(rf"export\s+default\s+class\s+{_JS_ID}"), "class"),
    (re.compile(rf"export\s+async\s+function\s*\*?\s*{_JS_ID}"), "function"),
    (re.compile(rf"export\s+function\s*\*?\s*{_JS_ID}"), "function"),
    (re.compile(rf"export\s+class\s+{_JS_ID}"), "class"),
    (re.compile(rf"export\s+(?:const|let|var)\s+{_JS_ID}"), "const-export"),
    (re.compile(r"export\s+type\s*\{"), None),               # type-only re-export
    (re.compile(rf"export\s+(?:type|interface|enum|namespace)\s+{_JS_ID}"), None),
    (re.compile(r"export\s*\{"), None),                       # named re-export (indexed at def site)
    (re.compile(r"export\s+\*"), None),                       # star re-export
    (re.compile(r"export\s+default\b"), None),                # anonymous default / default <expr>
)

def _remove_js_comments(text: str) -> str:
    """``text`` with every JS comment blanked, read in one walk that knows a string (TOOL-dMendedShelf-6 S1).

    Outside a ``'``, ``"`` or backtick string, a ``/* */`` span and a ``//`` comment to the end of its line
    become spaces, every newline they held kept, so line numbers hold and no two statements merge. Inside
    a string nothing is blanked: a quote opens one, a backslash escapes the next character, and the same
    quote closes it; a backtick string's ``${ }`` is read as part of the string. The regex strip this
    replaces read a prompt string's ``/*`` as a comment running to a ``*/`` hundreds of lines on, and the
    definitions between went unindexed. Ceiling: a regular-expression literal holding a quote opens a
    string here, because telling a regex literal from a division needs a parser."""
    out = list(text)
    i, n = 0, len(text)
    while i < n:
        ch = text[i]
        if ch in "'\"`":
            i += 1
            while i < n and text[i] != ch:
                i += 2 if text[i] == "\\" else 1
            i += 1
        elif text.startswith("/*", i):
            end = text.find("*/", i + 2)
            end = n if end < 0 else end + 2
            for j in range(i, end):
                if out[j] != "\n":
                    out[j] = " "
            i = end
        elif text.startswith("//", i):
            end = text.find("\n", i)
            end = n if end < 0 else end
            for j in range(i, end):
                out[j] = " "
            i = end
        else:
            i += 1
    return "".join(out)


#: Statement-leading DEFINITION forms for a JS/TS layer — the companion to JS_EXPORT_RULES, which
#: sees only what a file exports. (regex, kind). `export` prefixes are optional here: a form that is
#: both a definition and an export is emitted by both scans and deduped on `(id, file)`.
JS_DEFINITION_RULES: tuple[tuple[re.Pattern[str], str], ...] = (
    # `function(?:\s*\*\s*|\s+)` and NOT `function\s*\*?\s*`: the permissive form lets the keyword
    # run straight into the name, so a line of prose beginning "functionality, duplicate or …"
    # inside a prompt string was indexed as a function named `ality`. Measured — it was the one row
    # by which this probe disagreed with the lexicon's independently-authored set.
    (re.compile(rf"^\s*(?:export\s+)?(?:default\s+)?(?:async\s+)?function(?:\s*\*\s*|\s+){_JS_ID}",
                re.M), "function"),
    (re.compile(rf"^\s*(?:export\s+)?(?:default\s+)?class\s+{_JS_ID}", re.M), "class"),
    (re.compile(rf"^\s*(?:export\s+)?(?:const|let|var)\s+{_JS_ID}\s*=\s*(?:async\s*)?"
                r"(?:function\b|\([^)]*\)\s*=>|[A-Za-z_$][\w$]*\s*=>)", re.M), "function"),
)


def scan_js_definitions(
    base: Path,
    layer: str,
    *,
    extensions: frozenset[str] = frozenset({".js"}),
    rules: tuple[tuple[re.Pattern[str], str], ...] = JS_DEFINITION_RULES,
    root: Path | None = None,
    skip_dirs: frozenset[str] = _SKIP_DIRS,
) -> list[dict[str, str]]:
    """SYMBOL extractor for a JS layer's DEFINITIONS, not only its exports.

    WHY THIS EXISTS, MEASURED. ``enumerate_exports`` guarantees completeness over ``export`` FORMS —
    an unrecognised one raises. It guarantees nothing about a file with no ``export`` line at all,
    and that is the shape this repo's own kit hooks have. Measured on gov at ``b4f0cf1c``: the six
    tracked ``tools/**/*.js`` carry **30** top-level definitions and the recall index carried **3**
    rows for that layer — the three workflow ``meta`` blocks, which are objects and are DISJOINT from
    the 30. So the index carried none of the definitions, and the behaviour-to-seam lookup could not see
    ``boundedK`` (the review kit's ``check-verifier-fanout.js``), the binder every fan-out consumer routes through.
    The comment that kept it that way read "accurate coverage of a layer with few exports, not a
    hole"; it was true about exports and false about the layer.

    Fail-closed, in the only direction available. There is no stdlib JS parser, so this is a probe
    and says so — its ceiling is a definition FORM the rule set forgot, and a definition spelled
    inside a template literal (the ceiling ``enumerate_exports`` documents for itself). What it does
    guarantee is a LIVENESS floor: a scanned file yielding ZERO symbols raises MapError naming it,
    because a probe that silently reads nothing is exactly how the hole above stayed invisible.
    Measured at 5966e3109 (2026-08-17): every one of the six files under ``tools/`` yielded at
    least one definition when this was written (19, 4, 1, 2, 2, 2), so the floor is a measurement
    rather than an assumption.

    Comments are stripped by ``_remove_js_comments``, the string-aware walk ``enumerate_exports`` shares:
    a ``/*`` or ``//`` inside a string stays text, and a comment's span keeps its own newlines so
    removing one never merges two statements onto one line. Its ceiling: a
    regular-expression literal holding a quote opens a string there, because telling one from a
    division needs a parser.
    """
    root = root or repo_root()
    if not base.is_dir():
        raise MapError(f"{layer}: expected directory missing: {base}")
    out: list[dict[str, str]] = []
    for dirpath, dirnames, files in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in skip_dirs]
        for name in sorted(files):
            if not any(name.endswith(ext) for ext in extensions):
                continue
            path = Path(dirpath) / name
            rel = path.relative_to(root).as_posix()
            text = _remove_js_comments(path.read_text(encoding="utf-8"))
            seen: set[str] = set()
            for rx, kind in rules:
                for mm in rx.finditer(text):
                    sym = mm.group("id")
                    if sym in seen:
                        continue
                    seen.add(sym)
                    out.append({"id": sym, "kind": kind, "file": rel})
            if not seen:
                raise MapError(
                    f"{layer}: {rel} yielded NO definition. A JS file with no top-level function or "
                    f"class is either not what this layer is for, or a form these rules forgot — "
                    f"raising rather than indexing less, which is how this layer went 30-to-3 unseen"
                )
    return out


def _has_top_level_comma(s: str) -> bool:
    """True if ``s`` has a comma at bracket-depth 0 — for an ``export const/let/var`` line, a second
    declarator (``a = 1, b = 2``). A comma inside ``()``/``[]``/``{}``/``<>`` (an array/object/call
    initializer, or a TS generic like ``Record<string, string>`` / ``forwardRef<A, B>``) is NOT a
    declarator separator and must not trip this. Ceiling (documented, rare): a bare ``<``/``>``
    comparison or bit-shift appearing before a genuine second declarator can mask it — use a real
    parser for full fidelity. Tracking ``<>`` fixes the common false positive: a single-declarator
    ``export const x: Generic<A, B> = …`` is overwhelmingly more common than that comparison case."""
    depth = 0
    for ch in s:
        if ch in "([{<":
            depth += 1
        elif ch in ")]}>":
            depth = max(0, depth - 1)
        elif ch == "," and depth == 0:
            return True
    return False


def enumerate_exports(
    base: Path,
    layer: str,
    *,
    extensions: frozenset[str],
    rules: tuple[tuple[re.Pattern[str], str | None], ...] = JS_EXPORT_RULES,
    marker: str = "export",
    root: Path | None = None,
    skip_dirs: frozenset[str] = _SKIP_DIRS,
) -> list[dict[str, str]]:
    """SYMBOL extractor floor for a layer with no available parser (the F1b case). Walks
    ``extensions`` files under ``base``; for each statement-leading ``marker`` line the FIRST
    matching (regex, kind) rule emits {id: group('id'), kind, file}. kind None = recognized but
    not indexed. A ``marker`` line matching NO rule RAISES MapError — that raise IS the
    completeness guarantee: a form the rule set forgot fails the gate loudly instead of
    vanishing (stronger than a parsed-vs-keyword count check, which cannot name the offender).

    ``file`` is POSIX-relative to ``root``. Ceilings (documented, not silent): comments are
    stripped by the string-aware ``_remove_js_comments``, which reads a regular-expression literal
    holding a quote as a string, and only statement-leading markers
    are scanned — a ``marker`` inside a multi-line template literal would false-positive RAISE
    (fail-closed direction) and a multi-name ``export { a, b }`` is recognized-not-indexed
    (the names are indexed at their def sites). Use a real parser (tsc/tree-sitter) for full
    fidelity; this is the stdlib floor."""
    root = root or repo_root()
    if not base.is_dir():
        raise MapError(f"{layer}: expected directory missing: {base}")
    marker_re = re.compile(rf"^\s*{re.escape(marker)}\b")
    out: list[dict[str, str]] = []
    for dirpath, dirnames, files in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in skip_dirs]
        for name in sorted(files):
            if not any(name.endswith(ext) for ext in extensions):
                continue
            path = Path(dirpath) / name
            rel = path.relative_to(root).as_posix()
            # Every comment blanked in place, newlines kept, so removing a multi-line /* */ never
            # MERGES two statements onto one line (which would push a then-non-leading export out
            # of the statement-leading scan silently).
            text = _remove_js_comments(path.read_text(encoding="utf-8"))
            for line in text.splitlines():
                if not marker_re.match(line):
                    continue
                stripped = line.strip()
                for pattern, kind in rules:
                    match = pattern.match(stripped)
                    if match:
                        if kind == "const-export" and _has_top_level_comma(stripped):
                            raise MapError(
                                f"{layer}: {rel}: unmodelled multi-declarator export (capturing only "
                                f"the first name is the green-by-absence hole — split it or use a real "
                                f"parser): {stripped!r}"
                            )
                        if kind is not None:
                            out.append({"id": match.group("id"), "kind": kind, "file": rel})
                        break
                else:
                    raise MapError(
                        f"{layer}: {rel}: unmodelled '{marker}' form (add a rule or use a real "
                        f"parser — a silent skip is the green-by-absence hole): {stripped!r}"
                    )
    return out


# ======================================================================================
# Shared recall primitives (tokens · stems · fan-in)
# ======================================================================================
#
# The recall math, written ONCE in the library and read by house_index.py and gen_map's
# --seed-affordances. A copy inside any one CLI is the
# exact drift this whole tool exists to kill. Pure,
# stdlib, deterministic. NONE of this is committed to an artifact: fan-in restales a file on
# nearly every commit (that is why symbols.json is {id,kind,file}-only), so it is computed on
# demand OUTSIDE the freshness gate.

#: default fan-in + install sites at/above which a symbol counts as a reusable "seam" (files
#: referencing it plus files carrying an inlined canonical copy, `TOOL-aMendedFleet-42`). Override
#: per repo as SEAM_FANIN_THRESHOLD in .codebase-map.conf.
SEAM_FANIN_THRESHOLD_DEFAULT = 3

#: english glue dropped from a stem set so it never drives a match.
_STOPWORDS = frozenset(
    {"a", "an", "the", "to", "of", "in", "on", "for", "and", "or", "is", "be", "as",
     "at", "by", "from", "into", "with", "it", "this", "that"}
)

#: crude single-strip suffixes, LONGEST-first (so `slugify` -> `slug` via `ify`, never via `y`).
#: A documented crude-stemmer ceiling: no external NLP, so it won't unify irregular plurals or
#: synonyms — that is the agent-read's job (S3), not this lexical shortlist's.
_STEM_SUFFIXES = tuple(
    sorted(
        {"ations", "ization", "isation", "ation", "izing", "ising", "ing", "ings",
         "able", "ible", "ment", "ness", "tion", "sion", "ize", "ise", "ify",
         "ers", "ors", "er", "or", "ed", "es", "s", "e"},
        key=len,
        reverse=True,
    )
)

#: camelCase / snake / kebab / path / digit boundary splitter — `getUserID` -> [get,user,id],
#: `api/x/route.ts` -> [api,x,route,ts], `slugify` -> [slugify]. `[A-Z]+(?![a-z])` keeps an
#: acronym run (`HTTPServer` -> [http, server]) instead of shredding it.
_SUBTOKEN_RE = re.compile(r"[A-Z]+(?![a-z])|[A-Z][a-z]*|[a-z]+|[0-9]+")


def subtokens(text: str) -> list[str]:
    """Lowercase word pieces of an identifier, key, or free-text phrase, split on camelCase,
    snake_case, kebab, path (`/` `.`), and digit boundaries. The single tokenizer behind the
    recall corpus (S3) and the query stems compared against it."""
    return [t.lower() for t in _SUBTOKEN_RE.findall(text)]


def _stem(word: str) -> str:
    for suf in _STEM_SUFFIXES:
        if word.endswith(suf) and len(word) - len(suf) >= 3:
            return word[: -len(suf)]
    return word


def stems(text: str) -> frozenset[str]:
    """Stem set of any identifier, key, or behaviour query. Two strings SHARE A TOKEN STEM iff
    their stem sets intersect — the one definition of "lexically related" the lookup shortlist
    applies to names and prose alike, so a match means the same thing in both.
    Stopwords + 1-char tokens dropped; each subtoken crudely stemmed (see _STEM_SUFFIXES)."""
    return frozenset(
        _stem(t) for t in subtokens(text) if t not in _STOPWORDS and len(t) >= 2
    )


def derive_present_layers(root: Path, skip_dirs: frozenset[str] = _SKIP_DIRS) -> dict[str, int]:
    """`{extension: file count}` over every DEFINITION-CARRYING layer under ``root``.

    `TOOL-dTracedLattice-5` S1, widened by that build's closing review. It walks the WHOLE root
    rather than the symbol corpus's top-level dirs, because the question is "what languages are in
    this repository" and answering it over a population shaped by the symbol extractors makes the
    answer agree with the extractors by construction — a dark-layer check that cannot see a layer
    nobody extracts is a dark-layer check that reports every layer covered.

    THE POPULATION IS THE TRACKED FILE LIST, and that bound is the whole of the fix this function
    needed. A bare walk from the root has none: `.claude/worktrees/` holds a checkout per branch, so
    on a primary tree the first cut counted sixteen sibling worktrees as "this repository" —
    `{.js: 145, .py: 880, .sh: 1579}` against this tree's `{.js: 8, .py: 61, .sh: 94}`, with
    `.claude` contributing 2444 of 2604 files. Inflated counts print in a refusal, and one `.ts` on
    any sibling branch would have made the retired lookup exit 2 repo-wide. `git ls-files` is bounded by
    construction and is the same population every other check in this kit grades.

    It READS NOTHING either way: it counts names, so this costs one `git` call and no I/O. Where git
    cannot answer it FALLS BACK to a walk — with `.claude` skipped, because that directory is the
    measured cause — and an adopter's export tarball still gets an answer rather than a crash.
    """
    out: dict[str, int] = {}
    try:
        listing = subprocess.run(["git", "-C", str(root), "ls-files", "-z"],
                                 capture_output=True, check=True).stdout
        names = [n for n in listing.decode("utf-8", "replace").split("\0") if n]
    except (subprocess.CalledProcessError, FileNotFoundError, OSError):
        names = []
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in skip_dirs and d != ".claude"]
            names.extend(filenames)
    for name in names:
        suffix = Path(name).suffix
        if suffix in DEFINITION_CARRYING_EXTS:
            out[suffix] = out.get(suffix, 0) + 1
    return out


#: A canonical-copy block's OPENING line: `#` or `//`, then `>>>`, then the block name. The grammar
#: the shared resolve-python test extracts blocks by; only the opening line is read here.
_INSTALL_MARKER_RE = re.compile(r"^\s*(?:#|//) >>> ([A-Za-z_][A-Za-z0-9_]*)(.*)$")
_CANONICAL_SOURCE_RE = re.compile(r"canonical copy:\s*(\S+)")


def _scan_install_sites(root: Path) -> tuple[dict[str, set[str]], str]:
    """`({name: {files carrying an inlined copy}}, reason)` over the TRACKED tree.

    `TOOL-aMendedFleet-42` S1. `fan_in` subtracts every DEFINER, and an inlined copy defines the
    helper, so the more widely a helper is installed the less used it looked. A copy is an INSTALL
    SITE: a file with a `# >>> <name>` opening marker. The file whose basename the marker names after
    `canonical copy:` is the SOURCE, not an install, and is left out. Shell copies sit in heredocs and
    are no symbol definition in any layer, so only this marker scan sees them.

    One `git grep`. No git, or git failing, returns `({}, <why>)`; a scan that ran and matched
    nothing returns `({}, <why>)` too, so an empty count always carries its reason.
    """
    try:
        res = subprocess.run(
            ["git", "-C", str(root), "grep", "-I", "--null", "-E", "-e",
             r"^[[:space:]]*(#|//) >>> [A-Za-z_]"],
            capture_output=True, text=True, encoding="utf-8", errors="replace")
    except (FileNotFoundError, OSError) as exc:
        return {}, f"git not runnable ({exc.__class__.__name__})"
    if res.returncode == 1 and not res.stdout:
        return {}, "no canonical-copy marker in the tracked tree"
    if res.returncode != 0:
        return {}, f"git grep exited {res.returncode}"
    out: dict[str, set[str]] = {}
    for line in res.stdout.splitlines():
        path, _, text = line.partition("\0")
        hit = _INSTALL_MARKER_RE.match(text)
        if not hit:
            continue
        src = _CANONICAL_SOURCE_RE.search(hit.group(2))
        if src and Path(path).name == Path(src.group(1)).name:
            continue  # the canonical source names itself: not an install
        out.setdefault(hit.group(1), set()).add(path)
    if not out:
        return {}, "no canonical-copy marker in the tracked tree"
    return out, ""


def build_reference_index(
    files: list[str], *, root: Path | None = None, skip_dirs: frozenset[str] = _SKIP_DIRS,
    stats: dict | None = None,
) -> dict[str, set[str]]:
    """token -> {POSIX files mentioning it as an identifier}, scanned over the covered-layer
    source: the top-level dirs of ``files`` (a symbols.json file list), filtered to their
    extension set. This is the on-demand scan behind fan_in — NEVER committed. Fail-open by
    design on an unreadable file (skipped): this feeds a RANKING, not a gate, so a binary
    blob must not abort the lookup (the opposite of the extractor law, and deliberately so).

    ``stats``, when given, is FILLED with what this scan could and could not see — `files_scanned`,
    `parse_skips` and the sorted `extensions` it was filtered to. `TOOL-dTracedLattice-1` S6: a
    fail-open skip that reports nothing is the liveness failure the charter's `[gate]` practice names, because a
    ranking over half a corpus is indistinguishable from a ranking over all of it. An out-parameter
    rather than a second return value, so no existing caller has to change to keep working — and it
    counts what the walk already knows rather than adding a pass."""
    root = root or repo_root()
    roots = sorted({f.split("/", 1)[0] for f in files if f})
    exts = frozenset(Path(f).suffix for f in files if Path(f).suffix)
    index: dict[str, set[str]] = {}
    scanned = skips = 0
    # THE PRESENT-LAYER TALLY WALKS THE WHOLE ROOT, not `roots`. `roots` is derived from the SYMBOL
    # file list, so a language layer living in any other top-level directory would never be counted
    # as present — and everything downstream reads "not counted" as "not there", which turns a
    # dark-layer check into an affirmative false claim that every present layer is covered. Found by
    # this build's own closing review, reproduced with symbols under `src/` and an unextracted
    # `web/text.ts`: no refusal, no partial-recall paragraph, and the correct declaration reported
    # STALE. The walk reads no file — it counts dirents — so the second traversal is cheap.
    present = derive_present_layers(root, skip_dirs)
    for top in roots:
        base = root / top
        if not base.is_dir():
            continue
        for dirpath, dirnames, names in os.walk(base):
            dirnames[:] = [d for d in dirnames if d not in skip_dirs]
            for name in sorted(names):
                if exts and Path(name).suffix not in exts:
                    continue
                path = Path(dirpath) / name
                try:
                    text = path.read_text(encoding="utf-8")
                except (UnicodeDecodeError, OSError):
                    skips += 1
                    continue
                scanned += 1
                rel = path.relative_to(root).as_posix()
                for tok in _identifier_tokens(text, path.suffix):
                    index.setdefault(tok, set()).add(rel)
    if stats is not None:
        stats["files_scanned"] = scanned
        stats["parse_skips"] = skips
        stats["extensions"] = sorted(exts)
        stats["present_extensions"] = sorted(present)
        stats["present_counts"] = dict(sorted(present.items()))
        stats["roots"] = roots
    return index


def fan_in(index: dict[str, set[str]], symbol_id: str, def_files) -> int:
    """Distinct files referencing ``symbol_id`` as an identifier, minus EVERY file that defines it.
    An import/identifier-scoped HEURISTIC, not a resolved call graph (§3 non-goal): over-counts a
    common id (`get`), under-counts registry/dynamic dispatch — a documented recall FLOOR used for
    ranking, never gated.

    ``def_files`` IS A SET OF PATHS, not one path, and that is `TOOL-dTracedLattice-1` S1. A symbol
    defined in several files had one arbitrary definer subtracted and the others counted as
    references, so a homonym scored fan-in for being defined twice. 124 of 769 definitions in this
    repo have a co-definer.

    **A bare `str` is REFUSED rather than accepted.** Python iterates a string as characters, so the
    old one-path call site would subtract single letters and silently return the un-subtracted count
    — a wrong number with no error, at exactly the call sites this change exists to correct. The
    spec rejects a compatibility path for the same reason: a silent fallback at one site is how a
    precision fix half-lands."""
    if isinstance(def_files, str):
        raise TypeError(
            "fan_in takes a SET of definer paths, not one path: a str iterates as characters and "
            f"would subtract letters instead of files (got {def_files!r}). Pass the definer set."
        )
    return len(index.get(symbol_id, set()) - set(def_files))


def seam_fanin_threshold(root: Path | None = None) -> int:
    """The configured seam fan-in threshold (SEAM_FANIN_THRESHOLD in .codebase-map.conf),
    default SEAM_FANIN_THRESHOLD_DEFAULT: what the lookup's hot-seam ranking counts as "a seam"."""
    raw = load_conf(root).get("SEAM_FANIN_THRESHOLD")
    if not raw:
        return SEAM_FANIN_THRESHOLD_DEFAULT
    try:
        n = int(raw)
    except ValueError as exc:
        raise MapError(f"SEAM_FANIN_THRESHOLD must be an integer, got {raw!r}") from exc
    if n < 1:
        raise MapError(f"SEAM_FANIN_THRESHOLD must be >= 1, got {n}")
    return n


# ======================================================================================
# Dossier / baseline contract
# ======================================================================================


@dataclass(frozen=True)
class Dossier:
    feature: str
    title: str
    status: str
    streams: tuple[str, ...]
    decisions: tuple[str, ...]
    claims: dict[str, tuple[str, ...]] = field(default_factory=dict)
    globs: tuple[str, ...] = ()
    source: str = "<dossier>"
    #: The optional `stage` key, the build stages the feature serves; graded here for shape alone.
    stage: tuple[str, ...] | None = None
    #: The optional `[paths]` key `symbols`, each `<path>::<qualified name>`: the definitions its prose describes.
    symbols: tuple[str, ...] = ()


def _require_str_list(value: object, what: str, source: str) -> tuple[str, ...]:
    if not isinstance(value, list) or not all(isinstance(v, str) and v for v in value):
        raise MapError(f"{source}: {what} must be a list of non-empty strings")
    return tuple(value)


#: a dossier's symbol anchor, `<path>::<qualified name>`, forward slashes only (TOOL-dTotalRecall-8 S12)
SYMBOL_KEY_RE = re.compile(r"[^:\\\s][^:\\\n]*::[^:\s]+")


def parse_dossier(
    text: str,
    inventory_ids: tuple[str, ...],
    *,
    decision_id_re: re.Pattern[str] = DEFAULT_DECISION_ID_RE,
    source: str = "<dossier>",
) -> Dossier:
    """Parse a dossier's machine half — the FIRST ```` ```toml ```` fence. Fails loud on:
    no fence, TOML errors, missing/unknown top or claim keys (claims must carry EXACTLY the
    project's inventory ids — typo protection), bad status, malformed decision ids, non-string
    title, backslashes in globs, and an optional top-level `stage` that is not a list of non-empty
    strings (TOOL-dDeclaredLoop-4), whose step tags the loop kit grades. A dossier that doesn't parse must break the gate, never be
    skipped."""
    match = _TOML_FENCE_RE.search(text)
    if match is None:
        raise MapError(f"{source}: no ```toml fence found (the machine half is required)")
    try:
        data = tomllib.loads(match.group(1))
    except tomllib.TOMLDecodeError as exc:
        raise MapError(f"{source}: toml parse error: {exc}") from exc

    required_top = {"feature", "title", "status", "streams", "decisions", "claims", "paths"}
    missing = required_top - set(data)
    unknown = set(data) - required_top - {"stage"}
    if missing or unknown:
        raise MapError(
            f"{source}: top-level keys — missing {sorted(missing)}, unknown {sorted(unknown)}"
        )
    for key in ("feature", "title"):
        if not isinstance(data[key], str) or not data[key]:
            raise MapError(f"{source}: {key} must be a non-empty string")
    if data["status"] not in STATUS_VALUES:
        raise MapError(f"{source}: status {data['status']!r} not in {sorted(STATUS_VALUES)}")

    decisions = _require_str_list(data["decisions"], "decisions", source)
    bad_ids = [d for d in decisions if not decision_id_re.match(d)]
    if bad_ids:
        raise MapError(f"{source}: decision ids not matching the project grammar: {bad_ids}")

    claims_raw = data["claims"]
    if not isinstance(claims_raw, dict):
        raise MapError(f"{source}: [claims] must be a table")
    missing_c = set(inventory_ids) - set(claims_raw)
    unknown_c = set(claims_raw) - set(inventory_ids)
    if missing_c or unknown_c:
        raise MapError(
            f"{source}: [claims] keys — missing {sorted(missing_c)}, unknown {sorted(unknown_c)} "
            f"(exactly {list(inventory_ids)} required; empty lists are fine)"
        )
    claims = {k: _require_str_list(claims_raw[k], f"claims.{k}", source) for k in inventory_ids}

    paths = data["paths"]
    if not isinstance(paths, dict) or "globs" not in paths or set(paths) - {"globs", "symbols"}:
        raise MapError(f"{source}: [paths] must be a table with the key globs and no other but symbols")
    symbols = _require_str_list(paths.get("symbols", []), "paths.symbols", source)
    unkeyed = [s for s in symbols if not SYMBOL_KEY_RE.fullmatch(s)]
    if unkeyed:
        raise MapError(f"{source}: paths.symbols are <path>::<qualified name> keys: {unkeyed}")
    globs = _require_str_list(paths["globs"], "paths.globs", source)
    with_backslash = [g for g in globs if "\\" in g]
    if with_backslash:
        raise MapError(f"{source}: globs must be forward-slash only: {with_backslash}")
    # fnmatch treats [] as a character class, so a literal Next-style segment like [id] NEVER
    # matches its own path — require the [[] escape (which fnmatch reads as a literal '[').
    bracketed = [g for g in globs if "[" in g.replace("[[]", "").replace("[]]", "")]
    if bracketed:
        raise MapError(
            f"{source}: '[' in a glob is an fnmatch character class, not a literal — escape "
            f"as [[]id[]] (or drop the segment for a broader glob): {bracketed}"
        )

    return Dossier(
        feature=data["feature"],
        title=data["title"],
        status=data["status"],
        streams=_require_str_list(data["streams"], "streams", source),
        decisions=decisions,
        claims=claims,
        globs=globs,
        symbols=symbols,
        source=source,
        stage=_require_str_list(data["stage"], "stage", source) if "stage" in data else None,
    )


@dataclass(frozen=True)
class MapTree:
    foundation: Dossier
    dossiers: tuple[Dossier, ...]
    baseline: dict[str, tuple[str, ...]]


# THE TWO SHRINK-ONLY LISTS ARE LEDGER POPULATIONS (TOOL-dWitnessedBar-16 S6), read and written through
# the memory-tree kit's ledger factory this kit requires, in their own directory under `.txt` names
# because a TAB row is not TOML: `baseline.txt` keyed by inventory and key, `affordance-exempt.txt` by
# the dossier it graces. Each shape is its `[[ledger]]` table's in this kit's descriptor, whose header
# the factory's reader compares; a home holding no row is its header and the factory's unarmed line.
BASELINE_FILE = "baseline.txt"
AFFORDANCE_FILE = "affordance-exempt.txt"


def derive_list_registration(name: str):
    """The `Registration` shape of one of the two lists, homed at its file name under the map root."""
    if name == BASELINE_FILE:
        return LL.Registration("baseline", (), "key", ("kind", "key"), "key", "shrink-only", name, "")
    return LL.Registration("affordance-exempt", (), "key", ("seam",), "key", "shrink-only", name, "")


def render_list_rows(name: str, keys, sha: str) -> str:
    """One of the two lists in the ledger grammar: its header, then one `seeded` row per key at `sha`,
    or, holding no key, its header and the factory's unarmed dead-probe line."""
    reg = derive_list_registration(name)
    rows = sorted(set(keys))
    if not rows:
        return "%s\n%sdead probe · %s\n" % (LL.render_header(reg), LL.UNARMED_LEAD, sha)
    return LL.render_header(reg) + "\n" + "".join("\t".join([*k, "1", sha, "seeded"]) + "\n" for k in rows)


def parse_baseline(
    text: str, inventory_ids: tuple[str, ...], *, source: str = BASELINE_FILE
) -> dict[str, tuple[str, ...]]:
    rows, bad = LL._parse_rows(text.split("\n"), 2, ("sha", "disposition"), ())
    if bad:
        raise MapError(f"{source}: {LL.render_malformed(bad[0])}")
    unknown = {inv for inv, _key in rows} - set(inventory_ids)
    if unknown:
        raise MapError(f"{source}: unknown inventory keys {sorted(unknown)}")
    return {k: tuple(sorted(key for inv, key in rows if inv == k)) for k in inventory_ids}


def load_map_tree(
    inventory_ids: tuple[str, ...],
    *,
    root: Path | None = None,
    decision_id_re: re.Pattern[str] = DEFAULT_DECISION_ID_RE,
) -> MapTree:
    map_dir = map_root(root)
    foundation_path = map_dir / "FOUNDATION.md"
    if not foundation_path.is_file():
        raise MapError(f"missing {foundation_path}")
    rel = map_dir.name
    foundation = parse_dossier(
        foundation_path.read_text(encoding="utf-8"),
        inventory_ids,
        decision_id_re=decision_id_re,
        source=f"{rel}/FOUNDATION.md",
    )
    if foundation.feature != "foundation":
        raise MapError('FOUNDATION.md must declare feature = "foundation"')

    dossiers: list[Dossier] = []
    features_dir = map_dir / "features"
    if features_dir.is_dir():
        for path in sorted(features_dir.glob("*.md")):
            d = parse_dossier(
                path.read_text(encoding="utf-8"),
                inventory_ids,
                decision_id_re=decision_id_re,
                source=f"{rel}/features/{path.name}",
            )
            if d.feature != path.stem:
                raise MapError(f"{d.source}: feature {d.feature!r} != filename stem {path.stem!r}")
            dossiers.append(d)
    names = [d.feature for d in dossiers]
    if len(names) != len(set(names)):
        raise MapError(f"duplicate feature names across dossiers: {names}")

    baseline_path = map_dir / BASELINE_FILE
    baseline = (
        parse_baseline(baseline_path.read_text(encoding="utf-8"), inventory_ids)
        if baseline_path.is_file()
        else {k: () for k in inventory_ids}
    )
    return MapTree(foundation=foundation, dossiers=tuple(dossiers), baseline=baseline)


@dataclass(frozen=True)
class FeatureNode:
    """A dossier header read as the `feature.<name>` node of the tag system (TOOL-dLinkedLibrary-19 S1)."""
    tag: str
    title: str
    status: str
    streams: tuple[str, ...]
    decisions: tuple[str, ...]
    globs: tuple[str, ...]
    symbols: tuple[str, ...]
    path: str


def derive_feature_node(d: Dossier, path: str) -> FeatureNode:
    """The node of one parsed dossier header, `path` its dossier."""
    return FeatureNode(f"feature.{d.feature}", d.title, d.status, d.streams, d.decisions, d.globs, d.symbols, path)


def read_feature_nodes(
    inventory_ids: tuple[str, ...],
    *,
    root: Path | None = None,
    decision_id_re: re.Pattern[str] = DEFAULT_DECISION_ID_RE,
) -> list[FeatureNode]:
    """One `FeatureNode` per dossier `load_map_tree` parses, its `path` repo-relative. The inventory ids are
    the caller's, since only the project's `map_extractors.py` supplies them."""
    base = root or repo_root()
    tree = load_map_tree(inventory_ids, root=root, decision_id_re=decision_id_re)
    features = (map_root(root) / "features").relative_to(base).as_posix()
    return [derive_feature_node(d, f"{features}/{d.feature}.md") for d in tree.dossiers]


def load_dossier_texts(map_dir: Path) -> dict[str, str]:
    """{feature -> raw dossier markdown} for FOUNDATION.md + every features/*.md — the prose half,
    read WITHOUT parsing the toml claims (so it needs no inventory_ids and survives a claim-shape
    error). The reader behind the recall corpus the house index reads."""
    texts: dict[str, str] = {}
    foundation = map_dir / "FOUNDATION.md"
    if foundation.is_file():
        texts["foundation"] = foundation.read_text(encoding="utf-8")
    features = map_dir / "features"
    if features.is_dir():
        for path in sorted(features.glob("*.md")):
            texts[path.stem] = path.read_text(encoding="utf-8")
    return texts


# ======================================================================================
# Typed counts — a present-tense digit count of an inventory population in dossier prose
# ======================================================================================
#
# The charter's [derive]: no count of a derived population is written in prose. The map derives every
# inventory's size into MAP.md, so a dossier sentence saying "the 86 legs" is a second answer that
# goes stale on the next leg. A candidate is a digit count followed by an inventory noun; it is
# FROZEN, and passes, when its sentence reads as a past measurement (ANNOTATION-STYLE A4's first
# disposition). Digits only: a count spelled as a word is not read (TOOL-aMendedFleet-44 F3).
# Reads prose only — fenced blocks (the toml fence included) and inline code spans are blanked
# first, offsets kept, so line numbers stay true.

FROZEN_MARKERS = (
    re.compile(r"\b\d{4}-\d{2}-\d{2}\b"),                 # a date
    re.compile(r"\b[0-9a-f]{7,40}\b"),                    # a hex run: a sha
    re.compile(r"\bnode\s+[a-z]\b"),                      # node <tag>
    re.compile(r"\bPINNED\b"),
    re.compile(r"\b(?:measured|at\s+review|on\s+the\s+day)\b", re.IGNORECASE),
    re.compile(r"\b(?:was|were|had|shipped|landed|found|named|redded|left|read)\b", re.IGNORECASE),
)
# A COUNT: one to five digits not preceded by a word character, `§`, `#`, `.`, `/`, `-` or a backtick.
_TYPED_COUNT_DIGITS = r"(?<![\w§#./\-`])\d{1,5}(?!\d)"
# The one word allowed between count and noun may not be a determiner: "43 the Skill" is a check
# number followed by a noun phrase, not a count of skills.
_TYPED_COUNT_DETERMINERS = ("the", "a", "an", "its", "this", "that", "their")
_TYPED_COUNT_EXTRA_NOUNS = ("key", "keys", "dossier", "dossiers")
_FENCE_LINE_RE = re.compile(r"^ {0,3}(```|~~~)")
_CODE_SPAN_RE = re.compile(r"(`+)(?:(?!\n[ \t]*\n).)+?(?<!`)\1(?!`)", re.DOTALL)
#: The tail a cited path carries: `:<line>`, `:<lo>-<hi>` or `#<symbol>` (TOOL-dFurnishedOrders-1 S2).
_CITE_TAIL_RE = re.compile(r"(?::\d+(?:-\d+)?|#\S+)$")
_SENTENCE_END_RE = re.compile(r"(?<=[.;])\s+")
_PARAGRAPH_RE = re.compile(r"(?:[ \t]*\S[^\n]*(?:\n|$))+")


def _build_blank(text: str) -> str:
    return re.sub(r"[^\n]", " ", text)


def measure_typed_counts(text: str, inventory_ids) -> tuple[list[tuple[int, str]], int]:
    """([(line, matched text)] of every UNFROZEN typed count in `text`'s prose, frozen count).

    Pure. The nouns are the last hyphen segment of each inventory id, as written and singular,
    plus key/dossier in both numbers, each optionally preceded by `inventory`.
    """
    nouns: set[str] = set(_TYPED_COUNT_EXTRA_NOUNS)
    for inv_id in inventory_ids:
        noun = inv_id.rsplit("-", 1)[-1]
        nouns.add(noun)
        nouns.add(noun[:-2] if noun.endswith("sses") else noun[:-1] if noun.endswith("s") else noun)
    noun_alt = "|".join(sorted((re.escape(n) for n in nouns if n), key=len, reverse=True))
    determiners = "|".join(_TYPED_COUNT_DETERMINERS)
    count_re = re.compile(
        rf"{_TYPED_COUNT_DIGITS}(?:\s+of\s+the\s+\d{{1,5}})?"
        rf"(?:\s+(?!(?:{determiners})\b)[^\s`]+)??"
        rf"\s+(?:inventory\s+)?(?:{noun_alt})\b",
        re.IGNORECASE,
    )
    # Fences blanked: what the freezing markers read. Code spans blanked too: what counts read.
    lines = text.split("\n")
    in_fence = False
    for i, line in enumerate(lines):
        is_fence = bool(_FENCE_LINE_RE.match(line))
        if in_fence or is_fence:
            lines[i] = _build_blank(line)
        if is_fence:
            in_fence = not in_fence
    fenceless = "\n".join(lines)
    prose = _CODE_SPAN_RE.sub(lambda mt: _build_blank(mt.group(0)), fenceless)
    hits: list[tuple[int, str]] = []
    frozen = 0
    for para in _PARAGRAPH_RE.finditer(prose):
        start = para.start()
        bounds = [start, *(e.end() for e in _SENTENCE_END_RE.finditer(prose, start, para.end())), para.end()]
        for lo, hi in zip(bounds, bounds[1:]):
            for mt in count_re.finditer(prose, lo, hi):
                if any(rx.search(fenceless, lo, hi) for rx in FROZEN_MARKERS):
                    frozen += 1
                else:
                    hits.append((prose.count("\n", 0, mt.start()) + 1, " ".join(mt.group(0).split())))
    return hits, frozen


# ======================================================================================
# Affordance — the forward reuse menu (graced presence check, NOT a keyed inventory)
# ======================================================================================
#
# Every non-exempt dossier must carry a `## Reuse affordance` section that forces the reuse
# decision: list the seams this feature is reused THROUGH, or state `none — <why>`. PRESENCE is
# gated here; content QUALITY (does the id resolve? is the reason sound?) is the un-gatable
# ceiling, never a merge blocker. The delimiter
# (-/–/—) and every clause after the id are free: only the `seam:` prefix + first id token are
# load-bearing, so a graced dossier can't be gamed by a formatting nit yet a bare heading with no
# block still fails (a decision was dodged).


@dataclass(frozen=True)
class Affordance:
    seams: tuple[str, ...]      # seam ids, in document order (first token after `seam:`)
    is_none: bool               # an explicit `none — <why feature-specific>` declaration
    heading_present: bool       # the `## Reuse affordance` heading exists

    @property
    def has_block(self) -> bool:
        """A decision was recorded: at least one `seam:` line, or the `none` declaration."""
        return bool(self.seams) or self.is_none


_SEAM_RE = re.compile(r"^seam:\s*(?P<id>\S+)")
_NONE_RE = re.compile(r"^none\b")


def parse_affordance(text: str) -> Affordance:
    """Parse a dossier's `## Reuse affordance` section: ALL leading consecutive `seam:` lines
    (`seam: <id> — reuse for <need>; extend via <point>`) or the single `none — <why>` line. The
    block ends at the first blank/non-matching line (so trailing prose or the next heading stops
    it). Keys on the `seam:` prefix + first id token ONLY — delimiter and trailing clauses are
    free (review #20). A malformed block is still a block (a presence-pass, an
    affordance_coverage_% miss) — content is judged elsewhere, never here."""
    lines = text.splitlines()
    try:
        i = next(k for k, ln in enumerate(lines) if ln.strip() == AFFORDANCE_HEADING)
    except StopIteration:
        return Affordance(seams=(), is_none=False, heading_present=False)
    j = i + 1
    while j < len(lines) and not lines[j].strip():  # skip the blank line(s) after the heading
        j += 1
    seams: list[str] = []
    is_none = False
    while j < len(lines):
        s = lines[j].strip()
        if not s:
            break  # a blank line ends the leading run
        if m := _SEAM_RE.match(s):
            seams.append(m.group("id"))
        elif _NONE_RE.match(s):
            is_none = True
            break
        else:
            break  # any other prose ends the block
        j += 1
    return Affordance(seams=tuple(seams), is_none=is_none, heading_present=True)


def _read_affordance_runs(lines: list[str]) -> tuple[int | None, list[tuple[str, int, int]]]:
    """`(heading index or None, [(kind, start, stop)])` over a dossier's `lines`, the one reading of the
    affordance section behind `read_affordance_paragraphs`, the move's kept block and the prose gate."""
    head = next((k for k, ln in enumerate(lines) if ln.strip() == AFFORDANCE_HEADING), None)
    if head is None:
        return None, []
    end = next((k for k in range(head + 1, len(lines)) if lines[k].startswith("## ")), len(lines))
    runs, start = [], None
    for k in range(head + 1, end + 1):
        s = lines[k].strip() if k < end else ""
        if start is not None and (not s or _SEAM_RE.match(s)):
            first = lines[start].strip()
            kind = "seam" if _SEAM_RE.match(first) else "none" if _NONE_RE.match(first) else "prose"
            runs.append((kind, start, k))
            start = None
        if s and start is None:
            start = k
    return head, runs


def read_affordance_paragraphs(text: str) -> list[tuple[str, tuple[str, ...]]]:
    """The whole `## Reuse affordance` section, its lines after the heading up to the next `## ` heading or
    the end, as `(kind, lines)` paragraphs in document order (TOOL-dLinkedLibrary-19 S3). A paragraph is a
    run of non-blank lines ended by a blank line, by the next line opening `seam:`, or by the section's end;
    its kind is `seam` or `none` by its first line, stripped, and `prose` otherwise. So a wrapped seam is
    one paragraph, where `parse_affordance` reads the leading run alone."""
    lines = text.split("\n")
    return [(kind, tuple(lines[a:b])) for kind, a, b in _read_affordance_runs(lines)[1]]


def scan_prose_offenders(dossier_texts: dict[str, str]) -> list[str]:
    """The features whose dossier holds prose (TOOL-dLinkedLibrary-19 S4): a non-blank line outside its H1,
    its toml fence, its `Prose:` line, its AFFORDANCE_HEADING line and the `seam` and `none` paragraphs
    under it, so another `## ` heading, prose before it and a `prose` paragraph in the section all offend.
    WHAT IT DOES NOT READ: whether the kept seams are true, or whether the `Prose:` record exists."""
    out = []
    for feature in sorted(dossier_texts):
        text = dossier_texts[feature]
        lines = text.split("\n")
        kept = set()
        h1 = next((k for k, ln in enumerate(lines) if ln.startswith("# ")), None)
        prose = next((k for k, ln in enumerate(lines) if ln.startswith("Prose: ")), None)
        kept.update(k for k in (h1, prose) if k is not None)
        if fence := _TOML_FENCE_RE.search(text):
            kept.update(range(text.count("\n", 0, fence.start()), text.count("\n", 0, fence.end()) + 1))
        head, runs = _read_affordance_runs(lines)
        if head is not None:
            kept.add(head)
            kept.update(k for kind, a, b in runs if kind != "prose" for k in range(a, b))
        if any(ln.strip() and k not in kept for k, ln in enumerate(lines)):
            out.append(feature)
    return out


def load_affordance_exempt(root: Path | None = None, *, source: str = AFFORDANCE_FILE) -> frozenset[str]:
    """The shrink-only affordance grace list — feature names that predate the `## Reuse
    affordance` section and are skipped by the graced presence check, read through the ledger
    factory. Absent file, or one holding no row, = no grace (every dossier must carry the section —
    the fresh-repo default). Fail-closed on a malformed row: a wrong shape must break the gate, never
    silently un-exempt (or over-exempt) an adopter."""
    path = map_root(root) / AFFORDANCE_FILE
    if not path.is_file():
        return frozenset()
    rows, bad = LL.read_rows(path, 1)
    if bad:
        raise MapError(f"{source}: {LL.render_malformed(bad[0])}")
    return frozenset(key[0] for key in rows)


def render_affordance_exempt(names, sha: str) -> str:
    """The shrink-only affordance grace list in the ledger grammar (sorted, deduped), each row seeded
    at `sha`; with no name, its header and the factory's unarmed dead-probe line. Seeded from existing
    dossiers at adoption (`gen_map.py --seed-affordance-baseline`); only shrinks thereafter."""
    return render_list_rows(AFFORDANCE_FILE, [(n,) for n in names], sha)


def affordance_offenders(dossier_texts: dict[str, str], exempt) -> list[str]:
    """Feature names whose dossier lacks a required affordance block. A dossier in the
    (shrink-only) exempt set is skipped; every other must carry AFFORDANCE_HEADING with at least
    one `seam:` line or a `none` declaration under it. Pure over {feature: text} so the gate and
    selftest drive it identically — the gate reads the tree off disk, this judges the texts."""
    return [
        feature
        for feature in sorted(dossier_texts)
        if feature not in exempt and not parse_affordance(dossier_texts[feature]).has_block
    ]


# ======================================================================================
# The join factory, moved to the core (PLAY-dOrderedCharter-19 S9)
# ======================================================================================
# `compute_coverage`, `Coverage`, `drop_touched_exemptions`, `derive_baseline_additions` and the compare
# base live in the memory-tree kit's `coverage_join.py`, which this kit requires, so no core build imports
# this optional kit or reads its conf. Every consumer here imports them from there. This module keeps the
# four names below and the two-argument `derive_baseline_additions` so that an adopter's older copy of the
# gate, which reaches the coverage join or the two-argument baseline read through this module, still runs: a hold
# `install.deprecation-window` releases, declared by PLAY-dOrderedCharter-31's `module-export` row.
# The memory-tree directory is found through the inlined sibling-kit resolver, never a spelled path, and
# APPENDED to the import path, so a memory-tree module never shadows one of this kit's own.


# >>> resolve_kit_dir — canonical copy: resolve_kit_dir.py in gov's lib dir (byte-identical; gated)
def resolve_kit_dir(home, anchor, here):
    """The directory holding <anchor> of the kit gov homes at <tool root>/<home>, in THIS install.

    1. receipt — a `.governance/install.json` row whose `path` exists inside this tree and whose
       `source` ends in <home>/<anchor>, or a `rendered` row whose `source`, its template, sits
       directly under <home>/ and whose `path` names a file <anchor>. The only record of a RENAMED
       kit dir: no probe finds a memory-recall kit an adopter homed at `scripts/recall/`.
    2. probe — <here>/<home>/<anchor>, then <here>/../<home>/<anchor>.
    3. refuse — LookupError naming the three places looked; never a guessed prefix.
    A receipt row whose path escapes the tree or does not exist is skipped, never followed.
    """
    import json
    import pathlib
    here = pathlib.Path(here).absolute()  # never resolve(): a junction must not move it
    root = next((d for d in (here, *here.parents) if (d / ".git").exists()), here)
    receipt = root / ".governance" / "install.json"
    try:
        rows = json.loads(receipt.read_text(encoding="utf-8")).get("files") or []
    except (OSError, ValueError, AttributeError):
        rows = []
    for row in rows:
        if not isinstance(row, dict) or not row.get("path"):
            continue
        src = str(row.get("source") or "").split("/")
        made = row.get("role") == "rendered" and str(row["path"]).split("/")[-1] == anchor
        if src[-2:] != [home, anchor] and not (made and src[-2:-1] == [home]):
            continue
        hit = (root / str(row["path"])).absolute()
        if hit.is_file() and root in hit.parents and ".." not in hit.parts:
            return hit.parent
    probes = (here / home, here.parent / home)
    for cand in probes:
        if (cand / anchor).is_file():
            return cand
    raise LookupError("no %s kit holding %s in this install: looked in %s, %s and %s" % (
        home, anchor, receipt.as_posix(), probes[0].as_posix(), probes[1].as_posix()))
# <<< resolve_kit_dir


try:
    MEMORY_TREE_DIR = resolve_kit_dir("memory-tree", "coverage_join.py", Path(os.path.abspath(__file__)).parent)
except LookupError as _exc:
    raise MapError(f"codebase-map requires the memory-tree kit's coverage_join.py: {_exc}") from None
if str(MEMORY_TREE_DIR) not in sys.path:
    sys.path.append(str(MEMORY_TREE_DIR))

import coverage_join as _coverage_join  # noqa: E402
import legacy_ledger as LL  # noqa: E402  the ledger factory, the memory-tree kit's copy (TOOL-dWitnessedBar-16)
from coverage_join import Coverage, compute_coverage, drop_touched_exemptions, resolve_compare_base  # noqa: E402,F401


def derive_baseline_additions(root: Path, base: str) -> tuple[dict[str, list[str]] | None, str]:
    """The two-argument form an older gate copy calls: memory-tree's `derive_baseline_additions`
    adapter over this map's `baseline.txt` (TOOL-dWitnessedBar-16 §8 F8)."""
    rel = (map_root(root) / BASELINE_FILE).relative_to(root).as_posix()
    return _coverage_join.derive_baseline_additions(root, base, rel)


# The step gate's `module-export` class (PLAY-dOrderedCharter-31 S3): the names this module re-exports from the
# join factory, read from the source at a root and never imported, so a held name leaves only with a row naming it.
def derive_module_export_rel() -> str:
    """This file's path under the repository holding it, the same path in every tree the step gate reads."""
    here = Path(os.path.abspath(__file__))
    top = next((d for d in here.parents if (d / ".git").exists()), here.parent)
    return here.relative_to(top).as_posix()


def read_module_export_members(root) -> set:
    """The `module-export` class's reader: each name the module-level `from coverage_join import` binds."""
    path = Path(root) / derive_module_export_rel()
    if not path.is_file():
        return set()
    tree = ast.parse(path.read_bytes().decode("utf-8"))
    return {a.asname or a.name for n in tree.body if isinstance(n, ast.ImportFrom) and n.module == "coverage_join"
            for a in n.names}


def write_module_export_plant(clone) -> str:
    """The `module-export` class's plant: the second re-exported name taken off its import line, staged."""
    rel = derive_module_export_rel()
    path = Path(clone) / rel
    text = path.read_bytes().decode("utf-8")
    m = re.search(r"(?m)^(from coverage_join import \w+), (\w+)", text)
    if m is None:
        raise ValueError("the module-export plant found no import line re-exporting two names")
    path.write_bytes((text[:m.start()] + m[1] + text[m.end():]).encode("utf-8"))
    subprocess.run(["git", "-C", str(clone), "add", "--", rel], check=True, capture_output=True)
    return f"module-export:{m[2]}"


def owners_of(tree: MapTree) -> dict[str, dict[str, tuple[str, ...]]]:
    owners = {d.feature: d.claims for d in tree.dossiers}
    owners["foundation"] = tree.foundation.claims
    return owners


# ======================================================================================
# Generated artifacts (deterministic renders; byte-compared by the freshness gate)
# ======================================================================================

#: LEGACY: nothing in this kit reads it — use ``regen_cmd()``. It survives because a ``GATE_FILE``
#: installed before 1.1 references ``m.REGEN_CMD``, and an installed gate is project-owned: the
#: maintenance rule overwrites ENGINE files, never GATE_FILE, so removing this would break those
#: gates on an ordinary engine update. It used to be the ROOT-install spelling, so an old gate at any
#: other prefix printed a command naming nothing; it is now ``regen_cmd()``'s answer, computed at
#: import for THIS install (TOOL-aRepatriatedFork-25 S4), and the selftest pins the two equal.
REGEN_CMD = regen_cmd()


def render_inventories_json(inventories: dict[str, list[str]], inventory_ids: tuple[str, ...]) -> str:
    # Keys-only on purpose: pure dossier/claim edits must never stale this artifact.
    doc = {
        "$generator": f"codebase-map@{KIT_CODEBASE_MAP_VERSION}",
        "$comment": f"generated by {kit_rel()}/gen_map.py — do not hand-edit; regen: {regen_cmd()}",
        "inventories": {k: sorted(inventories[k]) for k in inventory_ids},
    }
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def render_symbols_json(symbols: list[dict[str, str]]) -> str:
    """The SYMBOL recall index: {id, kind, file} rows, ids sorted, POSIX paths, LF — so it is
    byte-deterministic across a Windows and a Linux run, exactly like inventories.json, and the
    freshness gate can byte-compare two renders. id/kind/file ONLY: NO fan-in (that would
    restale the artifact on nearly every commit — fan-in is computed on demand in the lookup).
    Fail-closed: a wrong-shape row, an unknown kind, or a backslash path RAISES —
    the byte-compare gate runs the SAME renderer twice so it cannot catch a fail-open producer;
    the shape is validated HERE."""
    rows: list[dict[str, str]] = []
    for s in symbols:
        if not isinstance(s, dict) or set(s) != {"id", "kind", "file"}:
            raise MapError(f"symbols.json: each symbol needs exactly id/kind/file: {s!r}")
        if not all(isinstance(s[k], str) and s[k] for k in ("id", "kind", "file")):
            raise MapError(f"symbols.json: id/kind/file must be non-empty strings: {s!r}")
        if s["kind"] not in SYMBOL_KINDS:
            raise MapError(f"symbols.json: unknown kind {s['kind']!r} (want {sorted(SYMBOL_KINDS)}): {s!r}")
        if "\\" in s["file"]:
            raise MapError(f"symbols.json: file must be POSIX (forward-slash): {s['file']!r}")
        rows.append({"id": s["id"], "kind": s["kind"], "file": s["file"]})
    rows.sort(key=lambda r: (r["id"], r["file"], r["kind"]))
    doc = {
        "$generator": f"codebase-map@{KIT_CODEBASE_MAP_VERSION}",
        "$comment": f"generated by {kit_rel()}/gen_map.py — do not hand-edit; regen: {regen_cmd()}",
        "symbols": rows,
    }
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def claimant_index(
    inventories: dict[str, list[str]],
    owners: dict[str, dict[str, tuple[str, ...]]],
    baseline: dict[str, tuple[str, ...]],
) -> dict[str, dict[str, list[str]]]:
    out: dict[str, dict[str, list[str]]] = {}
    for inv_id, keys in inventories.items():
        base = set(baseline.get(inv_id, ()))
        per_key: dict[str, list[str]] = {}
        for key in keys:
            who = sorted(o for o, claims in owners.items() if key in claims.get(inv_id, ()))
            if not who:
                who = ["baseline"] if key in base else ["UNCLAIMED"]
            per_key[key] = who
        out[inv_id] = per_key
    return out


def render_map_md(
    inventories: dict[str, list[str]],
    inventory_ids: tuple[str, ...],
    owners: dict[str, dict[str, tuple[str, ...]]],
    baseline: dict[str, tuple[str, ...]],
) -> str:
    """The human map: every inventory as a key -> claimant table. Deterministic: sorted inputs
    only, NO timestamps (determinism is what makes the freshness gate possible).

    The header's ``kit_rel()``/``regen_cmd()`` are NOT a timestamp-style input: the install prefix
    is a property of the repo being rendered, identical on every machine and both platforms
    (POSIX-joined), so the byte-compare still holds. A ``CODEBASE_MAP_ROOT`` pointing outside the
    kit falls back to the bare dir name, which is why fixture renders stay stable too."""
    idx = claimant_index(inventories, owners, baseline)
    counts = " · ".join(f"{k}: {len(inventories[k])}" for k in inventory_ids)
    lines: list[str] = [
        f"<!-- codebase-map@{KIT_CODEBASE_MAP_VERSION} · generated by {kit_rel()}/gen_map.py — do not hand-edit; regen: {regen_cmd()} -->",
        "",
        "# Codebase map — generated system inventory",
        "",
        "Every machine-enumerable moving part, annotated with its claimant "
        "(`<feature>` dossier · `foundation` · `baseline` · `UNCLAIMED`). Claims live in the "
        "map tree; this file just renders them.",
        "",
        f"Inventories: {counts}",
    ]
    for inv_id in inventory_ids:
        lines += ["", f"## {inv_id}", "", "| key | claimant |", "|---|---|"]
        lines += [f"| `{k}` | {', '.join(idx[inv_id][k])} |" for k in sorted(inventories[inv_id])]
    return "\n".join(lines) + "\n"


#: The byte budget of one feature card in ``generated/CARDS.md``, counted in UTF-8 from its heading
#: through its last line PLUS that line's newline and the blank line after it, so a reader splitting
#: the file on its ``## `` headings never sees a section over it (TOOL-aMendedFleet-43).
FEATURE_CARD_CAP_BYTES = 1024
_CARD_TITLE_BYTES = 160


def _render_cut_line(n: int) -> str:
    return f"- cut {n} item(s) to fit {FEATURE_CARD_CAP_BYTES} bytes; the dossier's toml fence lists them all"


def _render_card(d: Dossier, inventory_ids: tuple[str, ...], map_rel: str) -> str:
    """One feature card from the dossier's toml fence ALONE — never its prose, so a prose edit
    cannot stale it. Every list line is written with its full count, its room reserved up front
    with the cut line's; items are then added one at a time while the card stays within the cap,
    a line stopping at its first misfit, and every dropped item is counted on the cut line."""
    title = " ".join(d.title.split())  # a TOML title may carry a newline; a card line may not
    raw = title.encode("utf-8")
    if len(raw) > _CARD_TITLE_BYTES:
        title = raw[: _CARD_TITLE_BYTES - 3].decode("utf-8", errors="ignore") + "..."
    streams = ", ".join(f"`{s}`" for s in d.streams)
    lines = [
        f"## {d.feature}",
        "",
        title,
        "",
        f"- status `{d.status}` · streams {streams} · dossier `{map_rel}/features/{d.feature}.md`",
    ]
    groups = [("decisions", d.decisions)]
    groups += [(inv, d.claims.get(inv, ())) for inv in inventory_ids if d.claims.get(inv)]
    groups.append(("globs", d.globs))
    total = sum(len(items) for _, items in groups)
    heads = [f"- {label} {len(items)}" for label, items in groups]
    # +2: the last line's own newline and the blank line separating it from the next card.
    used = len("\n".join(lines + heads).encode("utf-8")) + 2
    budget = FEATURE_CARD_CAP_BYTES - len(("\n" + _render_cut_line(total)).encode("utf-8"))
    shown = 0
    for head, (_, items) in zip(heads, groups):
        line = head
        for item in items:
            piece = (": " if line == head else ", ") + f"`{item}`"
            if used + len(piece.encode("utf-8")) > budget:
                break  # a line stops at its first misfit; a later, shorter item is not tried
            line += piece
            used += len(piece.encode("utf-8"))
            shown += 1
        lines.append(line)
    if total > shown:
        lines.append(_render_cut_line(total - shown))
    return "\n".join(lines) + "\n"


def render_annotation_index() -> str:
    """TOOL-dLinkedLibrary-4 S5: `generated/annotations.json` (gen_map writes it, the installed gate compares it), the stdout of the memory-tree kit's
    `annotations.py index`, run as a process from the repo root and never imported, so this kit holds no
    second parser of a note; `[]` where the tree holds none. The kit is found through `map_lib`'s inline
    resolver, which an adopter's own `map_extractors.py` may not carry; MapError naming memory-tree where
    it does not resolve or the verb fails."""
    try:
        kit = resolve_kit_dir("memory-tree", "annotations.py", Path(os.path.abspath(__file__)).parent)
    except LookupError as exc:
        raise MapError(f"the annotation index needs the memory-tree kit's annotations.py: {exc}") from None
    p = subprocess.run([sys.executable, str(kit / "annotations.py"), "index"], cwd=str(repo_root()),
                       capture_output=True, stdin=subprocess.DEVNULL)
    if p.returncode != 0:
        said = p.stderr.decode("utf-8", "replace").strip().splitlines()
        raise MapError(f"the memory-tree kit's annotations.py index exited {p.returncode}: "
                         f"{said[-1] if said else 'no message'}")
    return p.stdout.decode("utf-8").replace("\r\n", "\n")


def render_cards_md(tree: MapTree, inventory_ids: tuple[str, ...], map_rel: str | None = None) -> str:
    """``generated/CARDS.md``: one card of at most ``FEATURE_CARD_CAP_BYTES`` per feature dossier,
    sorted by feature, rendered from the toml fences alone. ``FOUNDATION.md`` gets none — it is
    substrate, not a feature. Deterministic like ``render_map_md``: sorted inputs, LF, no
    timestamp. ``map_rel`` is the map root as the repo spells it; default, the conf's MAP_ROOT."""
    if map_rel is None:
        map_rel = load_conf()["MAP_ROOT"]
    map_rel = map_rel.rstrip("/")
    lines = [
        f"<!-- codebase-map@{KIT_CODEBASE_MAP_VERSION} · generated by {kit_rel()}/gen_map.py — do not hand-edit; regen: {regen_cmd()} -->",
        "",
        "# Feature cards",
        "",
        f"One card per feature dossier, at most {FEATURE_CARD_CAP_BYTES} bytes each, derived from "
        "each dossier's toml fence alone; the dossier's prose is never read here.",
    ]
    text = "\n".join(lines) + "\n"
    for d in sorted(tree.dossiers, key=lambda d: d.feature):
        text += "\n" + _render_card(d, inventory_ids, map_rel)
    return text


def render_baseline(baseline: dict[str, list[str]], inventory_ids: tuple[str, ...], sha: str) -> str:
    """The shrink-only ratchet baseline in the ledger grammar: one `<inventory> TAB <key>` row per item
    inventoried from code and not yet claimed by a dossier or FOUNDATION.md, each seeded at `sha`. It
    only SHRINKS: claim an item, delete its row; the coverage gate refuses a key the baseline at the
    branch's base did not carry, and this seed is the one write with no base to compare against."""
    return render_list_rows(BASELINE_FILE, [(i, k) for i in inventory_ids for k in baseline.get(i, [])], sha)


# ======================================================================================
# Map-diff attribution (pure)
# ======================================================================================


def attribute_paths(
    paths: list[str],
    tree: MapTree,
    *,
    keyed_attributors: tuple[tuple[re.Pattern[str], str], ...] = (),
) -> dict[str, list[str]]:
    """Attribute changed file paths to features: keyed attributors first (a regex whose
    group(1) is a claim key in the given inventory — e.g. a migration filename -> revision id),
    then dossier globs, then foundation globs, else UNMAPPED. Every claimant sees the path
    (multi-claim legal); nothing is silently dropped."""
    owners = [(d.feature, d) for d in tree.dossiers] + [("foundation", tree.foundation)]
    result: dict[str, list[str]] = {}
    for raw in paths:
        path = raw.replace("\\", "/")
        hits: list[str] = []
        for pattern, inv_id in keyed_attributors:
            m = pattern.match(path)
            if m:
                key = m.group(1)
                hits = [name for name, d in owners if key in d.claims.get(inv_id, ())]
                break
        if not hits:
            hits = [
                name
                for name, d in owners
                if any(
                    fnmatchcase(path, g) or fnmatchcase(path, g.rstrip("/") + "/*")
                    for g in d.globs
                )
            ]
        for owner in hits or ["UNMAPPED"]:
            result.setdefault(owner, []).append(path)
    return result


def read_refreshed(commits: list, map_rel: str, feature: str) -> str | None:
    """The newest commit of ``commits``, `(sha, parents, touched paths)` newest first, touching the feature's
    dossier; None where no commit carries it."""
    dossier = f"{map_rel.strip('/')}/features/{feature}.md"
    return next((sha for sha, _, ps in commits if dossier in ps), None)


def measure_claim_staleness(commits, owner: str, claimed, *, scope: frozenset[str] | None = None) -> dict:
    """Is the file ``owner`` older than the paths ``claimed``, the one staleness rule a dossier and a recalled
    record are both read by (TOOL-dFurnishedOrders-1 S1)?

    ``commits`` is `(sha, parents, touched paths)` newest first in TOPOLOGICAL order, and ``scope`` the shas a
    range covers, ``None`` for all of them. ``refreshed`` is the owner's own last commit, None where no commit
    carries it; ``stale`` is true when a commit in scope touching a path of ``claimed`` is not an ancestor of it,
    ancestry and never dates; ``behind`` counts those commits, ``newest`` is the newest of them and
    ``newest_path`` the claimed path that one touched, both None when none is behind."""
    refreshed = next((sha for sha, _, ps in commits if owner in ps), None)
    # Topological order puts every descendant first, so a commit is an ancestor of `refreshed` exactly
    # when some commit already known to be one names it as a parent.
    seen = {refreshed} if refreshed else set()
    behind = []
    for sha, parents, ps in commits:
        if sha in seen:
            seen.update(parents)
        elif (scope is None or sha in scope) and not claimed.isdisjoint(ps):
            behind.append((sha, ps))
    newest, touched = behind[0] if behind else (None, ())
    return {"refreshed": refreshed, "stale": bool(behind), "behind": len(behind), "newest": newest,
            "newest_path": next((p for p in touched if p in claimed), None)}


def read_cited_paths(root: Path, record: str, refreshed: str) -> set[str]:
    """The sources ``record`` cites (TOOL-dFurnishedOrders-1 S2): each code span of its text on disk that names a
    path tracked at ``refreshed``, the record's own last commit, so a source gone from HEAD since is still
    cited. A span's `:<lo>[-<hi>]` or `#<symbol>` tail is cut off first, and the record is no source of
    itself. Raises ``MapError`` when the record does not read or git cannot list the tree."""
    try:
        text = (root / record).read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        raise MapError(f"{record} does not read: {exc.strerror}") from None
    out = subprocess.run(["git", "-C", str(root), "ls-tree", "-r", "-z", "--name-only", refreshed],
                         capture_output=True, text=True, encoding="utf-8", errors="replace")
    if out.returncode != 0:
        raise MapError(f"git ls-tree failed: {(out.stderr.strip().splitlines() or ['no output'])[-1]}")
    spans = {_CITE_TAIL_RE.sub("", mt.group(0).strip("`").strip()) for mt in _CODE_SPAN_RE.finditer(text)}
    return spans & set(out.stdout.split("\0")) - {record}


def measure_dossier_staleness(
    commits: list[tuple[str, tuple[str, ...], tuple[str, ...]]],
    tree: MapTree,
    map_rel: str,
    *,
    keyed_attributors: tuple[tuple[re.Pattern[str], str], ...] = (),
    scope: frozenset[str] | None = None,
    anchors: dict[str, tuple[dict, dict]] | None = None,
) -> list[dict]:
    """One record per FEATURE dossier: is its prose older than the code it claims?

    ``commits`` is ``(sha, parents, touched paths)`` in TOPOLOGICAL order, newest first — every
    child before its parents, which is what lets ancestry be one forward pass with no graph walk.
    ``scope`` is the set of shas a range covers; ``None`` is the whole list.

    A dossier is STALE by ``measure_claim_staleness``: a commit in scope touching a path it claims is
    not an ancestor of the dossier's own last commit (``refreshed``). Ancestry, never dates: a dossier
    refreshed on a parallel branch did not see code that landed beside it. Claims are ``attribute_paths``'s, so
    the map keeps ONE answer to which feature owns a path. Every path under ``map_rel`` is left
    out of the claimed side: the map's own records are not the code a dossier describes, and
    refreshing one dossier must never stale another. A merge commit carries no paths here (the
    log prints none for it), so a change made only in a conflict resolution is not seen.

    ``anchors`` is ``{feature: ({symbol key: body hash at HEAD}, {the same at the dossier's own last
    commit})}`` for each dossier with `symbols`, `map_diff.read_anchor_hashes`'s. Such a dossier's anchored
    files are graded by their anchored definitions' hashes: a change to one of them stales it only when an
    anchored definition's hash differs between the two, and in range scope only when the range moved a path
    it claims too (TOOL-dTotalRecall-8 S12). Every other claimed path stays on commit ancestry, so a commit
    behind the dossier touching one stales it whatever the hashes say (TOOL-dTotalRecall-125 S3).

    ``refreshed`` is None for a dossier no commit carries yet; the caller leaves it out rather
    than reading it as stale or fresh. FOUNDATION.md is not measured: its globs name shared
    substrate rather than one feature."""
    prefix = map_rel.strip("/") + "/"
    paths = sorted({p for _, _, ps in commits for p in ps if not p.startswith(prefix)})
    owners: dict[str, set[str]] = {}
    claims = attribute_paths(paths, tree, keyed_attributors=keyed_attributors)
    for feature, claimed in claims.items():
        for p in claimed:
            owners.setdefault(p, set()).add(feature)
    touched_by = {sha: set().union(*(owners.get(p, ()) for p in ps)) for sha, _, ps in commits
                  if scope is None or sha in scope}
    rows: list[dict] = []
    for d in tree.dossiers:
        dossier = f"{prefix}features/{d.feature}.md"
        claimed = frozenset(claims.get(d.feature, ()))
        read = measure_claim_staleness(commits, dossier, claimed, scope=scope)
        stale = read["stale"]
        if anchors and d.feature in anchors:
            now, then = anchors[d.feature]
            # TOOL-dTotalRecall-125 S3: the hashes grade the anchored files alone; every other claimed path
            # stays on ancestry, so a commit behind the dossier touching one of them still stales it.
            held = {key.split("::")[0] for key in now}
            loose = measure_claim_staleness(commits, dossier, claimed - held, scope=scope)["stale"]
            stale = loose or (now != then and (scope is None or read["behind"] > 0))
        rows.append({"feature": d.feature, "dossier": dossier, "refreshed": read["refreshed"],
                     "stale": stale, "behind": read["behind"], "newest": read["newest"],
                     "touched": sum(d.feature in fs for fs in touched_by.values())})
    return rows


@dataclass(frozen=True)
class Candidate:
    """One reusable thing the query might already have a home in. Merged by name across the
    sources it appears in (a symbol that is also a declared affordance seam is ONE row)."""

    name: str
    sources: tuple[str, ...]        # subset of {symbol, inventory, affordance-seam, shared-seams}
    kind: str = ""                  # symbol kind (function/class/component/const-export), else ""
    # EVERY def file, not one. `TOOL-dTracedLattice-1` S1: a name merged across sources kept
    # `file or prev.file`, so a symbol defined in several files was reachable through one arbitrary
    # winner and the rest were unreachable at any K — 124 of 769 definitions in this repo. Ordered
    # and deduped by first appearance, so the shortlist is deterministic.
    files: tuple[str, ...] = ()     # def files (symbols only) — for fan-in + "read this"
    detail: str = ""                # inventory id / owning dossier — human context


# MULTI-LINE and COMMENTED arrays are legal TOML. This corpus had NEITHER when this was written, at
# 504533fb4 (2026-09-05) — measured, and
# said plainly, because an earlier revision of this comment claimed it had both in the build that
# shipped the rule against assertions with no observation behind them. The handling is kept anyway:
# the field is authored by hand, both shapes are legal, and without the strip a `# why` comment was
# emitted as an id and the real id on the next line was swallowed with it. That is a guard against a
# shape the corpus may grow, declared as such rather than dressed up as a shape it already has.
_DECISIONS_RE = re.compile(r"^decisions\s*=\s*\[([^\]]*)\]", re.M | re.S)
# THE AUTHORITY, not a retype of it. This was a hand-copied byte-identical duplicate of the same
# pattern in `map_lib`, in a module that already imports `map_lib` — a second reader of one rule
# with nothing comparing the pair, which is the defect this same build fixed one kit over.
#
# IT DOES NOT PICK UP A PROJECT OVERRIDE, and an earlier revision of this comment said it did. The
# override lives in the project-side extractor and every other reader resolves it with a `getattr`
# against that module; this one deliberately imports no project layer, which is the portability
# property the decisions read was written to preserve in the first place. So an adopter who
# overrides the grammar gets the default here. That is a KNOWN limitation of reading the field
# without the project layer, stated rather than claimed away — the alternative ends the portability.
_ID_SHAPE = DEFAULT_DECISION_ID_RE


def _parse_dossier_decisions(text: str) -> tuple:
    """The unit ids a dossier declares, read from its front matter TEXT.

    A front-matter read rather than a parse, so this module keeps needing no project layer.
    An absent or empty list yields an empty tuple, which prints no clause at all -- an empty
    clause would be noise on the dossiers that declare none, which the `dossier-decisions-empty`
    population keys, one row per feature. No figure here: it is a live count and it has already moved.
    """
    m_ = _DECISIONS_RE.search(text)
    if not m_:
        return ()
    body = re.sub(r"#[^\n]*", "", m_.group(1))
    toks = (t.strip().strip('"').strip("\'") for t in body.split(","))
    return tuple(t for t in toks if _ID_SHAPE.match(t))


@dataclass
class Corpus:
    candidates: dict[str, Candidate]        # name -> merged candidate
    shared_seams: dict[str, str]            # feature -> `## Shared seams` prose
    symbol_files: list[str]                 # symbols.json file list (reference-scan roots)
    decisions_by_feature: dict = None       # feature -> the unit ids that dossier declares
    recall_dark: tuple[str, ...] = ()       # layers declared uncovered in .codebase-map.conf
    threshold: int = SEAM_FANIN_THRESHOLD_DEFAULT
    has_symbols: bool = False               # was symbols.json present (recall tier adopted)?
    # TOOL-aMendedFleet-42: name -> files carrying an inlined canonical copy (source left out), and
    # why the mapping is empty when it is. Read once per corpus, never per candidate.
    installs: dict = field(default_factory=dict)
    installs_reason: str = ""


# ======================================================================================
# The recall corpus (committed artifacts + dossiers + conf — no project code needed), moved here
# from the retired lookup by TOOL-dLinkedLibrary-2 S1, so the house index and gen_map share one reader
# ======================================================================================


def _section_body(text: str, heading: str) -> str:
    """The lines under a `## Heading` up to the next `## ` heading (prose blob, joined)."""
    lines = text.splitlines()
    try:
        i = next(k for k, ln in enumerate(lines) if ln.strip() == heading)
    except StopIteration:
        return ""
    body: list[str] = []
    for ln in lines[i + 1:]:
        if ln.strip().startswith("## "):
            break
        body.append(ln)
    return "\n".join(body).strip()


def _read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def load_corpus(root: Path | None = None) -> Corpus:
    """Assemble the recall corpus from the committed map. Fail-open on a missing source (an
    opt-out repo has no symbols.json; a fresh repo has no dossiers) — the lookup is advisory, so
    a thin corpus is a thin shortlist, never a crash. A MALFORMED committed artifact still
    raises (json errors propagate): a broken symbols.json is a real problem, not an empty menu."""
    root = root or repo_root()
    conf = load_conf(root)
    map_dir = map_root(root)
    gen = map_dir / "generated"

    candidates: dict[str, Candidate] = {}

    def merge(name: str, source: str, *, kind: str = "", files: tuple[str, ...] = (),
              detail: str = "") -> None:
        if not name:
            return
        prev = candidates.get(name)
        if prev is None:
            candidates[name] = Candidate(name, (source,), kind, files, detail)
            return
        candidates[name] = Candidate(
            name,
            tuple(dict.fromkeys(prev.sources + (source,))),
            kind or prev.kind,
            # UNION, not `files or prev.files`. The last-write rule that governs the other fields is
            # what made a co-defined symbol reachable through one definer; def files are the one
            # field where every value is a real answer rather than a competing label.
            tuple(dict.fromkeys(prev.files + files)),
            detail or prev.detail,
        )

    symbol_files: list[str] = []
    has_symbols = (gen / "symbols.json").is_file()
    if has_symbols:
        for s in _read_json(gen / "symbols.json").get("symbols", []):
            merge(s["id"], "symbol", kind=s["kind"], files=(s["file"],))
            symbol_files.append(s["file"])

    if (gen / "inventories.json").is_file():
        for inv_id, keys in _read_json(gen / "inventories.json").get("inventories", {}).items():
            for key in keys:
                merge(key, "inventory", detail=inv_id)

    shared_seams: dict[str, str] = {}
    # KEYED BY FEATURE, not carried on the candidate, and that is the whole fix for two defects at
    # once. A candidate merges across sources under a per-field last-write rule, so a seam name
    # declared by two dossiers kept one dossier's label and the other's ids. And the synthetic
    # `<feature> (## Shared seams)` candidate is constructed elsewhere, so a per-candidate field
    # left it empty and a dossier surfaced as ITSELF could never print its own ids. One carrier,
    # looked up by the label the line already prints, cannot do either.
    decisions_by_feature: dict[str, tuple] = {}
    for feature, text in load_dossier_texts(map_dir).items():
        # The ids come out of the dossier TEXT, not a parsed dossier. That is the whole reason
        # this is a front-matter read: the parsed form needs the project-side extractor, and
        # this module's header declares it portable precisely so it needs none.
        decisions_by_feature[feature] = _parse_dossier_decisions(text)
        for seam in parse_affordance(text).seams:
            merge(seam, "affordance-seam", detail=feature)
        prose = _section_body(text, "## Shared seams")
        if prose:
            shared_seams[feature] = prose

    recall_dark = tuple(t for t in re.split(r"[,\s]+", conf.get("RECALL_DARK_LAYERS", "")) if t)
    installs, installs_reason = _scan_install_sites(root)
    return Corpus(
        candidates=candidates,
        shared_seams=shared_seams,
        decisions_by_feature=decisions_by_feature,
        symbol_files=sorted(set(symbol_files)),
        recall_dark=recall_dark,
        threshold=seam_fanin_threshold(root),
        has_symbols=has_symbols,
        installs=installs,
        installs_reason=installs_reason,
    )


def seed_affordances(corpus: Corpus, ref_index: dict[str, set[str]],
                     top: int) -> list[tuple[Candidate, int, int]]:
    """S4b — the bounded big-bang worklist: the ``top`` highest-scoring seams (fan-in + installs >=
    the seam threshold, `TOOL-aMendedFleet-42` S3, the lookup's own test) that NO dossier yet declares as a `## Reuse affordance` seam, so the
    reinvention-prone active surface converges first. A symbol already carrying an affordance seam
    line has BOTH 'symbol' and 'affordance-seam' in its merged sources and is DONE (excluded);
    a symbol below the threshold is not a seam and is not worklist-worthy. Pure + deterministic:
    ranked by fan-in + installs desc then id; each row is ``(candidate, fan-in, installs)``. Fan-in
    is on demand (never committed) — same math as the lookup so 'a seam' means one thing everywhere."""
    scored: list[tuple[Candidate, int, int]] = []
    for cand in corpus.candidates.values():
        if "symbol" not in cand.sources or not cand.files:
            continue  # only indexable symbols can have a fan-in / def file to point at
        if "affordance-seam" in cand.sources:
            continue  # already declared — off the worklist
        fanin = fan_in(ref_index, cand.name, cand.files)
        installs = len(corpus.installs.get(cand.name, ()))
        if fanin + installs >= corpus.threshold:
            scored.append((cand, fanin, installs))
    scored.sort(key=lambda cf: (-(cf[1] + cf[2]), cf[0].name))
    return scored[:top]



def lf(text: str) -> str:
    """LF-normalize before byte-comparing a committed artifact (CRLF-checkout defense)."""
    return text.replace("\r\n", "\n")
