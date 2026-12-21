"""map_extractors.py — coding-governance's inventory declarations (the only project-owned code).

Instantiated from map_extractors.template.py per INVENTORY-DERIVATION.md.

WHAT IS ENUMERABLE HERE. This repo's product is a merge bar and a set of copy-in kits, so the
surfaces where "somebody added one and nobody recorded it" actually hurts are the gate legs, the
kits, the hooks and the catalogues — not routes or screens. Every inventory below is a NAMED,
ADDABLE moving part of that product.

ROOT RESOLUTION. Handled by the engine since the aRootedPrefix unit: map_lib walks up for
`.codebase-map.conf` bounded by `.git`, so this repo's install prefix needs nothing here.

Rules honoured (each was a shipped bug once, per the derivation checklist):
- Fail CLOSED. Every extractor raises MapError rather than returning fewer keys; an extractor that
  quietly returns [] is a permanent coverage hole the freshness gate structurally cannot see.
- No hardcoded enum of anything forward-only. Kits, hooks and skills are enumerated from the tree,
  so tomorrow's member needs no code patch here.
- Exclude by SUFFIX or by a generated-file name, never by a list of today's filenames.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

import map_lib as m

# THE INSTALL PREFIX is no longer this file's problem. It used to set CODEBASE_MAP_ROOT from
# `Path(__file__).resolve().parents[2]`, because map_lib resolved the root as the kit dir's
# GRANDPARENT and this repo installs kits under `tools/`. the aRootedPrefix unit fixed that in the
# ENGINE — `map_lib.resolve_root()` walks up for `.codebase-map.conf`, bounded by `.git` — so the
# workaround is obsolete. It is also now BANNED: the kit's selftest rejects `resolve()` in kit code,
# since it follows a junction to the link target and would disagree with `map_lib.kit_dir()` about
# the prefix stamped into byte-compared artifacts.
ROOT = m.repo_root()
# THE TOOL ROOT, derived (TOOL-aRepatriatedFork-29 S6): the parent of this kit's own directory, spelled
# from ROOT the way every remedy in the kit spells it. Under a `CODEBASE_MAP_ROOT` pointed at a fixture
# tree `kit_rel` falls back to the kit's bare name, and the tool root is then ROOT itself.
TOOLS = ROOT / Path(m.kit_rel(ROOT)).parent


# TOOL-aRepatriatedFork-46: a SIBLING kit is reached through the resolver, which reads the install
# receipt first, never by joining that kit's name to the tool root.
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


def _tool_kits() -> list[str]:
    """Every kit directory directly under the tool root.

    Deliberately NOT README-gated: the hooks, lib and workflows dirs carry no README and
    are still kits. Gating on a README would have silently dropped three of ten, which is the
    green-by-absence class this file exists to avoid.
    """
    base = TOOLS
    if not base.is_dir():
        raise m.MapError(f"kits: {base.as_posix()} is missing — the extractor is mis-rooted")
    names = sorted(p.name for p in base.iterdir() if p.is_dir() and p.name != "__pycache__")
    if not names:
        raise m.MapError(f"kits: no kit directories under {base.as_posix()} — the extractor is mis-rooted")
    return names


#: The hook names githooks(5) documents. A name git never runs is not a hook, so a misspelt one
#: must not be inventoried as live; a hook git adds later fails loudly in _git_hooks until it is
#: added here (TOOL-aMendedFleet-39).
GIT_HOOK_NAMES = frozenset({
    "applypatch-msg", "pre-applypatch", "post-applypatch", "pre-commit", "pre-merge-commit",
    "prepare-commit-msg", "commit-msg", "post-commit", "pre-rebase", "post-checkout", "post-merge",
    "pre-push", "pre-receive", "update", "proc-receive", "post-receive", "post-update",
    "reference-transaction", "push-to-checkout", "pre-auto-gc", "post-rewrite",
    "sendemail-validate", "fsmonitor-watchman", "p4-changelist", "p4-prepare-changelist",
    "p4-post-changelist", "p4-pre-submit", "post-index-change",
})


def _git_hooks() -> list[str]:
    """The tracked git hooks in .githooks/ (core.hooksPath points here) — the files git RUNS.

    A hook's sibling `<stem>.test.sh` is its TEST, and any other file with an extension is a helper
    a hook sources or calls; neither is a key. An extension-less file whose name is not in
    GIT_HOOK_NAMES raises, because git will never run it.
    """
    base = ROOT / ".githooks"
    m.no_subdirs(base, "git-hooks")
    names = []
    for p in base.iterdir():
        if not p.is_file() or p.name.endswith(".test.sh") or p.suffix:
            continue
        if p.name not in GIT_HOOK_NAMES:
            raise m.MapError(
                f"git-hooks: .githooks/{p.name} is not a hook name git runs (githooks(5)) — "
                "rename it, give a helper an extension, or add a new git hook to GIT_HOOK_NAMES"
            )
        names.append(p.name)
    if not names:
        raise m.MapError("git-hooks: .githooks/ holds no hook files")
    return sorted(names)


_PROJECT_SCRIPT = re.compile(r"\$\{CLAUDE_PROJECT_DIR\}/([^\"'\s]+)")


#: The pack table settings-merge renders beside the settings file (TOOL-dWellOiledMachine-10 S3).
HOOK_PACKS = ROOT / ".claude" / "hook-packs.json"


def _resolve_hook_script(event: str, cmd: object) -> str:
    """The one repo-relative script a command runs under ${CLAUDE_PROJECT_DIR}/, fail-closed."""
    if not isinstance(cmd, str):
        raise m.MapError(f"harness-hooks: {event}: not a command hook: {cmd!r}")
    scripts = _PROJECT_SCRIPT.findall(cmd)
    if len(scripts) != 1:
        raise m.MapError(
            f"harness-hooks: {event}: command names {len(scripts)} "
            f"${{CLAUDE_PROJECT_DIR}}/ scripts, expected one: {cmd}"
        )
    if not (ROOT / scripts[0]).is_file():
        raise m.MapError(f"harness-hooks: {event}: {scripts[0]} is not a file in the tree: {cmd}")
    return scripts[0]


def _derive_harness_hooks(doc: object) -> object:
    """`<event> <script>` for every command hook .claude/settings.json wires.

    The script is the repo-relative path the command runs under ${CLAUDE_PROJECT_DIR}/; several
    matchers wiring one script on one event are one key. Fail-closed: a non-command hook, a command
    naming no project script or more than one, and a script not in the tree each raise naming the
    event and the command. A dispatcher entry (`<prefix>/runtime/dispatch.js`) is keyed by its event's packs
    in the table beside the settings file, never as itself (TOOL-dWellOiledMachine-10 S17): with no
    table, or no pack row for its event, it raises naming the event. PermissionRequest is the one
    event whose dispatcher entry carries no pack by design, its decision the dispatcher's own (S8),
    so it adds no key.
    """
    events = doc["hooks"] if isinstance(doc, dict) else None
    if not isinstance(events, dict):
        raise m.MapError("harness-hooks: expected a `hooks` table of events")
    packs = None
    keys = set()
    for event, groups in events.items():
        if not isinstance(groups, list):
            raise m.MapError(f"harness-hooks: {event}: expected a list of matcher groups")
        for group in groups:
            for hook in (group.get("hooks") if isinstance(group, dict) else None) or [None]:
                if not isinstance(hook, dict) or hook.get("type") != "command":
                    raise m.MapError(f"harness-hooks: {event}: not a command hook: {hook!r}")
                script = _resolve_hook_script(event, hook.get("command"))
                if not script.endswith("/dispatch.js"):
                    keys.add(f"{event} {script}")
                    continue
                if packs is None:
                    if not HOOK_PACKS.is_file():
                        raise m.MapError(f"harness-hooks: {event}: a dispatcher entry with no pack table {HOOK_PACKS}")
                    packs = json.loads(HOOK_PACKS.read_text(encoding="utf-8")).get("events")
                    if not isinstance(packs, dict):
                        raise m.MapError(f"harness-hooks: malformed {HOOK_PACKS}: expected an `events` table")
                rows = packs.get(event)
                if event == "PermissionRequest" and not rows:
                    continue
                if not isinstance(rows, list) or not rows:
                    raise m.MapError(f"harness-hooks: {event}: a dispatcher entry with no pack row in {HOOK_PACKS}")
                for row in rows:
                    keys.add(f"{event} {_resolve_hook_script(event, row.get('command') if isinstance(row, dict) else None)}")
    return keys


def _gate_legs(doc: object) -> object:
    """Leg names from <prefix>/gate-legs.json — the single source the runner reads.

    Raises through json_artifact_inventory on a malformed doc. A leg with no name is a MapError
    rather than a dropped key, because a nameless leg is exactly the one nobody would notice.
    """
    if not isinstance(doc, list):
        raise m.MapError("gate-legs: expected a JSON array of legs")
    for leg in doc:
        if not isinstance(leg, dict) or not leg.get("name"):
            raise m.MapError(f"gate-legs: a leg carries no name: {leg!r}")
    return (leg["name"] for leg in doc)


# --------------------------------------------------------------------------------------
# EXTRACTORS — inventory id -> zero-arg callable returning sorted list[str] of keys.
# --------------------------------------------------------------------------------------

EXTRACTORS: dict[str, object] = {
    # The merge bar itself. The runner single-sources its legs from this artifact and
    # <prefix>/run-gates/run-gates.test.sh forbids a hardcoded leg command, so the JSON IS the registry.
    "gate-legs": lambda: m.json_artifact_inventory(
        TOOLS / "gate-legs.json", "gate-legs", _gate_legs
    ),
    # The copy-in kits — the deployable product.
    "kits": _tool_kits,
    # The tracked hooks that enforce the bar at the git boundary.
    "git-hooks": _git_hooks,
    # The harness hooks that steer a session, one key per event and script (TOOL-aMendedFleet-39).
    "harness-hooks": lambda: m.json_artifact_inventory(
        ROOT / ".claude" / "settings.json", "harness-hooks", _derive_harness_hooks
    ),
    # The multi-agent harnesses and the gates over them.
    "workflow-scripts": lambda: m.glob_inventory(
        resolve_kit_dir("workflows", "tier2-review.js", TOOLS), "*.js", "workflow-scripts"
    ),
    # The skill ENGINE sources (machine-junctioned per node).
    "skill-engines": lambda: m.walk_dir_keys(
        ROOT / "skills", frozenset({"SKILL.md"}), "skill-engines"
    ),
    # The RENDERED skills a session actually loads (adopters re-render these from a template).
    "rendered-skills": lambda: m.walk_dir_keys(
        ROOT / ".claude" / "skills", frozenset({"SKILL.md"}), "rendered-skills"
    ),
    # The bug-class catalogue. INDEX.md is GENERATED from the records and is not itself a class.
    "gotcha-classes": lambda: m.glob_inventory(
        ROOT / "memory" / "gotchas",
        "*.md",
        "gotcha-classes",
        exclude=frozenset({"INDEX.md"}),
    ),
    # Charter-cited binding documents — each one spends from the read-path budget (hygiene 16).
    "guides": lambda: m.glob_inventory(ROOT / "memory" / "guides", "*.md", "guides"),
    # One file per id family, per .memory-tree.conf FAMILIES, whose ROLE depends on BACKLOG_MODE:
    # under `shards` each is the family's authored backlog, and under `builds` each is a GENERATED
    # view of the live asks filed in the per-build BACKLOG.md files. The key keeps its name in both
    # modes, because every dossier carries it and a rename would churn all of them to say this.
    "backlog-shards": lambda: m.glob_inventory(
        ROOT / "memory" / "backlog", "*.md", "backlog-shards"
    ),
    # The DECLARED verb table, one key per verb. PROJECT-OWNED and never in the template: an adopter
    # who takes codebase-map without the lexicon has no `.lexicon.conf` for this to read.
    #
    # `EXTRACTORS`, not `SYMBOL_EXTRACTORS`, and the choice is the point. The symbol tier feeds the
    # recall corpus ONLY and never the ratchet — a new symbol there never fails CI — so declaring the
    # table here would have answered none of the closure question this inventory exists for. What the
    # ratchet buys, stated honestly per direction: the ADDITION half is weak for a hand-authored
    # vocabulary (claiming a verb is a one-line dossier edit by the same author in the same commit,
    # so it buys VISIBILITY in the diff, not cost), and the DELETION half is the load-bearing one —
    # a dossier still describing a verb that `VERBS` no longer carries reds, which is the
    # map-rots-into-fiction case nothing else here catches.
    "lexicon-verbs": lambda: _read_lexicon_verbs(),
}


def _read_lexicon_verbs() -> list[str]:
    """The declared verbs, read through the lexicon kit's OWN reader.

    `.lexicon.conf`'s block grammar is not the sibling `KEY=VALUE` one, so `map_lib.load_conf()`
    cannot read it — and a hand-rolled parser here would be a second answer to a question the lexicon
    already answers, which is the class this repo has a catalogue record about. An explicit
    `sys.path` insert against the install prefix is the seam instead.

    An ABSENT conf yields an EMPTY inventory rather than a raise: the lexicon is opt-in, and a
    codebase-map adopter who never took it must not inherit an exception from `all_inventories()`.
    That is also the mid-teardown state, which `adopt-lexicon.sh --check` names.
    """
    conf = ROOT / ".lexicon.conf"
    if not conf.is_file():
        return []
    # A conf can exist while the kit is NOT importable at this prefix: a root-prefix install, a
    # mid-teardown tree, or an unparseable conf. Raising there would take out `all_inventories()`
    # and every leg that calls it, on account of an OPTIONAL kit. Fail to the empty inventory, which
    # is the same answer the absent-conf case gives and is what the dossier ratchet then reports.
    import sys as _sys
    try:
        kit = str(resolve_kit_dir("lexicon", "lexicon_conf.py", TOOLS))
        if kit not in _sys.path:
            _sys.path.insert(0, kit)
        from lexicon_conf import load_conf  # noqa: E402
        return sorted((load_conf(conf).get("VERBS") or {}).keys())
    except Exception:
        return []


# --------------------------------------------------------------------------------------
# SYMBOL_EXTRACTORS — the reuse RECALL tier. Feeds generated/symbols.json only, never the
# ratchet, so a new symbol never fails CI.
#
# Shell is COVERED by `kit-sh`, through the tokenizer `parse_shell_defs` in this kit's own
# `extract_code.py` rather than a regex: a regex over shell function definitions would be exactly the
# silently-skips-what-it-forgot extractor the fail-closed law bans, and it reports a function inside a
# heredoc body as shell. PROJECT-OWNED and never in the template, which no clause asks to grow a layer.
# --------------------------------------------------------------------------------------

#: The PRODUCT shell roots (TOOL-aMendedFleet-35 F1): the tool root, the tracked hooks and the
#: skills. Shell under `memory/builds/` is evidence in a build record, not a seam, and stays out.
SHELL_ROOTS = (TOOLS, ROOT / ".githooks", ROOT / "skills")


def scan_shell_layer(layer: str, roots, *, root: Path | None = None) -> list[dict[str, str]]:
    """One `function` row per PUBLIC shell definition in every `*.sh` under `roots`.

    Read through `parse_shell_defs` in this kit's own `extract_code.py`, a tokenizer, so a
    heredoc-embedded function is not a definition. A name starting with `_` is private and skipped,
    the rule `python_symbols` applies to Python. `file` is POSIX-relative to `root` (the repo root by
    default).

    FAIL CLOSED, none of which yields a smaller index: a root that is not a directory, a file the
    tokenizer refuses, and a layer that yields zero rows over all roots (the `_live_py` liveness
    rule) each raise MapError. No sibling kit is resolved: the tokenizer ships in this kit
    (TOOL-dTotalRecall-13 S5).
    """
    from extract_code import parse_shell_defs
    root = root or ROOT

    out: list[dict[str, str]] = []
    for base in roots:
        if not Path(base).is_dir():
            raise m.MapError(f"{layer}: expected directory missing: {Path(base).as_posix()}")
        for dirpath, dirnames, files in os.walk(base):
            dirnames[:] = sorted(d for d in dirnames if d not in m._SKIP_DIRS)
            for name in sorted(files):
                if not name.endswith(".sh"):
                    continue
                path = Path(dirpath) / name
                # A root outside the tree (a fixture) keeps its absolute POSIX spelling.
                rel = (path.relative_to(root) if root in path.parents else path).as_posix()
                try:
                    defs = parse_shell_defs(path.read_text(encoding="utf-8"))[0]
                except (SyntaxError, UnicodeDecodeError) as exc:
                    raise m.MapError(f"{layer}: shell parse error in {rel}: {exc}") from exc
                for ident in dict.fromkeys(n for n, _line in defs if not n.startswith("_")):
                    out.append({"id": ident, "kind": "function", "file": rel})
    if not out:
        raise m.MapError(f"{layer}: no public shell definition under {[Path(b).as_posix() for b in roots]}")
    return out


def _live_py(layer: str) -> list[dict[str, str]]:
    """Python symbols under tools/, minus the `*.template.py` scaffolding sources.

    A template and its instantiated twin define the SAME function names in two files, and
    map_lib.fan_in() counts distinct referencing files minus EVERY file defining the symbol — so the
    twin counts as a reference and every duplicated symbol's fan-in is inflated by one. Measured
    here: with the templates indexed, two `test_*` functions from test_codebase_map.template.py
    outranked walk_dir_keys in the reuse shortlist on that artifact alone.

    This filters the RESULT of the real parser rather than narrowing its walk, so a SyntaxError in
    a template still raises instead of being skipped. The exclusion is by the `.template.py`
    suffix, a kit-wide naming convention, not by a list of today's filenames.
    """
    rows = m.python_symbols(TOOLS, layer)
    live = [r for r in rows if not r["file"].endswith(".template.py")]
    if not live:
        raise m.MapError(f"{layer}: every python symbol under the tool root was filtered as a template")
    return live


def _build_js_layer(layer: str) -> list[dict[str, str]]:
    """The JS layer: every EXPORT plus every top-level DEFINITION, deduped on `(id, file)`.

    BOTH SCANS, because neither sees the other's population. `enumerate_exports` reads
    `export const meta = {…}` — an object, not a function — and `scan_js_definitions` cannot;
    `scan_js_definitions` reads `function boundedK(…)` in a CommonJS file with no `export` line, and
    the export scan cannot. MEASURED at `b4f0cf1c`: 3 export rows, 30 definition rows, DISJOINT.

    The comment this replaces read "the only exports are the workflow `meta` blocks. That is accurate
    coverage of a layer with few exports, not a hole." It was accurate about EXPORTS and wrong about
    the layer, and it is the sentence that kept `TOOL-aNumeralWarden-4` open — the behaviour-to-seam
    lookup could not see `boundedK` or any other seam inside the kit's own hooks.
    """
    rows = m.enumerate_exports(TOOLS, layer, extensions=frozenset({".js"}))
    rows += m.scan_js_definitions(TOOLS, layer)
    out, seen = [], set()
    for r in rows:
        key = (r["id"], r["file"])
        if key not in seen:
            seen.add(key)
            out.append(r)
    return out


SYMBOL_EXTRACTORS: dict[str, object] = {
    # Real-parser-backed (ast); raises MapError on a SyntaxError rather than indexing less.
    "kit-py": lambda: _live_py("kit-py"),
    # Export scan UNION definition probe — see _build_js_layer for why one of them alone indexed 3 of 33.
    "kit-js": lambda: _build_js_layer("kit-js"),
    # Tokenizer-backed (parse_shell_defs, in this kit's own extract_code.py); raises MapError on a
    # file it refuses.
    "kit-sh": lambda: scan_shell_layer("kit-sh", SHELL_ROOTS),
}


def all_symbols() -> list[dict[str, str]]:
    """Every covered layer's symbols, concatenated (recall index source)."""
    out: list[dict[str, str]] = []
    for layer, fn in SYMBOL_EXTRACTORS.items():
        out.extend(fn())  # type: ignore[operator]
    return out


#: Record ids are `FAMILY-<slug>-<seq>` over the FAMILIES enum in .memory-tree.conf. The families
#: are forward-only — a fifth stream is a conf edit, not a code edit — so the default open grammar
#: is kept rather than pinning today's PLAY/KICK/TOOL/DEPL alternation here.
DECISION_ID_RE = m.DEFAULT_DECISION_ID_RE

#: No path in this repo encodes a claim key in its filename (no migration chain, no revision ids),
#: so map_diff attributes purely through dossier globs.
KEYED_ATTRIBUTORS: tuple[tuple[re.Pattern[str], str], ...] = ()


def inventory_ids() -> tuple[str, ...]:
    if not EXTRACTORS:
        raise m.MapError(
            "map_extractors.EXTRACTORS is empty — declare this project's inventories "
            "(see <prefix>/codebase-map/INVENTORY-DERIVATION.md); an inventory-less map enforces nothing"
        )
    return tuple(EXTRACTORS)


def all_inventories() -> dict[str, list[str]]:
    return {inv_id: fn() for inv_id, fn in EXTRACTORS.items()}  # type: ignore[operator]
