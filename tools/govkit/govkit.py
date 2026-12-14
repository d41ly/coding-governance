#!/usr/bin/env python3
"""govkit — the mechanical deployer.

Contract: the deployer unit's spec under memory/builds/aSealedCaravan/spec/

WHAT THIS FILE DOES TODAY, AND WHAT IT DOES NOT. The verbs are `selfcheck`, the read-only `shipped`, `plan`,
`check`, `update` and `adopt`, the writing `apply` / `apply --resume`, and `intake`. THE COUNT IS
NOT SPELLED HERE and the list is not a second source: `USAGE` and `main`'s dispatch tuple own it
between them, a selftest arm joins the two, and the sentence that used to say "all five" was wrong
from the commit that landed the sixth. What it does NOT do is stated on every run
rather than left to be discovered — see the two SKIPPED lines `apply` prints. A subcommand that
parses and does nothing is indistinguishable, from the outside, from one that works, and this unit
exists because that class of silence ships broken installs.

`apply` lands the roles it can honour and REFUSES the ones it cannot, by name. Two steps of S5's hard
order have no implementation anywhere in this repo — writing a gov-owned region into a target-owned
file, and emitting a leg into the target's own gate runner — and both are REPORTED on every run
rather than skipped quietly. A deployer that says nothing about what it did not do is the failure
this unit was built to end.

`selfcheck` is the ratchet. Its most load-bearing arm is the SURFACE predicate (spec S12): every
tracked path in the declared surface is an entry, a member of exactly one entry's file rules, or an
exemption with a reason. The spec states no population count anywhere on purpose — it stated two
across its life and both were true when measured and false when read — so this is where a count is
allowed to exist, derived, once, at the moment it is checked.

EVERY REFUSAL PRINTS ITS OWN MESSAGE AND IS COUNTED. Exit 0 clean, 1 findings, 2 misconfigured.
"""

from __future__ import annotations

import ast
import functools
import hashlib
import importlib.util
import io
import json
import os
import pathlib
import posixpath
import re
import subprocess
import sys
import tempfile
import time

KIT_GOVKIT_VERSION = "1.15"  # gov:kit govkit@1.15 — kit identity; set HERE, never from a conf

RECEIPT_SCHEMA = 4  # readers accept 1 to 4; 4 is reached by the step govkit/receipt-schema-4, or by a first install's apply or adopt

# The REPO-LOCAL GATE POLICY keys, one tuple that check 7h3's predicate compiles its alternation from
# (TOOL-dDerivedDocket-24 S14). `GATE_SELFTESTS` is TOOL-dUnstalledConvoy-28's; `INHERITED_RED_MAX_AGE`
# is the inherited-red age bound, whose gov value is 10 — a choice no adopter may inherit by a kit
# copying the file that makes it. Which red blocks moved to the policy key `verdict.blocks`
# (TOOL-dWitnessedBar-3), which no gate file assigns. A key typed into the pattern instead
# would be a second list of what a policy is, and the one a new key forgets.
# `GATE_DOC_PATHS` joined with TOOL-dThriftyLanding-3: which paths a repository calls non-code decides
# which legs its doc-only pushes skip, so it is that repository's answer and no kit may carry gov's.
POLICY_KEYS = ("GATE_SELFTESTS", "INHERITED_RED_MAX_AGE", "GATE_DOC_PATHS")


def build_policy_re() -> "re.Pattern[str]":
    """The line predicate check 7h3 grades every shipped line with: an ASSIGNMENT of a POLICY_KEYS key.

    One compiled object, built here and nowhere else, so the selftest grades the engine's own pattern
    rather than a copy of it. The value arm takes a double- or single-quoted value holding blanks
    beside a bare one (TOOL-dThriftyLanding-10): `GATE_DOC_PATHS` is a space-separated list, and the
    old bare non-blank run stopped at its first blank, so the doc class was invisible in the only
    spelling it has. The
    tail is unchanged — blanks, an optional comment, end of line — so `KEY="a b" bash x` is still an
    invocation and not a policy.
    """
    pk = "|".join(re.escape(k) for k in POLICY_KEYS)
    return re.compile(
        r"^[ \t]*(?::[ \t]+)?(?:export[ \t]+)?"
        r"(?:(" + pk + r")=(?:\"[^\"]*\"|'[^']*'|\S*)|\$\{(" + pk + r"):?=[^}]*\})"
        r"[ \t]*(?:#.*)?$")

# The hard order's step ids, RESERVED here in one ordered tuple — including the steps this engine
# does not perform yet. A step id is data, not a print: the ordering criterion is an assertion about
# ORDER, and before this there was nothing stable to order. Later units FILL steps and may never
# rename one. The owning unit per id is a table in this build's spec set; no count of
# them is written anywhere, because a count in prose is what this build spends a unit removing.
STEP_BASELINE = "BASELINE"
STEP_ATTRIBUTES = "ATTRIBUTES"
STEP_LAND = "LAND"
STEP_STAGE = "STAGE"
STEP_HOOKPROBE = "HOOKPROBE"
STEP_CONFIGURE = "CONFIGURE"
STEP_OBSERVE = "OBSERVE"
STEP_RENORMALIZE = "RENORMALIZE"
STEP_LEGS = "LEGS"
STEP_AFTER = "AFTER"
STEP_RECEIPT = "RECEIPT"
STEPS = (STEP_BASELINE, STEP_ATTRIBUTES, STEP_LAND, STEP_STAGE, STEP_HOOKPROBE, STEP_CONFIGURE,
         STEP_OBSERVE, STEP_RENORMALIZE, STEP_LEGS, STEP_AFTER, STEP_RECEIPT)


def step(name: str, detail: str = "") -> None:
    """Print one phase line carrying its step id. Refuses an id outside the reserved tuple."""
    if name not in STEPS:
        raise Refusal(f"'{name}' is not a reserved step id; the tuple is the vocabulary")
    print(f"govkit apply — [{STEPS.index(name) + 1}/{name}]" + (f" {detail}" if detail else ""))

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover - the message is the product on an old interpreter
    sys.stderr.write(
        "govkit: this tool needs tomllib, which ships with every interpreter at the floor\n"
        "govkit: python-floor.txt in gov's lib dir declares. The descriptors are TOML and there is no\n"
        "govkit: vendored parser: a second TOML dialect is a second source of truth about the same\n"
        "govkit: files, which is the defect class this unit exists to close.\n"
    )
    raise SystemExit(2)


def load_upgrade_steps():
    """The upgrade-step reader beside this file, imported by its PATH (TOOL-dSafePassage-1).

    `Refusal` lives there, and is bound here below, so the reader and this engine raise ONE class
    and every catcher of `govkit.Refusal` still resolves. By path rather than by `sys.path`, because
    a caller that loads this file by its own path adds no directory to it. Where the reader is
    already loaded from that file, the running program included, it is that module, never a second
    copy with a second `Refusal`. A copy of this engine without the file beside it stops here.
    """
    path = pathlib.Path(__file__).resolve().parent / "upgrade_steps.py"
    mod = sys.modules.get("upgrade_steps")
    if mod is not None and getattr(mod, "__file__", None) and pathlib.Path(mod.__file__).resolve() == path:
        return mod
    if not path.is_file():
        sys.stderr.write(f"govkit: no upgrade_steps.py beside {path.parent.as_posix()} — the engine "
                         f"reads its succession rows and its `Refusal` from it, so a copy of the "
                         f"engine carries both files\n")
        raise SystemExit(2)
    spec = importlib.util.spec_from_file_location("upgrade_steps", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["upgrade_steps"] = mod
    spec.loader.exec_module(mod)
    return mod


upgrade_steps = load_upgrade_steps()
Refusal = upgrade_steps.Refusal
# TOOL-dSafePassage-35 S24: argv resolution's closure is the step module's own. govkit binds back
# each moved name a reader still spells off govkit, as it binds `blob_at`. `_BASH`, the cache
# `resolve_bash` reassigns, is the step module's alone: a copy here would be an alias no reset reaches.
resolve_bash = upgrade_steps.resolve_bash
resolve_shell_argv = upgrade_steps.resolve_shell_argv
resolve_tokens = upgrade_steps.resolve_tokens
demand_safe_token = upgrade_steps.demand_safe_token
target_context = upgrade_steps.target_context
OPT_IN_ALL = upgrade_steps.OPT_IN_ALL
SEEDED_TOKENS = upgrade_steps.SEEDED_TOKENS
TOKEN_RX = upgrade_steps.TOKEN_RX


# ---------------------------------------------------------------------------- repo + git plumbing
#: TOOL-aRepatriatedFork-29 S1 — this file's own directory. The registry sits beside it and the TOOL
#: ROOT is its parent, so neither is spelled: gov runs at whatever kit root it was checked out under.
GOVKIT_DIR = pathlib.Path(__file__).resolve().parent
REGISTRY_NAME = "registry.toml"


def repo_root() -> pathlib.Path:
    """The gov checkout this file lives in.

    Walk UP for the checkout rather than asking git. Two reasons, both measured in this repo. A
    `git -C <dir> rev-parse --show-toplevel` returns <dir> itself when an absolute GIT_DIR is
    inherited — which is what git exports to a merge driver in a linked worktree, and it is exactly
    how the row-keyed merge driver was found to be inert here. And a fixed number of `parents[]` is
    correct only at one install prefix. The walk is correct at any prefix and inherits nothing.

    TOOL-aRepatriatedFork-29 S1: the walk starts at the TOOL ROOT, this file's grandparent, and stops
    at the first directory holding a `.git` entry — a file in a linked worktree, a directory in a
    primary. The registry beside this file is required first; a tree with no `.git` above the tool
    root answers with the tool root's parent, which is what the old one-segment walk returned.
    """
    here = GOVKIT_DIR / REGISTRY_NAME
    if not here.is_file():
        raise Refusal(
            f"no {REGISTRY_NAME} beside {GOVKIT_DIR.as_posix()} — govkit reads its population from "
            f"the registry and has no directory-listing fallback, by design"
        )
    tool_root = GOVKIT_DIR.parent
    for parent in (tool_root, *tool_root.parents):
        if (parent / ".git").exists():
            return parent
    return tool_root.parent


def derive_tool_root(root: pathlib.Path | str) -> str:
    """TOOL-aRepatriatedFork-29 S1 — the repo-relative directory the kits sit under, for `root`.

    For gov's own checkout that is this file's grandparent, relative to `root`, and `""` when the
    kits sit at the repo root. For any other `root` — a scratch fixture a caller hands in — it is the
    parent of the one directory under `root` holding a `<govkit>/registry.toml`, searched at depths
    0 to 2. None found, or more than one, is a refusal: a guessed prefix is the shape that makes a
    broken install look like a working one. The answer is not memoised, because a caller may move
    the tree under one root between two calls, as the upgrade walk's clone does
    (TOOL-dSafePassage-89).
    """
    root = pathlib.Path(root).resolve()
    own = GOVKIT_DIR.parent
    if own == root or root in own.parents:
        rel = own.relative_to(root).as_posix()
        return "" if rel == "." else rel
    found = sorted({p.parent.parent for pat in ("", "*/", "*/*/")
                    for p in root.glob(f"{pat}{GOVKIT_DIR.name}/{REGISTRY_NAME}")})
    if len(found) != 1:
        raise Refusal(f"cannot derive the tool root under {root.as_posix()}: "
                      f"{len(found)} {GOVKIT_DIR.name}/{REGISTRY_NAME} candidate(s) found")
    rel = found[0].relative_to(root).as_posix()
    return "" if rel == "." else rel


# The `{prefix}` resolution (TOOL-aRepatriatedFork-47), INLINED byte-identically from the
# canonical copy named on its marker line and gated by the resolve-python self-test.
# >>> resolve_prefix_token -- canonical copy: resolve_prefix_token.py in the gov lib dir (byte-identical; gated)
def resolve_prefix_token(spelled, troot):
    """<spelled> with its {prefix} token resolved against the tool root <troot>.

    An empty or "." root is a root install: the token drops with its slash, and a bare token
    becomes ".". Any other root replaces the token. Text with no token passes unchanged.
    """
    spelled = str(spelled)
    if not troot or troot == ".":
        return spelled.replace("{prefix}/", "").replace("{prefix}", ".")
    return spelled.replace("{prefix}", troot)
# <<< resolve_prefix_token


# The sibling-kit resolver (TOOL-aRepatriatedFork-2 S3), INLINED byte-identically from the canonical
# copy named on its marker line and gated by the resolve-python self-test. Selfcheck 5b resolves the
# version gate's carrier directories through it, as the gate itself does (closing review round 1 M3).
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


# The kit succession (PLAY-dOrderedCharter-31 S10), INLINED byte-identically from the canonical copy named on
# its marker line and gated by the resolve-python self-test. `resolve_selection` reads a target's `kits`
# through it, as the playbook renderer's kit readers do with their own copy.
# >>> retired_kits — canonical copy: retired_kits.py in gov's lib dir (byte-identical; gated)
def resolve_retired_kits(kits, entries, retired):
    """<kits> with each id that is not in <entries> and that a row of <retired> names replaced by the
    row's successor, or dropped where the successor is "none", in first-seen order with no id twice.
    An id no entry and no row names comes back as it was, for its caller's own refusal."""
    succ = {}
    for n, row in enumerate(retired or [], 1):
        rid, to = (row.get("id"), row.get("successor")) if isinstance(row, dict) else (None, None)
        if not (isinstance(rid, str) and rid and isinstance(to, str) and to):
            raise ValueError(f"[[retired]] row {n} needs a non-empty string id and successor")
        succ[rid] = to
    out = []
    for k in kits:
        k = k if k in entries else succ.get(k, k)
        if k != "none" and k not in out:
            out.append(k)
    return out
# <<< retired_kits


def read_policy_value(key: str, root: pathlib.Path | str, rev: str | None = None) -> tuple:
    """-> (value, source, reason) for policy key `key` in the repository at `root`, as the policy
    kit's `policy.py get` answers it: the committed policy at the landed revision, or at `rev` when
    one is given, an unset key reading the catalogue default (TOOL-dSafePassage-6, -9, -13).

    govkit reaches the policy kit as a subprocess and never imports it, finding it through the
    inlined `resolve_kit_dir` from this directory; no kit found raises its LookupError, and a reader
    refusal or any other failed read is a Refusal carrying the reader's own line.
    """
    kit = resolve_kit_dir("policy", "policy.py", GOVKIT_DIR)
    argv = [sys.executable, str(kit / "policy.py"), "get", key, "--json", *(["--rev", rev] if rev else [])]
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    try:
        p = subprocess.run(argv, cwd=str(root), capture_output=True, text=True, encoding="utf-8",
                           errors="replace", stdin=subprocess.DEVNULL, env=env)
    except OSError as exc:
        raise Refusal(f"govkit: policy.py get {key} did not run: {exc}") from None
    try:
        hit = json.loads(p.stdout) if p.returncode == 0 else None
    except ValueError:
        hit = None
    if not isinstance(hit, dict) or "value" not in hit:
        raise Refusal((p.stderr or "").strip() or f"govkit: policy.py get {key} exited {p.returncode}")
    return hit["value"], hit.get("source"), hit.get("reason")


def resolve_tool_path(root: pathlib.Path | str, *parts: str) -> pathlib.Path:
    """`root` joined to its derived tool root and then to `parts` — a name spelled kit-relatively."""
    tr = derive_tool_root(root)
    return pathlib.Path(root).joinpath(*([tr] if tr else []), *parts)


def derive_registry_path(root: pathlib.Path | str) -> pathlib.Path:
    """The registry `root` declares its population in, at its derived tool root."""
    return resolve_tool_path(root, GOVKIT_DIR.name, REGISTRY_NAME)


def load_registry(root: pathlib.Path | str) -> dict:
    """The registry, with every `{prefix}`-tokened path joined to `root`'s derived tool root ONCE.

    TOOL-aRepatriatedFork-29 S1. The registry names its members through the token — a bare
    `<kit>/<file>` is itself the literal the carried-prefix ban counts — so every reader downstream
    receives the repo-relative spelling it always has: entry descriptors, exemption paths, surface
    globs and gov-only pin patterns. `[[exempt_leg]]` rows name legs, not paths, and are untouched.
    """
    reg = load_toml(derive_registry_path(root))
    tr = derive_tool_root(root)
    for e in reg.get("entry", []) or []:
        if isinstance(e.get("descriptor"), str):
            e["descriptor"] = resolve_prefix_token(e["descriptor"], tr)
    for key in ("exempt", "gov_only_pin"):
        for x in reg.get(key, []) or []:
            for f in ("path", "pattern"):
                if isinstance(x.get(f), str):
                    x[f] = resolve_prefix_token(x[f], tr)
    surf = reg.get("surface") or {}
    if isinstance(surf.get("globs"), list):
        surf["globs"] = [resolve_prefix_token(g, tr) for g in surf["globs"]]
    return reg


def git(root: pathlib.Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=False
    )
    if out.returncode != 0:
        raise Refusal(f"git {' '.join(args)} failed in {root.as_posix()}: {out.stderr.strip()}")
    return out.stdout


def tracked(root: pathlib.Path, at: str | None = None) -> list[str]:
    """The index's paths, or with `at` the paths the tree at that commit holds (TOOL-dSafePassage-65 S2)."""
    args = ("ls-tree", "-r", "--name-only", "-z", at) if at else ("ls-files", "-z")
    return [p for p in git(root, *args).split("\0") if p]


# ------------------------------------------------------------------------------------- the model
def load_toml(path: pathlib.Path) -> dict:
    try:
        with path.open("rb") as fh:
            return tomllib.load(fh)
    except FileNotFoundError as e:
        raise Refusal(f"no such descriptor: {path.as_posix()}") from e
    except tomllib.TOMLDecodeError as e:
        raise Refusal(f"{path.as_posix()} is not valid TOML: {e}") from e


def derive_withheld_names(kit_dir: pathlib.Path) -> list[str]:
    """The file names the kit at `kit_dir` withholds from installs: each `include` of each `[[files]]`
    rule of its `kit.toml` whose `role` is `project-owned`, in rule order, a string include read as a
    one-name list, read through `load_toml`. A fixture copying a kit source spreads these into its
    ignore list, so no copy restates a withheld name (TOOL-dLandedOwners-4 S9)."""
    rules = load_toml(pathlib.Path(kit_dir) / "kit.toml").get("files", [])
    return [n for r in rules if r.get("role") == "project-owned"
            for n in (r.get("include") if isinstance(r.get("include"), list) else [r.get("include")])]


def surface_paths(root: pathlib.Path, globs: list[str]) -> set[str]:
    """Tracked paths inside the declared surface, as repo-relative posix strings.

    `tools/*` means depth-1 entries under tools/ — a FILE at depth 1, or the directory a deeper
    tracked path sits in. Quantifying over directories alone is precisely the predicate this
    replaces: it left every single-file deployable the runbook prescribes in no population at all.
    """
    out: set[str] = set()
    files = tracked(root)
    for g in globs:
        if g.endswith("/*"):
            prefix = g[:-2] + "/"
            for f in files:
                if not f.startswith(prefix):
                    continue
                rest = f[len(prefix):]
                out.add(prefix + rest.split("/", 1)[0])
        elif g.endswith("/**"):
            prefix = g[:-3] + "/"
            out.update(f for f in files if f.startswith(prefix))
        else:
            rx = re.compile("^" + re.escape(g).replace(r"\*", "[^/]*") + "$")
            out.update(f for f in files if rx.match(f))
    return out


def rule_sources(desc: dict, rule: dict) -> list[str]:
    """The repo-relative source paths a file rule names, globs excluded.

    `root_relative` exists because one entry's bytes straddle two trees: the lander lives under the
    install prefix and its hook lives at a verbatim repo-root path with no prefix at all. Resolving
    every include against `home` put that hook under `tools/`, where it does not exist — caught by
    this gate's own first run, which is the point of running a new predicate over the real tree
    before trusting it.
    """
    home = (desc.get("home") or "").rstrip("/")
    inc = rule.get("include")
    srcs = inc if isinstance(inc, list) else ([inc] if inc else [])
    out = []
    for s in srcs:
        if not s or any(ch in s for ch in "*?["):
            continue
        out.append(s if rule.get("root_relative") or not home else f"{home}/{s}")
    return out


def rule_relpath(desc: dict, rule: dict, src: str) -> str:
    """`{relpath}` — the source relative to the RULE'S BASE, which is not always its basename.

    The base is the repo root for a `root_relative` rule and the entry's `home` otherwise. Resolving
    it through the basename instead is a measured defect: push-main's hook rule declares
    `to = "{relpath}"` over `.githooks/pre-push`, so the destination resolved to a bare `pre-push` at
    the target ROOT while the same rule's own `claims` spelled `.githooks/pre-push` — two spellings of
    one destination inside one rule, and the wrong one is the one that would have been written.
    """
    home = (desc.get("home") or "").rstrip("/")
    if rule.get("root_relative") or not home:
        return src
    if src.startswith(home + "/"):
        return src[len(home) + 1:]
    return pathlib.PurePosixPath(src).name


def destinations_for(desc: dict, rule: dict, src: str) -> list[str]:
    """The destination template(s) ONE source reaches under this rule. Tokens unresolved.

    An explicit `to` WINS for every role; the kit-relative form is the default only where the rule
    declared no destination. Defaulting regardless is how a flat entry — one with no kit directory at
    all — silently lands under a directory it does not have.
    """
    to = rule.get("to")
    rel = rule_relpath(desc, rule, src)
    if not to:
        return ["{kit}/" + rel]
    dests = to if isinstance(to, list) else [to]
    return [d.replace("{relpath}", rel) for d in dests]


def rule_destinations(desc: dict, rule: dict) -> list[str]:
    """Every destination template a rule writes, over the sources it names literally.

    `to` is a LIST because one source can reach two places — the hook that must exist both as a kit
    copy and as a wired copy, whose parity arm fails outright when the wired one is absent. A rule
    naming no literal source still declares its destination: a delegated rule has no gov bytes and is
    written by an adopter, and returning nothing for it would hide the destination from every
    consumer that reasons about what a kit puts in a target.
    """
    to = rule.get("to")
    if not to:
        return []
    srcs = rule_sources(desc, rule)
    if not srcs:
        dests = to if isinstance(to, list) else [to]
        return [d for d in dests if "{relpath}" not in d]
    out: list[str] = []
    for s in srcs:
        out.extend(destinations_for(desc, rule, s))
    return list(dict.fromkeys(out))


# ------------------------------------------------------------------------------------ the resolver
# Roles `apply` can land. `project-owned` is deliberately NOT here: it is a SOURCE-level carve-out,
# not a writer, and after the playbook entry was retagged `seed` no rule in the tree needs
# write-if-absent semantics. Adding the branch would be a widening nothing exercises.
LANDABLE_ROLES = ("engine", "seed")

# Why a role does not land, and WHO produces it instead. Every unlanded rule prints one of these.
# There is no path out of the land loop that says nothing: the silent skip this replaces swallowed
# thirteen rules across the shipped descriptors, and a role dropped without a word is
# indistinguishable from a role that landed.
UNLANDED_REASON = {
    "project-owned": "the target authors it — gov supplies no bytes for this source, ever",
    "generated": "produced in the target by its own tooling, never carried across",
    "rendered": "written by this kit's own adopter; a second renderer would race the real one",
    "merged": "a gov-owned region inside a target-owned file — no writer exists yet",
    # DEPL-dCarriedReceipt-10 S3. gov's copy is a DERIVATIVE of the target's, so gov's bytes are
    # wrong for that target BY CONSTRUCTION and are wrong there whether or not the target's own copy
    # is absent. This line is what makes `selfcheck` arm 7g demand an `UPDATE_ROLE` row for the role
    # without that demand being written a second time: 7g's `known_roles` is built from this table.
    "forked": "gov's copy is a derivative of the target's — gov keeps these bytes for itself and "
              "has no right to send them; reported in both directions, written in neither",
    # DEPL-aRepatriatedFork-13 S2. A TARGET's claim, never a descriptor's: it reaches a receipt only
    # through `adopt` reading the target's `[[own]]` rows, and it is deliberately NOT in `ROLE_KINDS`,
    # so selfcheck arm 3b refuses a descriptor that spells it. Here so arm 7g demands its dispatch row.
    "adopter-owned": "the target declares it owns these bytes in its deploy.toml [[own]] — gov grades "
                     "the contract other kits call, never the bytes",
    # TOOL-dSafePassage-9 S3. Like `adopter-owned`, reached only through `update` and so not in
    # `ROLE_KINDS`: the row's verdict cell (`differs`, `absent`) records it, and every later run
    # dispatches the row by this role. Here so arm 7g demands its dispatch row.
    "retired-edited": "the target edited a file gov no longer ships, so gov keeps the target's bytes "
                      "and orders it",
}


def expand_rules(root: pathlib.Path, desc: dict, ctx: dict[str, str],
                 at: str | None = None) -> list[dict]:
    """Every (rule index, source, destination template, role) the descriptor names, BEFORE precedence.

    A `**` include enumerates the tracked files under `home`; everything else is literal. A rule that
    names no source at all still contributes its declared destinations, because a delegated rule has
    no gov bytes and its destination must still be visible to `plan` and to the receipt.
    """
    home = (desc.get("home") or "").rstrip("/")
    out: list[dict] = []
    for i, rule in enumerate(desc.get("files", [])):
        role = rule.get("role", "engine")
        # THE SAME POOL `plan` AND the write loop use. This function used to carry its own glob
        # expansion; another node landed `resolve_rule_pool` for the same reason on the same file,
        # and two expanders for one question is the class this repo keeps a record about. Theirs is
        # landed and recorded, so this defers to it — and their pool already excludes a source whose
        # DESTINATION another rule claims, which is the same protection this function's carve-out
        # provides and measurably reaches further.
        if derive_opted_out(rule, ctx):
            continue      # neither its sources nor a source-less destination: the target declined
        pool = resolve_rule_pool(root, desc, rule, ctx, home, at=at)
        for src in pool:
            for dest, miss in resolve_dests(desc, rule, src, ctx, home):
                out.append({"rule": i, "src": src, "dest": dest, "role": role, "miss": miss})
        if not pool:
            for dest in rule_destinations(desc, rule):
                out.append({"rule": i, "src": None, "dest": dest, "role": role, "miss": []})
    return out


def resolve_entry(root: pathlib.Path, desc: dict, ctx: dict[str, str],
                  at: str | None = None) -> dict:
    """Apply precedence. TWO operations, TWO keys — the distinction the whole unit turns on.

    A `project-owned` rule is a SOURCE-level carve-out: it removes its sources from every EARLIER
    rule's contribution, and gov supplies no bytes for them ever. Among what survives, the WRITER of
    each destination is the LAST landable rule reaching it.

    Reducing by destination alone elects the seed template over the carve-out and makes the carve-out
    unobservable; reducing by source alone cannot express one source legitimately reaching two
    destinations under two roles, which two shipped descriptors do. Worked: codebase-map's `**` glob,
    its `map_extractors.py` carve-out and its template seed all touch one destination — the carve-out
    stops gov's own FILLED module travelling, and the seed elects the template as that destination's
    writer. Before this, gov's filled module landed byte-identical in the target and the receipt
    called it `engine`.

    Returns writes (resolved destination -> row), unlanded rows with their reasons, the carved source
    set, and the census of destinations whose winner is not the first rule that matched them. With
    `at`, a `**` rule pools the files gov tracks at that commit (TOOL-dSafePassage-65 S2).
    """
    rows = expand_rules(root, desc, ctx, at=at)

    carve_at: dict[str, int] = {}
    for r in rows:
        if r["role"] == "project-owned" and r["src"]:
            carve_at.setdefault(r["src"], r["rule"])
    survivors = [r for r in rows
                 if not (r["src"] in carve_at and r["rule"] < carve_at[r["src"]])]

    writes: dict[str, dict] = {}
    first: dict[str, dict] = {}
    unlanded: list[dict] = []
    missing: list[str] = []
    for r in survivors:
        dest, miss = r["dest"], r.get("miss", [])
        row = dict(r, dest=dest, missing=miss)
        missing += miss
        if r["role"] in LANDABLE_ROLES:
            first.setdefault(dest, row)
            writes[dest] = row          # later wins
        else:
            unlanded.append(row)

    census = [d for d, w in writes.items() if first[d]["rule"] != w["rule"]]
    return {"writes": writes, "unlanded": unlanded, "carved": set(carve_at),
            "census": census, "missing": sorted(set(missing)), "survivors": survivors}


def canonical_ctx(eid: str) -> dict[str, str]:
    """A ctx for reasoning about a descriptor with no target in hand — `selfcheck`'s only need.

    EVERY OPT-IN COUNTS AS TAKEN here: this ctx answers what gov CAN ship, so the shipped surface,
    the version epoch and every ban graded over it keep reading a file only some targets choose.

    The prefix is gov's OWN tool root, derived (TOOL-aRepatriatedFork-29 S1): this ctx reasons about
    gov's tree as it sits, so a `{prefix}` it resolves names a path that exists here."""
    tr = derive_tool_root(repo_root())
    return {"prefix": tr or ".", "kit_id": eid, "kit": f"{tr}/{eid}" if tr else eid,
            "memory_root": "memory", OPT_IN_ALL: "yes"}


def derive_opted_out(rule: dict, ctx: dict[str, str]) -> bool:
    """TOOL-aRepatriatedFork-36 rev-3 (the round-1 fold, I4). A file rule declaring `opt_in = "<key>"`
    lands only where the target's `[kit.<eid>]` table sets that key to "yes".

    Kit SELECTION could not say it: selection is per entry, and the one file that must wait for an
    ask ships inside a kit every adopter takes. `recall-opened.js` promised "no `--with-hook`, no
    file", and the `**` engine rule shipped it to every adopter; one that declined then read UNWIRED
    on its own bar for a supported end state. ONE predicate, read by `expand_rules` and
    `resolve_rule_pool`, so plan, apply, update and check agree about the file, and a rule whose
    target declined contributes nothing — not even the source-less destination row."""
    key = rule.get("opt_in")
    if not key:
        return False
    return ctx.get(str(key)) != "yes" and ctx.get(OPT_IN_ALL) != "yes"


def entry_version(root: pathlib.Path, desc: dict) -> str:
    """The kit's version constant AS RESOLVED NOW, for the receipt.

    A declared absence resolves to a marker rather than to a null, because a null is a value the next
    reader has to interpret and every reader will interpret it differently.
    """
    vf = desc.get("version_from")
    if not vf or "none" in vf:
        return "(none declared)"
    home = (desc.get("home") or "").rstrip("/")
    f, pat = vf.get("file"), vf.get("pattern")
    if not f or not pat:
        return "(unresolvable)"
    target = root / (f"{home}/{f}" if home else f)
    if not target.is_file():
        return "(unresolvable)"
    rx = re.compile(pat)
    for ln in target.read_text(encoding="utf-8", errors="replace").splitlines():
        if rx.search(ln):
            return ln.strip()
    return "(unresolvable)"


# The remote ladder (TOOL-dLadderedRemote-2), INLINED byte-identically from the canonical copy
# named on its marker line and gated by the resolve-python self-test.
# >>> remote_ladder_py -- canonical copy: resolve_remote.py in the gov lib dir (byte-identical; gated)
def resolve_remote(root):
    """-> (remote, branch, observed, refusal) for the repository at <root>. Fetches nothing.

    remote    GOV_REMOTE, else branch.<current>.remote unless it is ".", else the ONLY remote.
              Several remotes and none chosen, or a chosen name that is not a remote here, is a
              REFUSAL naming GOV_REMOTE. No remote at all is remote "" and NO refusal: the caller
              keeps its own no-remote fallback.
    observed  the branch refs/remotes/<remote>/HEAD names, or "". A caller whose GOV_DEFAULT_BRANCH
              only CROSS-CHECKS the observation reads this one.
    branch    GOV_DEFAULT_BRANCH, else observed, else "".
    A refusal empties the other three, so no caller can pick a remote the ladder refused.
    """
    import os
    import subprocess

    def read(*args):
        try:
            p = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
        except OSError:
            return ""
        return p.stdout.strip() if p.returncode == 0 else ""

    names = read("remote").split()
    listed = " ".join(names) or "none"
    # FULL refs, never `--short`: a tag or branch sharing the name makes the short form ambiguous
    # (`heads/x`, `remotes/r/x`), and the prefix is stripped exactly instead.
    cur = read("symbolic-ref", "--quiet", "HEAD")
    cur = cur[len("refs/heads/"):] if cur.startswith("refs/heads/") else ""
    remote, how = os.environ.get("GOV_REMOTE") or "", "GOV_REMOTE"
    if not remote and cur:
        remote, how = read("config", "branch." + cur + ".remote"), "branch." + cur + ".remote"
        if remote == ".":
            remote = ""
    if not remote and len(names) == 1:
        remote = names[0]
    if not remote and len(names) > 1:
        where = "branch " + cur if cur else "a detached HEAD"
        return "", "", "", ("cannot choose a remote: GOV_REMOTE is unset, %s has no configured remote, "
                            "and this repository has %d remotes (%s). Name it: export GOV_REMOTE=<remote>."
                            % (where, len(names), listed))
    if remote and remote not in names:
        return "", "", "", ("%s names %s, which is no remote of this repository (%s). Name one that is: "
                            "export GOV_REMOTE=<remote>." % (how, remote, listed))
    observed = ""
    if remote:
        pre = "refs/remotes/" + remote + "/"
        head = read("symbolic-ref", "--quiet", pre + "HEAD")
        if head.startswith(pre) and len(head) > len(pre):
            observed = head[len(pre):]
    return remote, os.environ.get("GOV_DEFAULT_BRANCH") or observed, observed, ""
# <<< remote_ladder_py


def resolve_measurer_currency(root: pathlib.Path, to_commit: str) -> tuple[str, str]:
    """Is the GOV checkout doing the measuring current with its own remote?

    DEPL-dGaugedVintage-10. `demand_published_vintage` and `demand_forward_vintage` answer
    reachability and direction, and BOTH are satisfied by any commit the local clone can see — so a
    clone that has not fetched reports every row `current` for everything gov has since moved. That
    is a green meaning the measurer was behind, not that the target was level.

    IDENTITY, never distance. An advertisement returns a sha, not objects: on exactly the stale clone
    this exists to catch, `rev-list --count` dies with a bad-object error and `merge-base` has no
    remote history to walk. Equal-or-not is the whole answerable question without a fetch, and
    fetching on the operator's behalf is a side effect nobody asked for.

    Reads the REMOTE's advertisement rather than a tracking ref, because a tracking ref is exactly as
    stale as the clone — the same rule `memory/guides/UNATTENDED-PROTOCOL.md` section 1 states for a
    BASE. Returns (verdict, detail); `unverified` when the remote cannot be reached, which is
    ANNOUNCED rather than treated as current.
    """
    # A TEST SEAM, and it is named rather than inferred. This probe spawns one `ls-remote` per
    # PROCESS, and `selftest.py` spawns a fresh `update` process dozens of times — measured: the
    # suite blew its 600 s ceiling on network round-trips alone. So a harness may turn the probe off
    # and gets `unverified` for it, which is the honest answer: the probe did not run.
    #
    # It is not a gate-disabling flag. `unverified` is ANNOUNCED and is never read as up to date,
    # which is S3's whole point, so a run with the probe off cannot be mistaken for a clean one.
    if os.environ.get("GOVKIT_NO_REMOTE_PROBE"):
        return "unverified", "probe disabled by GOVKIT_NO_REMOTE_PROBE"
    _memo = getattr(resolve_measurer_currency, "_memo", None)
    if _memo is None:
        _memo = {}
        resolve_measurer_currency._memo = _memo
    _key = (str(root), to_commit)
    if _key in _memo:
        return _memo[_key]
    # THE REMOTE IS THE LADDER'S (TOOL-dLadderedRemote-2): this read `branch.main.remote` and
    # defaulted to a literal name, which half-implemented the lander's ladder and asked a remote
    # that does not exist on a node naming its remote after the project. A refusal or no remote at
    # all is `unverified` with the reason, never a guessed remote. GOV_REMOTE is set aside for this
    # one read: it names the TARGET repository's remote, and an operator exporting it for an adopter's
    # update must not steer which remote the gov checkout asks (TOOL-dLadderedRemote-5).
    _held = os.environ.pop("GOV_REMOTE", None)
    try:
        remote, _branch, _observed, refusal = resolve_remote(root)
    finally:
        if _held is not None:
            os.environ["GOV_REMOTE"] = _held
    if refusal or not remote:
        return _memo.setdefault(_key, ("unverified", refusal or "this checkout has no remote to ask"))
    try:
        adv = subprocess.run(["git", "-C", str(root), "ls-remote", "--symref", "--exit-code",
                              remote, "HEAD"], capture_output=True, text=True, timeout=20)
    except (subprocess.TimeoutExpired, OSError) as e:
        return _memo.setdefault(_key, ("unverified", f"{remote} did not answer ({type(e).__name__})"))
    if adv.returncode != 0:
        return _memo.setdefault(_key, ("unverified", f"{remote} did not answer (exit {adv.returncode})"))
    head = ""
    for ln in adv.stdout.splitlines():
        parts = ln.split("\t")
        if len(parts) == 2 and parts[1].strip() == "HEAD" and re.fullmatch(r"[0-9a-f]{40}", parts[0]):
            head = parts[0]
            break
    if not head:
        return _memo.setdefault(_key, ("unverified", f"{remote} advertised no HEAD sha"))
    if head == to_commit:
        return _memo.setdefault(_key, ("current", head))
    # NOT-EQUAL IS NOT THE SAME AS BEHIND, and saying so needs no fetch. Found by running this
    # against a feature branch: the measurer was AHEAD of the advertised head and the message told
    # the operator to fetch, which is wrong advice and the kind that trains people to ignore a
    # warning. If the advertised object is already in this clone, ancestry answers it exactly. If it
    # is NOT, that absence is itself the answer: the remote has a commit this clone has never seen.
    _have = subprocess.run(["git", "-C", str(root), "cat-file", "-e", head + "^{commit}"],
                           capture_output=True).returncode == 0
    if not _have:
        return _memo.setdefault(_key, ("behind", f"measuring at {to_commit[:8]}; {remote} "
                                       f"advertises {head[:8]}, which this clone does not have"))
    _anc = subprocess.run(["git", "-C", str(root), "merge-base", "--is-ancestor", head, to_commit],
                          capture_output=True).returncode == 0
    if _anc:
        return _memo.setdefault(_key, ("ahead", f"measuring at {to_commit[:8]}, a descendant "
                                       f"of {remote}'s advertised {head[:8]}"))
    return _memo.setdefault(_key, ("diverged", f"measuring at {to_commit[:8]}, {remote} "
                                   f"advertises {head[:8]}"))


def resolve_entry_version_at(root: pathlib.Path, desc: dict, commit: str, batch=None) -> str:
    """`entry_version`, resolved AT A COMMIT rather than in the working tree.

    DEPL-dGaugedVintage-9 S1. `update --to <rev>` can name a commit that is not HEAD, and stamping a
    row with the working tree's constant would record a version the run did not land. Returns the
    same sentinels `entry_version` does, so its three non-level outcomes stay one vocabulary.
    """
    vf = desc.get("version_from") or {}
    if "none" in vf or not vf.get("file"):
        return "(none declared)"
    home = (desc.get("home") or "").rstrip("/")
    src = f"{home}/{vf['file']}" if home else vf["file"]
    data = blob_at(root, commit, src, batch=batch)
    if data is None:
        return "(unresolvable)"
    try:
        rx = re.compile(vf["pattern"])
    except re.error:
        return "(unresolvable)"
    for ln in data.decode("utf-8", "replace").splitlines():
        if rx.search(ln):
            return ln.strip()
    return "(unresolvable)"


def read_target_kit_version(target: pathlib.Path, desc: dict, receipt: dict) -> str | None:
    """DEPL-aRepatriatedFork-17 S7. The kit's version constant as the TARGET's copy spells it.

    The copy is found through the receipt row whose `source` is the kit's `version_from` file, so a
    relocating prefix is followed rather than guessed. None when no such row, file or line exists:
    the caller then falls back to the receipt's own row versions and says nothing new.
    """
    vf = desc.get("version_from") or {}
    if "none" in vf or not vf.get("file") or not vf.get("pattern"):
        return None
    home = (desc.get("home") or "").rstrip("/")
    src = f"{home}/{vf['file']}" if home else vf["file"]
    row = next((f for f in receipt.get("files") or [] if f.get("source") == src), None)
    try:
        dp = (target / demand_contained_dest(str(row["path"]), "a receipt row")
              if row and row.get("path") else None)
    except Refusal:
        return None
    if dp is None or not dp.is_file():
        return None
    try:
        rx = re.compile(vf["pattern"])
    except re.error:
        return None
    for ln in dp.read_text(encoding="utf-8", errors="replace").splitlines():
        if rx.search(ln):
            return ln.strip()
    return None


def entry_members(root: pathlib.Path, entry_id: str, desc: dict, desc_path: str) -> set[str]:
    """Every surface path this entry claims.

    A directory-shaped entry claims its own directory; a flat entry claims the paths its file rules
    name. Both are read from the descriptor, never inferred from the id.
    """
    claimed: set[str] = set()
    home = desc.get("home")
    if home and desc.get("kind") != "flat":
        claimed.add(home.rstrip("/"))
    for rule in desc.get("files", []):
        claimed.update(rule_sources(desc, rule))
        claimed.update(rule.get("claims", []))
    return claimed


def derive_marker_basis(root: pathlib.Path, descs: dict[str, tuple[dict, str]]) -> dict[str, set[str]]:
    """TOOL-aMendedFleet-64 S1. Each entry's `gov:kit` marker population: every tracked path its
    `entry_members` claim, plus its declared `marker_carriers`, `*.test.sh` excluded.

    ONE function because two readers need the same set: `selfcheck` check 5c grades it and
    `write_version_carriers` writes it, so a file the fixer would miss is a file the check misses too.
    `*.test.sh` is out because `check-verdict-epoch.test.sh` carries a marker inside a `sed` that
    mutates a scratch fixture — noise in a deployer's grep, not a wrong claim.
    """
    # `-z` AND A NUL SPLIT, never a whitespace one: git quotes a non-ASCII path and prints a spaced
    # one raw, so a bare `.split()` here loses both. Same defect as the renormalize guards, one
    # repository over — a tree carrying no such path never exercises the split, which is exactly
    # why it would rot.
    tracked_gov = [f for f in subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"],
        capture_output=True, text=True).stdout.split("\0") if f]
    tracked_set = set(tracked_gov)
    # Derived only when a carrier needs resolving: a fixture with no registry has no tool root.
    troot = (derive_tool_root(root)
             if any(d.get("marker_carriers") for d, _dp in descs.values()) else "")
    basis: dict[str, set[str]] = {}
    for eid, (d, dpath) in descs.items():
        pref = entry_members(root, eid, d, dpath)
        # `{prefix}`-tokened, never a literal `tools/`: a descriptor ships to adopters and a
        # hardcoded prefix in one resolves to nothing in a target installed elsewhere. This is
        # the class `check-install-prefix.sh` grades, and it caught this line on the first bar.
        allow = {resolve_prefix_token(c, troot) for c in (d.get("marker_carriers") or [])}
        basis[eid] = {f for f in allow if f in tracked_set} | {
            f for f in tracked_gov
            if not f.endswith(".test.sh")
            and any(f == p or f.startswith(p.rstrip("/") + "/") for p in pref)}
    return basis


def write_version_carriers(root: pathlib.Path, descs: dict[str, tuple[dict, str]],
                           basis: dict[str, set[str]]) -> list[tuple[str, str, str, str, str]]:
    """TOOL-aMendedFleet-64 S2, S3. Write every version carrier in `basis` from its entry's
    `version_from` constant; return one `(path, entry, carrier id, old, new)` per rewrite.

    Within an entry's basis it rewrites: every `gov:kit <entry>@<n>` marker whose number differs;
    and, on a line matching a `version_from` pattern then an optional quote and a number, that
    number plus every same-line `gov:kit <alias>@<n>` whose alias is no OTHER entry's id — but only
    when the line carries this entry's marker, or the file does elsewhere and carries no other
    entry's marker at all. That ownership clause keeps review-harness's `version: ` number out of
    the drift-audit harnesses its `**` also claims. A pattern counts only in its own entry's basis:
    `playbook`'s matched a playbook-render selftest fixture outside playbook's basis, so every mint
    wrote playbook-render's number there with no bump (TOOL-dRedressedBar-20). On the constant's
    own line only the aliases move; its number is the source.

    WHAT IT DOES NOT DO: mint a value, run a `[[regenerate]]` argv, or touch a file outside the
    basis. Bytes are kept: read and written as UTF-8 with `newline=""`, split on `\\n` alone, and a
    file is written only when a byte changed. A file that does not decode is named and skipped.
    """
    mk = re.compile(r"gov:kit ([a-z0-9-]+)@([0-9]+(?:\.[0-9]+)*)")
    numv = re.compile(r"([0-9]+(?:\.[0-9]+)+)")
    carrier_rxs: dict[str, re.Pattern] = {}   # entry id -> its pattern, an optional quote, a number
    for rid, (d, _dp) in descs.items():
        vf = d.get("version_from") or {}
        if "none" in vf or not vf.get("pattern"):
            continue
        try:
            carrier_rxs[rid] = re.compile("(?:" + vf["pattern"] + r")['\"]?([0-9]+(?:\.[0-9]+)*)")
        except re.error:
            continue
    texts: dict[str, list[str]] = {}   # path -> [as read, as rewritten so far]
    skipped: set[str] = set()
    rewrites: list[tuple[str, str, str, str, str]] = []
    for eid, (d, _dp) in sorted(descs.items()):
        vf = d.get("version_from") or {}
        if "none" in vf or not vf.get("file") or not vf.get("pattern"):
            continue
        m = numv.search(entry_version(root, d) or "")
        if not m:
            continue
        want = m.group(1)
        home = (d.get("home") or "").rstrip("/")
        src = f"{home}/{vf['file']}" if home else vf["file"]
        try:
            own_rx = re.compile(vf["pattern"])
        except re.error:
            continue
        for f in sorted(basis.get(eid, ())):
            if f in skipped:
                continue
            if f not in texts:
                fp = root / f
                if not fp.is_file():
                    continue
                try:
                    with open(fp, encoding="utf-8", newline="") as fh:
                        raw = fh.read()
                except UnicodeDecodeError:
                    print(f"govkit: fix skip {f} · not UTF-8, left untouched")
                    skipped.add(f)
                    continue
                except OSError:
                    continue
                texts[f] = [raw, raw]
            lines = texts[f][1].split("\n")
            file_ids = {h.group(1) for h in mk.finditer(texts[f][1])}
            foreign = any(i != eid and i in descs for i in file_ids)
            file_rxs = [rx for rid, rx in carrier_rxs.items() if f in basis.get(rid, ())]
            const_at = (next((n for n, ln in enumerate(lines) if own_rx.search(ln)), -1)
                        if f == src else -1)
            for n, ln in enumerate(lines):
                line_own = any(h.group(1) == eid for h in mk.finditer(ln))
                owned = line_own or (eid in file_ids and not foreign)
                hits = [h for h in (rx.search(ln) for rx in file_rxs) if h] if n != const_at else []
                num = min(hits, key=lambda h: h.start(1)) if hits and owned else None
                aliases = num is not None or (n == const_at and line_own)
                edits = []   # (start, end, carrier id, old)
                if num is not None and num.group(1) != want:
                    edits.append((num.start(1), num.end(1), eid, num.group(1)))
                for h in mk.finditer(ln):
                    cid = h.group(1)
                    if h.group(2) != want and (cid == eid or (aliases and cid not in descs)):
                        edits.append((h.start(2), h.end(2), cid, h.group(2)))
                for s, e, cid, old in sorted(edits, reverse=True):
                    ln = ln[:s] + want + ln[e:]
                    rewrites.append((f, eid, cid, old, want))
                lines[n] = ln
            texts[f][1] = "\n".join(lines)
    for f, (raw, cur) in sorted(texts.items()):
        if cur != raw:
            with open(root / f, "w", encoding="utf-8", newline="") as fh:
                fh.write(cur)
    return sorted(rewrites)


# ------------------------------------------------------------------------------- selection + tokens
# The DEFAULT set is DECLARED IN THE REGISTRY, not here. It began as a constant in this file, and a
# scratch fixture caught what that meant: the engine named five kits by hand while the registry named
# the population, so any registry but gov's own reported five entries missing. Two answers to one
# question, inside the tool whose whole thesis is that there should be one. `--all` was already
# derived; the default set now comes from the same single source.
def default_kits(reg: dict) -> tuple[str, ...]:
    return tuple((reg.get("selection") or {}).get("default") or ())


def all_kits(descs: dict[str, tuple[dict, str]]) -> list[str]:
    """Every non-conditional entry. Derived; never a literal list."""
    return sorted(e for e, (d, _) in descs.items() if d.get("selectable") != "conditional")


# The order a needs graph allows, and its cycles: `derive_install_order` orders a selection through it.
# >>> needs_graph_py -- canonical copy: needs_graph.py in the gov lib dir (byte-identical; gated)
class NeedsCycle(ValueError):
    """No order exists. `stuck` holds the nodes left unplaced, sorted: every node on a cycle and every
    node that needs one, so `scan_cycles` is what names the cycles themselves."""

    def __init__(self, stuck):
        super().__init__("a needs cycle among %s" % ", ".join(stuck))
        self.stuck = stuck


def derive_needs_order(nodes, needs):
    """`nodes` in an order where each follows every node `needs[node]` names: Kahn, each ready tier
    sorted, so the order is sorted order wherever no edge applies. A need outside `nodes` constrains
    nothing, and a node needing itself is a cycle. NeedsCycle where no order exists."""
    want = set(nodes)
    deps = {n: {d for d in needs.get(n, ()) if d in want} for n in nodes}
    out, placed = [], set()
    while len(out) < len(nodes):
        ready = sorted(n for n in nodes if n not in placed and deps[n] <= placed)
        if not ready:
            raise NeedsCycle(sorted(n for n in nodes if n not in placed))
        out.extend(ready)
        placed.update(ready)
    return out


def scan_cycles(edges, live=None):
    """Every cycle of `edges`, `{node: the nodes it points at}`, each reported ONCE and rotated to its
    smallest member, in sorted order; a node pointing at itself is a cycle of one. `live`, a predicate
    over a node, leaves out each node it answers False for, as a start and as a step; None keeps all.
    Once and rotated, because a cycle found from each of its members is one finding."""
    keep = live if live is not None else (lambda node: True)
    found = {}
    for start in [a for a in sorted(edges) if keep(a)]:
        stack = [(start, (start,))]
        while stack:
            node, path = stack.pop()
            for nxt in sorted(edges.get(node, ())):
                if not keep(nxt):
                    continue
                if nxt == start:
                    low = path.index(min(path))
                    key = path[low:] + path[:low]
                    found.setdefault(key, key)
                elif nxt not in path:
                    stack.append((nxt, path + (nxt,)))
    return [found[k] for k in sorted(found)]
# <<< needs_graph_py


def derive_install_order(ids: list[str], descs: dict[str, tuple[dict, str]]) -> list[str]:
    """Order a selection so a kit follows everything it `requires`. Alphabetical within a tier.

    `requires` was DECLARED by `memory-recall` and read by nothing: every mode of
    `resolve_selection` returned `sorted(...)`, so CONFIGURE ran adopters alphabetically and
    `memory-recall` ran BEFORE `memory-tree` had seeded `.memory-tree.conf`. Its adopter exited 1,
    govkit could not classify that code, and the default-selection apply arm failed on every node.
    Running the same adopter by hand a moment later exited 0 — the ordering was the whole defect.

    A dependency OUTSIDE the selection is not an error HERE: `--kits drift-audit` orders one entry
    and this function raises nothing. It is an error one layer up — `apply` refuses a selection whose
    `requires` target is neither selected nor already claimed by the target's receipt, via
    `derive_unsatisfied_requires` below, and `plan` prints the same finding without moving its exit
    code. So `--kits drift-audit` is no longer a legal APPLY, while this sentence stays literally
    true about this function: only the edges among the selected ids constrain the order.

    Kahn with an alphabetical ready-queue, so the result is deterministic and reduces to today's
    alphabetical order whenever no edge applies. A cycle REFUSES rather than falling back to
    alphabetical: an install order nobody can satisfy is not an order, and silently picking one is
    how this class returns. The order is the gov lib's needs-graph helper, carried inline above.
    """
    want = set(ids)
    deps = {i: sorted({d for d in (descs[i][0].get("requires") or []) if d in want and d != i})
            for i in ids}
    try:
        return derive_needs_order(ids, deps)
    except NeedsCycle as e:
        raise Refusal(
            f"`requires` has a cycle among {', '.join(e.stuck)} — refusing to invent an install "
            f"order. Break the cycle in the descriptors; an order nobody can satisfy is not one"
        ) from None


def derive_unsatisfied_requires(selection: list[str], descs: dict[str, tuple[dict, str]],
                                receipt: dict | None) -> list[tuple[str, str]]:
    """Every (kit, dependency) edge in this selection whose target is neither selected nor installed.

    ONE PREDICATE, TWO CALLERS, and that is the whole reason this is a function. `apply` REFUSES on a
    non-empty result and `plan` PRINTS it; a second copy would be two answers to one question, and the
    copy that drifted would be the preview — which is the half nobody re-runs to check.

    The satisfied set is `selection | receipt.kits` and needs no probe of its own, because `apply`'s
    AC8 block has already killed the run for any registry kit PRESENT in the target that the receipt
    does not claim. So by the time this is consulted, "resolvable in the target" and "claimed by the
    receipt" name the same set. `plan` reads the receipt only to compute this, and passes None where
    there is none, which yields the empty set through the same `or` guard `derive_install_order` uses.

    It RETURNS rather than raising: a predicate that refuses cannot be reused by the verb whose whole
    contract is not to.
    """
    installed = set(selection) | set((receipt or {}).get("kits") or [])
    return sorted(
        (eid, dep)
        for eid in selection
        for dep in (descs[eid][0].get("requires") or [])
        if dep != eid and dep not in installed
    )


def derive_default_gained(root: pathlib.Path, base_commit: str | None, to_commit: str,
                          receipt: dict, descs: dict[str, tuple[dict, str]]) -> tuple[list[str], str]:
    """TOOL-aRoutedQuill-5 S4: the entries the registry's DEFAULT set gained since this receipt.

    `(gained, why)`. Gained is every id the `[selection] default` holds in gov's registry at
    `to_commit` and did not hold at the receipt's `gov_commit`, less those the receipt claims and
    less any id the current registry no longer declares. The answer is the registry's own, read at
    both vintages through `blob_at`, never a list typed here. A receipt with no `gov_commit`, or a
    registry unreadable at either vintage, gains nothing, and `why` names which, so the empty answer
    is never mistaken for "the default did not move".
    """
    if not base_commit:
        return [], "the receipt records no gov_commit, so there is no vintage to compare the default set against"
    sets = []
    for commit in (base_commit, to_commit):
        reg, why = read_registry_at(root, commit)
        if reg is None:
            return [], f"{why}, so the default set there is unknown"
        sets.append(default_kits(reg))
    was, now = sets
    claimed = set(receipt.get("kits") or [])
    return [e for e in now if e not in was and e not in claimed and e in descs], ""


def read_registry_at(root: pathlib.Path, commit: str) -> tuple[dict | None, str]:
    """TOOL-dDeclaredLoop-73 S1: gov's registry parsed AT `commit`, and '' — or None and why not.

    The one read both vintage readers make, through the module name `blob_at` with three positional
    arguments so a selftest stand-in for it still answers. The path is built from the tool root as
    the working tree's is, never spelled."""
    tr = derive_tool_root(root)
    rel = "/".join(([tr] if tr else []) + [GOVKIT_DIR.name, REGISTRY_NAME])
    blob = blob_at(root, commit, rel)
    if blob is None:
        return None, f"{rel} does not resolve at {commit[:8]}"
    try:
        return tomllib.loads(blob.decode("utf-8")), ""
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as e:
        return None, f"{rel} at {commit[:8]} does not parse ({e})"


def read_requires_at(root: pathlib.Path, commit: str, ids: list[str],
                     batch=None) -> tuple[dict[str, tuple[dict, str]], dict[str, str]]:
    """TOOL-dDeclaredLoop-73 S2: each id's `requires` as gov holds it AT `commit`, `(descs_at, unknown)`.

    The descriptor path is the registry's at that commit, so a descriptor that moved is read where
    that vintage keeps it. An id that registry does not declare has no edge there and maps to an
    empty `requires`; a declared descriptor absent or unparseable there, or every id when the
    registry itself is, goes to `unknown` with its reason, never graded as requiring nothing."""
    reg, why = read_registry_at(root, commit)
    if reg is None:
        return {}, {e: why for e in ids}
    tr = derive_tool_root(root)
    paths = {e.get("id"): e.get("descriptor") for e in reg.get("entry", [])}
    out: dict[str, tuple[dict, str]] = {}
    unknown: dict[str, str] = {}
    for eid in ids:
        if eid not in paths:
            out[eid] = ({"requires": []}, "")
            continue
        dpath = resolve_prefix_token(paths[eid] or "", tr)
        try:
            desc = read_descriptor_at(root, commit, dpath, batch=batch)
        except Refusal as e:
            unknown[eid] = str(e)
            continue
        if desc is None:
            unknown[eid] = f"{dpath} does not resolve at {commit[:8]}"
            continue
        out[eid] = ({"requires": list(desc.get("requires") or [])}, dpath)
    return out, unknown


def demand_claimed_requires(claimed: list[str], gained: list[str], descs: dict[str, tuple[dict, str]],
                            receipt: dict, why: str) -> None:
    """TOOL-dDeclaredLoop-57 S1, S2: `update` refuses a claimed kit whose `requires` it leaves unmet.

    The claimed kits plus the gained ones go through `derive_unsatisfied_requires`, the predicate
    `apply` refuses by, so the update and the install answer one question one way. `why` is the
    reason `derive_default_gained` returned for gaining nothing; it rides in the refusal so "no
    vintage" and "registry unreadable at a vintage" read differently from "the default never held
    it", which carries no reason clause. The text names every pair, and the route every kit of every
    pair, once each, in the order the pairs are listed (TOOL-dDeclaredLoop-75 S26).

    THE POPULATION IS EVERY CLAIMED KIT'S `requires` AT `to_commit`, accepted and stated: a receipt
    that predates an edge its kit gained since, such as the ones the unattended kit's descriptor
    gained, is refused here until `apply --kits` installs the kits the route names.
    """
    unmet = derive_unsatisfied_requires(list(claimed) + list(gained), descs, receipt)
    if unmet:
        pairs = ", ".join(f"'{k}' requires '{d}'" for k, d in unmet)
        kits = ",".join(dict.fromkeys(k for pair in unmet for k in pair))
        raise Refusal(f"update would leave {pairs} unmet"
                      + (f"; default-gained did not cover it: {why}" if why else "")
                      + f"; `apply --kits {kits}` installs them")


def add_deploy_kits(target: pathlib.Path, ids: list[str]) -> str:
    """TOOL-aRoutedQuill-5 S4: append `ids` to the `kits` list a target's `deploy.toml` declares.

    Returns the descriptor's repo-relative path when it wrote, else ''. A descriptor declaring no
    `kits` key takes the registry default already, so it is left alone. The edit is TEXTUAL and
    confined to the one array: everything else in a file the target authored keeps its bytes.
    """
    path = target / ".governance" / "deploy.toml"
    if not ids or not path.is_file():
        return ""
    text = path.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in text else "\n"
    m = re.search(r"(?ms)^(kits[ \t]*=[ \t]*\[)(.*?)(\])", text)
    if not m:
        return ""
    have = set(re.findall(r'"([^"]*)"', m.group(2)))
    add = [i for i in ids if i not in have]
    if not add:
        return ""
    body = m.group(2).rstrip()
    sep = "" if not body.strip() or body.endswith(",") else ","
    if "\n" in body:
        new = body + sep + "".join(f'{nl}  "{i}",' for i in add) + nl
    else:
        new = body + sep + (" " if body.strip() else "") + ", ".join(f'"{i}"' for i in add)
    path.write_bytes((text[:m.start(2)] + new + text[m.end(2):]).encode("utf-8"))
    return ".governance/deploy.toml"


def derive_marker_coupling(root: pathlib.Path,
                           descs: dict[str, tuple[dict, str]]) -> dict[str, set[str]]:
    """Which kits must move TOGETHER, because one ships a file carrying the other's version marker.

    A descriptor's `marker_carriers` names files OUTSIDE its own claim that carry its `gov:kit`
    marker, and selfcheck holds that list complete. The entry that owns such a file is the one that
    ships it, so a pull moving the owner and not the declarer lands the declarer's new marker over
    its old constant, and a pull moving the declarer and not the owner does the reverse. Either way
    the tree's cross-kit version parity reds. Measured at NicoCares on 2026-09-13: review-harness 1.8
    pulled alone wrote `drift-audit-code.js` at drift-audit 1.10 beside `drift_report.py` at 1.9,
    and its parity leg's arm 9 redded.

    SYMMETRIC, because both directions split the marker. The owner is found the way selfcheck finds
    a claim, through `entry_members` and the same `{prefix}` spelling, never from a path's segments.
    """
    members = {eid: entry_members(root, eid, d, dp) for eid, (d, dp) in descs.items()}
    edges: dict[str, set[str]] = {}
    for eid, (d, _dp) in descs.items():
        for carrier in d.get("marker_carriers") or []:
            path = resolve_prefix_token(carrier, derive_tool_root(root))
            for owner, pref in members.items():
                if owner != eid and any(path == m or path.startswith(m.rstrip("/") + "/")
                                        for m in pref):
                    edges.setdefault(eid, set()).add(owner)
                    edges.setdefault(owner, set()).add(eid)
    return edges


def resolve_selection(reg: dict, descs: dict[str, tuple[dict, str]], mode: str,
                      kits: list[str], deploy: dict | None = None) -> list[str]:
    """Which entries this run installs.

    `deploy` is the TARGET's own `deploy.toml`, and passing it is what makes the no-`--kits` path
    mean "what this target declared" rather than "gov's registry default". Every caller that HAS a
    target descriptor passes it; `intake` does not, because it is the verb that writes that file and
    has none to read (TOOL-aScouredKit-13).

    In the two branches that read a target-authored list, `--kits` and the target's `kits`, an id that
    is no entry and that a `[[retired]]` row of `reg` names reads as its successor, or leaves the list
    where the successor is `none`, through the shared `resolve_retired_kits`, so a target selecting a
    kit that left still installs (PLAY-dOrderedCharter-31 S10). An id no entry and no row names is
    refused as before, and a malformed row is a refusal.
    """
    # TOOL-aScouredKit-13, corrected twice by this build's own closing review. The shape guard sits
    # HERE, above the branch split, because BOTH branches consume a target-authored list: `cmd_adopt`
    # routes `deploy['kits']` through the `mode == "kits"` branch, so a guard that lived only in the
    # default branch left the adopt path exactly as it was. Round 2 reproduced `[1]` and `[["a"]]`
    # through it against the live registry, both TypeErrors.
    #
    # It grades the CONTAINER before the elements. `kits = 5` raised on `list()` one line above the
    # element check, and `kits = "memory-tree"` — a plausible typo, the string instead of a list of
    # one — is iterable, so it exploded into eleven single characters and produced a refusal naming
    # `m, e, m, o, r, y` as unknown entries. Both now say what is actually wrong.
    def _check_kits_shape(src: object, where: str) -> list[str]:
        if src is None:
            return []
        if isinstance(src, str) or not isinstance(src, (list, tuple)):
            raise Refusal(
                f"{where} must be a LIST of registry entry ids; got {type(src).__name__} "
                f"{src!r}. A bare string is the usual slip and it is refused rather than iterated "
                f"into single characters"
            )
        bad = [repr(k) for k in src if not isinstance(k, str)]
        if bad:
            raise Refusal(
                f"{where} holds {', '.join(bad)}, which {'is' if len(bad) == 1 else 'are'} not a "
                f"string; it is a list of registry entry ids and nothing else"
            )
        return list(src)

    if mode == "all":
        return derive_install_order(all_kits(descs), descs)
    if mode == "kits":
        kits = _check_kits_shape(kits, "the kit selection")
        try:
            kits = resolve_retired_kits(kits, descs, reg.get("retired"))
        except ValueError as e:
            raise Refusal(f"the registry's succession is malformed: {e}") from None
        unknown = [k for k in kits if k not in descs]
        if unknown:
            raise Refusal(
                f"--kits names {', '.join(unknown)}, which {'is' if len(unknown) == 1 else 'are'} "
                f"not a registry entry; the population is the registry, never a directory listing"
            )
        return derive_install_order(sorted(kits), descs)
    # TOOL-aScouredKit-13. THE TARGET'S OWN LIST WINS over gov's registry default. `cmd_adopt` has
    # always read it (by picking the "kits" mode at its call site) and `plan`/`apply` did not, so a
    # target declaring `kits = ["check-wiring"]` got a six-kit preview and then an `apply` that
    # exited 2 over an answer intake never asked for — the documented no-`--kits` install path was
    # the broken one, and `plan` previewed the same wrong set so nothing warned first.
    declared = _check_kits_shape((deploy or {}).get("kits"), "the target's deploy.toml `kits`")
    if declared:
        try:
            declared = resolve_retired_kits(declared, descs, reg.get("retired"))
        except ValueError as e:
            raise Refusal(f"the registry's succession is malformed: {e}") from None
        unknown = [k for k in declared if k not in descs]
        if unknown:
            raise Refusal(
                f"the target's deploy.toml names {', '.join(unknown)} in `kits`, which "
                f"{'is' if len(unknown) == 1 else 'are'} not a registry entry; the population is "
                f"the registry, never a directory listing"
            )
        return derive_install_order(sorted(declared), descs)
    dk = default_kits(reg)
    if not dk:
        raise Refusal("registry.toml declares no [selection] default set, and this tool will not "
                      "invent one: a default nobody declared is a decision nobody made")
    missing = [k for k in dk if k not in descs]
    if missing:
        raise Refusal(f"the default set names {', '.join(missing)}, absent from the registry")
    return derive_install_order(sorted(dk), descs)


#: PLAY-dOrderedCharter-34 S6: the state words of the composition's delta report, S22's six and `widening`.
COMPOSITION_STATES = ("unchanged", "amended", "replaced", "excluded", "stale", "orphaned", "widening")
COMPOSITION_LINE_RE = re.compile(r"^  (" + "|".join(COMPOSITION_STATES) + r") +\[[^\]]*\] \S.*$")


def derive_composition_lines(stdout: str | None) -> list[str]:
    """The lines of a regenerate's stdout in the composition's delta-report shape, `{state:<18} [{origin:<13}]
    <what>` indented two, whose state word is one of COMPOSITION_STATES; every other line is dropped, so an
    adopter's regenerate cannot put arbitrary text into update's output (PLAY-dOrderedCharter-34 S6)."""
    return [ln for ln in (stdout or "").splitlines() if COMPOSITION_LINE_RE.match(ln)]


def derive_delta_tag(line: str) -> str:
    """The tag a delta line names, the first word after its `[origin]` (PLAY-dOrderedCharter-49 S62): the
    unit drift's lines and a regenerate's composition lines share the shape, so one tag joins the two."""
    return line.partition("] ")[2].split(" ", 1)[0]


def run_target_argv(argv: list[str] | tuple[str, ...],
                    target: pathlib.Path) -> subprocess.CompletedProcess:
    """Run a kit's resolved target-side argv in `target`, its output captured and decoded as UTF-8
    with every undecodable byte REPLACED (TOOL-dRedressedBar-23).

    THREE CALLERS, ONE DECODE RULE: `apply`'s CONFIGURE spawn, `update`'s `[[regenerate]]` spawn
    and `update`'s gained-kit adopter spawn. Each spelled its own keywords, and the gained loop's
    lacked `errors="replace"`, so an adopter writing one non-UTF-8 byte to stderr made its refusal
    line claim it printed nothing on Windows, and raised `UnicodeDecodeError` out of `update` on
    POSIX. One helper holds the rule so the three cannot disagree again.
    """
    return subprocess.run(resolve_shell_argv(list(argv)), cwd=str(target), capture_output=True,
                          text=True, encoding="utf-8", errors="replace")


def demand_contained_dest(dest: str, where: str) -> str:
    """Refuse a resolved destination that leaves the target repository (round 3, REPRODUCED).

    `demand_safe_token` bounds a token value to path-fragment CHARACTERS, and `.` and `/` are both
    in that class because every legitimate value here is a path fragment. So `prefix = "../../x"`
    passes it cleanly, and nothing downstream disagreed: `plan` printed 26 rows rooted at
    `../../PWNED/`, and `apply` WROTE all 26 of them outside the target. Reproduced in a sandbox
    before this was written -- the escape landed in a scratch directory and the files were counted.

    THE CONTAINMENT CHECK ALREADY EXISTED, IN THE WRONG VERB. `cmd_update`'s write loop resolves the
    row against the target root and refuses on `ValueError`, with a comment calling this "the one
    boundary this whole tool is built around". `apply` had no such check on the path it derives from
    the target's own `prefix`, which is the same class as B1/B2 one operation over: a target-supplied
    value reaching a dangerous operation because the guard was written for a different caller.

    HERE, AND NOT IN THE WRITE LOOP, on purpose. Every verb that resolves a destination routes
    through `resolve_dests`, so a refusal here reaches `plan` as well as `apply` -- and a `plan` that
    cheerfully PREVIEWS 26 escaping writes is its own defect, because the preview is what an operator
    approves. A guard in the write loop alone would leave the preview lying.

    PURE STRING CONTAINMENT, no target root needed and none taken. The decision is
    `upgrade_steps.derive_contained_rel`'s, the one answer the step module's before-image paths
    share (TOOL-dSafePassage-72 S2): a destination escapes when it normalises to `.`, `..` or a
    `../` climb, is rooted, UNC or drive-absolute, or holds a colon anywhere (§8 F1).
    """
    if upgrade_steps.derive_contained_rel(dest) is None:
        raise Refusal(
            f"the resolved destination {dest!r} leaves the target repository -- refusing the whole "
            f"run. Destinations are repo-relative by construction, "
            f"and one that escapes is a write into a tree the operator did not name. Source: "
            f"{where}. This is almost always a `prefix` in the target's .governance/deploy.toml "
            f"carrying `..` or an absolute path")
    return dest


def resolve_adopter_argv(target: pathlib.Path, deploy: dict, eid: str,
                         descs: dict[str, tuple[dict, str]]) -> list[str]:
    """The adopter argv CONFIGURE runs for `eid`, resolved in the context of the entry that owns it.

    THE `via` GRAMMAR (TOOL-dRedressedBar-15). An entry's `[adopt]` table may hold `via = "<entry>"`
    in place of an `argv`: "my adopter is that entry's adopter". The source entry is then `<entry>`,
    else `eid` itself, and the source's `[adopt].argv` comes back with every element passed through
    `resolve_tokens` against the SOURCE's `target_context`, so `{prefix}` and `{kit}` take the
    source's per-kit table, exactly as its own CONFIGURE resolves them. Element `[0]` is kept as both
    spawn sites always kept it. An entry, or a source, with no argv returns `[]`. The key is read
    from gov's descriptors only: a target's `[kit.<eid>]` values become ctx tokens, never `[adopt]`
    keys, so a target cannot point one entry's adopter at another.

    THE SOURCE CHOICE IS `scan_entry_argv`'s, asked for `[adopt]` alone, and this returns the
    resolved texts it yields (TOOL-dRedressedBar-17). The key's PRESENCE declares the delegate: a
    `via` that is not a non-empty string naming a registry entry raises `KeyError` naming `eid`, and
    never falls back to `eid`'s own argv.

    The measured case: agent-cap's adopter is settings-merge.py's default action, and the file is
    settings-merge's. Spelled as its own `{prefix}/settings-merge.py`, it resolved through
    agent-cap's table, so `[kit.agent-cap] prefix = "scripts"` ran `scripts/settings-merge.py`, a
    file nothing installed there, and python exited 2.

    THE SIX RULES selfcheck enforces on every `via`, the first broken one reported: it is a
    non-empty string; it names a registry entry; that entry is in `eid`'s `requires`, so its script
    is installed whenever `eid` is configured; that entry declares a non-empty `[adopt] argv` of its
    own, which rules out a chain; `eid`'s own `[adopt]` declares no non-empty `argv` beside it; and
    `eid`'s `[[files]]` holds no `rendered`, `generated` or `merged` rule, because
    `check_entry_producer` and the merged-rule guard in `apply` read `eid`'s own declared argv.

    IT VALIDATES NOTHING beyond that `KeyError`. selfcheck is the one validator of a gov-authored
    descriptor. The CONFIGURED entry's own descriptor and context still classify the exit and still
    decide the inert, hole and resume skips; only the argv and the context its tokens resolve in are
    the source's.
    """
    return [res for _e, _src, _kind, _name, _decl, res, _miss
            in scan_entry_argv(descs, [eid], target, deploy, ("[adopt]",))]


def load_deploy(target: pathlib.Path) -> dict:
    p = target / ".governance" / "deploy.toml"
    if not p.is_file():
        raise Refusal(
            f"no target descriptor at {p.as_posix()} — `intake` writes it and `apply --unattended` "
            f"reads every answer from it. Refusing to guess: an answer this tool invents is one the "
            f"operator never made and cannot audit"
        )
    return load_toml(p)


def resolve_owned_rows(root: pathlib.Path, target: pathlib.Path, deploy: dict,
                       descs: dict[str, tuple[dict, str]]) -> dict[str, dict]:
    """DEPL-aRepatriatedFork-13 S1. The target's `[[own]]` declarations, graded, keyed by `path`.

    `path` becomes a probe argv, so it takes the STRICT class and the containment guard, like
    `prefix`. `implements` must name a source some rule of that entry ships as `engine` AT THIS
    TARGET and that no other rule reaches: a seed, rendered, generated, forked or project-owned
    source already says who owns its bytes, and a declaration overriding that is the thing refused.
    """
    own = deploy.get("own") or []
    if not isinstance(own, list):
        raise Refusal("the target descriptor's `own` must be an array of [[own]] tables")
    out: dict[str, dict] = {}
    for i, o in enumerate(own, 1):
        where = f"[[own]] row {i} of the target's .governance/deploy.toml"
        o = o if isinstance(o, dict) else {}
        path, impl, why = o.get("path"), o.get("implements"), o.get("why")
        if not (isinstance(path, str) and path and isinstance(impl, str) and ":" in impl
                and isinstance(why, str) and why.strip()):
            raise Refusal(f"{where} needs `path`, `implements = \"<entry>:<source>\"` and a `why`")
        demand_contained_dest(demand_safe_token("own.path", path, where), where)
        # Closing review round 1 M3. Every reader joins on this exact string, so `./x` or `a//x`
        # matched no destination and the owned file was written as engine. Refused, never re-keyed:
        # the operator's spelling is wrong, and a silent re-key would hide that from them.
        if path != posixpath.normpath(path):
            raise Refusal(f"{where}: '{path}' is not canonical — spell it "
                          f"'{posixpath.normpath(path)}', because every reader joins on the exact path")
        if path in out:
            raise Refusal(f"{where} declares '{path}' a second time")
        eid, _, rel = impl.partition(":")
        if eid not in descs:
            raise Refusal(f"{where}: `implements = {impl!r}` names no registry entry")
        d = descs[eid][0]
        home = (d.get("home") or "").rstrip("/")
        src = f"{home}/{rel}" if home else rel
        res = resolve_entry(root, d, target_context(target, deploy, eid, d))
        others = sorted({x["role"] for x in res["survivors"] if x["src"] == src} - {"engine"})
        dests = sorted(k for k, w in res["writes"].items() if w["src"] == src and w["role"] == "engine")
        if others or not dests:
            raise Refusal(
                f"{where}: `implements = {impl!r}` " + (
                    f"names a source gov ships as {', '.join(others)}, which already states who "
                    f"owns those bytes" if others else
                    f"names no source a rule of '{eid}' ships as engine"))
        if not (target / path).is_file():
            raise Refusal(f"{where}: '{path}' is not a file in the target")
        out[path] = {"entry": eid, "source": src, "implements": impl, "why": why, "dests": dests}
    return out


def build_owned_row(dest: str, kit: str, version: str, source: str, own: dict, data: bytes,
                    oid: str | None) -> dict:
    """DEPL-aRepatriatedFork-13 S2. The ONE shape of an `adopter-owned` receipt row, which `adopt`
    and `apply` both build (closing review round 1 residual e): a key added to one copy was
    silently missing from the other. No `commit` or `gov_oid`, because gov never supplied the
    bytes. `sha256` is the target's own bytes, and `oid` its index blob where one was read."""
    row = {"path": dest, "role": "adopter-owned", "kit": kit, "version": version,
           "source": source, "sha256": hashlib.sha256(data).hexdigest()}
    if oid is not None:
        row["oid"] = oid
    row.update({"implements": own["implements"], "why": own["why"], "evidence": "declared"})
    return row


def derive_owned_engine_refusals(rows: list[dict], owned: dict[str, dict]) -> dict[str, str]:
    """Closing review round 1 M4. An `engine` receipt row at a path the target's `[[own]]` declares.

    `apply` reads the declaration and `update` and `check` read the receipt, so a declaration added
    after the install left `update --write` merging gov's bytes into the adopter's program. Both
    verbs call this and refuse the row: `adopt --re-adopt` is what moves the receipt to agree.
    """
    return {f["path"]: f"receipt row '{f['path']}' is recorded engine, and the target's deploy.toml declares "
            f"'{f['path']}' adopter-owned ([[own]] implements '{owned[f['path']]['implements']}'). "
            f"gov writes nothing there until `govkit adopt --re-adopt --target <this target> "
            f"--write` records the declaration"
            for f in rows if f.get("role", "engine") == "engine" and f.get("path") in owned}


# ----------------------------------------------------------------------------------- the findings
class Report:
    def __init__(self) -> None:
        self.problems: list[str] = []
        self.notes: list[str] = []

    def fail(self, msg: str) -> None:
        self.problems.append(msg)

    def note(self, msg: str) -> None:
        self.notes.append(msg)

    def emit(self) -> int:
        for n in self.notes:
            print(f"govkit: {n}")
        for p in self.problems:
            print(f"govkit: {p}")
        if self.problems:
            print(f"govkit: {len(self.problems)} problem(s)")
            return 1
        return 0


# ------------------------------------------------------------------------------------- selfcheck
def derive_root_confs(descs: dict) -> set[str]:
    """The `root-conf` guard class's population. TOOL-dDerivedDocket-21 S4.

    Every loaded descriptor's `[config] file`, minus empties and anything carrying a `/`: the root
    files a kit declares as its own conf. DERIVED, never listed, so a kit that declares a conf widens
    the class the day it lands and one that stops declaring it narrows it. A root file no descriptor
    declares belongs to no class, and 7c still reds it — which is the half that keeps the class from
    admitting every file without a `/`.
    """
    out: set[str] = set()
    for _eid, (d, _dpath) in descs.items():
        f = str((d.get("config") or {}).get("file") or "").strip()
        if f and "/" not in f:
            out.add(f)
    return out


def derive_root_shipped(descs: dict) -> set[str]:
    """The `root-shipped` guard class's population. PLAY-dOrderedCharter-80 S3. Every source a
    `root_relative` [[files]] rule ships from the repo root, derived as `derive_root_confs` derives
    the root confs, so a root file no descriptor ships still falls into no class and reds 7c."""
    return {s for d, _p in descs.values() for rule in d.get("files") or []
            if rule.get("root_relative") for s in rule_sources(d, rule) if "/" not in s}


def scan_argv_neighbours(root: pathlib.Path, rel: str, tracked: set[str]) -> list[str]:
    """Tracked files an argv file pulls in BY NAME — the near-miss population of check 7c2.

    Two shapes and no third. A Python `import x` or `from x import ...` whose `x.py` sits BESIDE the
    file, and a shell `.` or `source` of a LITERAL path, resolved against the repo root and against
    the file's own directory. A path composed at run time, a dotted or package import, or a module
    found anywhere else on `sys.path` is outside both — which is why 7c2 REPORTS what this finds and
    never reds on it. TOOL-dDerivedDocket-21 S5.
    """
    path = root / rel
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    here = posixpath.dirname(rel)
    found: list[str] = []
    if rel.endswith(".py"):
        names: list[str] = []
        for m in re.finditer(r"^[ \t]*from[ \t]+([A-Za-z_]\w*)[ \t]+import\b", text, re.M):
            names.append(m.group(1))
        for m in re.finditer(r"^[ \t]*import[ \t]+([A-Za-z_][\w \t,]*?)[ \t]*(?:#.*)?$", text, re.M):
            for part in m.group(1).split(","):
                word = part.split()
                if word:
                    names.append(word[0])
        for name in names:
            cand = posixpath.join(here, f"{name}.py") if here else f"{name}.py"
            if cand in tracked and cand != rel:
                found.append(cand)
    else:
        for m in re.finditer(r"""^[ \t]*(?:\.|source)[ \t]+["']?([^\s"'$`;|&<>()]+)""", text, re.M):
            lit = m.group(1)
            for cand in (posixpath.normpath(lit),
                         posixpath.normpath(posixpath.join(here, lit)) if here else lit):
                if cand in tracked and cand != rel:
                    found.append(cand)
    return sorted(set(found))


# ---- DEPL-cMendedVintage-23 S3. THE MUTATORS, and they are a closed list rather than a guess.
# ---- Every name here moves or destroys bytes at the path it is called on. `open` is deliberately
# ---- absent: its read mode is the common case here, and a predicate that reds a read is the
# ---- predicate that gets waived rather than fixed.
ROOT_JOIN_MUTATORS = ("write_text", "write_bytes", "unlink", "mkdir", "touch", "rename",
                      "replace", "rmdir", "symlink_to", "hardlink_to", "chmod")
# ---- Module-level functions that WRITE the path handed to them. `write_block` is not one: it
# ---- returns a string and the caller does the writing, so listing it would grade the wrong line.
ROOT_JOIN_WRITERS = ("write_atomic",)


def scan_uncontained_writes(src: str) -> list[tuple[int, str, str]]:
    """Every join of the target root onto a mapping value that reaches a write ungraded.

    WHAT THIS ASSERTS, exactly: a statement binding a name to `target / <mapping>[<key>]`, where
    that name then reaches a mutating call before anything rebinds it, and where the joined
    expression carries no containment check in either of the two spellings this engine uses — the
    helper by name, or the inline resolve-and-compare on the bound name. Returns one row per
    offender as `(line, bound name, operand source)`; an empty list is the clean state.

    WHAT THIS DOES NOT ASSERT, stated here because a structural check that oversells itself is
    worse than no check. It is silent about every write whose destination is not a root-join on a
    mapping subscript — a join on a local, a join built in pieces, a path handed in as an argument.
    It does not assert that the engine contains every write; it asserts one shape, which is the
    shape the escape this arm was written for arrived in, twice.

    AND IT PROVES REACHABILITY, NOT DOMINANCE. The containment evidence is searched module-wide, so
    a join whose expression is graded in a DIFFERENT function counts as guarded. That is a
    deliberate width: one live call site grades its expression from the caller's own pre-write pass,
    and scoping the evidence to the enclosing function would red it — correct code, on the arm's
    first run, which is how a structural arm gets waived instead of obeyed.

    THE WIDTH WAS MEASURED BEFORE IT WAS WIRED, over this engine's own source, and the two wider
    predicates were rejected on what they RED rather than on taste. Grading every `target /` join
    with a non-literal operand reds nearly all of them, because the operand is usually a local a
    reader cannot resolve to a target-supplied value without following the binding. Grading every
    subscript join still reds the majority, among them the write loop's own containment — spelled
    inline, and reported only for not naming the helper, which is a red on correct code. Requiring
    the bound name to reach a write is what leaves no false red.

    No count from that measurement is written here. The populations are this file's own and move
    with every commit to it, so a figure typed beside them would be wrong on the next one and
    nobody would notice; the live figure is derived by the caller at every run, and the dated
    measurement that chose the width is in the record that owns it.
    """
    tree = ast.parse(src)

    def read_join(node: ast.AST) -> ast.AST | None:
        """The right operand of a `target / X` join, through any trailing attribute calls."""
        while isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            node = node.func.value
        if (isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div)
                and isinstance(node.left, ast.Name) and node.left.id == "target"):
            return node.right
        return None

    def read_segment(node: ast.AST) -> str:
        return ast.get_source_segment(src, node) or ""

    funcs = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    # The GRADED expressions, module-wide, each reduced through one wrapping call so that
    # `demand_contained_dest(str(gr["file"]), ...)` grades `gr["file"]`.
    graded: set[str] = set()
    for n in ast.walk(tree):
        if (isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
                and n.func.id == "demand_contained_dest" and n.args):
            arg = n.args[0]
            graded.add(read_segment(arg))
            if isinstance(arg, ast.Call) and arg.args:
                graded.add(read_segment(arg.args[0]))

    out: list[tuple[int, str, str]] = []
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)):
            continue
        operand = read_join(node.value)
        if not isinstance(operand, ast.Subscript):
            continue
        name, op_src = node.targets[0].id, read_segment(operand)
        fn = max((f for f in funcs if f.lineno <= node.lineno <= (f.end_lineno or f.lineno)),
                 key=lambda f: f.lineno, default=None)
        if fn is None:
            continue
        # THE BINDING'S OWN WINDOW, not the whole function body. One function here binds `dp` five
        # times over as many loops; crediting every `dp.write_text` in it to every binding reported
        # three read-only probes as unguarded writes. The window ends at the next rebinding.
        stop = fn.end_lineno or node.lineno
        for n in ast.walk(fn):
            lines = [t.lineno for t in getattr(n, "targets", []) if isinstance(t, ast.Name)
                     and t.id == name] if isinstance(n, ast.Assign) else []
            tgt = getattr(n, "target", None) if isinstance(n, (ast.For, ast.comprehension)) else None
            if isinstance(tgt, ast.Name) and tgt.id == name:
                lines.append(getattr(n, "lineno", stop))
            for ln in lines:
                if node.lineno < ln < stop:
                    stop = ln
        # THE WRITE SCAN'S UPPER BOUND IS NOT THE NARROWING LOOP'S, and folding them into one value
        # made this predicate blind to the smallest write helper there is — join, write, end of
        # function. A REBINDING line genuinely ends the previous binding's window, so that test
        # stays exclusive; the function's LAST line does not, and an exclusive bound there skipped
        # a mutating call sitting on it by exactly one. Round 2 H1: the arm that consumes this
        # printed a clean count over a shape it had never looked at, and its own staged break only
        # ever put the write mid-function, so nothing could see the gap. Re-measured over this
        # engine's whole source with the inclusive bound: still no offender, so the widening cost
        # no red on correct code.
        stop_write = stop + 1 if stop == (fn.end_lineno or node.lineno) else stop
        writes, inline = False, False
        for n in ast.walk(fn):
            if not (isinstance(n, ast.Call)
                    and node.lineno <= getattr(n, "lineno", 0) < stop_write):
                continue
            f = n.func
            if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id == name:
                writes = writes or f.attr in ROOT_JOIN_MUTATORS
                inline = inline or f.attr == "relative_to"
            elif isinstance(f, ast.Name) and f.id in ROOT_JOIN_WRITERS:
                writes = writes or any(isinstance(a, ast.Name) and a.id == name for a in n.args)
        if writes and not inline and op_src not in graded:
            out.append((node.lineno, name, op_src))
    return sorted(out)


def check_source_rows(root: pathlib.Path, descs: dict, r: "Report") -> None:
    """PLAY-dOrderedCharter-70 S10: no SHIPPED ENGINE FILE holds a row citing gov's own records — a line whose
    first tab cell starts `{memory_root}/builds/`, expanded through gov's ctx; a line with no tab is prose. Such a list is gov's alone and
    reaches an adopter as rows naming files it does not have. DOES NOT CHECK: a record path outside the first
    tab cell, a gov path outside the record tree, or a role other than `engine`."""
    hits: dict[str, int] = {}
    for eid, (d, _p) in descs.items():
        ctx = canonical_ctx(eid)
        builds = resolve_tokens("{memory_root}/builds/", ctx)[0]
        for row in resolve_entry(root, d, ctx)["writes"].values():
            src = row.get("src")
            if not src or row["role"] != "engine" or src in hits:
                continue
            try:
                text = (root / src).read_bytes().decode("utf-8", "replace")
            except OSError:
                continue
            n = sum(1 for ln in text.splitlines() if "\t" in ln and ln.split("\t", 1)[0].startswith(builds))
            if n:
                hits[src] = n
    for src, n in sorted(hits.items()):
        r.fail(f"'{src}' ships as an engine file holding {n} row(s) whose first cell cites gov's own records "
               f"under memory/builds/ — withhold it as `project-owned`, or drop the rows")
    r.note(f"source rows: {len(hits)} shipped engine file(s) citing gov's records")


def check_generated_attributes(root: pathlib.Path, descs: dict, r: "Report") -> None:
    """TOOL-dTotalRecall-37 S2: under the tool root, the paths git reads `linguist-generated` as `set` on
    are the kits' rendered outputs that are no Markdown, both ways. The code record leaves out what
    carries the attribute, so a source marked is a source no reader sees and a render unmarked enters
    it twice. Only `set` counts, the value that record reads. DOES NOT CHECK: a generated path outside
    the tool root; a rendered `.md`; a render written outside a `role = "rendered"` row, or by a row
    whose include is a glob; whether the record honours the attribute."""
    tr = derive_tool_root(root)
    head = f"{tr}/" if tr else ""
    rendered: set[str] = set()
    for eid, (d, _p) in descs.items():
        ctx = derive_home_ctx(root, eid, d)
        for rule in d.get("files", []):
            if rule.get("role") != "rendered":
                continue
            for src in rule_sources(d, rule):
                for dest, missing in resolve_dests(d, rule, src, ctx, (d.get("home") or "").rstrip("/")):
                    if dest.endswith(".md"):
                        continue
                    if missing:
                        r.fail(f"entry '{eid}' renders '{src}' to '{dest}', whose token(s) "
                               f"{', '.join('{' + m + '}' for m in missing)} gov cannot resolve, so no "
                               f"linguist-generated line can be held against it")
                    elif dest.startswith(head):
                        rendered.add(dest)
    marked = {p for p, v in read_attr_population(root, "linguist-generated").items()
              if v == "set" and p.startswith(head)}
    for p in sorted(rendered - marked):
        r.fail(f"'{p}' is rendered but not linguist-generated — name it in .gitattributes, or its "
               f"definitions enter the code record beside its source's")
    for p in sorted(marked - rendered):
        r.fail(f"'{p}' is linguist-generated but rendered by no kit — unmark it in .gitattributes, or "
               f"the code record holds nothing of it")
    r.note(f"generated attributes: {len(rendered)} non-Markdown render output(s), {len(marked)} "
           f"linguist-generated path(s) under the tool root")


def check_descriptor_keys(root: pathlib.Path, descs: dict,
                          ungraded: list[str] | None = None) -> tuple[list[str], int]:
    """DEPL-dBlankedReceipt-2 S2 to S4, selfcheck arm 3e: every descriptor key graded against
    `DESCRIPTOR_KEYS`, and every reader that table cites graded against the key it claims to read.

    `descs` is `read_descriptors`' answer. Each descriptor is walked from its top: every key of a
    table instance is one graded occurrence; a declared key whose value is a table is walked as
    `<table>.<key>`, and one whose value is a non-empty list of tables walks each row, numbered from
    0. An undeclared key is a finding and its value is not walked, so one typo reports once. A
    `[[files]]` row with no `include` KEY is a finding too: `rule_sources` reads `include` and
    `root_relative` only, so such a row names no source and the kit's other rules decide its file's
    role. An `include = []` row is a declared rule with no gov bytes, and passes.

    The reader half runs once over the declaration: each reader other than DOC_ONLY must exist under
    `root` and spell its key in quotes. That is a FLOOR, not proof the reader reads the key from that
    table. A missing reader is skipped, not graded, only when all three hold (DEPL-dBlankedReceipt-4
    S2): its top path below the tool root, a kit directory or a tool-root file, does not exist; no
    `[[entry]]` descriptor and no `[[exempt]]` path of this tree's registry sits at that top path; and
    no walked descriptor carries the key at the table it is cited for. That is the reader of a kit a
    scratch gov holding govkit and one demo kit neither holds nor needs, which it must not hold
    untracked-and-unclaimed either. Any other missing reader, a misspelled kit segment or a missing
    tool-root file among them, is the finding `does not exist`. The skip is decided per citation, and
    each skipped reader path is appended once to `ungraded` when the caller passes a list, so
    selfcheck prints the count instead of a silent pass.
    Returns the findings, descriptors first, and the number of key occurrences graded.
    """
    found: list[str] = []
    graded = 0
    carried: set[tuple[str, str]] = set()
    for eid, (d, _dpath) in descs.items():
        todo: list[tuple[str, int | None, dict]] = [("", None, d)]
        while todo:
            table, row, node = todo.pop(0)
            declared = DESCRIPTOR_KEYS.get(table, {})
            where = f"entry '{eid}' table {table or '<top>'}" + ("" if row is None else f" row {row}")
            nested: list[tuple[str, int | None, dict]] = []
            for key, val in node.items():
                graded += 1
                carried.add((table, key))
                if "*" not in declared and key not in declared:
                    found.append(f"{where}: undeclared key '{key}' — DESCRIPTOR_KEYS names no reader "
                                 f"for it, so nothing reads its value. Declare it with its reader, "
                                 f"or remove it")
                    continue
                sub = f"{table}.{key}" if table else key
                if isinstance(val, dict):
                    nested.append((sub, None, val))
                elif isinstance(val, list) and val and all(isinstance(x, dict) for x in val):
                    nested += [(sub, n, x) for n, x in enumerate(val)]
            if table == "files" and "include" not in node:
                found.append(f"{where}: names no source — it carries no `include`, so it claims "
                             f"nothing and the kit's other rules decide its file's role. Spell "
                             f"`include`; an empty list declares a rule with no gov bytes")
            todo[0:0] = nested
    troot = derive_tool_root(root)
    head = f"{troot}/" if troot else ""
    reg = load_registry(root)
    named = {p[len(head):].split("/", 1)[0]
             for p in ([e.get("descriptor") for e in reg.get("entry", []) or []]
                       + [x.get("path") for x in reg.get("exempt", []) or []])
             if isinstance(p, str) and p.startswith(head)}
    texts: dict[str, str | None] = {}
    for table, keys in DESCRIPTOR_KEYS.items():
        for key, reader in keys.items():
            if key == "*" or reader == DOC_ONLY:
                continue
            path = resolve_prefix_token(reader, troot)
            rel = path[len(troot) + 1:] if troot and path.startswith(f"{troot}/") else path
            top = rel.split("/", 1)[0]
            if (not (root / (f"{troot}/{top}" if troot else top)).exists() and top not in named
                    and (table, key) not in carried):
                if ungraded is not None and path not in ungraded:
                    ungraded.append(path)
                continue
            if path not in texts:
                p = root / path
                texts[path] = p.read_text(encoding="utf-8", errors="replace") if p.is_file() else None
            text = texts[path]
            at = f"DESCRIPTOR_KEYS table {table or '<top>'} key '{key}'"
            if text is None:
                found.append(f"{at}: its reader {path} does not exist")
            elif f'"{key}"' not in text and f"'{key}'" not in text:
                found.append(f"{at}: its reader {path} never spells '{key}' in quotes")
    return found, graded


def selfcheck(root: pathlib.Path, write: bool = False, fix: bool = False) -> int:
    reg = load_registry(root)
    if fix:
        # TOOL-aMendedFleet-64 S4. The carriers are written FIRST, then every arm below grades the
        # result exactly as it would without the flag. The descriptors are read here on a throwaway
        # report so a read failure is reported once, by the arms' own read below.
        fdescs = read_descriptors(root, reg, Report())
        fixed = write_version_carriers(root, fdescs, derive_marker_basis(root, fdescs))
        for f, _eid, cid, old, new in fixed:
            print(f"govkit: fix {f} · {cid} {old} -> {new}")
        for eid in sorted({row[1] for row in fixed}):
            argvs = [" ".join(a) for a in derive_regenerate_argvs(root, eid, fdescs[eid][0])]
            if argvs:
                print(f"govkit: fix {eid} moved · next: {' ; '.join(argvs)}")
            else:
                print(f"govkit: fix {eid} moved · declares no [[regenerate]], nothing to re-render")
        print(f"govkit: fix total {len(fixed)} carrier(s) rewritten")
    r = Report()

    entries = reg.get("entry", [])
    exempts = reg.get("exempt", [])
    if not entries:
        r.fail("registry.toml declares no entries — an empty population makes every assertion "
               "keyed on it vacuously true, which is the failure this file exists to prevent")
        return r.emit()

    # ---- 1: every entry names a descriptor, and the descriptor exists and parses. ONE reader,
    #         shared with plan and check — a second copy of this loop would be the very class the
    #         version cross-check below exists to catch, committed inside the tool that catches it.
    descs = read_descriptors(root, reg, r)

    # ---- 2: the descriptor's own id agrees with the registry's. Two spellings of one fact.
    for eid, (d, dpath) in descs.items():
        if d.get("id") != eid:
            r.fail(f"descriptor {dpath} declares id '{d.get('id')}' but the registry calls it "
                   f"'{eid}' — a descriptor and its registry row are two spellings of one fact")

    # ---- 3: every file a descriptor declares as a literal source actually exists.
    for eid, (d, _dpath) in descs.items():
        for rule in d.get("files", []):
            for src in rule_sources(d, rule):
                if not (root / src).exists():
                    r.fail(f"entry '{eid}' declares a source that does not exist: {src}")

    # ---- 3b: every role a descriptor SPELLS is a key of ROLE_KINDS. Caught here rather than at
    #          install time, because a role the table does not carry has no defined outcome in
    #          either verb — and the fallback that would let it through is `write`, the one kind
    #          that promises a file. An ABSENT role still defaults to `engine`; this is about a
    #          role spelled and unrecognised.
    for eid, (d, _dpath) in descs.items():
        for rule in d.get("files", []):
            role = rule.get("role")
            if role is not None and role not in ROLE_KINDS:
                r.fail(f"entry '{eid}' declares role '{role}', which is not in ROLE_KINDS "
                       f"({', '.join(sorted(ROLE_KINDS))}) — `plan` and `apply` both read that "
                       f"table, so an unlisted role has no defined outcome in either verb")

    # ---- 3b-ii: A KIT SHIPPING A `rendered`/`generated` ROW DECLARES A `[[regenerate]]` ARGV.
    #          `update` already REPORTS the gap, per kit, per run — and reporting it at the adopter
    #          is reporting it to the one person who cannot fix it. TOOL-dRetiredFork-29 sat open
    #          while six kits and twelve rows carried it, and what the adopters actually saw was
    #          their own parity legs going red on artifacts a vintage stale, twice rolling the kit
    #          back mid-update. Gated HERE because gov is where a descriptor is authored and a
    #          missing declaration is a one-line fix; the class recurs the moment kit seven ships a
    #          rendered row, which is precisely what an instance-level fix would not catch.
    for eid, (d, _dpath) in sorted(descs.items()):
        # `rendered` ONLY, and `generated` deliberately NOT: the same predicate `update`'s own
        # decline uses. A `generated` row is a target-owned MEASUREMENT seeded empty — the two
        # waiver registries and the carried-prefix ratchet say so in their own notes — and gov
        # regenerating one would overwrite the adopter's rows with gov's. A first cut of this rule
        # read both kinds and reported exactly those three as defects; they are the counter-example
        # the predicate is narrowed against.
        _rendered = [rule for rule in d.get("files", [])
                     if rule.get("role") == "rendered"]
        if _rendered and not (d.get("regenerate") or []):
            r.fail(f"entry '{eid}' ships {len(_rendered)} `rendered` row(s) and "
                   f"declares no `[[regenerate]]` argv, so `update` has nothing to run with "
                   f"GOVKIT_RERENDER=1 and every one of them goes a vintage stale in every adopter "
                   f"tree on every update — the "
                   f"kit's own drift check then reds on a file the adopter never edited. Declare a "
                   f"narrow re-render entrypoint; the adopter's `[adopt]` argv is NOT one, it "
                   f"no-ops or refuses on an already-adopted tree")

    # ---- 3b-iii (DEPL-aHalvedInstall-3): A KIT WITH AN ADOPTER DECIDES WHETHER `update` RE-RUNS IT.
    #          3b-ii's population is kits shipping a `rendered` ROW, and a kit can render without one:
    #          `playbook-render`'s adopter writes the charter region from the engine's bytes and its
    #          `[check]` compares that region with a fresh render, so every renderer change rolled it
    #          back at every adopter while 3b-ii stayed green. Which adopters re-derive an artifact from
    #          engine bytes is a fact only the kit's author knows, so the arm asks for it rather than
    #          guessing: a descriptor with a non-empty `[adopt].argv` declares `[[regenerate]]` or a
    #          non-blank `[adopt] why_no_regenerate`, the same declared-absence idiom as `[check] none`
    #          and `why_no_adopter`. WHAT IT DOES NOT CHECK: that a stated reason is TRUE, or that a
    #          declared argv re-renders anything — the reason is read by the reviewer of the descriptor,
    #          and the argv by `update`'s outcome probes and the kit's own check.
    _n_adopt = _n_regen = _n_why = 0
    for eid, (d, _dpath) in sorted(descs.items()):
        if not ((d.get("adopt") or {}).get("argv") or []):
            continue
        _n_adopt += 1
        if d.get("regenerate"):
            _n_regen += 1
            continue
        if str((d.get("adopt") or {}).get("why_no_regenerate") or "").strip():
            _n_why += 1
            continue
        r.fail(f"entry '{eid}' declares an [adopt] argv and neither a [[regenerate]] block nor an "
               f"[adopt] why_no_regenerate reason — if that adopter writes anything from engine "
               f"bytes, every engine change leaves it one vintage stale at every adopter and the "
               f"kit's own check rolls the update back. Declare the re-render, or say why there is "
               f"nothing to re-render")
    r.note(f"adopters: {_n_adopt} descriptor(s) declare one, {_n_regen} with [[regenerate]], "
           f"{_n_why} with a stated why_no_regenerate")

    # ---- 3b-iv (DEPL-aHalvedInstall-1 rev-3, closing review M1): A REQUIRED KEY THE KIT'S OWN ADOPTER
    #          DEFAULTS IS NOT REQUIRED. `read_conf_key_gaps` enforces `required_keys_*` less
    #          `[config].defaults`, so a key the adopter itself falls back on — `${KEY:-value}` with a
    #          non-empty value — and the descriptor does not default makes govkit red a conf the kit
    #          accepts: two answers to one question, found as drift-audit's MEMORY_ROOT and
    #          codebase-map's MAP_ROOT and GATE_FILE. WHAT IT DOES NOT CHECK: a default applied in a
    #          kit's Python engine rather than its shell adopter, or a `${KEY:=value}` assignment; it
    #          reads `adopt-*.sh` beside the descriptor, which is where every shipped kit renders.
    _n_def = 0
    for eid, (d, _dpath) in sorted(descs.items()):
        _cfg = d.get("config") or {}
        if not _cfg.get("file"):
            continue
        _defs = _cfg.get("defaults") or {}
        _req = [k for k in dict.fromkeys(list(_cfg.get("required_keys_gate") or [])
                                         + list(_cfg.get("required_keys_render") or []))
                if k not in _defs]
        for _ad in sorted((root / _dpath).parent.glob("adopt-*.sh")):
            if _ad.name.endswith(".test.sh"):
                continue
            _src = _ad.read_text(encoding="utf-8", errors="replace")
            for _k in _req:
                _n_def += 1
                _m = re.search(r"\$\{" + re.escape(_k) + r":-([^}]+)\}", _src)
                if _m:
                    r.fail(f"entry '{eid}' declares {_k} required, and its adopter {_ad.name} "
                           f"defaults it to '{_m.group(1)}' — govkit then reds a conf the kit "
                           f"accepts. Declare it in [config].defaults, or stop defaulting it")
    r.note(f"adopter defaults: {_n_def} required key/adopter pair(s) read")

    # ---- 3c: a `forked` rule declares BOTH of `FORK_RULE_KEYS`, and `direction` is drawn from the
    #          closed enum. DEPL-dCarriedReceipt-10 S5.
    #
    #          THE DEMAND IS ON THE DESCRIPTOR AND NOWHERE ELSE. A receipt row is READ by `update`'s
    #          report printer and is never validated by it, because that printer keys on the
    #          RECEIPT's role and therefore meets rows this unit never wrote. Required on write,
    #          tolerated on read — the refusal lives where an operator can fix it, which is the rule
    #          file, not somebody else's installed target.
    #
    #          Neither key defaults. An unstated direction is the same silence `version_from`
    #          already refuses, and a fork with no ratifying record is a fork nobody agreed to.
    #          `direction` is a LABEL on a report: nothing in either verb branches on its value, and
    #          the enum exists so two descriptors cannot spell one answer two ways for the human who
    #          reads it.
    #
    #          WHAT THIS DOES NOT CHECK: whether the file IS a fork. That is a claim about
    #          provenance which no predicate over a descriptor can settle — this arm grades whether
    #          the claim is stated completely, never whether it is true.
    for eid, (d, _dpath) in descs.items():
        for rule in d.get("files", []):
            if rule.get("role") != "forked":
                continue
            direction = rule.get("direction")
            if not direction:
                r.fail(f"entry '{eid}' declares a `forked` rule with no `direction` — a fork that "
                       f"does not say which way the derivation runs tells the next reader nothing "
                       f"about whose bytes are authoritative. Declare one of "
                       f"{', '.join(FORK_DIRECTIONS)}")
            elif direction not in FORK_DIRECTIONS:
                r.fail(f"entry '{eid}' declares a `forked` rule with direction '{direction}', which "
                       f"is outside the closed set {', '.join(FORK_DIRECTIONS)} — a free-form "
                       f"direction is a field two descriptors spell two ways, and this one is read "
                       f"by a person deciding whether to touch the file")
            if not str(rule.get("record") or "").strip():
                r.fail(f"entry '{eid}' declares a `forked` rule with no `record` — name the id that "
                       f"ratified the fork. A fork nobody agreed to is a local edit wearing a role")

    # ---- 3d: a kit source whose HEAD declares `FORKED from` is claimed by a `forked` rule.
    #          DEPL-dCarriedReceipt-10 S6. The header is the author's own statement that gov's
    #          copy is a derivative of somebody else's file; this arm makes that statement bind a
    #          role, so the class is gated rather than the three instances fixed. Landing it
    #          without S7 would red gov's own registry on the first run, which is why the spec
    #          requires the same commit.
    #
    #          KEYED ON `rule_sources`, NOT REPO-WIDE, and the difference is measured: a repo-wide
    #          grep returns FOUR files, and the fourth is gov's own `.claude/hooks/recall-opened.js`,
    #          which NO descriptor claims as a destination. A repo-wide predicate would demand a
    #          `forked` declaration from an entry that does not own the path and red gov for its
    #          own hand-wired hook.
    #
    #          THE HEAD IS BOUNDED. A `FORKED from` deep inside a file is prose about something
    #          else -- this repo's own specs and records discuss the header constantly -- and an
    #          unbounded scan would grade them. The declaration is a header or it is not one.
    FORK_HEADER_BYTES = 800
    for eid, (d, _dpath) in descs.items():
        _fctx = canonical_ctx(eid)
        _fhome = (d.get('home') or '').rstrip('/')
        for rule in d.get('files', []):
            # THE EXPANDED POOL, not `rule_sources`. `rule_sources` skips any include carrying a glob
            # character, and the rule that would swallow an undeclared fork is exactly the `**` one --
            # so an arm keyed on it grades only literal includes and cannot fail on the case it exists
            # for. Observed: undeclaring `extract.py` left selfcheck GREEN.
            for src in resolve_rule_pool(root, d, rule, _fctx, _fhome):
                sp = root / src
                if not sp.is_file():
                    continue
                try:
                    head = sp.read_bytes()[:FORK_HEADER_BYTES].decode('utf-8', 'replace')
                except OSError:
                    continue
                if 'FORKED from' not in head:
                    continue
                if rule.get('role') != 'forked':
                    r.fail(f"'{src}' declares `FORKED from` in its head but entry '{eid}' claims "
                           f"it with role '{rule.get('role')}' — a forked source landed as an "
                           f"engine row is overwritten by gov's copy on the next update, and the "
                           f"target's own divergence is destroyed. Declare the rule `forked`")

    # ---- 3e: every descriptor key is one its table declares, every [[files]] rule names a source,
    #          and every reader DESCRIPTOR_KEYS cites spells the key it is cited for.
    #          DEPL-dBlankedReceipt-2 S5. Arm 3b grades a rule's `role` VALUE; no arm graded a key
    #          NAME, so memory-tree's two seed rules spelled `path`, which nothing reads, and both
    #          files shipped as `engine`. The note is the arm's liveness: an empty walk prints 0.
    _dk_absent: list[str] = []
    _dk_found, _dk_graded = check_descriptor_keys(root, descs, _dk_absent)
    for _dk in _dk_found:
        r.fail(_dk)
    r.note(f"descriptor keys: {_dk_graded} occurrence(s) graded in {len(descs)} descriptor(s) "
           f"against {len(DESCRIPTOR_KEYS)} declared table(s); {len(_dk_absent)} reader(s) that no "
           f"descriptor here carries a key for and no registry row names, not graded"
           f"{': ' + ', '.join(_dk_absent) if _dk_absent else ''}")

    # ---- 4: no two file rules across the whole registry write the SAME destination.
    #         One source reaching two destinations is legal; two sources contending for one is not.
    dest_owner: dict[str, str] = {}
    for eid, (d, _dpath) in descs.items():
        for rule in d.get("files", []):
            for dest in rule_destinations(d, rule):
                if dest in dest_owner and dest_owner[dest] != eid:
                    r.fail(f"two entries write the same destination '{dest}': "
                           f"'{dest_owner[dest]}' and '{eid}'")
                dest_owner[dest] = eid

    # ---- 4b: a rule declaring BOTH `to` and `claims` resolves `to` INTO its own claims.
    #          DEPL-dCarriedReceipt-1 S4. The unit's defect was `{relpath}` resolving to a basename
    #          in the seam that writes while `destinations_for` resolved it through `rule_relpath`,
    #          so push-main's hook rule landed a bare `pre-push` at the target ROOT while the same
    #          rule's `claims` spelled `.githooks/pre-push`. Two spellings of one destination inside
    #          one rule. This arm gates the CLASS: fixing the instance and scanning only the instance
    #          certifies coverage that does not exist, and the next token to go wrong is not
    #          necessarily `{relpath}`.
    #
    #          Scoped to rules declaring BOTH keys, because `claims` is what makes the disagreement
    #          decidable -- a rule declaring no claims states no second opinion to contradict. A
    #          destination still carrying an unresolved `{...}` token is SKIPPED rather than failed:
    #          those are answer keys a target supplies, `claims` are written without them, and
    #          comparing the two spellings would red every templated rule in the registry.
    for eid, (d, _dpath) in descs.items():
        for rule in d.get("files", []):
            claims = rule.get("claims")
            if not rule.get("to") or not claims:
                continue
            # THROUGH `resolve_dests`, which is what `plan`, the write loop and the wildcard
            # exclusion all call. The first draft of this arm asked `rule_destinations`, which
            # routes through `destinations_for` -- the resolver that was already correct -- so
            # staging the defect back in left selfcheck GREEN. An arm that reads a different value
            # from the one the writer uses cannot fail on the writer's bug.
            _ctx = canonical_ctx(eid)
            _home = (d.get("home") or "").rstrip("/")
            _dests: list[str] = []
            for _s in rule_sources(d, rule):
                _dests.extend(dest for dest, _m in resolve_dests(d, rule, _s, _ctx, _home))
            for dest in _dests:
                if "{" in dest:
                    continue
                if dest not in claims:
                    r.fail(f"entry '{eid}' declares a rule whose destination '{dest}' is not among "
                           f"its own claims ({', '.join(sorted(claims))}) — one rule spelling one "
                           f"destination two ways, which is the shape that landed a bare basename "
                           f"at a target root while the claims named the real path")

    # ---- 4c: an `opt_in` names ONE key a target can set in its `[kit.<eid>]` table, on a rule
    #          that lands. TOOL-aRepatriatedFork-36 rev-3. A value that is not an identifier would
    #          never match anything a target writes, so its files would ship to nobody, silently;
    #          on a role that never lands it would claim a choice the target cannot make.
    for eid, (d, _dpath) in descs.items():
        for rule in d.get("files", []):
            if "opt_in" not in rule:
                continue
            _oi = rule.get("opt_in")
            if not (isinstance(_oi, str) and re.fullmatch(r"[a-z][a-z0-9_]*", _oi)) \
                    or _oi in SEEDED_TOKENS or _oi == OPT_IN_ALL:
                r.fail(f"entry '{eid}' declares opt_in {_oi!r}, which is not a key a target can "
                       f"set in its [kit.{eid}] table")
            elif rule.get("role", "engine") not in LANDABLE_ROLES:
                r.fail(f"entry '{eid}' declares opt_in {_oi!r} on a '{rule.get('role')}' rule, which "
                       f"never lands, so the target's choice would change nothing")

    # ---- 5: version_from resolves to EXACTLY one line, or declares an explicit `none` with a reason.
    for eid, (d, _dpath) in descs.items():
        vf = d.get("version_from")
        if vf is None:
            r.fail(f"entry '{eid}' declares no version_from — declare the constant, or declare "
                   f"`version_from = {{ none = \"<reason>\" }}`; silence is not a third option")
            continue
        if "none" in vf:
            if not str(vf.get("none")).strip():
                r.fail(f"entry '{eid}' declares version_from.none with an empty reason")
            continue
        home = (d.get("home") or "").rstrip("/")
        f, pat = vf.get("file"), vf.get("pattern")
        if not f or not pat:
            r.fail(f"entry '{eid}' version_from needs both `file` and `pattern`")
            continue
        target = root / (f"{home}/{f}" if home else f)
        if not target.is_file():
            r.fail(f"entry '{eid}' version_from names a file that does not exist: {f}")
            continue
        rx = re.compile(pat)
        hits = [ln for ln in target.read_text(encoding="utf-8", errors="replace").splitlines()
                if rx.search(ln)]
        if len(hits) != 1:
            r.fail(f"entry '{eid}' version_from pattern matches {len(hits)} lines in {f}, not "
                   f"exactly one — a pattern matching none is unfillable and one matching several "
                   f"cannot say which is the version")
        # DEPL-dGaugedVintage-1. EXISTING IN GOV IS NOT SHIPPING. Everything above asks whether the
        # constant is here; nothing asked whether an adopter RECEIVES it. A kit whose version_from
        # names a file its own `[[files]]` rules exclude is unpinnable in the target while every
        # gate stays green, which is the shape this repo calls green-by-absence.
        #
        # Resolved through `resolve_entry`, the resolver `apply` itself uses, rather than a second
        # walk over the same rules — a re-implementation would be a second answer to the question
        # "what does this entry ship".
        _src = f"{home}/{f}" if home else f
        try:
            _w = resolve_entry(root, d, canonical_ctx(eid))["writes"]
        except Exception:                      # a descriptor too broken to resolve is check 4's
            _w = None
        if _w is not None and not any(row.get("src") == _src for row in _w.values()):
            r.fail(f"entry '{eid}' declares its version constant in '{_src}', which its own "
                   f"[[files]] rules do not land — an adopter receives the kit without the constant "
                   f"they pin against, and every version gate here would still be green")

    # ---- 5b: the version claims cross-checked against the repo's OWN version gate, BOTH directions.
    #
    # This arm exists because without it the registry is a SECOND POPULATION describing the same
    # fact as `check-kit-versions.sh`'s `need` list, and nothing would assert they agree — which is
    # exactly the defect class this unit was built to close, reproduced inside the unit. It is not a
    # tautology: the two sides are authored independently, in different languages, by different
    # units. A disagreement is REPORTED rather than repaired; repairing gov's own version bookkeeping
    # is a stated non-goal of this unit and is filed as its own backlog row.
    gate = resolve_tool_path(root, "check-kit-versions.sh")
    gate_name = gate.relative_to(root).as_posix()
    if gate.is_file():
        gate_txt = gate.read_text(encoding="utf-8", errors="replace")
        # TOOL-aRepatriatedFork-29 S3: the gate names each carrier kit-relatively under `${K}`, the
        # tool root it derives from its own location; joined here to the one this process derived.
        _k = (derive_tool_root(root) + "/") if derive_tool_root(root) else ""
        # THE GATE'S OWN CARRIER VARIABLES, resolved as the gate resolves them (closing review round 1
        # M3, TOOL-aRepatriatedFork-46). A `need` line names its file under a directory the gate asks
        # the sibling-kit resolver for, `MT_DIR=$(resolve_carrier_kit memory-tree ...)`, and a scrape
        # that substituted `${K}` alone matched no registry file: every kit read as a pair of notes.
        # Each resolver-fed variable is resolved here by the same resolver from the gate's own
        # directory, then each plain alias (`T2R="${WF_DIR}/tier2-review.js"`) in source order.
        _vars = {"K": _k}
        for _name, _home, _anchor in re.findall(
                r'^(\w+)=\$\(resolve_carrier_kit (\S+) (\S+)\)\s*$', gate_txt, re.M):
            try:
                _vars[_name] = resolve_kit_dir(_home, _anchor, gate.parent).relative_to(
                    root.resolve()).as_posix()
            except (LookupError, ValueError):
                pass                           # left unresolved, so the need line below FAILS by name

        def _resolve_vars(text: str) -> str:
            return re.sub(r'\$\{?(\w+)\}?', lambda m: _vars.get(m.group(1), m.group(0)),
                          text.strip('"'))
        for _name, _val in re.findall(r'^(\w+)="?(\$[^"\s]*)"?\s*$', gate_txt, re.M):
            _vars.setdefault(_name, _resolve_vars(_val))
        gate_files = {_resolve_vars(f) for f in re.findall(r'^need\s+"[^"]*"\s+(\S+)', gate_txt, re.M)}
        # A LIVENESS ASSERTION, not a note: a carrier still spelled through a variable names no file
        # this check can compare, so a scrape that resolved nothing would otherwise read as twenty
        # notes of drift and stay green.
        for f in sorted(x for x in gate_files if "$" in x):
            r.fail(f"{gate_name} asserts a constant in '{f}', a carrier this check could not "
                   f"resolve — selfcheck 5b compares nothing for it")
        gate_files = {x for x in gate_files if "$" not in x}
        reg_files: dict[str, str] = {}
        for eid, (d, _dpath) in descs.items():
            vf = d.get("version_from") or {}
            if "none" in vf or not vf.get("file"):
                continue
            home = (d.get("home") or "").rstrip("/")
            reg_files[f"{home}/{vf['file']}" if home else vf["file"]] = eid
        for f, eid in sorted(reg_files.items()):
            if f not in gate_files:
                r.note(f"entry '{eid}' declares a version constant in '{f}' that "
                       f"{gate_name} does not assert — reported, not repaired")
        for f in sorted(gate_files - set(reg_files)):
            r.note(f"{gate_name} asserts a constant in '{f}' that no registry entry "
                   f"claims — reported, not repaired")

    # ---- 5c: DEPL-dGaugedVintage-4. EVERY `gov:kit <id>@<n>` MARKER AGREES WITH ITS ENTRY'S
    # ---- CONSTANT, over a DERIVED basis and a DECLARED cross-entry allowance.
    #
    # THE BASIS IS NAMED rather than left implicit, because the implicit answer is wrong here:
    # `<prefix>/workflows/kit.toml` is entry `review-harness` and claims BOTH drift-audit workflow
    # harnesses through its own `**`, while those two files carry `gov:kit drift-audit@`. No
    # per-entry resolution can reach them. So a descriptor may declare `marker_carriers` — paths
    # outside its own claim that carry its marker — DECLARED, never inferred, so the exception is
    # visible. It works around `TOOL-aScouredKit-26`: no cross-entry destination token exists.
    #
    # THE POPULATION IS DECLARED TOO. A bare `git grep` for the marker returns spec and review PROSE
    # under `memory/builds/**` — including the records of the unit that asked for this check — so
    # that set is self-referential and cannot be the population. This walks each entry's own claim.
    #
    # `*.test.sh` is excluded: `check-verdict-epoch.test.sh` carries a marker inside a `sed` that
    # mutates a scratch fixture. It is noise in a deployer's grep, not a wrong claim.
    _mk = re.compile(r"gov:kit ([a-z0-9-]+)@([0-9]+(?:\.[0-9]+)*)")
    _numv = re.compile(r"([0-9]+(?:\.[0-9]+)+)")
    # `-z` AND A NUL SPLIT, never a whitespace one: git quotes a non-ASCII path and prints a spaced
    # one raw, so a bare `.split()` here loses both. Same defect as the renormalize guards, one
    # repository over — a tree carrying no such path never exercises the split, which is exactly
    # why it would rot.
    # The basis is `derive_marker_basis`, which `selfcheck --fix` writes through too
    # (TOOL-aMendedFleet-64 S1): one population, so the fixer writes exactly what is graded.
    _claimed = derive_marker_basis(root, descs)
    _owner: dict[str, str] = {}
    for eid, files in _claimed.items():
        for f in files:
            _owner.setdefault(f, eid)
    for eid, (d, _dp) in sorted(descs.items()):
        vf = d.get("version_from") or {}
        if "none" in vf or not vf.get("file"):
            continue
        _line = entry_version(root, d) or ""
        _m = _numv.search(_line)
        if not _m:
            continue
        want, seen = _m.group(1), 0
        for f in sorted(_claimed[eid]):
            fp = root / f
            if not fp.is_file():
                continue
            try:
                txt = fp.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            for hit in _mk.finditer(txt):
                if hit.group(1) != eid:
                    continue
                seen += 1
                if hit.group(2) != want:
                    r.fail(f"entry '{eid}': {f} carries `gov:kit {eid}@{hit.group(2)}` but the "
                           f"constant is {want}. Basis: entry_members + declared marker_carriers")
        if seen == 0:
            # DEPL-dGaugedVintage-5 S2/S3. A REFUSAL, not a note: an entry with a constant and no
            # marker is a kit a deployer cannot read a version out of in an adopting tree, which is
            # what `<prefix>/check-kit-versions.sh` calls the marker's whole job.
            #
            # ONE exemption and it is DECLARED, never special-cased by id: `version_from.kind`.
            # `playbook` versions by a `governance-template: vN.N` marker rather than a `gov:kit`
            # one, and its descriptor has said so since it was written — the key was simply read by
            # nothing. Consuming it here is what makes the declaration true. A descriptor omitting
            # `kind` is NOT exempted, which is the half that keeps this an assertion.
            if (vf.get("kind") or "") == "marker":
                r.note(f"entry '{eid}' is exempt from the gov:kit marker rule by its own declared "
                       f"version_from.kind = \"marker\" — it versions by another convention")
            else:
                r.fail(f"entry '{eid}' declares a version constant and carries NO gov:kit marker in "
                       f"its derived set, so a deployer cannot read its version from an adopting "
                       f"tree. Add one, or declare version_from.kind if it versions another way")

    # S3, the REVERSE direction, over the same declared population and no other. A file carrying a
    # marker for an entry that neither claims it nor declares it a carrier is a marker nothing can
    # keep true: whichever entry bumps, this file is not in its basis. Scoped to KNOWN entry ids, so
    # a marker for something outside the registry is not read as a claim about the registry.
    for f in sorted(_owner):
        fp = root / f
        if not fp.is_file():
            continue
        try:
            txt = fp.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for hit in _mk.finditer(txt):
            mid = hit.group(1)
            if mid in descs and f not in _claimed.get(mid, set()):
                r.fail(f"'{f}' carries `gov:kit {mid}@{hit.group(2)}` but entry '{mid}' neither "
                       f"claims that path nor declares it in marker_carriers, so no bump can keep "
                       f"it true")

    # ---- 6: every declared hole carries a discharge probe. A hole observed by NEITHER flag is the
    #         majority case measured across the shipped kits, and there the probe is the only
    #         evidence the hole exists at all.
    for eid, (d, _dpath) in descs.items():
        for h in d.get("hole", []):
            hid = h.get("id", "<unnamed>")
            if not h.get("discharge"):
                r.fail(f"entry '{eid}' hole '{hid}' carries no discharge probe — 'discharged' is "
                       f"then undefined, and check has no evaluator for it")
            if not str(h.get("why", "")).strip():
                r.fail(f"entry '{eid}' hole '{hid}' carries no reason")
            # DEPL-aRepatriatedFork-1 S4. A `when_selected` member naming no entry never matches a
            # selection, so the stand-down its author meant never happens and nothing says so.
            # ONE refusal site for every malformed shape, so the one arm that stages a typo reaches it.
            # DEPL-aRepatriatedFork-13 S5. `when_owned` is the second trigger, and its members are
            # sources relative to this entry's home that a rule ships as `engine`; a member naming
            # anything else could never be `adopter-owned` at a target, so it would never stand down.
            if "stands_down" in h:
                sd = h["stands_down"] if isinstance(h["stands_down"], dict) else {}
                ws, wo = sd.get("when_selected", []), sd.get("when_owned", [])
                _home = (d.get("home") or "").rstrip("/")
                _eng = {x["src"] for x in resolve_entry(root, d, canonical_ctx(eid))["survivors"]
                        if x["role"] == "engine" and x["src"]}
                stray = ([str(m) for m in ws if m not in descs] if isinstance(ws, list) else []) + (
                    [str(m) for m in wo if f"{_home}/{m}" not in _eng] if isinstance(wo, list) else [])
                if (not isinstance(ws, list) or not isinstance(wo, list) or not (ws or wo) or stray
                        or not str(sd.get("why", "")).strip()):
                    r.fail(f"entry '{eid}' hole '{hid}' stands_down needs a non-empty "
                           f"when_selected of registry entry ids or when_owned of engine sources, "
                           f"and a why; non-entries named: {', '.join(stray) or 'none'}")

        # ---- DEPL-aRepatriatedFork-13 S3. A `[[contract]]` names an engine source, and every clause
        # ---- cites a TRACKED consumer: a clause nothing calls reports a false gap forever. A contract
        # ---- with no clause would print `0/0 hold`, which reads as a pass and measured nothing.
        _eng_c = {x["src"] for x in resolve_entry(root, d, canonical_ctx(eid))["survivors"]
                  if x["role"] == "engine" and x["src"]} if d.get("contract") else set()
        _home_c = (d.get("home") or "").rstrip("/")
        _trk_c = set(tracked(root)) if d.get("contract") else set()
        for c in d.get("contract", []):
            cid = c.get("id") or "<unnamed>"
            cl = c.get("clause") if isinstance(c.get("clause"), list) else []
            bad = [] if f"{_home_c}/{c.get('source')}" in _eng_c else [
                f"source '{c.get('source')}' is not an engine source of this entry"]
            bad += [] if cl else ["it has zero clauses"]
            for k in cl:
                probe, imps = k.get("probe"), k.get("imports")
                if (probe is None) == (imps is None):
                    bad.append("a clause carries neither or both of `probe` and `imports`")
                elif probe is not None and not (isinstance(probe, list) and "{own}" in probe
                                                and isinstance(k.get("expect"), str)):
                    bad.append(f"probe {probe!r} needs an `{{own}}` argument and an `expect`")
                elif imps is not None and not (isinstance(imps, list) and imps):
                    bad.append("an `imports` clause names no module attribute")
                cons = resolve_consumer_paths(descs, eid, k.get("consumer"))
                try:
                    re.compile(k.get("expect") or "")
                except re.error as e:
                    bad.append(f"expect {k.get('expect')!r} is not a regex: {e}")
                if not cons or any(x not in _trk_c for x in cons):
                    bad.append(f"consumer {', '.join(x for x in cons if x not in _trk_c) or '(none)'}"
                               f" is not a tracked gov file")
            if bad:
                r.fail(f"entry '{eid}' contract '{cid}': " + "; ".join(bad))
            else:
                r.note(f"contract {cid} ({eid}:{c.get('source')}): {len(cl)} clause(s)")

    # ---- 6b (DEPL-aHalvedInstall-2): EVERY HOLE PROBE IS RUN ON AN EMPTY TREE, AND MUST NOT PASS THERE.
    #          A probe written as a refutation -- `! grep <bad value> <file>` -- exits 0 when the file
    #          or the key is not there at all, so it reports DISCHARGED for exactly the target it was
    #          written to catch. Two shipped holes had that shape, `keepalive-tool-names` and
    #          `playbook-placeholders`, and the first let an adopter with no RESUME_SCHEDULE pair at all
    #          through until its render refused. The class is any shape that passes on absence -- a
    #          negated grep, an `|| true`, a loop over an empty glob -- so the arm RUNS each probe
    #          rather than reading its text: an empty directory holds nothing to be discharged, and a
    #          probe that exits 0 there has no liveness.
    #
    #          Tokens resolve through `canonical_ctx`, all of them relative, and a token that context
    #          lacks -- a target answer such as `{playbook_path}` -- resolves to its own name, which
    #          names nothing in an empty directory. WHAT THIS DOES NOT CHECK: that a probe goes red on
    #          the specific bad value its hole names, only that it does not go green on nothing; and a
    #          probe that cannot LAUNCH is counted apart and never refused, because it did not report
    #          discharged. There is no waiver: no hole whose honest answer is "discharged when absent"
    #          exists to write one for.
    _vac_ran = _vac_bad = _vac_nolaunch = 0
    for eid, (d, _dpath) in sorted(descs.items()):
        for h in d.get("hole", []):
            _cmd = (h.get("discharge") or {}).get("command")
            if not isinstance(_cmd, list) or not _cmd:
                continue
            _ctx6 = dict(canonical_ctx(eid))
            _argv6 = []
            for _a in _cmd:
                _s6, _miss6 = resolve_tokens(str(_a), _ctx6)
                if _miss6:
                    _s6, _ = resolve_tokens(str(_a), {**_ctx6, **{m: m for m in _miss6}})
                _argv6.append(_s6)
            _rc6 = run_probe_in_empty_dir(_argv6)
            if _rc6 is None:
                _vac_nolaunch += 1
                continue
            _vac_ran += 1
            if _rc6 == 0:
                _vac_bad += 1
                r.fail(f"entry '{eid}' hole '{h.get('id')}': its discharge probe exits 0 in an EMPTY "
                       f"directory, so it reports the hole discharged where there is nothing to "
                       f"discharge it — assert the subject is PRESENT before refuting a bad value in "
                       f"it: {' '.join(str(x) for x in _cmd)[:240]}")
    r.note(f"hole probes on an empty tree: {_vac_ran} ran, {_vac_bad} exited 0, "
           f"{_vac_nolaunch} could not launch")
    # ---- 6c (TOOL-aWindowedPass-4): A `[[generated]]` ROW NAMES A GENERATOR THE KIT SHIPS AND A PATH
    #          THE UNATTENDED KIT CAN RESOLVE. The unattended kit reads these rows in a target to tell a
    #          hook-forced regeneration from a pass's own write; a row naming a generator that is not in
    #          the kit, or a path token its shell reader does not resolve, is a declaration nothing can
    #          honour, and the reader skips it with a stderr line nobody reads on a green bar. WHAT THIS
    #          DOES NOT CHECK: that the generator really writes the path, or that a `when` row's conf key
    #          exists in its kit.
    #          The path is graded AS THE READER RESOLVES IT (closing review r1, M9): the three tokens are
    #          removed and any brace left is a row the reader skips, whatever its case or balance. A
    #          `when` is `<conf file>:<KEY>=<value>` or `exists:<path>`, the two shapes the readers
    #          evaluate (TOOL-dWitnessedBar-54 S2).
    #          AND THE ROWS THEMSELVES ARE THE ONES THE SHELL READER SEES (closing review r2, M2). The reader
    #          is a column-0, double-quote-only awk in `resolve_generated_indexes`; a single-quoted or
    #          indented value parses in tomllib and is mangled or dropped there, so its rows - ported line
    #          for line below - must equal tomllib's, or the row is graded on values no reader uses.
    def _read_shell_generated_rows(text):
        rows, on, cur = [], False, None

        def _read_quoted_value(s):
            s = re.sub(r'^[^=]*=[ \t]*"', "", s, count=1)
            return re.sub(r'".*$', "", s, count=1)
        for line in text.split("\n"):
            line = line[:-1] if line.endswith("\r") else line
            if re.match(r"^\[\[generated\]\][ \t]*$", line) or line.startswith("["):
                if on and cur["p"]:
                    rows.append((cur["p"], cur["g"], cur["w"]))
                on = bool(re.match(r"^\[\[generated\]\][ \t]*$", line))
                cur = {"p": "", "g": "", "w": ""}
                continue
            for key, k in (("path", "p"), ("generator", "g"), ("when", "w")):
                if on and re.match(rf"^{key}[ \t]*=", line):
                    cur[k] = _read_quoted_value(line)
        if on and cur["p"]:
            rows.append((cur["p"], cur["g"], cur["w"]))
        return rows
    _gen_tokens = {"memory_root", "map_root", "kit"}
    # An `exists:<path>` when (TOOL-dWitnessedBar-54 S2) is graded by run-gates' `regen.py`, the reader
    # that runs it: its path is admitted when `regen.resolve_argv` leaves no token in it, so the three
    # readers share regen's TOKENS rather than a third list. No regen to load refuses every such row.
    # Imported HERE: the function-local import further down makes `importlib` local to all of it.
    import importlib.util
    _rg_home = (descs.get("run-gates", ({}, ""))[0].get("home") or "").rstrip("/")
    _rg_spec = importlib.util.spec_from_file_location("gov_regen", str(root / _rg_home / "regen.py")) \
        if _rg_home and (root / _rg_home / "regen.py").is_file() else None
    _regen = importlib.util.module_from_spec(_rg_spec) if _rg_spec and _rg_spec.loader else None
    if _regen is not None:
        _rg_spec.loader.exec_module(_regen)

    # A resolved path is graded by govkit's one containment rule, `derive_contained_rel`, which folds
    # every `\` to `/` and refuses a `.`, `..` or `../` climb, a rooted, UNC or drive-absolute path and a
    # colon anywhere, with unit 62 S22's `..`-segment refusal kept on the folded path
    # (TOOL-dWitnessedBar-63 S10): regen's `check_when` and the shell reader apply the same rule.
    # The other Python spelling admits `1:x`: <prefix>/memory-tree/gen_build_index.py's `--asks --path` check,
    # memory-tree's `read_asks_args`, whose `^[A-Za-z]:` tests the first character alone. It is not imported,
    # because kits are copy-installed. This rule refuses a colon anywhere, as unit 65 S1's table and
    # lib-unattended's `*:*` do, so it refuses `1:x` (TOOL-dWitnessedBar-67 S15).
    def _check_exists_refused(w):
        if _regen is None or not w:
            return True
        try:
            rel = _regen.resolve_argv([w], {t: "x" for t in _regen.TOKENS}, "when")[0]
        except _regen.Refusal:
            return True
        return upgrade_steps.derive_contained_rel(rel) is None or ".." in rel.replace("\\", "/").split("/")
    _n_gen = 0
    for eid, (d, _dpath) in sorted(descs.items()):
        _gtoml = [(str(_r.get("path") or ""), str(_r.get("generator") or ""), str(_r.get("when") or ""))
                  for _r in d.get("generated", []) or [] if _r.get("path")]
        _gshell = _read_shell_generated_rows((root / _dpath).read_text(encoding="utf-8")) if _gtoml else []
        if _gtoml != _gshell:
            r.fail(f"entry '{eid}' [[generated]] rows read by the unattended kit's shell reader differ from "
                   f"tomllib's - write each key at column 0 as a double-quoted string: shell {_gshell} "
                   f"vs tomllib {_gtoml}")
        for _gr in d.get("generated", []) or []:
            _n_gen += 1
            _gp, _gg = str(_gr.get("path") or ""), str(_gr.get("generator") or "")
            _gleft = re.sub(r"\{(memory_root|map_root|kit)\}", "", _gp)
            _gw = _gr.get("when")
            _gwbad = _gw is not None and (
                _check_exists_refused(str(_gw)[len("exists:"):]) if str(_gw).startswith("exists:")
                else not re.fullmatch(r"[^:\s]+:[A-Z_][A-Z0-9_]*=\S+", str(_gw)))
            _gsrc = (root / _dpath).parent / _gg if _gg else None
            if not _gp or not _gg or "{" in _gleft or "}" in _gleft or _gwbad \
                    or not (_gsrc and _gsrc.is_file()) or not str(_gr.get("why") or "").strip():
                r.fail(f"entry '{eid}' [[generated]] row {_gp or '(no path)'}: needs a path whose only "
                       f"tokens are {sorted(_gen_tokens)} (left after them: '{_gleft}'), a generator "
                       f"file beside the descriptor (got '{_gg}'), a when shaped <conf>:<KEY>=<value> "
                       f"or exists:<path>, its path non-empty, repo-relative with no '..' segment and "
                       f"with no token outside run-gates' "
                       f"regen.TOKENS{'' if _regen is not None else ' (no regen.py to read them from)'}, "
                       f"if any (got {_gw!r}), and a why")
    r.note(f"generated outputs: {_n_gen} [[generated]] row(s) declared across the descriptors")

    # ---- 7: a requires_if condition names keys that resolve in the named kit's config lists, and
    #         names a kit that is a registry entry. PLAIN `requires` gets the same name arm, because
    #         check 7 is already the single place a dependency edge's kit NAME is graded and splitting
    #         `requires` into its own number would put one class in two places. A typo in a plain
    #         `requires` named nothing and redded nothing until this arm existed: the edge is dropped
    #         by `derive_install_order`'s `if d in want` before it can constrain anything, which is
    #         how it was found rather than reported.
    key_lists = ("required_keys_gate", "required_keys_render", "optional_keys", "conditional_keys")
    for eid, (d, _dpath) in descs.items():
        for dep in d.get("requires") or []:
            if dep not in descs:
                r.fail(f"entry '{eid}' requires '{dep}', which is not a registry entry — the edge "
                       f"then orders nothing and reds nothing. Fix the id, or add the entry")
        for edge in d.get("requires_if", []):
            other = edge.get("kit")
            if other and other not in descs:
                r.fail(f"entry '{eid}' requires_if names '{other}', which is not a registry entry")
            declared: set[str] = set()
            cfg = d.get("config", {})
            for kl in key_lists:
                declared.update(cfg.get(kl, []))
            for k in edge.get("when_any_key_set", []):
                if k not in declared:
                    r.fail(f"entry '{eid}' requires_if names condition key '{k}', which appears in "
                           f"none of its own config key lists — selfcheck then has no key to resolve")

    # ---- 7b: the selections are DERIVED, and every default-set member is a real entry. `--all` is
    #          computed from the registry rather than listed anywhere, so an entry cannot exist that
    #          no selection reaches — the state the unattended kit was found in.
    derived_all = all_kits(descs)
    for k in default_kits(reg):
        if k not in descs:
            r.fail(f"the default set names '{k}', which is not a registry entry")
    # PLAY-dOrderedCharter-31 S11: the default set is closed under `requires`, read through the one
    # predicate `plan` and `apply` share with no receipt, so a default install never meets an UNMET line.
    for eid, dep in derive_unsatisfied_requires([k for k in default_kits(reg) if k in descs], descs, None):
        r.fail(f"the default set holds '{eid}', which requires '{dep}', and does not hold '{dep}'")
    unreachable = [e for e in descs if e not in derived_all
                   and descs[e][0].get("selectable") != "conditional"]
    for e in unreachable:
        r.fail(f"entry '{e}' is reached by no selection and is not marked conditional")

    # ---- 7d (TOOL-aHonedRuleset-8 S4): a conditional mark must carry a REASON a machine can grade.
    #      `why_conditional` was free text NOTHING read: three descriptors carried it, no code path
    #      and no gate looked at it. The one entry whose stated reason failed measurement was the one
    #      that omitted the field entirely. This copies registry.toml's `[[exempt]]` discipline --
    #      an empty reason is "an omission wearing a label" -- to the other escape hatch.
    for e in sorted(descs):
        d0 = descs[e][0]
        if d0.get("selectable") == "conditional" and not str(d0.get("why_conditional", "")).strip():
            r.fail(f"entry '{e}' is marked conditional and carries no why_conditional — a conditional "
                   f"mark without a stated reason is an omission wearing a label, and this is the one "
                   f"field that would have caught a mark whose argument had stopped being true")

    # ---- 7e (TOOL-aHonedRuleset-8 S5): an entry whose `requires` names a default-set member must be
    #      reachable by SOME declared selection. The quantifier is deliberate and was measured: read
    #      as "default-reachable" the arm demands drift-audit, playbook-render and unattended join the
    #      default set, which is the wrong arm; read as "reachable by some selection" the violating
    #      set is exactly the entry this unit fixes. It sits BESIDE 7b, never modifying it -- 7b's
    #      conditional escape is correct for the four entries that earn it, and this asks a different
    #      question: not "is it reachable" but "is a DEPENDENT of the default set reachable at all".
    _reachable = set(default_kits(reg)) | set(all_kits(descs))
    for e in sorted(descs):
        needs = descs[e][0].get("requires") or []
        if any(dep in default_kits(reg) for dep in needs) and e not in _reachable:
            r.fail(f"entry '{e}' requires a default-set member but is reached by no declared "
                   f"selection, so the dependency is documented and the entry ships to nobody")

    # ---- 7c: every guard pathspec in gov's OWN manifest falls into exactly ONE declared class.
    #          A class table that does not partition its input is how the emitter gets a rule for the
    #          majority and no rule for the rest — which is what happened when the hooks directory
    #          and the kickoff tree were classed "cannot exist in a target" while the same revision
    #          deployed both.
    #
    #          THE SIXTH CLASS, `root-conf` (TOOL-dDerivedDocket-21 S4). The five prefix classes gave
    #          a root file no home, so a guard could not name the conf its own leg reads and a
    #          conf-only commit skipped that leg: struck twice for `.lexicon.conf`, and the leg
    #          TOOL-aWalkedCorpus-5 was filed on. Its population is DERIVED from the descriptors, so
    #          a root file no kit declares as its conf still falls into none and still reds here.
    #          THE SEVENTH, `root-shipped` (PLAY-dOrderedCharter-80 S3): a root file a `root_relative`
    #          rule ships, the charter template since PLAY-dOrderedCharter-34, which a leg guards
    #          without its being any kit's conf. Derived too, and kept apart from `root-conf`, since
    #          a conf a leg reads and a file a kit ships are two facts.
    root_confs = derive_root_confs(descs)
    root_shipped = derive_root_shipped(descs)
    legs_path = resolve_tool_path(root, "gate-legs.json")
    _legs_rel = legs_path.relative_to(root).as_posix()  # named in the messages below, never typed
    if legs_path.is_file():
        _tr = derive_tool_root(root)
        kit_dirs = {f"{_tr}/{e}/" if _tr else f"{e}/" for e in descs} | ({f"{_tr}/"} if _tr else set())
        exempt_prefixes = {x.get("path", "").rstrip("/") + "/" for x in exempts if x.get("path")}
        verbatim = (".githooks/", ".claude/")
        renamed = ("skills/session-kickoff/",)
        for leg in json.loads(legs_path.read_text(encoding="utf-8")):
            for g in leg.get("guard", []) or []:
                g = resolve_prefix_token(g, _tr)  # TOOL-aRepatriatedFork-29 §8 F1: the manifest's token
                classes = []
                if g.startswith("memory/"):
                    classes.append("memory-root-relative")
                if any(g.startswith(v) for v in verbatim):
                    classes.append("verbatim-repo-root")
                if any(g.startswith(v) for v in renamed):
                    classes.append("renamed")
                if any(g == p.rstrip("/") or g.startswith(p) for p in exempt_prefixes):
                    classes.append("exempt")
                if any(g == k or g.startswith(k) for k in kit_dirs) and "exempt" not in classes:
                    classes.append("kit-relative")
                if g in root_confs:
                    classes.append("root-conf")
                if g in root_shipped:
                    classes.append("root-shipped")
                if len(classes) != 1:
                    r.fail(f"guard pathspec '{g}' (leg '{leg.get('name')}') falls into "
                           f"{len(classes)} declared classes {classes or '[]'}, not exactly one — "
                           f"a taxonomy that does not partition its own input gives the emitter no "
                           f"rule for the remainder")

    # ---- 7c2: A GUARDED BAR LEG WHOSE ARGV READS A DECLARED ROOT CONF NAMES IT IN ITS GUARD.
    #           TOOL-dDerivedDocket-21 S5.
    #
    #           A guard scopes a run, so a checker that reads `.lexicon.conf` while guarded on `tools/`
    #           SKIPS on the one commit shape that moves its verdict without touching code: a conf-only
    #           pin raise. 7c's `root-conf` class made the fix expressible; this makes it binding.
    #
    #           THE POPULATION IS THE RUNNER'S OWN: a non-empty guard and NOT held, where
    #           `run-gates.sh` holds a leg when `subject == kit OR chunk == selftests`. A held leg runs
    #           only under GATE_SELFTESTS=1, and the Definition-of-Done form of that run also sets
    #           GATE_FULL=1, which bypasses every guard.
    #
    #           WHAT THIS DOES NOT CHECK, because a green row reads as more than it is. It reads the
    #           BYTES of each argv element git tracks, and a mention anywhere counts — a comment, a
    #           fixture write — which costs one re-run on a conf-only diff and never hides a red. It
    #           does NOT see a conf reached through an import, a sourced library or a name composed
    #           at run time: those print as NEAR-MISS notes and never red, since a transitive rule
    #           would red on every shared library a conf name passes through. It does not grade held
    #           legs, and it does not compare a descriptor's guard with the manifest's
    #           (TOOL-aPacedTurnstile-12 records that nothing does).
    if legs_path.is_file():
        tracked_set = set(tracked(root))
        graded = readers = 0
        for leg in json.loads(legs_path.read_text(encoding="utf-8")):
            guard = [g for g in (leg.get("guard") or []) if g]
            # The KIT hold, `derive_hold_source`'s `kit` word, restated and kept: govkit cannot import the
            # run-gates kit, and a selection-held leg is still guarded in the manifest, so it is graded
            # here as the row it is (TOOL-dWitnessedBar-51 S21).
            if not guard or leg.get("subject") == "kit" or leg.get("chunk") == "selftests":
                continue
            graded += 1
            nm = leg.get("name")
            argv_files = [a for a in (leg.get("argv") or [])
                          if isinstance(a, str) and a in tracked_set]
            named: set[str] = set()
            for rel in argv_files:
                try:
                    txt = (root / rel).read_text(encoding="utf-8", errors="replace")
                except OSError:
                    continue
                for conf in sorted(root_confs - named):
                    if conf not in txt:
                        continue
                    named.add(conf)
                    if conf not in guard:
                        r.fail(f"leg '{nm}' reads root conf {conf} (argv file {rel}) and its guard "
                               f"does not name it — a commit touching only {conf} then skips the "
                               f"leg whose verdict it moves. Add {conf} to that leg's guard in "
                               f"{_legs_rel}, and in the descriptor row that declares it")
            if named:
                readers += 1
            reach: dict[str, set[str]] = {}
            for rel in argv_files:
                for nb in scan_argv_neighbours(root, rel, tracked_set):
                    try:
                        ntxt = (root / nb).read_text(encoding="utf-8", errors="replace")
                    except OSError:
                        continue
                    for conf in root_confs - set(guard) - named:
                        if conf in ntxt:
                            reach.setdefault(conf, set()).add(nb)
            for conf in sorted(reach):
                r.note(f"near-miss: leg '{nm}' may read root conf {conf} through "
                       f"{', '.join(sorted(reach[conf]))} (not graded)")
        r.note(f"guarded bar legs graded {graded} · root-conf readers {readers}")
        # LIVENESS. A zero with confs to protect reads exactly like a corpus with nothing to fix. A
        # zero with NO declared conf is true — a tree with nothing this check could ever grade — and
        # a refusal there would red every fixture that is not about this check.
        if graded == 0 and root_confs:
            r.fail(f"check 7c2 graded ZERO guarded bar legs in {_legs_rel} while the "
                   f"registry declares {len(root_confs)} root conf(s) — a probe that grades nothing "
                   f"reads exactly like a corpus with nothing to fix. Either the manifest's "
                   f"`guard`, `subject` or `chunk` keys moved, or no bar leg carries a guard any "
                   f"more; say which")

    # ---- 7d: `mutates_index` is DERIVED, never trusted as a declared value. A `git add` string
    #          inside an `echo` is not a staging call, and mistaking one for the other is how this
    #          unit's own spec published a measured claim that was three times the truth.
    for eid, (d, _dpath) in descs.items():
        adopt = d.get("adopt") or {}
        declared = adopt.get("mutates_index")
        if declared is None:
            continue
        argv = adopt.get("argv") or []
        script = next((a for a in argv if a.endswith(".sh")), None)
        if not script:
            continue
        home = (d.get("home") or "").rstrip("/")
        cand = root / (f"{home}/{pathlib.PurePosixPath(script).name}" if home
                       else pathlib.PurePosixPath(script).name)
        if not cand.is_file():
            continue
        actual = any(re.match(r"^[ \t]*git add ", ln)
                     for ln in cand.read_text(encoding="utf-8", errors="replace").splitlines())
        if bool(declared) != actual:
            r.fail(f"entry '{eid}' declares mutates_index = {str(declared).lower()} but its adopter "
                   f"{'does' if actual else 'does not'} execute `git add` — the declared value is "
                   f"not the measured one")

    # ---- 7e: the step-id vocabulary is a TUPLE, and `step()` is its only printer. Deriving the
    #          ordinal from the tuple is what makes the ordering criterion an assertion about order
    #          rather than about a substring; a hand-numbered print would drift from the tuple the
    #          first time a step was inserted.
    for i, name in enumerate(STEPS):
        if not name.isupper() or not name.isalpha():
            r.fail(f"step id '{name}' is not an upper-case word — the vocabulary is compared by "
                   f"exact string and a decorated id cannot be matched")
    if len(set(STEPS)) != len(STEPS):
        r.fail("the step-id tuple repeats an id, so an ordinal does not identify a step")

    # ---- 7f: PRECEDENCE, both halves, over gov's own descriptors.
    #          The census is a NOTE: an overlap is legal and is how a carve-out is spelled. What
    #          FAILS is a source a carve-out excluded that is nonetheless written — A1 as a predicate.
    later_wins = carves = carves_that_change = 0
    for eid, (d, _dpath) in descs.items():
        try:
            res = resolve_entry(root, d, canonical_ctx(eid))
        except Refusal as e:
            r.fail(f"entry '{eid}' does not resolve: {e}")
            continue
        later_wins += len(res["census"])
        carves += len(res["carved"])
        written_srcs = {w["src"] for w in res["writes"].values() if w["src"]}
        for s in sorted(res["carved"] & written_srcs):
            r.fail(f"entry '{eid}' carves out '{s}' as project-owned and writes it anyway — gov "
                   f"must supply no bytes for a carved source, and this is the shape that landed "
                   f"gov's own filled extractors in a target")
        # Does the carve-out change any WRITE, or is it redundant with destination last-wins? Both
        # figures are reported, and a zero on the second does NOT red. Measured on gov at 0dfc56ffa
        # (2026-08-16) it WAS zero: both shipped carve-outs sat in front of a seed rule that already
        # won the same destination. Reporting only the first figure would hide that; reddening on the second would
        # red a true state, which is how a gate teaches its operator to waive it.
        if res["carved"]:
            bare = dict(d, files=[x for x in d.get("files", [])
                                  if x.get("role") != "project-owned"])
            try:
                alt = resolve_entry(root, bare, canonical_ctx(eid))
            except Refusal:
                continue
            a = {k: (v["src"], v["role"]) for k, v in res["writes"].items()}
            b = {k: (v["src"], v["role"]) for k, v in alt["writes"].items()}
            if a != b:
                carves_that_change += 1
    r.note(f"precedence: {later_wins} destination(s) won by a later rule than the first match · "
           f"{carves} carve-out source(s) declared, of which {carves_that_change} change a write")

    # ---- 7g: `update`'s dispatch is COMPLETE over BOTH enumerations. Two arms, because the role arm
    #          structurally cannot see a missing GRID cell — which is how the grid shipped with no
    #          answer for a file deleted on both sides, and the verdict routed to a restore of a blob
    #          that does not exist. A refusal counts as a row; silence does not.
    for _gap in derive_dispatch_gaps(UPDATE_ROLE, UNLANDED_REASON, LANDABLE_ROLES, VERDICT_GRID):
        r.fail(_gap)
    # DEPL-cMendedVintage-24 S6. AND THE DECLARED WRITING SET IS A SUBSET OF WHAT THAT TABLE MAPS TO.
    # Two preconditions and `update`'s closing tally all take their population from this set; a
    # member misspelled here matches no row, empties all three populations at once, and every one of
    # them reports a clean run. A member that no role maps to is either that typo or a disposition
    # somebody removed, and both are states to red on rather than to grade nothing under.
    for _wd in WRITING_DISPOSITIONS:
        if _wd not in set(UPDATE_ROLE.values()):
            r.fail(f"the declared writing set names disposition '{_wd}', which `update`'s dispatch "
                   f"maps no role to — so it selects nothing, and the guards reading that set grade "
                   f"an empty population while reporting a clean run")
    # DEPL-cMendedVintage-27 S4. THE SAME ASSERTION OVER THE SECOND SET, written out rather than
    # folded into the loop above, because the consequence of a typo differs and a shared message
    # would name neither. Here an unmatched member does not empty a graded population: it empties the
    # role-move branch's exception, so every moved row stands back again, the reconciliation this
    # unit restored is gone, and the run that lost it reports exactly as clean as one that kept it.
    for _kwd in KIT_WRITING_DISPOSITIONS:
        if _kwd not in set(UPDATE_ROLE.values()):
            r.fail(f"the declared kit-writing set names disposition '{_kwd}', which `update`'s "
                   f"dispatch maps no role to — so no role move can match it, every moved row "
                   f"stands back again, and a kit's own regenerate overwrites those rows unnamed")

    # ---- 7i: DEPL-dCarriedReceipt-8 S4/AC5. THE NO-CLOBBER GUARANTEE, asserted STRUCTURALLY over
    #          the grid rather than behaviourally over the one row that exposed it. `differs` on the
    #          OURS axis means the target's index blob is not gov's blob at this row's `commit` — an
    #          adopter's edit, or a carried copy `-9` proves a rung for. A cell that routed such a
    #          row to a verdict in `RAW_WRITE_VERDICTS` would hand it to the arm that overwrites
    #          with gov's raw bytes, which is precisely the destruction `-8` closed. Both sets are
    #          READ from the module, so widening the write arm or repointing a cell reds HERE rather
    #          than shipping.
    #
    #          WHAT THIS DOES NOT CHECK, because a structural check reads as a semantic one.
    #          Not whether the delta predicate itself is right — that is `classify_row`'s
    #          `gov_oid` comparison, graded behaviourally. Not whether the merge branch stamps
    #          the right identity — S1, likewise behavioural. And nothing at all about the
    #          `absent` OURS row: a carried row the target DELETED reaches `missing`
    #          legitimately, and that cell is `-9` S11's rather than this arm's.
    for o, t, v in raw_write_cells(VERDICT_GRID):
        r.fail(f"the verdict grid maps (ours={o}, theirs={t}) to '{v}', which `update`'s write "
               f"loop RAW-WRITES with gov's bytes. An OURS axis of `differs` says the target holds "
               f"something gov did not ship, so that cell silently destroys it — the defect "
               f"DEPL-dCarriedReceipt-8 closed. A delta row routes to the three-way merge, always")

    # ---- 7h: THE LEG MANIFEST'S READ, and the purpose presence arm it still holds. Each leg is
    #          declared ONCE, as a descriptor's [[gate_leg]] row or a registry [[exempt_leg]] row,
    #          and <prefix>/run-gates/leg_factory.py renders the manifest from them; its `--conform`
    #          (the `gate-leg conformance` leg) grades the population both ways and every field, so
    #          no comparison of two spellings is left here (TOOL-dWitnessedBar-11 S7). The read stays
    #          because 7h2 and 7j4 below read `manifest`, `manifest_subject` and `manifest_chunk`.
    legs_path = resolve_tool_path(root, "gate-legs.json")
    if legs_path.is_file():
        _legs_json = json.loads(legs_path.read_text(encoding="utf-8"))
        manifest = {leg.get("name") for leg in _legs_json}
        manifest_subject = {leg.get("name"): leg.get("subject") for leg in _legs_json}
        # TOOL-aScouredKit-3. TWO fields decide whether a leg runs on an automatic bar, and
        # <prefix>/run-gates/run-gates.sh is the code that decides: it holds when
        # `subject == kit OR chunk == selftests`. Pinning and counting the subject alone left six
        # legs — both run-gates canaries among them, which the runner itself calls the bar's own
        # liveness assertion — held off every bar while this file reported them running.
        manifest_chunk = {leg.get("name"): leg.get("chunk") for leg in _legs_json}

        # ---- 7h: THE LEG'S PURPOSE PRESENCE (TOOL-dWitnessedBar-19 S5) and its `purposes:` note, read
        #          from the MANIFEST, so an [[exempt_leg]] leg is graded as a claimed one is. The shape
        #          and the uniqueness of a purpose are `leg_factory.py --conform`'s `purpose` arm
        #          (TOOL-dWitnessedBar-11 §8 F8); presence and this note stay here until
        #          TOOL-dWitnessedBar-51 S8 moves presence to `--conform`. PRESENCE admits no exception:
        #          the review that derived every purpose left no leg underived, so no pending population
        #          exists (TOOL-dWitnessedBar-19 S6), and a row with no purpose is a new leg that owes one.
        _purposes = 0
        for leg in _legs_json:
            if "purpose" not in leg:
                r.fail(f"gate leg '{leg.get('name')}' carries no `purpose` in <prefix>/gate-legs.json — "
                       f"the purpose presence arm: a leg must say what it is for")
                continue
            _purposes += 1
        # `pending` is the exception list's size, which is empty while no pending population exists.
        _purpose_pending: set[str] = set()
        r.note(f"purposes: {_purposes} declared · {len(_purpose_pending)} pending")

        # ---- 7h2: THE SUBJECT RATCHET. TOOL-dUnstalledConvoy-29.
        #
        # WHAT THIS DOES NOT CHECK, said here because a check named for subjects sitting green on a
        # bar reads to everybody who did not write it as evidence the subjects are RIGHT. It is not.
        # Deciding whether a leg belongs on the automatic bar means knowing what its failure MEANS,
        # which no predicate over a descriptor can see. This grades CHANGE and nothing else: a
        # subject cannot move without the move appearing in a diff somebody reviews. A green row here
        # is evidence that nobody flipped a value quietly, never that the value is correct.
        #
        # PINNED OVER THE MANIFEST, not over the descriptors. The leg factory's gate renders the
        # manifest from every declaration and reds a stale one (`leg_factory.py --conform`), so pinning
        # the manifest pins every descriptor leg transitively AND
        # covers the [[exempt_leg]] rows, which no descriptor claims and a descriptor-derived pin
        # would therefore leave free to move. The spec asked for the descriptors; this is the amended
        # answer and -29 rev-2 records why.
        pin_path = resolve_tool_path(root, GOVKIT_DIR.name, "subject-pins.tsv")
        pin_rel = pin_path.relative_to(root).as_posix()
        legs_rel = resolve_tool_path(root, "gate-legs.json").relative_to(root).as_posix()
        regen = f"python {pin_path.parent.relative_to(root).as_posix()}/govkit.py selfcheck --write"
        live = {nm: (manifest_subject.get(nm) or "repo") for nm in manifest if nm}
        live_chunk = {nm: (manifest_chunk.get(nm) or "") for nm in manifest if nm}
        bad_name = sorted(nm for nm in live if "\t" in nm)
        for nm in bad_name:
            r.fail(f"gate leg '{nm}' carries a TAB in its name, which is this pin file's field "
                   f"separator — a name that cannot be recorded cannot be ratcheted")
        body = "".join(f"{nm}\t{live[nm]}\t{live_chunk[nm]}\n"
                       for nm in sorted(live) if nm not in bad_name)
        header = (
            "# subject-pins.tsv — GENERATED. Regenerate with `python <prefix>/govkit/govkit.py "
            "selfcheck --write`.\n"
            "#\n"
            "# One row per gate leg in <prefix>/gate-legs.json: <name>\\t<subject>\\t<chunk>. TWO fields\n"
            "# decide whether a leg runs on an automatic bar, and <prefix>/run-gates/run-gates.sh is the\n"
            "# code that decides: it HOLDS a leg when `subject == kit` OR `chunk == selftests`, and\n"
            "# runs it otherwise. Both are pinned here, because pinning one left the other free to\n"
            "# take a leg off every bar with nothing in a diff to see (TOOL-aScouredKit-3).\n"
            "#\n"
            "# THIS FILE GRADES CHANGE, NOT CORRECTNESS. It exists so a subject cannot move without\n"
            "# the move appearing in a diff. Whether any given value is RIGHT is a review judgement\n"
            "# — the criterion is stated once, at the `subject` field declaration in\n"
            "# <prefix>/run-gates/run-gates.sh: ask what a FAILURE of the leg MEANS.\n")
        want = header + body
        if write:
            pin_path.parent.mkdir(parents=True, exist_ok=True)
            pin_path.write_text(want, encoding="utf-8", newline="\n")
            subprocess.run(["git", "-C", str(root), "add", "--", pin_rel],
                           capture_output=True, check=False)
            print(f"govkit selfcheck — wrote {len(live)} subject pin(s) to "
                  f"{pin_rel}")
        elif not pin_path.is_file():
            r.fail(f"{pin_rel} is missing — the subject ratchet has no pin to "
                   "compare against, so every leg could leave the automatic bar unobserved. "
                   f"Regenerate with `{regen}`")
        else:
            pinned: dict[str, str] = {}
            pinned_chunk: dict[str, str] = {}
            for ln in pin_path.read_text(encoding="utf-8").split("\n"):
                if not ln.strip() or ln.lstrip().startswith("#"):
                    continue
                nm, _tab, sv = ln.partition("\t")
                if not _tab:
                    r.fail(f"{pin_rel} has a row with no tab: {ln!r}")
                    continue
                # A pre-TOOL-aScouredKit-3 row carries two fields; the chunk half is then EMPTY,
                # which is also the legal value for a leg that declares no chunk. The two are
                # indistinguishable on purpose — a stale file reds on the SUBJECT rows it already
                # had, and `selfcheck --write` regenerates every row with both fields.
                sv, _tab2, cv = sv.partition("\t")
                pinned[nm] = sv.strip()
                pinned_chunk[nm] = cv.strip()
            for nm in sorted(set(live) - set(pinned)):
                r.fail(f"gate leg '{nm}' has no row in {pin_rel} — a NEW leg "
                       f"reds until its subject is on the record, because an unpinned leg is one "
                       f"whose side of the bar nobody chose. Regenerate with "
                       f"`{regen}`")
            for nm in sorted(set(pinned) - set(live)):
                r.fail(f"{pin_rel} pins '{nm}', which names no leg of "
                       f"{legs_rel} — a stale pin row is a pin for nothing, and it hides "
                       f"the next leg that arrives under that name")
            for nm in sorted(set(live) & set(pinned)):
                if live[nm] != pinned[nm]:
                    moved = ("OFF the automatic bar: it will run only under GATE_SELFTESTS=1"
                             if live[nm] == "kit" else
                             "ON to the automatic bar: it will run on every gate run")
                    r.fail(f"gate leg '{nm}' is subject '{live[nm]}' and pinned '{pinned[nm]}' — "
                           f"this moves the leg {moved}. If that is intended, move the pin in the "
                           f"SAME commit with `{regen}`; "
                           f"this check grades the CHANGE and never whether the value is right")
                if live_chunk[nm] != pinned_chunk[nm]:
                    moved = ("OFF the automatic bar: it will run only under GATE_SELFTESTS=1"
                             if live_chunk[nm] == "selftests" else
                             "ON to the automatic bar: it will run on every gate run"
                             if pinned_chunk[nm] == "selftests" else
                             "between chunks; its side of the bar is unchanged")
                    r.fail(f"gate leg '{nm}' is chunk '{live_chunk[nm] or '(none)'}' and pinned "
                           f"'{pinned_chunk[nm] or '(none)'}' — this moves the leg {moved}. If that "
                           f"is intended, move the pin in the SAME commit with "
                           f"`{regen}`; this check grades "
                           f"the CHANGE and never whether the value is right")
            # HELD is the RUNNER's predicate, not the subject alone — run-gates.sh holds on
            # `subject == kit OR chunk == selftests`. Counting subjects reported 40 where the bar
            # holds 46, and the six it missed included both run-gates canaries.
            r.note(f"subject pins: {len(pinned)} pinned · "
                   f"{sum(1 for nm in live if live[nm] == 'kit' or live_chunk[nm] == 'selftests')}"
                   f" held")

    # ---- 7h3: A REPO-LOCAL POLICY MAY NOT RIDE OUT IN A KIT'S PAYLOAD. TOOL-dUnstalledConvoy-28.
    #
    # `.githooks/pre-push` ships VERBATIM to every push-main adopter, so a `GATE_SELFTESTS`
    # assignment written into it is a choice every adopter inherits without making it — and it would
    # turn the kit self-tests back on for exactly the repositories TOOL-dUnstalledConvoy-26 exists to
    # spare, at exactly the boundary it was measured for. The mechanism may travel; the choice may
    # not. This is the assertion that keeps that true after everyone has forgotten why it was chosen.
    #
    # WHAT IT DOES NOT CHECK: whether the policy is the RIGHT one, or whether the file that carries
    # it is wired to anything. It answers one question — is a file that DECIDES this also a file a
    # kit COPIES — and the shipped set is derived through the same descriptors `apply` writes from,
    # never listed, because a second list of what a kit ships is the two-spellings class this build
    # has already paid for twice.
    #
    # THE PREDICATE IS A BARE ASSIGNMENT, deliberately: `GATE_SELFTESTS=1 bash ...` is an INVOCATION
    # and appears in docs, arms and refusal strings all over this tree, while a line that is nothing
    # but the assignment is a policy. Run over the tracked tree before wiring: 0 hits and 54
    # near-misses, none of them a policy. Records under the memory root are excluded — a decision
    # log quoting a policy line is not executing one.
    # TWO EVASIONS the first spelling admitted, both of them things a person writes without
    # thinking: a trailing comment (`export GATE_SELFTESTS=1  # gov only`) and the shell default
    # form (`: ${GATE_SELFTESTS:=1}`), which assigns exactly as hard as `=`. Re-run over the tracked
    # tree after widening: still one hit, still no invocation matched.
    # THE KEYS ARE `POLICY_KEYS`, compiled into one alternation (TOOL-dDerivedDocket-24 S14), so the
    # inherited-red age bound is caught in every spelling `GATE_SELFTESTS` is. Re-run over the tracked
    # tree after widening: one policy file, `.githooks/gate-env.sh`, and still no invocation matched. The first capture that matched names the key in the refusal.
    policy_re = build_policy_re()
    # THE SHIPPED SET, resolved the way `apply` resolves it. `claims` covers only 13 of 58 file
    # rules in this tree, so deriving from that key alone would have quantified over a third of the
    # payload and reported a confident zero over the rest — the could-not-fail shape, arriving as an
    # under-derived population rather than as a wrong predicate. `**` is expanded against the
    # entry's home exactly as check 7i expands it.
    _all_tracked = tracked(root)
    shipped_owner: dict[str, str] = {}
    for eid, (d, _dpath) in descs.items():
        _home = (d.get("home") or "").rstrip("/")
        for rule in d.get("files", []):
            _inc = rule.get("include")
            _srcs = _inc if isinstance(_inc, list) else ([_inc] if _inc else [])
            if any(s == "**" for s in _srcs) and _home:
                _paths = [f for f in _all_tracked if f.startswith(_home + "/")]
            else:
                _paths = rule_sources(d, rule)
            for _c in list(_paths) + [str(c) for c in (rule.get("claims") or [])]:
                shipped_owner.setdefault(_c, eid)
    policy_files = []
    policy_key: dict[str, str] = {}
    for f in _all_tracked:
        if not f or f.startswith("memory/") or f.endswith(".md"):
            continue
        try:
            txt = (root / f).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for ln in txt.split("\n"):
            _pm = policy_re.match(ln)
            if _pm:
                policy_files.append(f)
                policy_key[f] = _pm.group(1) or _pm.group(2)
                break
    for f in sorted(set(policy_files) & set(shipped_owner)):
        owner = shipped_owner[f]
        r.fail(f"'{f}' carries a bare {policy_key[f]} assignment AND is shipped by kit '{owner}' — "
               f"a repo-local gate policy written into a file a kit copies is a policy every adopter "
               f"inherits without choosing it. Move the assignment to a path no kit claims; the "
               f"mechanism that reads it may travel, the choice may not")
    r.note(f"gate policy: {len(policy_files)} file(s) assign a key of {' '.join(POLICY_KEYS)} · "
           f"{len(shipped_owner)} shipped path(s) derived from the descriptors")

    # ---- TOOL-aRepatriatedFork-18 S8. A SHIPPED GATE SHIPS ITS ARMS. The memory-tree kit's
    # ---- `check-arms.py` runs at every adopter and demands a positive assertion for every `fail`
    # ---- branch of every tracked gate, read from the gate's sibling `<stem>.test.sh`. A gate that
    # ---- lands without that sibling is therefore red at every adopter the day it arrives, and was,
    # ---- for four gates, until TOOL-aRepatriatedFork-18. The PREDICATE is check-arms' own
    # ---- `discover()`, imported from where the memory-tree descriptor says that kit lives, so this
    # ---- arm and the gate it protects cannot disagree about what a gate is. The population is every
    # ---- LANDABLE source, resolved the way `apply` resolves it. WHAT IT DOES NOT CHECK: that the
    # ---- suite ARMS anything — check-arms' own leg grades that, in gov and at the adopter.
    # ---- A gov whose memory-tree entry does not LAND check-arms.py (a scratch gov, or one with no
    # ---- memory-tree entry at all) ships no reader of a gate's arms, so there is nothing to grade:
    # ---- the arm stands down and SAYS so. Only a check-arms.py that ships and will not load reds.
    import importlib.util
    _mt = (descs.get("memory-tree", ({}, ""))[0].get("home") or "").rstrip("/")
    _arms_path = root / _mt / "check-arms.py"
    _landed: set[str] = set()
    if _mt and _arms_path.is_file():
        for eid, (d, _dpath) in descs.items():
            _landed |= {w["src"] for w in resolve_entry(root, d, canonical_ctx(eid))["writes"].values()
                        if w.get("src")}
    _sp = importlib.util.spec_from_file_location("gov_check_arms", str(_arms_path)) if _mt else None
    if f"{_mt}/check-arms.py" not in _landed:
        r.note("shipped-gate arms: stood down — no entry ships check-arms.py"
               + (f" from '{_mt}'" if _mt else " (no memory-tree entry)")
               + ", so no adopter reads a gate's sibling suite")
    elif _sp is None or _sp.loader is None:
        r.fail(f"shipped-gate arms: cannot load check-arms.py from the memory-tree entry's home "
               f"('{_mt}'), so no shipped gate's sibling suite can be graded — refusing rather than "
               f"reporting a confident zero over nothing")
    else:
        _arms = importlib.util.module_from_spec(_sp)
        _sp.loader.exec_module(_arms)
        _gates = [(g, t) for g, t in _arms.discover(str(root)) if g in _landed]
        for g, t in _gates:
            if t not in _landed:
                r.fail(f"shipped-gate arms: '{g}' ships and check-arms reads it as a gate, but its "
                       f"sibling suite '{t}' does not ship — every adopter's `gate-arms` leg reads "
                       f"that file for the gate's arms, so each of its `fail` branches arrives "
                       f"unarmed. Ship the suite as `engine` beside the gate (its LEG can stay "
                       f"withheld, as an [[exempt_leg]] row)")
        if not _gates:
            r.fail("shipped-gate arms: check-arms' predicate found NO shipped gate — a dead probe, "
                   "since the memory-tree kit ships at least its own hygiene gate")
        r.note(f"shipped-gate arms: {len(_gates)} shipped gate(s), each graded for a shipped sibling suite")

    # ---- DEPL-dCarriedReceipt-6 S4. THE GOV-SIDE ARM, and this is where the class is actually
    # ---- gated: `apply`'s bar catches the leg at ONE adopter's install, after the descriptor has
    # ---- already shipped; this catches it here, before any adopter can receive it.
    #
    # IT IS `silenced_legs` ITSELF NOW, pointed at a bare target — one predicate, not a second
    # spelling of its question. TOOL-aLeakedHandle-1's closing review, F1. The first cut compared
    # each argv element against `shipped_owner`, the gov-SOURCE map arm 7h3 builds, and SKIPPED any
    # element carrying a token other than `{prefix}` because the map could not resolve one. Measured
    # on this tree at the moment it failed: 20 argv elements graded, 113 skipped — every `{kit}` and
    # every `{memory_root}` path, which is nearly all of them — while its note printed a confident
    # `0 unshippable`. A leg naming `{memory_root}/project/…` sailed through it, shipped, and
    # withheld itself at every adopter with `apply` exiting 1. That is the could-not-fail shape
    # arriving as an under-derived population rather than as a wrong predicate.
    #
    # THE FIXTURE IS A BARE TARGET: a scratch directory holding nothing. A target that holds nothing
    # cannot supply a path by accident, so every argv element the predicate resolves must be
    # accounted for by some rule in some descriptor or it names nothing anywhere. Nothing is written
    # to it and nothing is read from it — `planned_writes` walks GOV's tree, and the directory is
    # only ever a resolution root. This resolves `{prefix}` by substitution rather than by the tail
    # match the source-keyed map needed: the question is now "does a rule PUT a file there", which
    # is the question `apply` asks, so the kickoff ratchet's `{prefix}/manifest-check.sh` — gov's
    # copy of which lives under `skills/session-kickoff/` — passes on its DESTINATION and needs no
    # special case.
    #
    # `have` IS EVERY RESOLVED PLAN DESTINATION AT EVERY KIND, and NOT the `write` set `cmd_plan`
    # passes. The difference is what makes this gateable: a leg naming a `project-owned` path is a
    # DELIBERATE withhold — `process-monitor` documents that mechanism in its own descriptor and
    # `drift-audit` copies it, both relying on `silenced_legs` to drop the leg with the file — and
    # failing on those would red a design. A leg naming a path NO rule resolves to at ANY role is
    # the defect. Measured before wiring: 3 hits, of which 2 were those withholds and 1 was F1.
    # DEPL-aRepatriatedFork-14 S4 REVERSED the first half: a withheld leg printed a `SILENT` row in
    # every adopter's `plan`, so arm 7j3 below now refuses a leg naming its OWN descriptor's
    # `project-owned` path, and such a leg moves to an `[[exempt_leg]]` row instead.
    #
    # WHAT THIS DOES NOT CHECK. Whether the file gov ships to that path is the RIGHT one, whether
    # the leg passes, or an argv element carrying an UNANSWERED intake token — this fixture answers
    # nothing on purpose, and `silenced_legs` leaves an unresolved element to the sibling refusal at
    # `apply`. It answers one question: does some rule put a file where this leg's argv looks.
    #
    # THE POPULATION IS EVERY REGISTRY ENTRY, and the first cut of THIS arm got that wrong in F1's
    # own direction — round 2, D2. It selected `all_kits(descs)`, which drops every entry marked
    # `selectable = "conditional"`: 21 of 26 graded while the note beside it counted argv over all
    # 26, so one output disagreed with itself. A conditional entry is excluded from `--all`, not
    # from installation — `resolve_selection`'s `kits` mode validates against `descs` — so
    # `apply --kits check-microformats` installs one and emits its legs, and the five dropped here
    # carried 9 legs and 20 argv elements ungraded. The count below is therefore summed over the
    # SELECTION the predicate visits and states that selection against the registry, so a narrower
    # population can never again be reported as the whole one.
    with tempfile.TemporaryDirectory() as _bare:
        _bare_t = pathlib.Path(_bare)
        _bare_deploy = {"gov_source": "local", "prefix": "tools"}
        _bare_sel = derive_install_order(sorted(descs), descs)
        # ITS OWN REPORT, discarded. A bare target answers no intake token, so `planned_writes`
        # legitimately refuses a destination for every kit that takes one; those are findings about
        # the FIXTURE and not about gov, and the rows carrying them are excluded from `have` below
        # by the same `missing` key.
        _bare_rows = planned_writes(root, _bare_t, _bare_deploy, descs, _bare_sel, Report())
        _bare_have = {x["dest"] for x in _bare_rows if not x["missing"]}
        # The `[[gate_leg]]` part of the population the cross-entry note below counts whole, by the
        # one walk both read (TOOL-dRedressedBar-17).
        _leg_argv = sum(1 for _t in scan_entry_argv(descs, _bare_sel, _bare_t, _bare_deploy,
                                                     ("[[gate_leg]]",)))
        _silent = silenced_legs(descs, _bare_sel, _bare_t, _bare_deploy, _bare_have)
        for _eid, _nm, _bad in sorted(_silent):
            r.fail(f"entry '{_eid}' declares gate leg '{_nm}' whose argv names "
                   f"{', '.join(_bad)}, which NO rule in any descriptor writes, seeds, orders or "
                   f"produces — so `apply` withholds the leg and exits 1 at every target selecting "
                   f"this kit, and the receipt records no coverage for it. Ship the file (a `seed` "
                   f"rule is how a leg's data file travels), or take the path from an intake answer "
                   f"the operator supplies")
        # ---- DEPL-cMendedVintage-9: NO PLANNED DESTINATION UNDER `{memory_root}/project/`.
        #
        # That directory is a CLOSED NAME SET at every target, and gov cannot widen it from here.
        # Check 3 of a target's `check-memory-hygiene.sh` admits a hardcoded whitelist plus whatever
        # that target declares in `PROJECT_REGISTRY_EXTRA`: the whitelist reaches them only on a
        # later `update --kits memory-tree`, and a FORKED checker takes it never. So a descriptor
        # landing a file there ships a RED gate to somebody else's repo, and this is the only place
        # gov can catch it — before anyone installs anything.
        #
        # THE PREFIX IS RESOLVED, per entry, through the SAME context that resolved the rows. A
        # literal `memory/project/` here would be a second spelling of a token the destinations were
        # already resolved with, and a target declaring its own `memory_root` would be graded
        # against gov's. THE DESTINATION IS THE FACT, never the descriptor's source text: a literal
        # `memory/project/…` in a `to`, and a destination assembled from two tokens, both land there
        # and neither is a grep hit for `{memory_root}/project`.
        #
        # GRADED OVER `_bare_rows` AND NOT `_bare_have`, which drops every `missing` row: a rule
        # whose destination needs an intake answer the bare fixture cannot supply still lands under
        # the reserved prefix at a real target, and grading the narrower set would leave exactly
        # those ungraded. The population is counted in the note below, because after
        # TOOL-cMendedVintage-2 the hit count is zero by design and a zero with no population beside
        # it is indistinguishable from a predicate that ran over nothing.
        #
        # WHAT THIS DOES NOT CHECK: any other reserved name set, whether the memory tree is even
        # adopted at the target, or whether the file gov would ship there is the right one.
        _reserved = {_e: resolve_tokens("{memory_root}/project/",
                                        target_context(_bare_t, _bare_deploy, _e, descs[_e][0]))[0]
                     for _e in _bare_sel}
        _dests = sorted({(x["kit"], x["dest"]) for x in _bare_rows})
        _reserved_hits = [(k, d) for k, d in _dests if d.startswith(_reserved[k])]
        for _eid, _dest in _reserved_hits:
            r.fail(f"entry '{_eid}' plans a file at '{_dest}', under the reserved "
                   f"'{_reserved[_eid]}' prefix. That directory is a closed NAME set at every "
                   f"target: check 3 of their `check-memory-hygiene.sh` admits a hardcoded "
                   f"whitelist plus whatever they declare in `PROJECT_REGISTRY_EXTRA`, and gov can "
                   f"widen neither from here — a target takes the whitelist only on a later "
                   f"`update --kits memory-tree`, and a forked checker takes it never. So this rule "
                   f"ships a RED memory-hygiene gate to every adopter selecting this kit. Land the "
                   f"file inside the entry's own home and point whatever reads it there")
        r.note(f"gate legs: {len(_bare_sel)} of {len(descs)} registry entries graded · "
               f"{_leg_argv} argv element(s) offered against a bare target · "
               f"{len(_silent)} naming a path no rule produces · "
               f"{len(_dests)} planned destination(s) graded against the reserved "
               f"`{{memory_root}}/project/` prefix, {len(_reserved_hits)} under it")

        # ---- TOOL-dRedressedBar-15: NO ARGV NAMES A FILE ONLY ANOTHER ENTRY SHIPS.
        #
        # Each entry's tokens resolve from its OWN `[kit.<eid>]` table, so an argv spelling
        # `{prefix}/<file>` for a file a SIBLING ships agrees with that sibling only while both
        # share one prefix. Measured: agent-cap's adopter was a copy of settings-merge's, and at
        # `[kit.agent-cap] prefix = "scripts"` it ran `scripts/settings-merge.py`, which nothing
        # installed, and python exited 2. A per-entry prefix on either side moves one half and not
        # the other. The remedy is `[adopt] via`, which `resolve_adopter_argv` resolves in the named
        # entry's context.
        #
        # TWO PARTS. The `via` rules, the first broken one per entry, and an entry breaking one is
        # left out of the join so the walk never meets an invalid `via`. Then the OWNERSHIP JOIN
        # over the four argv kinds the engine resolves through the declaring entry's own
        # `target_context`: `[adopt]` (joined to the SOURCE entry), `[check]` (`run_kit_check`),
        # `[[gate_leg]]` (`write_gate_legs`) and `[[regenerate]]` (`update`'s re-render). The walk
        # is `scan_entry_argv`, the one `silenced_legs` reads (TOOL-dRedressedBar-17), so every
        # element it yields is OFFERED, it is GRADED by `silenced_legs`' own rule, a resolved text
        # carrying `/` with nothing missing, and it is a HIT when some entry plans that path and the
        # source entry does not. Owners are the bare rows with nothing missing.
        #
        # THE FIRST AND SIXTH `via` RULES are TOOL-dRedressedBar-17's. A value that is not a
        # non-empty string read `names no registry entry`, a reason about the wrong thing. And an
        # entry carrying a `rendered`, `generated` or `merged` rule is read through its OWN declared
        # argv by `check_entry_producer` and by `apply`'s merged-rule guard, so beside `via` the
        # first would call it a non-producer and the second refuse a delegate CONFIGURE runs.
        #
        # WHAT THIS DOES NOT CHECK: an element whose resolved text carries no `/` (the gap
        # `silenced_legs` pins); an unresolved element, which is counted and not graded; `[[hole]]`
        # discharge commands; `[[outcome]]` probe paths; a path NO entry ships, which
        # `silenced_legs` grades for legs; whether the delegate's adopter succeeds; and a real
        # per-entry prefix, since the bare target has one, so the class shows here as ownership
        # rather than as a missing file.
        _xa_owners: dict[str, set[str]] = {}
        for _xa_row in _bare_rows:
            if not _xa_row["missing"]:
                _xa_owners.setdefault(_xa_row["dest"], set()).add(_xa_row["kit"])
        _xa_sel: list[str] = []
        for _xa_e in _bare_sel:
            _xa_d = descs[_xa_e][0]
            _xa_adopt = _xa_d.get("adopt") or {}
            if "via" in _xa_adopt:
                _xa_v = _xa_adopt.get("via")
                if not (isinstance(_xa_v, str) and _xa_v):
                    _xa_why = "is not a non-empty string"
                elif _xa_v not in descs:
                    _xa_why = "names no registry entry"
                elif _xa_v not in (_xa_d.get("requires") or []):
                    _xa_why = "is not in its requires, so that entry's script may not be installed"
                elif not ((descs[_xa_v][0].get("adopt") or {}).get("argv") or []):
                    _xa_why = "declares no [adopt] argv of its own"
                elif _xa_adopt.get("argv") or []:
                    _xa_why = "sits beside an [adopt] argv in the same table"
                elif any(_xa_rule.get("role", "engine") in ("rendered", "generated", "merged")
                         for _xa_rule in _xa_d.get("files", [])):
                    _xa_why = ("carries a rendered, generated or merged rule, which the producer "
                               "test and the merged-rule guard read through its own [adopt] argv")
                else:
                    _xa_why = ""
                if _xa_why:
                    r.fail(f"entry '{_xa_e}' declares [adopt] via = '{_xa_v}', which {_xa_why}")
                    continue
            _xa_sel.append(_xa_e)
        _xa_offered = _xa_graded = _xa_hits = 0
        for _xa_e, _xa_s, _xa_kind, _xa_nm, _xa_a, _xa_p, _xa_miss in scan_entry_argv(
                descs, _xa_sel, _bare_t, _bare_deploy,
                ("[adopt]", "[check]", "[[gate_leg]]", "[[regenerate]]")):
            _xa_offered += 1
            if _xa_miss or "/" not in _xa_p:
                continue
            _xa_graded += 1
            _xa_own = _xa_owners.get(_xa_p) or set()
            if not _xa_own or _xa_s in _xa_own:
                continue
            _xa_hits += 1
            _xa_o = ", ".join(sorted(_xa_own))
            _xa_label = f"gate leg '{_xa_nm}'" if _xa_kind == "[[gate_leg]]" else _xa_kind
            r.fail(f"entry '{_xa_e}': its {_xa_label} argv names '{_xa_p}', a file entry "
                   f"'{_xa_o}' ships and '{_xa_s}' does not. Each entry's tokens resolve "
                   f"from its own table, so a per-entry prefix on either moves one side and "
                   f"not the other. An adopter that runs another entry's script declares "
                   f"[adopt] via = \"{_xa_o}\"")
        r.note(f"cross-entry argv: {_xa_offered} argv element(s) offered by [adopt], "
               f"[check], [[gate_leg]] and [[regenerate]] across {len(_bare_sel)} entries, "
               f"{_xa_graded} graded, {_xa_hits} naming a file only another entry ships")
        if _xa_offered and not _xa_graded:
            r.fail(f"cross-entry argv: {_xa_offered} element(s) offered and none graded — every one "
                   f"carried an unresolved token or resolved with no `/`, so the predicate read "
                   f"nothing")

    # ---- 7i: per-file claim inside a NON-FLAT entry's home. Scoped deliberately: five `kind="flat"`
    #          entries declare `home = "tools"` as a source-resolution base, and quantifying over
    #          that home would red on every tracked file under it — hundreds — rather than on the one
    #          real exposure. A flat entry's home resolves sources; it is not an ownership boundary.
    exempt_paths_pre = {x.get("path") for x in exempts if x.get("path")}
    files_all = tracked(root)
    unclaimed_in_home = 0
    for eid, (d, _dpath) in descs.items():
        home = (d.get("home") or "").rstrip("/")
        if not home or d.get("kind") == "flat":
            continue
        named = set()
        for rule in d.get("files", []):
            inc = rule.get("include")
            srcs = inc if isinstance(inc, list) else ([inc] if inc else [])
            if any(s == "**" for s in srcs):
                named.update(f for f in files_all if f.startswith(home + "/"))
            else:
                named.update(rule_sources(d, rule))
        for f in files_all:
            if f.startswith(home + "/") and f not in named and f not in exempt_paths_pre:
                unclaimed_in_home += 1
                r.fail(f"entry '{eid}' has '{f}' under its home and no file rule claims it — a file "
                       f"added inside a kit whose includes are a literal list is otherwise invisible "
                       f"to the surface predicate, which is depth-1")
    r.note(f"per-file claim: {unclaimed_in_home} unclaimed file(s) under a non-flat home")

    # ---- 7j: `--check` WIRING PARITY, derived in BOTH directions like `mutates_index`. A shipped
    #          script that accepts the arm and is wired by no descriptor is a verifier nobody runs; a
    #          `[check].argv` naming a script with no such arm is a claim the engine cannot honour.
    #          The scan is scoped to the NAMED script, which is what excludes the false positives a
    #          repo-wide grep would collect.
    n_scanned = 0
    for eid, (d, _dpath) in descs.items():
        chk = d.get("check") or {}
        wired, declared_none = bool(chk.get("argv")), "none" in chk
        home = (d.get("home") or "").rstrip("/")

        # The population is every ADOPTER-shaped script this entry ships, not only the ones an argv
        # names — the two entries this arm exists for name their script in no argv at all, and an
        # argv-only scan cannot see them.
        cands: list[pathlib.Path] = []
        for av in ((d.get("adopt") or {}).get("argv") or [], chk.get("argv") or []):
            for a in av:
                if a.endswith(".sh"):
                    cands.append(root / (f"{home}/{pathlib.PurePosixPath(a).name}" if home
                                         else pathlib.PurePosixPath(a).name))
        for rule in d.get("files", []):
            for s in rule_sources(d, rule):
                if s.endswith(".sh") and not s.endswith(".test.sh"):
                    cands.append(root / s)

        for cand in dict.fromkeys(cands):
            if not cand.is_file():
                continue
            n_scanned += 1
            body = [ln for ln in cand.read_text(encoding="utf-8", errors="replace").splitlines()
                    if not ln.lstrip().startswith("#")]
            accepts = any("--check" in ln for ln in body)
            # A DECLARED absence is the legal escape, exactly as it is for a version constant: an
            # entry may say `[check] = { none = "<reason>" }` and may not say nothing.
            if accepts and not wired and not declared_none:
                r.fail(f"entry '{eid}': {cand.name} accepts `--check`, no `[check].argv` wires it, "
                       f"and no reason is declared — a verifier the kit ships and nothing runs")
            if wired and not accepts and cand.name in "".join(chk.get("argv") or []):
                r.fail(f"entry '{eid}': `[check].argv` names {cand.name}, which has no `--check` arm")
    r.note(f"check wiring: {n_scanned} shipped script(s) read")

    # ---- 7j2: DEPL-aRepatriatedFork-14 S3. EVERY ENTRY DECLARES `[check].argv` OR `[check].none`.
    #          `run_kit_check` already refuses the silence, but only at a target and only after the
    #          install, which is reporting a gov authoring defect to the one person who cannot fix
    #          it. Same predicate, lifted here. DOES NOT CHECK that the argv passes or the reason is
    #          true; 7j above grades the argv's wiring, and nothing can grade a reason.
    _no_check = sorted(eid for eid, (d, _p) in descs.items()
                       if not (d.get("check") or {}).get("argv") and "none" not in (d.get("check") or {}))
    for eid in _no_check:
        r.fail(f"entry '{eid}' declares neither `[check].argv` nor `[check] = {{ none = \"…\" }}` — "
               f"`govkit check` reds this at every target selecting it; declare the absence with a "
               f"reason")

    # ---- 7j3: DEPL-aRepatriatedFork-14 S4. NO `[[gate_leg]]` RUNS A PATH ITS OWN DESCRIPTOR
    #          WITHHOLDS. A `project-owned` rule means no target ever receives that file, so the leg
    #          is emitted nowhere and prints a `SILENT` row in every adopter's `plan`. The bare-target
    #          arm cannot see it, because it counts an `order` row as a produced file. A gov-only leg
    #          is an `[[exempt_leg]]` row in the registry. DOES NOT CHECK a path withheld by ANOTHER
    #          descriptor, or an argv element without a `/` (the `silenced_legs` predicate's own gap).
    _legs_graded = 0
    for eid, (d, _p) in sorted(descs.items()):
        _ctx = canonical_ctx(eid)
        _held = {p for x in resolve_entry(root, d, _ctx)["unlanded"] if x["role"] == "project-owned"
                 for p in (x["dest"], x["src"]) if p}
        for leg in d.get("gate_leg", []):
            _legs_graded += 1
            for a in leg.get("argv", []):
                s = resolve_tokens(a, _ctx)[0]
                if s in _held:
                    r.fail(f"entry '{eid}' gate leg '{leg.get('name')}' runs {s}, which its own "
                           f"`project-owned` rule withholds from every target — move the leg to an "
                           f"`[[exempt_leg]]` row in <prefix>/govkit/registry.toml")
    r.note(f"declared check: {len(descs)} entries, {len(_no_check)} silent · withheld-path legs: "
           f"{_legs_graded} descriptor leg(s) graded")

    # ---- 7j4: DEPL-aBenchedProbe-1. NO `[[gate_leg]]` IS HELD ON GOV'S BAR AND SHIPPED UNHELD.
    #          A leg is SELF-TEST-SHAPED when its manifest chunk is `selftests` or the basename of a
    #          resolved argv element matches `*.test.sh`, `test_*.py` or `*selftest*` (the bare
    #          `--selftest` flag included). It is EXEMPT when its chunk is present and is anything
    #          else: gov runs it on every bar, and subject-pins.tsv shows any move of that chunk in a
    #          diff. A shaped, non-exempt leg whose descriptor subject is not `kit` reaches every
    #          adopter's default bar while gov holds it. In today's tree every manifest row carries a
    #          chunk, so the filename clause reds only a row that LOST its chunk; the live predicate
    #          is `chunk == selftests AND subject != kit`. DOES NOT CHECK: legs outside
    #          `[[gate_leg]]` (the run-gates canary) or `[[exempt_leg]]` rows; whether gov's chunk is
    #          right; a self-test whose file name matches none of the globs or that runs indirectly,
    #          e.g. through `sh -c`; that an exempt leg is cheap.
    #          TWO STAND-DOWNS (DEPL-aBenchedProbe-3). An absent manifest is a note, not a refusal,
    #          because the leg factory's gate has rendered no leg here without one. The zero-graded and
    #          zero-shaped liveness reds bind only while the manifest holds at least one row in chunk
    #          `selftests`; with
    #          none, a zero is TRUE rather than a broken predicate (7c2's rule), and the note says the
    #          reds stood down. On gov's tree, 7h2's chunk pins red every `selftests` chunk that
    #          vanishes from the manifest, so the case this gives up is covered there.
    import fnmatch
    if not legs_path.is_file():
        r.note(f"7j4: {legs_path.relative_to(root).as_posix()} is absent, so no leg's chunk is known "
               f"and a held self-test cannot be told from an exempt check — nothing was graded")
    else:
        _j4_pop = sum(1 for c in manifest_chunk.values() if c == "selftests")
        _j4_graded, _j4_shaped, _j4_exempt = 0, 0, []
        for eid, (d, _p) in sorted(descs.items()):
            _ctx = canonical_ctx(eid)
            for leg in d.get("gate_leg", []):
                nm = leg.get("name")
                _j4_graded += 1
                chunk = manifest_chunk.get(nm)
                hit = next((s for s in (resolve_tokens(a, _ctx)[0] for a in leg.get("argv", []))
                            if any(fnmatch.fnmatchcase(posixpath.basename(s), g)
                                   for g in ("*.test.sh", "test_*.py", "*selftest*"))), None)
                if chunk != "selftests" and hit is None:
                    continue
                _j4_shaped += 1
                if chunk and chunk != "selftests":
                    _j4_exempt.append(nm)
                    continue
                if leg.get("subject") != "kit":
                    why = ("manifest chunk `selftests`, so gov holds it" if chunk else
                           f"argv element {hit}, and the manifest files it in no chunk")
                    r.fail(f"7j4: entry '{eid}' gate leg '{nm}' is a self-test by its {why}, while its "
                           f"descriptor subject is '{leg.get('subject')}', so every adopter runs it on "
                           f"its default bar. Hold it everywhere: `subject = \"kit\"` "
                           f"in the descriptor and <prefix>/gate-legs.json, then `selfcheck --write`. Or "
                           f"run it everywhere: file it in a chunk other than `selftests`")
        _j4_live = r.fail if _j4_pop else r.note
        if not _j4_graded:
            _j4_live("7j4: graded zero descriptor gate legs — the held-self-test arm saw nothing")
        elif not _j4_shaped:
            _j4_live("7j4: found zero self-test-shaped legs among "
                     f"{_j4_graded} — the predicate has stopped matching, so a green here proves nothing")
        r.note(f"held self-test legs: {_j4_graded} graded, {_j4_shaped} self-test-shaped, "
               f"exempt by chunk: {', '.join(sorted(_j4_exempt)) or 'none'} · population {_j4_pop} "
               f"in chunk selftests" + ("" if _j4_pop else " — the zero-population reds stand down"))

    # ---- 7k: entry-level `scope` is DERIVED and asserted against the declared value. Every
    #          descriptor declares one and the engine read only the rule-level spelling, so the
    #          contract's machine-scoped criterion had no referent at all.
    n_scope = 0
    for eid, (d, _dpath) in descs.items():
        if "scope" not in d:
            continue
        n_scope += 1
        rules = d.get("files", [])
        derived = "machine" if rules and all(
            rr.get("scope") == "machine" or rr.get("link") for rr in rules) else "repo"
        if d["scope"] != derived:
            r.fail(f"entry '{eid}' declares scope '{d['scope']}' and its rules derive '{derived}' — "
                   f"an entry is machine-scoped only when every one of its rules is")
    r.note(f"entry scope: {n_scope} declaration(s) checked against their derived value")

    # ---- 7l: A KIT THAT DECLARES `[[regenerate]]` MAY NOT CLAIM THAT `update` RE-RENDERS WITHOUT
    #          NAMING THE FLAG THAT GATES IT, in the same sentence. Build dPolishedVitrine's round-1
    #          review, F5: five carriers said an update re-renders the kit's artifacts, or names it one
    #          vintage stale, and with GOVKIT_RERENDER=0 exported it does neither -- the regenerate
    #          is declined, and every run that had not opted in was such a run until
    #          DEPL-cMendedVintage-7 made the step the default. That flip narrowed the population
    #          this arm protects; it did not empty it, because the value is still readable. Every
    #          kit that adds a block will want to write that sentence, so the CLASS is gated here,
    #          over each such kit's own tracked files and its descriptor, rather than one kit's copy.
    #
    #          WHAT THIS DOES NOT CHECK. A sentence is a claim when it names `update` and one of the
    #          re-render words; its truth is not graded, only that it names the flag. The sentence
    #          split is a heuristic over prose with comment leaders stripped, so a claim broken
    #          across a paragraph boundary, or one that never says `update`, is not seen. Probed over
    #          the real tree before it was wired: four hits in the review-harness kit, the four the
    #          review named, one in the unattended descriptor it did not, and no near-miss that was a
    #          claim.
    #
    #          THE NEGATIVE HALF, from round 2's R2-7. Naming the flag is not enough when the sentence
    #          then says the flag-off run is SILENT. It is not: the verdict loop relabels a moved
    #          template's `rendered` row `re-rendered` and prints it before the flag is read, so a
    #          flag-off update prints `re-rendered` over a render nothing ran. Three carriers said
    #          "prints nothing" beside that line, and a reader takes the line as proof. So a sentence
    #          naming `update`, the flag, and a silence word has to name the `re-rendered` line it
    #          still prints. Probed over the real tree first: three hits, all in the review-harness
    #          kit, the three the review named plus the descriptor sentence it offered as the model,
    #          and no near-miss.
    #
    #          THE INVERTED POPULATION, DEPL-cMendedVintage-8. Everything above opens by skipping a
    #          descriptor that declares no [[regenerate]], so its population is the kits that ALREADY
    #          have the block and what it grades is their prose. The kits that NEED one are exactly
    #          the ones it cannot see — a predicate whose population excludes every instance of the
    #          defect it names. So the join runs first, over the same descriptor map: a descriptor
    #          shipping any `role = "rendered"` row and declaring no [[regenerate]] is a refusal,
    #          because `update` can only report those rows and the adopter's copies go one vintage
    #          stale at every update with nothing able to refresh them. It is the same predicate
    #          `update` already applies to decline a kit at install time, asserted here over gov's
    #          own registry so the defect cannot ship in the first place.
    #
    #          WHAT THIS HALF DOES NOT CHECK. Only that a block is DECLARED — not that its argv
    #          exists, runs, or re-renders the rows the rule names; the outcome probes and the
    #          `update` verb own that. Nor does it refuse the mirror shape, a declared regenerate
    #          over no rendered row: that argv runs and re-renders nothing, which is harmless. There
    #          is no waiver, deliberately: a kit that genuinely wants an unrefreshable rendered row
    #          has no escape until one exists to write it for.
    n_rr_rendered = n_rr_rendered_declared = 0
    for eid, (d, _dpath) in descs.items():
        n_rendered = sum(1 for _row in (d.get("files") or [])
                         if str((_row or {}).get("role")) == "rendered")
        if not n_rendered:
            continue
        n_rr_rendered += 1
        if d.get("regenerate"):
            n_rr_rendered_declared += 1
            continue
        r.fail(f"entry '{eid}' ships {n_rendered} `rendered` row(s) and declares no [[regenerate]] "
               f"— `update` can only REPORT those rows, so every adopter's copy goes one vintage "
               f"stale at the first update and nothing can refresh it. Declare the block, or give "
               f"the kit a render entrypoint first and then declare it")
    r.note(f"rendered rows: {n_rr_rendered} descriptor(s) ship at least one, "
           f"{n_rr_rendered_declared} of those declare [[regenerate]]")

    _rr_lead = re.compile(r"^\s*(#+|//+|\*+|>+|-\s)?\s?")
    _rr_split = re.compile(r"(?<=[.!?])\s+(?=[A-Z`(\"'*_])")
    _rr_update = re.compile(r"\bupdate\b", re.I)
    _rr_claim = re.compile(r"re-?render|regenerat|re-runs? the render|vintage stale", re.I)
    _rr_flag = re.compile(r"GOVKIT_RERENDER|\bflag\b")
    _rr_silent = re.compile(r"\b(?:prints?|says?|outputs?|reports?)\s+nothing\b|without\s+printing"
                            r"|\bin\s+silence\b|\bsilent(?:ly)?\b|\bno\s+output\b", re.I)
    n_rr_kits = n_rr_claims = n_rr_silent = 0
    for eid, (d, dpath) in descs.items():
        if not d.get("regenerate"):
            continue
        n_rr_kits += 1
        _home = (d.get("home") or "").rstrip("/")
        _ls = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--", f"{_home}/"],
                             capture_output=True, text=True, check=False).stdout.split("\0")
        # `root / dpath`, not `pathlib.Path(dpath)`: the descriptor path is repo-relative and a bare
        # `.resolve()` anchors it to the PROCESS CWD. `repo_root()` walks up from this file and
        # inherits nothing, so `selfcheck` is meant to run from any directory — and from any
        # directory but the gov checkout this line raised ValueError on the first kit declaring a
        # [[regenerate]], which is every kit that ships a rendered row. Found by the control fixture
        # of DEPL-cMendedVintage-8, whose scratch tree is not the cwd.
        _rel_d = (root / dpath).resolve().relative_to(pathlib.Path(root).resolve()).as_posix()
        for _f in sorted({x for x in _ls if x} | {_rel_d}):
            try:
                _text = (root / _f).read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                continue
            _para: list[str] = []
            _sents: list[str] = []
            for _ln in _text.splitlines() + [""]:
                _s = _rr_lead.sub("", _ln).strip()
                if _s:
                    _para.append(_s)
                elif _para:
                    _sents += _rr_split.split(" ".join(_para))
                    _para = []
            for _s in _sents:
                if not _rr_update.search(_s):
                    continue
                if _rr_flag.search(_s) and _rr_silent.search(_s):
                    n_rr_silent += 1
                    if "re-rendered" not in _s:
                        r.fail(f"'{_f}' (kit '{eid}', which declares [[regenerate]]) says a "
                               f"flag-off `update` is silent, and it is not: it still prints the "
                               f"row as `re-rendered` while no render ran. Say so in the same "
                               f"sentence: {_s[:200]}")
                if not _rr_claim.search(_s):
                    continue
                n_rr_claims += 1
                if "GOVKIT_RERENDER" not in _s:
                    r.fail(f"'{_f}' (kit '{eid}', which declares [[regenerate]]) says `update` "
                           f"re-renders without naming GOVKIT_RERENDER in the same sentence, and "
                           f"with GOVKIT_RERENDER=0 exported `update` declines the regenerate: "
                           f"{_s[:200]}")
    r.note(f"re-render claims: {n_rr_claims} sentence(s) naming `update` and a re-render, and "
           f"{n_rr_silent} calling a flag-off run silent, across {n_rr_kits} kit(s) declaring "
           f"[[regenerate]]")

    # ---- 8: the SURFACE predicate, both directions (spec S12). This is the arm that stops a
    #         population claim going stale, and the one place a count is derived rather than spelled.
    globs = reg.get("surface", {}).get("globs", [])
    if not globs:
        r.fail("registry.toml declares no surface globs — the completeness assertion would then "
               "quantify over nothing and pass vacuously")
        return r.emit()

    surface = surface_paths(root, globs)
    claimed: dict[str, str] = {}
    for eid, (d, dpath) in descs.items():
        for m in entry_members(root, eid, d, dpath):
            claimed.setdefault(m, eid)

    exempt_paths: dict[str, str] = {}
    for x in exempts:
        p, why = x.get("path"), str(x.get("why", "")).strip()
        if not p:
            r.fail(f"an exemption row carries no path: {x!r}")
            continue
        if not why:
            r.fail(f"exemption '{p}' carries an empty reason — an exemption without one is an "
                   f"omission wearing a label")
        if not (root / p).exists():
            r.fail(f"exemption '{p}' names a path that no longer exists — a stale exemption "
                   f"silently widens the surface it was written to narrow")
        exempt_paths[p] = why

    unowned = sorted(s for s in surface if s not in claimed and s not in exempt_paths)
    for u in unowned:
        r.fail(f"tracked path '{u}' is in the declared surface but is neither an entry member nor "
               f"an exemption — a new moving part must red until a declaration claims it")

    stale_claims = sorted(c for c in claimed if c not in surface and not (root / c).exists())
    for c in stale_claims:
        r.fail(f"entry '{claimed[c]}' claims '{c}', which is not tracked")

    r.note(f"surface {len(surface)} tracked path(s) · {len(descs)} entr(y|ies) · "
           f"{len(exempt_paths)} exemption(s) · {len(unowned)} unclaimed")

    # ---- 9: DEPL-cMendedVintage-23 S3. NO WRITE LEAVES THE TARGET ON A RECEIPT-SUPPLIED PATH.
    #         The finding this closes was two joins of the target root onto a value read out of the
    #         target's own committed receipt, written with no containment check while the ROLLBACK
    #         for the same row had one. Two calls close those two sites and say nothing about the
    #         next write site somebody adds; this arm is the half that outlives them.
    #
    #         OVER THIS FILE'S OWN SOURCE, derived from the module rather than named by a literal,
    #         so an installed copy grades the copy that will actually run. The predicate, its two
    #         admitted spellings of a containment check, and the widths it was measured against are
    #         `scan_uncontained_writes`'s own docstring, which also states what it does NOT cover.
    #         The count is DERIVED at every run; no figure for it is written anywhere.
    _self_src = pathlib.Path(__file__).resolve().read_text(encoding="utf-8")
    _escapes = scan_uncontained_writes(_self_src)
    for _ln, _nm, _op in _escapes:
        r.fail(f"line {_ln} joins the target root onto the receipt-supplied `{_op}`, binds it to "
               f"`{_nm}` and writes through it with no containment check — a value this engine does "
               f"not own reaching a write is how gov's bytes land outside the repository the "
               f"operator named. Grade it with `demand_contained_dest` before the join, or resolve "
               f"and compare against the target root before the write")
    r.note(f"root-join writes on receipt-supplied values: {len(_escapes)} ungraded")

    # ---- 10: TOOL-aRepatriatedFork-31. NO SHIPPED FILE NAMES AN ADOPTER. An adopter's brand gate
    #          reds on another adopter's name, and gov's provenance comments carried one into it. The
    #          names are `adopters.toml`'s `[[adopter]]` rows, never a literal here, so a new adopter
    #          is banned the day it registers. Not `registry.toml`: the playbook renderer ships that
    #          file, so a name declared there would reach every adopter. The population is
    #          `cmd_shipped --epoch`'s, the survivors whose role is in `EPOCH_ROLES`: gov supplies no
    #          bytes for a `project-owned`, `forked` or `generated` source, so only a receiving role
    #          puts a source here (PLAY-dOrderedCharter-71). A PURE BAN: TOOL-aRepatriatedFork-35
    #          drained the last carried sites and retired the carry table, so a row still declaring
    #          one is refused rather than silently ignored.
    #          DOES NOT CHECK: gov's own records, the deployer, or any file no descriptor ships; a
    #          name spelled across a line break; a brand no row declares; a source only a role
    #          outside `EPOCH_ROLES` names; a `project-owned` file a `cp -r` copy install still
    #          carries, which the runbook's `rm -f` steps own.
    _adopters = load_toml(resolve_tool_path(root, GOVKIT_DIR.name, "adopters.toml")).get("adopter", [])
    _akey: dict[str, str] = {}
    for _a in _adopters:
        _ns = [str(x).strip() for x in (_a.get("names") or []) if str(x).strip()]
        if not _ns:
            r.fail(f"an adopters.toml row declares no names, so the ban scans for nothing: {_a!r}")
        if "carried" in _a:
            r.fail(f"adopters.toml row {_ns} declares `carried`, which the ban no longer reads — "
                   f"drain the sites and delete the table (TOOL-aRepatriatedFork-35)")
        for _nm in _ns:
            _akey[_nm] = f"adopter {_a['key']}" if _a.get("key") else "an adopter"
    _anames = list(_akey)
    if not _anames:
        r.fail("adopters.toml declares no [[adopter]] names — the adopter-name ban would pass "
               "over every shipped file while grading nothing")
    _shipped = sorted({row["src"] for eid, (d, _p) in descs.items()
                       for row in resolve_entry(root, d, canonical_ctx(eid))["survivors"]
                       if row.get("src") and row["role"] in EPOCH_ROLES})
    _measured: dict[tuple, int] = {}
    for _src in _shipped:
        try:
            _low = (root / _src).read_bytes().decode("utf-8", "replace").lower()
        except OSError:
            continue
        for _nm in _anames:
            _c = _low.count(_nm.lower())
            if _c:
                _measured[(_src, _nm)] = _c
    for (_src, _nm), _m in sorted(_measured.items()):
        r.fail(f"'{_src}' names the adopter `{_nm}` {_m} time(s) — a shipped file reaches every "
               f"adopter, and one's brand gate reds on another's name. Cite the record id and "
               f"`{_akey[_nm]}` instead")
    r.note(f"adopter names: {len(_anames)} from {len(_adopters)} adopters.toml row(s) over "
           f"{len(_shipped)} shipped file(s) · {sum(_measured.values())} site(s)")
    check_source_rows(root, descs, r)
    check_generated_attributes(root, descs, r)

    # ---- 11: TOOL-dSafePassage-6. EVERY FORWARDER IS ITS RENDER, AND NONE CLOSES BEFORE ITS WINDOW.
    #          `shims.py`'s parity over `shims.toml` (each open row's forwarder equals its render,
    #          each closed row's file is gone) and its window (a `closed = true` row is refused until
    #          `install.deprecation-window` releases are cut since its landing, and while no release
    #          exists). The count prints on every run, a zero included, since gov ships no shim yet.
    #          DOES NOT CHECK: that a forwarder's target exists — the step gate sees a vanished member.
    #          A govkit copied without `shims.py` beside it (a self-test's scratch gov) declares no
    #          shim to grade, and the arm says it stood down rather than printing a graded zero.
    _sh_src = GOVKIT_DIR / "shims.py"
    if not _sh_src.is_file():
        r.note(f"shims: arm 11 stood down, graded nothing: no {_sh_src.name} beside {GOVKIT_DIR.as_posix()}")
        return r.emit()
    _sh_spec = importlib.util.spec_from_file_location("shims", _sh_src)
    shims = importlib.util.module_from_spec(_sh_spec)
    _sh_spec.loader.exec_module(shims)
    try:
        _sh_rows = shims.read_shim_rows(root)
        _sh_n, _sh_parity = shims.check_shim_parity(root)
        _sh_held = shims.check_shim_windows(root)
    except Refusal as exc:
        _sh_rows, _sh_n, _sh_parity, _sh_held = [], 0, [str(exc)], []
    for _f in (*_sh_parity, *_sh_held):
        r.fail(_f)
    _sh_closed = sum(bool(row["closed"]) for row in _sh_rows)
    r.note(f"shims: {_sh_n} row(s) graded · {_sh_n - _sh_closed} open · {_sh_closed} closed")
    return r.emit()


# ------------------------------------------------------------------------------ roles → outcomes
# THE ONE TABLE. `plan` classifies with it, `apply` derives its write condition from it, and
# `selfcheck` asserts the declared role population is a subset of its keys. TWO FUNCTIONS DECIDING
# INDEPENDENTLY WHAT `apply` WILL DO IS THE DEFECT THIS TABLE DELETES — the same class as the
# `resolve_dests`/`resolve_rule_pool` seam one level down, and the same class the repo records at
# memory/gotchas/two-answers-to-one-question.md.
#
# `merged` maps to `blocked` rather than to a write because writing a gov-owned region into a file
# the target owns is the one shape with no seam anywhere in this repo — measured, nothing here writes
# a `.gitattributes` block or performs the renormalize that follows it — and `cmd_apply` refuses the
# whole install over one. `rendered`/`generated` map to `side-effect` because a step `apply` runs
# produces them; whether such a step EXISTS is a per-entry question and `derive_rule_kind` asks it.
# `forked` maps to a kind of its OWN — DEPL-dCarriedReceipt-10 S1 — and reusing `blocked` was
# rejected on two measured grounds rather than on taste. `planned_writes` previews a `blocked` rule
# from `rule_destinations` alone and never from the source pool, so a forked rule derived from a `**`
# include with no `to` would preview NOTHING; and `SKIP_REASONS["blocked"]` is a sentence about
# gov-owned regions inside target-owned files, which is `merged`'s situation and is false of a fork.
# The forked kind previews from the pool like every non-blocked role, prints its own mark, and
# carries its own reason.
#
# WHAT `forked` IS, because the name invites the wrong reading: it is a claim the DESCRIPTOR RULE
# makes about a file's PROVENANCE — gov's copy is derived from the target's — and it is re-read from
# that rule on every run. It is never inferred from what an attribution walk found, and no
# measurement of bytes can promote a row to it or demote a row out of it.
ROLE_KINDS = {
    "engine": "write",
    "seed": "write",
    "rendered": "side-effect",
    "generated": "side-effect",
    "project-owned": "order",
    "merged": "blocked",
    "forked": "forked",
}

#: The closed enum a `forked` rule's `direction` is drawn from (DEPL-dCarriedReceipt-10 §8 F1). A
#: free string is a field two descriptors spell two ways, and the value is read by a human deciding
#: whether to touch the file. It is a LABEL on a report and never an instruction: nothing in either
#: verb branches on it.
FORK_DIRECTIONS = ("gov-from-target", "target-from-gov", "both")

#: The keys a `forked` rule must declare. REQUIRED ON THE DESCRIPTOR, TOLERATED ON A RECEIPT ROW —
#: one rule, two call sites. `selfcheck` refuses a descriptor that omits either, because that is
#: where an operator can fix it; `update`'s printer keys on the RECEIPT's role and therefore meets
#: rows this unit never wrote (one stamped before the role existed, one whose descriptor has since
#: changed its keys), and a printer that raised on a missing key would convert a report into a crash
#: on the single path that exists to avoid acting.
FORK_RULE_KEYS = ("direction", "record")

#: Every key an `[[outcome]] probe` may carry, mapped to whether the thing it names must be found.
#: DECLARED ONCE (TOOL-dRedressedBar-11): `classify_outcome` loops over it, and the matrix reads it
#: both for the agreement rule's union by `want` and for the rule that every shipped key is one here.
#: `DESCRIPTOR_KEYS["outcome.probe"]` is built from it, never retyped (DEPL-dBlankedReceipt-2).
OUTCOME_PROBE_KEYS = {"must_exist": True, "must_not_exist": False, "must_not_resolve": False}

#: The reader of a key only a person reads: a reason, a note, a fallback described in prose.
DOC_ONLY = "doc"

#: The LEG_KEYS members the leg factory renders from a [[gate_leg]] declaration onto gov's manifest
#: row, from the row or from its [gate_leg.gov] table: every member but `pass_leg`, which pass_legs.py
#: derives and the factory refuses on a declaration, and `precommit`, which govkit.py reads.
#: govkit selftest's catalog join reds when the factory's KEY_ORDER or LEG_KEYS holds a member that
#: either table does not declare (DEPL-dBlankedReceipt-3, DEPL-dBlankedReceipt-4).
LEG_RENDERED_KEYS = ("argv ceiling chunk doc_reads enforces guard impure level name pack purpose "
                     "reads scope_of signature stage subject tag tests")
#: Every member a leg's `reads` table admits, on the row or under [gate_leg.gov]: the leg factory's
#: READ_CLASSES, and `paths`, the one member that is no class (TOOL-aLoweredFloor-7).
LEG_READ_MEMBERS = "base clock history paths remote"

#: Every key each descriptor table admits, mapped to the repo file that reads it, spelled through
#: the `{prefix}` token, or to DOC_ONLY. A table is named by its dotted path from the descriptor's
#: top: "" for the top level, "files" for every [[files]] row, "gate_leg.gov.reads" for the table
#: under each [[gate_leg]] row's `gov` table. A table whose keys are the kit's own names declares the
#: single key "*". A key that holds a table or an array of tables is declared in its parent too.
#: DEPL-dBlankedReceipt-2: a key no reader reads shipped silently (memory-tree's two seed rules
#: spelled `path`, which govkit never read), and `check_descriptor_keys`, selfcheck arm 3e, now
#: refuses any key this table does not declare. Each row below is (reader, keys). A key SPELLED
#: BARE here, space-separated, is quoted nowhere in this declaration, so that arm's reader check
#: finds it only where its reader quotes it. A table built from a declared tuple takes its keys from
#: that tuple, so a key set has one spelling: `upgrade` from upgrade_steps.STEP_KEYS, `outcome.probe`
#: from OUTCOME_PROBE_KEYS, and the fork-rule keys from FORK_RULE_KEYS. That tuple's own quoted
#: spelling satisfies the reader check, and for `must_exist`, `must_not_exist` and every STEP_KEYS
#: key it is the only one, so for those keys the check proves only that the cited file declares the
#: key, not that it reads it, and only the descriptor walk grades them (DEPL-dBlankedReceipt-4). The
#: four `gate_leg` sets are the leg factory's, spelled once above as LEG_RENDERED_KEYS and
#: LEG_READ_MEMBERS, bare strings like the rest. `govkit selftest`'s CATALOG_JOINS joins
#: each reader catalog it lists to this table, and a reader catalog that no row lists is not
#: joined (DEPL-dBlankedReceipt-3).
DESCRIPTOR_KEYS: dict[str, dict[str, str]] = {
    table: {key: reader for reader, keys in rows
            for key in (keys.split() if isinstance(keys, str) else keys)}
    for table, rows in {
        "": (("{prefix}/govkit/govkit.py",
              "adopt check config contract files gate_leg gate_runner_seed generated hole home "
              "home_root_relative id kind lf_pin marker_carriers outcome regenerate requires "
              "requires_if scope selectable sentinel version_from why_conditional"),
             ("{prefix}/playbook/check_layers.py", "layer optional"),
             ("{prefix}/playbook/render_playbook.py", "block drive placeholder"),
             ("{prefix}/lib/legacy_ledger.py", "ledger"),
             ("{prefix}/run-gates/product_tests.py", "test_runner"),
             ("{prefix}/run-gates/verdict_backends.py", "verdict_backend"),
             ("{prefix}/loop/factories.py", "command"),
             ("{prefix}/govkit/upgrade_steps.py", "upgrade"),
             (DOC_ONLY, "why_two_ids")),
        "adopt": (("{prefix}/govkit/govkit.py", "argv mutates_index via why_no_regenerate"),
                  ("{prefix}/check-kit-placeholders.py", "why_no_adopter")),
        "block": (("{prefix}/playbook/render_playbook.py", "legacy name why"),),
        "check": (("{prefix}/govkit/govkit.py", "argv none"),),
        "command": (("{prefix}/loop/factories.py", "run verb"),),
        "config": (("{prefix}/govkit/govkit.py",
                    "conditional_keys defaults file optional_keys required_keys_gate "
                    "required_keys_render"),
                   (DOC_ONLY, "owner")),
        "config.defaults": (("{prefix}/govkit/govkit.py", "*"),),
        "contract": (("{prefix}/govkit/govkit.py", "clause id source"),),
        "contract.clause": (("{prefix}/govkit/govkit.py", "consumer expect imports probe"),),
        "drive": (("{prefix}/playbook/render_playbook.py", "command role stage when"),),
        "files": (("{prefix}/govkit/govkit.py",
                   "block_id claims include insert link marker_style opt_in role root_relative "
                   "scope side_effects to"),
                  ("{prefix}/govkit/govkit.py", FORK_RULE_KEYS),
                  ("{prefix}/check-kit-placeholders.py", "placeholders"),
                  (DOC_ONLY, "note why")),
        "gate_leg": (("{prefix}/run-gates/leg_factory.py", LEG_RENDERED_KEYS),
                     ("{prefix}/run-gates/leg_factory.py", "gov unguarded_why"),
                     ("{prefix}/govkit/govkit.py", "history_depth precommit red_after_land")),
        "gate_leg.gov": (("{prefix}/run-gates/leg_factory.py", LEG_RENDERED_KEYS),
                         ("{prefix}/govkit/govkit.py", "precommit")),
        "gate_leg.gov.reads": (("{prefix}/run-gates/leg_factory.py", LEG_READ_MEMBERS),),
        "gate_leg.reads": (("{prefix}/run-gates/leg_factory.py", LEG_READ_MEMBERS),),
        "gate_runner_seed": (("{prefix}/govkit/govkit.py",
                              "command dedupe_key file grammar kind observed_failed observed_held "
                              "observed_ran observed_reused observed_skipped run_all_env"),),
        "generated": (("{prefix}/govkit/govkit.py", "check generator path stage when why write"),),
        "hole": (("{prefix}/govkit/govkit.py",
                  "blocks_adopt blocks_gate discharge id kind stands_down why"),),
        "hole.discharge": (("{prefix}/govkit/govkit.py", "command"),),
        "hole.stands_down": (("{prefix}/govkit/govkit.py", "when_owned why"),),
        "ledger": (("{prefix}/lib/legacy_ledger.py",
                    "direction drain fields home key leg population seed verbatim"),),
        "lf_pin": (("{prefix}/govkit/govkit.py", "pattern why"),),
        "optional": (("{prefix}/playbook/check_layers.py", "part point"),
                     (DOC_ONLY, "fallback")),
        "outcome": (("{prefix}/govkit/govkit.py", "code means ok probe"),),
        "outcome.probe": (("{prefix}/govkit/govkit.py", tuple(OUTCOME_PROBE_KEYS)),),
        "placeholder": (("{prefix}/playbook/render_playbook.py", "class default key kit legacy probe"),
                        (DOC_ONLY, "why")),
        "regenerate": (("{prefix}/govkit/govkit.py", "argv check stage writes"),),
        "requires_if": (("{prefix}/govkit/govkit.py", "kit when_any_key_set"),
                        (DOC_ONLY, "why")),
        "test_runner": (("{prefix}/run-gates/product_tests.py", "argv detect levels runner"),),
        "upgrade": (("{prefix}/govkit/upgrade_steps.py", upgrade_steps.STEP_KEYS),),
        "verdict_backend": (("{prefix}/run-gates/verdict_backends.py",
                             "name off_node owner reader workflow"),
                            ("{prefix}/run-gates/remote_verdict.py", "job step")),
        "version_from": (("{prefix}/govkit/govkit.py", "file none pattern"),),
    }.items()
}

#: DERIVED, never declared beside the table. A role added with any kind other than `write` is
#: automatically not landable and a role added as `write` is automatically landed, in BOTH verbs,
#: from one edit — which is what makes the single-table rule mechanical rather than remembered.
LANDABLE_ROLES = tuple(k for k, v in ROLE_KINDS.items() if v == "write")

#: The plan marks, in the order `cmd_plan` prints them. Kept beside the table so a new kind cannot
#: reach the printer without a mark.
KIND_MARKS = {"write": "write ", "order": "ORDER ", "side-effect": "SIDE  ",
              "covered": "COVER ", "blocked": "BLOCK ", "forked": "FORK  "}


def check_entry_producer(desc: dict) -> bool:
    """Does `apply` run anything for this entry that could produce a `rendered`/`generated` file?

    MEASURED, not assumed. CONFIGURE is `resolved = resolve_adopter_argv(target, deploy, eid,
    descs)` followed by `if not resolved: continue`, so an entry with an empty adopter runs NOTHING
    — and an entry carrying a `rendered`/`generated` rule declares exactly that in writing:
    `review-harness` ("the render is performed by the parity gate's own --render mode rather than
    by a separate adopter"). Previewing it as a side-effect would be the same over-promise this unit
    deletes, moved one mark over.

    CONFIGURE FOLLOWS `[adopt] via` THERE, and this reads the entry's OWN declared argv
    (TOOL-dRedressedBar-15, -17). It is asked only about an entry carrying a `rendered` or
    `generated` rule, and selfcheck's `via` rules refuse `via` on an entry carrying a `rendered`,
    `generated` or `merged` rule, so the two never disagree. The merged-rule guard in `apply` reads
    the declared argv the same way, under the same rule.

    A `blocks_adopt` hole makes CONFIGURE skip too. Whether a shipped descriptor declares one is the
    descriptors' fact and not this docstring's, so that half is armed by a FIXTURE in `selftest.py`
    rather than by the shipped tree, which is the difference between a guard and a claim.
    """
    if not ((desc.get("adopt") or {}).get("argv") or []):
        return False
    return not any(h.get("blocks_adopt") for h in desc.get("hole", []))


def scan_produced_destinations(desc: dict, ctx: dict) -> set[str]:
    """Destinations some rule in this descriptor declares as a `side_effects` product."""
    out: set[str] = set()
    for rule in desc.get("files", []):
        for sfx in rule.get("side_effects", []):
            out.add(resolve_tokens(sfx, ctx)[0])
    return out


def scan_written_destinations(root: pathlib.Path, desc: dict, ctx: dict, home: str) -> set[str]:
    """Every destination a LANDABLE rule in this descriptor actually writes.

    Exists because a role does not determine an outcome on its own. In 2 of this tree's 4
    `project-owned` rules a sibling `seed` rule lands that exact path in the SAME apply —
    `map_extractors.py` beside `map_extractors.template.py`, and `drift_signals.py` beside its
    template. Classifying on the role alone printed two contradictory verbs for one path.
    """
    out: set[str] = set()
    for rule in desc.get("files", []):
        if ROLE_KINDS.get(rule.get("role", "engine")) != "write":
            continue
        if rule.get("scope") == "machine" or rule.get("link"):
            continue
        for src in resolve_rule_pool(root, desc, rule, ctx, home):
            out.update(d for d, _m in resolve_dests(desc, rule, src, ctx, home))
    return out


#: What `apply` prints when it declines a rule, keyed by the kind the PREVIEW gave that rule — so
#: the two verbs cannot describe one skip two ways.
SKIP_REASONS = {
    "side-effect": "a step this apply runs produces it; govkit does not copy it",
    "order": "nothing in this install produces it — the target or its operator must supply it",
    "covered": "a sibling rule in this entry writes that same path in this run",
    "blocked": "no verb here can write a gov-owned region into a target-owned file",
    "forked": "gov's copy is a derivative of this target's file — its bytes are wrong here by "
              "construction, and that stays true when the target's own copy is absent",
}


def _resolve_skip_destinations(root: pathlib.Path, desc: dict, rule: dict, ctx: dict,
                       home: str) -> list[tuple[str, list[str]]]:
    """The destinations a SKIPPED rule would have had, for reporting only.

    Machine-scoped and link rules never resolve a source pool, so they answer from
    `rule_destinations` the way `planned_writes` does for them.
    """
    if rule.get("scope") == "machine" or rule.get("link") \
            or ROLE_KINDS.get(rule.get("role", "engine")) == "blocked":
        return [resolve_tokens(x, ctx) for x in rule_destinations(desc, rule)]
    return [p for src in resolve_rule_pool(root, desc, rule, ctx, home)
            for p in resolve_dests(desc, rule, src, ctx, home)]


def derive_rule_kind(eid: str, desc: dict, rule: dict, dest: str, written: set[str],
                  produced: set[str], r: "Report") -> str | None:
    """What `apply` will do at ONE resolved destination. `None` means the role is unknown and `r`
    now carries the refusal.

    An unknown role does NOT fall back to `write`. Defaulting an unrecognised role to the one kind
    that promises a file is how this defect would be reintroduced by the next role someone adds; an
    ABSENT role still defaults to `engine`, which is the documented existing behaviour.
    """
    role = rule.get("role", "engine")
    if rule.get("scope") == "machine" or rule.get("link"):
        return "order"          # an act on the machine, not on the tree — role does not enter
    kind = ROLE_KINDS.get(role)
    if kind is None:
        r.fail(f"entry '{eid}' declares role '{role}', which is not in ROLE_KINDS "
               f"({', '.join(sorted(ROLE_KINDS))}) — refusing rather than guessing whether "
               f"`apply` writes it. Add the role to the table with the kind it deserves")
        return None
    if kind == "side-effect" and not (check_entry_producer(desc) or dest in produced):
        return "order"          # nothing in this install produces it; someone else must
    if kind == "order" and dest in written:
        return "covered"        # a sibling rule writes this same path in this same apply
    return kind


# ----------------------------------------------------------------------------------------- plan
# ---- WHERE THE CONTAINMENT GUARD LIVES, and it took three placements to get right.
# ---- Round 3 REPRODUCED an arbitrary file write: a target's own `prefix = "../../PWNED"` made
# ---- `plan` preview 26 rows rooted outside the target and `apply` WRITE all 26 of them.
# ---- `demand_safe_token` cannot catch it -- `.` and `/` are legal token characters, because every
# ---- legitimate value there is a path fragment.
# ----
# ---- FIRST PLACEMENT, `resolve_dests`: eight call sites, so a whole-run Refusal from inside it hit
# ---- `-11`'s escaping-rename fixture and PRE-EMPTED that unit's own refusal -- the "two units
# ---- refusing one state with two messages" defect this codebase keeps recording, introduced by the
# ---- fix for a different one.
# ---- SECOND PLACEMENT, `resolve_entry`: measured, and it is the WRONG SEAM. `plan` does not route
# ---- through it at all (it has `planned_writes`, the seam `resolve_rule_pool`'s docstring already
# ---- records), while `update`, `adopt` and `selfcheck` all do. Exactly backwards: the verb that
# ---- needed the guard did not get it and the verbs that own their own refusals did.
# ---- THIRD, AND HERE: the two row producers of the two verbs that had NO guard, named explicitly.
# ---- `update` contains every row in its write loop and `-11` reports an escaping rename per row;
# ---- both keep their behaviour and their message.
# ----
# ---- A machine-scoped or linked rule lands outside by design and `apply` writes NOTHING for it (it
# ---- emits an order), so those are exempt. Run over all 46 declared destinations in this tree
# ---- before wiring, per S7: zero false positives, zero near-misses, and the exemption is
# ---- load-bearing -- kickoff-manifest's `{user_skills}/session-kickoff` is absolute by design.
def demand_contained_rows(rows, files, where: str) -> None:
    """Refuse the run if any planned row lands outside the target. ONE caller: `_cmd_apply`.

    ROUND 4's L4. This said "two callers" and there has only ever been one. The intended second
    producer, `planned_writes`, inlines `demand_contained_dest` instead, with its own comment
    explaining why -- plan rows never carried `row["rule"]`, so the machine/link exemption could not
    fire there. An `attributes` exemption also stood here and was DEAD from the sole caller:
    `.gitattributes:<pattern>` destinations are minted only inside `planned_writes`, while this
    caller's rows come from `resolve_entry`, whose roles come from descriptor `[[files]]` rules --
    and `attributes` is not in `ROLE_KINDS`, which selfcheck arm 3b refuses. Deleted rather than
    routed: making the claim true by threading a rule index through `planned_writes` is a refactor
    wearing a comment fix's clothes.
    """
    for row in rows:
        ri = row.get("rule")
        rule = files[ri] if isinstance(ri, int) and 0 <= ri < len(files) else {}
        if rule.get("scope") == "machine" or rule.get("link"):
            continue
        dest = row.get("dest") or ""
        if dest:
            demand_contained_dest(dest, where)


def planned_writes(root: pathlib.Path, target: pathlib.Path, deploy: dict,
                   descs: dict[str, tuple[dict, str]], selection: list[str],
                   r: Report) -> list[dict]:
    """What `apply` would DO, one row per resolved destination. WRITES NOTHING.

    A row's `kind` comes from `derive_rule_kind()` — the ONE table `apply` derives its write condition
    from. Every non-`write` kind is a promise this tool does NOT make: `order` (someone else supplies
    it), `side-effect` (a step `apply` runs produces it), `covered` (a sibling rule writes that same
    path), `blocked` (`apply` refuses the install over it).

    THIS FUNCTION USED TO STAMP `write` ON EVERY ROLE. `apply` writes only `LANDABLE_ROLES`, so a
    preview of the `playbook` entry — in the DEFAULT selection — promised two files and `apply`
    landed zero and exited 0. Four of the six declared roles were previewed as writes and never
    written.
    """
    commit = git(root, "rev-parse", "HEAD").strip()
    source = test_source_target(root, target)
    out: list[dict] = []
    for eid in selection:
        d, _dpath = descs[eid]
        ctx = target_context(target, deploy, eid, d)
        home = (d.get("home") or "").rstrip("/")
        # Computed ONCE per entry: which destinations a landable rule in this descriptor writes, so
        # a `project-owned` row that shares a path with a sibling `seed` is not previewed as an
        # ORDER for a file this same run creates.
        written = scan_written_destinations(root, d, ctx, home)
        produced = scan_produced_destinations(d, ctx)
        for rule in d.get("files", []):
            role = rule.get("role", "engine")
            srcs = rule_sources(d, rule)
            if ROLE_KINDS.get(role) == "blocked":
                # PREVIEWED FROM `to`, NOT FROM A SOURCE POOL. `cmd_apply` refuses the whole install
                # on a `merged` rule regardless of what it includes, so a preview that reads the pool
                # shows NOTHING for a merged rule declaring `include = []` — measured on
                # `settings-merge`, where plan listed one write and one side-effect while apply
                # refused. The refusal is the most important thing a preview can carry.
                for dest in rule_destinations(d, rule):
                    resolved, missing = resolve_tokens(dest, ctx)
                    out.append({"kit": eid, "role": role, "kind": "blocked",
                                "dest": resolved, "missing": missing, "src": ", ".join(srcs) or "(no source)",
                                "commit": commit})
                continue
            # THE SAME POOL `apply` WILL USE. This used to read `rule_destinations()`, which resolves
            # sources through `rule_sources()` and therefore skips every glob — so a `**` rule
            # produced no rows at all and the operator approved a plan describing a fraction of the
            # write. Measured on the lexicon kit before this changed: plan 3, apply 12.
            for src in resolve_rule_pool(root, d, rule, ctx, home):
                for resolved, missing in resolve_dests(d, rule, src, ctx, home):
                    if missing and source:
                        # TOOL-dSafePassage-8 S3. In gov's own tree the row's bytes already sit
                        # where they are read from, so an unanswered destination is its source.
                        resolved, missing = src, []
                    for k in missing:
                        r.fail(f"entry '{eid}' needs answer '{k}' to resolve a destination for "
                               f"'{src}', and the target descriptor supplies none — refusing before "
                               f"any write, and naming the key rather than inventing a value")
                    kind = derive_rule_kind(eid, d, rule, resolved, written, produced, r)
                    if kind is None:
                        continue
                    # CONTAINMENT, inside the loop because the RULE is in hand here and a plan row
                    # does not carry one. The first cut checked at the return over `out` and read
                    # `row["rule"]`, which plan rows have never had -- so the machine/link exemption
                    # could not fire and `kickoff-manifest`'s `{user_skills}/session-kickoff` would
                    # have been refused on every plan. Caught by reading the row shape rather than
                    # by the suite, which is cheaper by about ten minutes a round.
                    if not (rule.get("scope") == "machine" or rule.get("link")):
                        demand_contained_dest(resolved, f"entry '{eid}' (plan)")
                    out.append({"kit": eid, "role": role, "kind": kind,
                                "dest": resolved, "missing": missing, "src": src,
                                "commit": commit})
        # The attributes destination and ONE row per declared PIN PATTERN. Never the resolved path
        # list: that population is git's answer about which paths the block governs, and at plan
        # time the block is unwritten, so git resolves nothing. The resolved list is asserted
        # receipt-versus-post-condition instead, which is why it is not a plan row.
        for pin in d.get("lf_pin", []):
            pat, miss = resolve_tokens(pin.get("pattern", ""), ctx)
            out.append({"kit": eid, "role": "attributes", "kind": "order",
                        "dest": ".gitattributes:" + pat, "missing": miss, "src": "",
                        "why": "a line-ending pin, emitted into one govkit-owned block"})

    return out


def silenced_legs(descs: dict[str, tuple[dict, str]], selection: list[str], target: pathlib.Path,
                  deploy: dict, have: set[str]) -> list[tuple[str, str, list[str]]]:
    """Gate legs whose argv names a path the target does not hold (DEPL-dCarriedReceipt-6 S1).

    `apply` emits a target's gate legs and refuses only on an UNRESOLVED TOKEN in the argv. Four
    lines later it asks precisely THIS question of the leg's GUARDS, dropping one that matches no
    tracked path. The same question aimed at the thing the leg actually EXECUTES was never asked —
    so gov could hand an adopter a leg row naming a file gov never ships, record it in the receipt
    as emitted coverage, and nobody would notice. Measured before this was wired, the rule fired on
    exactly one leg at each live target, and that leg is a gov defect rather than an adopter's.

    THE `/` RULE IS THE WHOLE PREDICATE, deliberately. An argv element containing a slash is a path;
    everything else is a flag, a binary name or a number. Widening it to "anything that is not a
    flag and not an integer" was considered and rejected: it grades argument STRINGS by guessing
    what they are, which is how a predicate starts reporting a byte count as a missing file. What
    the rule leaves uncovered is a leg naming a repo-ROOT file with no slash, and that gap is pinned
    in the spec rather than implied away.

    IT DOES NOT TELL AN ENGINE FROM A LEG'S SUBJECT, and the finding is shaped for that: it is
    reported per LEG and names every offending element, rather than claiming each is a missing
    engine. A path the leg merely READS and the target does not hold is still a true hit — the leg
    cannot run — it is simply not an engine absence.

    `have` IS THE CALLER'S, and that is the design rather than a parameter that got away. `apply`
    passes the target's index AFTER its own stage step, so this run's writes count as present;
    `plan` passes the index UNION this plan's own write destinations, because at plan time nothing
    has been written and the tracked-only predicate would red every first install.

    THE WALK IS `scan_entry_argv`'s (TOOL-dRedressedBar-17), asked for `[[gate_leg]]` alone, so the
    selfcheck ownership join grades an element by this same rule: a resolved text carrying `/` with
    nothing missing. Elements group per entry and leg name, in the order the walk yields them.
    """
    hits: dict[tuple[str, str], list[str]] = {}
    for eid, _src, _kind, name, _decl, s, miss in scan_entry_argv(
            descs, selection, target, deploy, ("[[gate_leg]]",)):
        if miss or "/" not in s:
            continue          # an unresolved token is the sibling branch's finding, not this
        if s not in have:
            hits.setdefault((eid, name), []).append(s)
    return [(eid, name, bad) for (eid, name), bad in hits.items()]


def scan_entry_argv(descs: dict[str, tuple[dict, str]], selection: list[str], target: pathlib.Path,
                    deploy: dict, kinds: tuple[str, ...]):
    """Yield every argv element the asked `kinds` declare for each entry in `selection`, resolved.

    ONE WALK, three readers (TOOL-dRedressedBar-17). `silenced_legs` asks for `[[gate_leg]]`,
    `resolve_adopter_argv` for `[adopt]`, and selfcheck's cross-entry ownership join for all four
    kinds: `[adopt]`, `[check]`, `[[gate_leg]]` and `[[regenerate]]`. Two walks beside each other
    disagreed on which element is a path, one grading the resolved text and one the declared, so
    one selfcheck output offered two populations that did not nest.

    Each yield is `(eid, source, kind, name, declared, resolved, missing)`, in selection order and,
    per entry, in the kind order above. `name` is the leg's name for `[[gate_leg]]` and `None`
    otherwise. Every element passes through `resolve_tokens` with the `target_context` of the entry
    that OWNS it, which is `source`: the entry itself, except for `[adopt]` under `[adopt] via`.

    THE `via` SOURCE CHOICE IS MADE HERE, ONCE. The `via` key's PRESENCE declares a delegate, so a
    value that is not a non-empty string naming a registry entry raises `KeyError` naming the entry,
    and never falls back to the entry's own argv: `via = ""` fell back, and agent-cap, which declares
    no argv of its own, resolved to nothing and CONFIGURE skipped it without a line. selfcheck's
    `via` rules refuse such a value first, with a reason, and pass this walk only the entries they
    left valid. A source declaring no argv yields nothing, and its context is never read.

    A kind outside the four raises `ValueError`, so a misspelt kind cannot read as an empty walk.
    """
    _bad_kinds = [k for k in kinds if k not in ("[adopt]", "[check]", "[[gate_leg]]",
                                                "[[regenerate]]")]
    if _bad_kinds:
        raise ValueError(f"scan_entry_argv: unknown argv kind(s) {_bad_kinds}")
    for eid in selection:
        d = descs[eid][0]
        if "[adopt]" in kinds:
            adopt = d.get("adopt") or {}
            src = eid
            if "via" in adopt:
                via = adopt.get("via")
                if not (isinstance(via, str) and via and via in descs):
                    raise KeyError(f"entry '{eid}' declares [adopt] via = {via!r}, which is not a "
                                   f"non-empty string naming a registry entry")
                src = via
            d_src = descs[src][0]
            argv = (d_src.get("adopt") or {}).get("argv") or []
            if argv:
                ctx_src = target_context(target, deploy, src, d_src)
                for a in argv:
                    s, miss = resolve_tokens(str(a), ctx_src)
                    yield (eid, src, "[adopt]", None, str(a), s, miss)
        if not any(k != "[adopt]" for k in kinds):
            continue
        ctx = target_context(target, deploy, eid, d)
        owned: list[tuple[str, str | None, list]] = []
        if "[check]" in kinds:
            owned.append(("[check]", None, (d.get("check") or {}).get("argv") or []))
        if "[[gate_leg]]" in kinds:
            owned += [("[[gate_leg]]", str(leg.get("name")), leg.get("argv") or [])
                      for leg in d.get("gate_leg", [])]
        if "[[regenerate]]" in kinds:
            owned += [("[[regenerate]]", None, blk.get("argv") or [])
                      for blk in d.get("regenerate") or []]
        for kind, name, argv in owned:
            for a in argv:
                s, miss = resolve_tokens(str(a), ctx)
                yield (eid, eid, kind, name, str(a), s, miss)


# ---- THE DECLARED ADOPTER-BAR DESTINATION SET (DEPL-cMendedVintage-21 S2) --------------------
# WHAT THESE ARE: not paths, but the SOURCE SPELLINGS this engine writes a destination through.
# Every path an adopter's whole bar reads is TARGET-supplied — the gate-leg manifest is whatever
# that target's `[gate_runner].file` names — so there is no literal path here to declare, and a
# declaration by literal would grade nothing.
#
# A DECLARED POPULATION, never a glob. The routing assertion in the self-test walks this module's
# own syntax, follows every name assigned from one of these spellings through its path-shaped
# derivations, and refuses a direct write to any of them. It grades THE DECLARED MEMBERS ONLY: a
# destination nobody added here is a destination nobody grades, and the assertion would read as
# coverage it does not have. Adding a member is meant to be a deliberate act.
#
# `receipt_path` IS THE SECOND MEMBER (TOOL-dRedressedBar-17): `.governance/install.json`, which
# the adopter's `receipt sync` leg reads and the next `apply`, `update` and `adopt` parse. Its writes
# were a plain `write_text`, so an exception mid-write left a truncated receipt the next run crashed
# on or read as empty. Every one of them — `apply`'s early, re-stamp and RECEIPT writes, `update`'s
# three and `adopt`'s one — now routes through `write_atomic`, and the assertion reds on any left.
#
# `"install.sums"` IS THE THIRD (TOOL-dRedressedBar-19 S40): `.governance/install.sums`, the flat
# sidecar of the receipt that `check` compares with it both ways. It is written beside the receipt by
# ONE writer, `write_install_receipt` (TOOL-dSafePassage-62 S2), which `apply`'s RECEIPT step,
# `update`'s write before its step walk and its three after it, and `adopt`'s one all call: each file
# through `write_atomic` and the sidecar BEFORE its receipt, so an interrupt between the two leaves a
# new sidecar beside the old receipt, which `check` reports until the next apply rewrites both, and
# never a truncated sidecar.
ADOPTER_BAR_PATHS = ('gr["file"]', 'receipt_path', '"install.sums"')


# The one atomic writer moved to `upgrade_steps.py` (TOOL-dSafePassage-26 S15), so the step
# program and the walk write through the same function; govkit's callers read it here.
write_atomic = upgrade_steps.write_atomic


def derive_kit_attestations(root: pathlib.Path, to_commit: str) -> list[dict]:
    """TOOL-dQuietDisk-14 S1 to S4. Which kits gov's own green held runs proved, by content.

    One `{"kit", "digest", "gov_commit", "sources", "legs"}` per entry whose every `subject = "kit"`
    `[[gate_leg]]` holds a held-tier record, `<git common dir>/gate-selftest-last/<name key>`, the
    file `run-gates.sh` writes after a first-attempt green on a clean, unmoved tree. The record's
    `row` must equal the runner's row hash of the leg's current manifest row, and every attested
    `(source, gov_oid)` pair, the entry's `EPOCH_ROLES` survivors and those of every entry it
    requires transitively, must name the same blob at the record's `sha` as at `to_commit`. The
    digest is the SHA-256 of the sorted `<source>TAB<gov_oid>LF` lines; `sources` is that list.

    The record's `sha` is read for blob identity only, never as a verdict. The survivors come from
    the working tree's descriptors, as `cmd_shipped` resolves them, so a `to_commit` other than
    HEAD answers `[]`. A failure at any step costs that entry its attestation, never the caller's
    write, and every blob is asked through one `git cat-file --batch-check`.
    """
    root = pathlib.Path(root)
    try:
        if git(root, "rev-parse", "HEAD").strip() != to_commit:
            return []
        descs = read_shipped_descriptors(root)
        manifest = json.loads(resolve_tool_path(root, "gate-legs.json").read_text(encoding="utf-8"))
        common = pathlib.Path(git(root, "rev-parse", "--git-common-dir").strip())
    except (Refusal, OSError, ValueError):
        return []
    rows = {str(m.get("name")): m for m in manifest if isinstance(m, dict)} \
        if isinstance(manifest, list) else {}
    held = (common if common.is_absolute() else root / common) / "gate-selftest-last"
    # THE RUNNER'S ROW HASH, its declarative keys read from their one home beside the runner, loaded
    # by path as `regen.py` is. Where that file will not load, the whole row is hashed, the runner's
    # own fallback, so a record earned under the tuple reads stale rather than attesting.
    keys: tuple = ()
    rg_home = (descs.get("run-gates", ({}, ""))[0].get("home") or "").rstrip("/")
    if rg_home and (root / rg_home / "held_halves.py").is_file():
        saved = list(sys.path)
        try:
            spec = importlib.util.spec_from_file_location(
                "gov_held_halves", str(root / rg_home / "held_halves.py"))
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            keys = tuple(mod.DECLARATIVE_LEG_KEYS)
        except Exception:
            keys = ()
        finally:
            sys.path[:] = saved
    legs = {eid: [g for g in (d.get("gate_leg") or []) if isinstance(g, dict) and g.get("subject") == "kit"]
            for eid, (d, _p) in descs.items()}
    legs = {eid: gs for eid, gs in legs.items() if gs}
    # The `requires` closure at `to_commit`, through the one vintage reader; `None` is unknown.
    requires: dict[str, list[str] | None] = {}
    frontier = sorted(legs)
    while frontier:
        try:
            at, unknown = read_requires_at(root, to_commit, frontier)
        except Refusal:
            at, unknown = {}, {e: "" for e in frontier}
        for e in frontier:
            requires[e] = None if e in unknown or e not in at else [str(x) for x in at[e][0]["requires"]]
        frontier = sorted({x for e in frontier for x in (requires[e] or []) if x not in requires})
    survivors: dict[str, set[str] | None] = {}
    candidates: dict[str, tuple[set[str], list[dict]]] = {}
    for eid in sorted(legs):
        members, todo = {eid}, [eid]
        while todo:
            nxt = requires.get(todo.pop())
            if nxt is None:
                members = set()
                break
            todo += [x for x in nxt if x not in members]
            members |= set(nxt)
        srcs: set[str] = set()
        for m in sorted(members):
            if m not in survivors:
                try:
                    survivors[m] = {row["src"] for row in resolve_entry(
                        root, descs[m][0], canonical_ctx(m))["survivors"]
                        if row.get("src") and row["role"] in EPOCH_ROLES} if m in descs else None
                except Refusal:
                    survivors[m] = None
            if survivors[m] is None:
                srcs = set()
                break
            srcs |= survivors[m]
        evidence: list[dict] = []
        for g in legs[eid] if srcs else []:
            name = str(g.get("name"))
            try:
                lines = (held / hashlib.sha1(name.encode()).hexdigest()[:16]).read_text(
                    encoding="utf-8").splitlines()
            except OSError:
                break
            rec = dict(ln.rstrip("\r").split("\t", 1) for ln in lines if "\t" in ln)
            row = rows.get(name)
            if row is None or not rec.get("sha") or rec.get("row") != hashlib.sha1(json.dumps(
                    {k: v for k, v in row.items() if k not in keys}, sort_keys=True).encode()).hexdigest():
                break
            evidence.append({"name": name, "sha": rec["sha"], "row": rec["row"]})
        else:
            if srcs and evidence:
                candidates[eid] = (srcs, evidence)
    asks = sorted({f"{c}:{s}" for srcs, ev in candidates.values()
                   for c in {to_commit, *(e["sha"] for e in ev)} for s in srcs if "\n" not in s})
    if not asks:
        return []
    out = subprocess.run(["git", "-C", str(root), "cat-file", "--batch-check"], capture_output=True,
                         input="".join(f"{a}\n" for a in asks).encode("utf-8"), check=False)
    answers = out.stdout.decode("utf-8", "replace").splitlines() if out.returncode == 0 else []
    oids = {a: ans.split()[0] for a, ans in zip(asks, answers)
            if len(ans.split()) == 3 and ans.split()[1] == "blob"}
    attestations: list[dict] = []
    for eid, (srcs, ev) in sorted(candidates.items()):
        pairs = sorted((s, oids.get(f"{to_commit}:{s}")) for s in srcs)
        if any(o is None for _s, o in pairs) or any(
                oids.get(f"{e['sha']}:{s}") != o for e in ev for s, o in pairs):
            continue
        attestations.append({
            "kit": eid,
            "digest": hashlib.sha256("".join(f"{s}\t{o}\n" for s, o in pairs).encode("utf-8")).hexdigest(),
            "gov_commit": to_commit, "sources": [[s, o] for s, o in pairs], "legs": ev})
    return attestations


def write_install_receipt(target: pathlib.Path, receipt_path: pathlib.Path, doc: dict,
                          attest: tuple[pathlib.Path, str] | None = None) -> list[dict] | None:
    """Write `.governance/install.sums` from every `doc["files"]` row carrying `sha256`, then the
    receipt `doc` at `receipt_path`, each through `write_atomic` and in that order
    (TOOL-dRedressedBar-19 S40). The one writer of the pair (TOOL-dSafePassage-62 S2).

    TOOL-dQuietDisk-14 S5. With `attest=(root, to_commit)` the top-level `attestations` key is set
    from `derive_kit_attestations` before the write, replacing any the document held, and the list
    is returned for the caller's count line. A key new to the document goes before `steps`, which
    stays the receipt's last key. Without it the document is written as given and None returned;
    `install.sums` is derived from `files` alone either way."""
    att = None
    if attest is not None:
        att = derive_kit_attestations(*attest)
        if "attestations" not in doc and "steps" in doc:
            steps = doc.pop("steps")
            doc["attestations"] = att
            doc["steps"] = steps
        else:
            doc["attestations"] = att
    write_atomic(target / ".governance" / "install.sums",
                 "".join(f"{f['sha256']}  {f['path']}\n" for f in doc["files"] if "sha256" in f))
    write_atomic(receipt_path, json.dumps(doc, indent=2) + "\n")
    return att


def derive_receipt_schema(prior) -> dict:
    """The `schema` and `steps` keys of the receipt `apply` or `adopt` writes over `prior`, the
    parsed receipt the run rewrites, or None for a first install (TOOL-dSafePassage-3 S5).

    A first install is born at RECEIPT_SCHEMA with an empty `steps`. A prior at schema 4 or more
    keeps its schema and, where it holds the key, its `steps` verbatim: the field records EVENTS,
    so D2's rule holds for it and a re-run never re-measures it. Any other prior — below 4, no
    `schema`, a non-int, or `{}` for a receipt `--re-adopt` could not parse — is written at 3 with
    no `steps`, so only the step govkit/receipt-schema-4 lifts an existing receipt to 4. A carried
    `steps` is not checked here: `check` reports a malformed one through `read_step_states`."""
    if prior is None:
        return {"schema": RECEIPT_SCHEMA, "steps": []}
    s = prior.get("schema") if isinstance(prior, dict) else None
    if isinstance(s, int) and not isinstance(s, bool) and s >= 4:
        return {"schema": s, **({"steps": prior["steps"]} if "steps" in prior else {})}
    return {"schema": 3}


def check_leg_claimable(argv: list[str], runner_leg: object) -> bool:
    """DEPL-aRepatriatedFork-17 S8. Is the runner's same-named leg gov's own, by its resolved argv?

    EXACT equality over the argv list and nothing looser: a claim is an ownership record, and a
    near-miss accepted here is a target's command recorded as gov's."""
    return isinstance(runner_leg, dict) and runner_leg.get("argv") == argv


def write_gate_legs(verb: str, target: pathlib.Path, deploy: dict, gr: dict,
                    descs: dict[str, tuple[dict, str]], selection: list[str],
                    receipt: dict | None, have: set[str], r: Report,
                    orders: list[dict] | None = None,
                    carry_out_of_scope: bool = False,
                    refuse_bad_runner: bool = True) -> tuple[list[dict], bool]:
    """Resolve the selected kits' gate legs and either write them into the target's runner or
    withhold them, returning `(emitted, legs_withheld)` for the caller's receipt
    (DEPL-cMendedVintage-13 S1).

    ONE IMPLEMENTATION, TWO VERBS. `apply` called this inline and `update` never emitted at all, so
    every `[[gate_leg]]` gov started shipping reached an adopter only on the verb that overwrites
    engine bytes unconditionally. The ownership rules here have been got wrong twice in this
    engine's recorded history — once by blanking `emitted` on the withheld path, once on the
    non-manifest branch — and a second copy would be a third occasion.

    WHAT THE CALLER DECIDES, and why each one is a parameter rather than a branch on `verb`:

    `have` is the caller's index read, exactly as `silenced_legs` takes one. `apply` reads it after
    its stage step so this run's own writes count as present; `update` reads it after its write loop
    AND after its verify pass, so a kit whose writes were reverted is graded against the tree that
    actually survived.

    `refuse_bad_runner` splits on WHAT HAS ALREADY HAPPENED. `apply` raises, and raising is right
    there because nothing has been written when this step is reached. In `update` the bytes are
    already on disk, so an abort would leave the target updated with an un-restamped receipt and no
    emission — a wedge recorded against this step twice.

    `carry_out_of_scope` is S4, and both verbs now pass it, because both keep every claimed kit in
    the receipt's `kits`. `update` narrows which rows it classifies and leaves `kits` whole; `apply`
    keeps `kits` and `files` whole for every claimed kit its selection did not name
    (TOOL-dRedressedBar-12). Either way an out-of-scope kit is still claimed, so its ownership rows
    must survive this run (TOOL-dRedressedBar-16). The same-argv rule (`check_leg_claimable`,
    DEPL-aRepatriatedFork-17 S8) cannot stand in for the carry: it claims a leg only while gov's
    resolved argv equals the runner's, and an argv gov has changed is never claimable, so a kit
    whose row this run dropped would be refused by either verb once gov changed that leg's argv.
    The non-manifest branch's ORDER lists every claimed kit's legs under the carry, the selection's
    first and then each carried kit gov's registry still declares, in the receipt's `kits` order
    (TOOL-dRedressedBar-23): the file is rewritten whole, so listing the selection's alone dropped a
    carried kit's legs from it while `emitted` kept them. Each carried leg takes the D7 test below,
    and a carried kit's silenced leg is listed under WITHHELD and raises NO problem: the manifest
    branch resolves no carried kit's leg and so raises none for the same selection, and one
    selection must not get two exit codes by runner kind. The run that selected the kit raised it.

    `orders` is `apply`'s list and `update` passes None: the non-manifest branch writes the same
    order at the same path either way, and `update` maintains no `orders` list at BASE. Minting one
    here would put a second writer on a field `apply` owns.
    """
    prior = list(((receipt or {}).get("gate_runner") or {}).get("emitted", []))
    emitted: list[dict] = []
    # Set on the WITHHELD path below, and recorded in the receipt so a later reader can tell a run
    # that wrote its legs from one that carried the previous run's rows forward. Without it the two
    # receipts are byte-identical and the withheld fact lives only in stdout nobody kept.
    _legs_withheld = False
    # TOOL-aScouredKit-11. The write-back below used to be guarded on the GLOBAL `r.problems`,
    # accumulated since step 1, while LEGS is step 9 — so ANY earlier problem, including a by-design
    # one, withheld the manifest for every kit in the run. Measured: a `--all` install recorded 57
    # emitted legs in the receipt and wrote no manifest anywhere, which is zero gate coverage under
    # a receipt claiming full coverage. This snapshot is what makes the guard mean "did THIS step
    # fail", which is the question the comment at the loop below already thought it was asking.
    _legs_problems_before = len(r.problems)
    # D7, from the aScouredKit closing review. `-6`'s bar was built INSIDE the manifest branch, so
    # the `else:` below — taken whenever `[gate_runner].kind` is `none` or absent, which is the
    # normal state of a target that has not promoted a runner — looped the same legs and wrote every
    # one into the outbox order as a written INSTRUCTION to the adopter, unfiltered and with no
    # finding anywhere. On a manifest target the same leg reds and is withheld. That is
    # `gate the CLASS, not the instance` broken one branch over from the unit that closed the class,
    # and no `-6` arm could see it because every fixture declared `kind = "manifest"`.
    #
    # TOOL-dRedressedBar-23 S2. Under the carry, the claimed kits outside `selection` that `descs`
    # declares, bound ONCE in the receipt's `kits` order, and `_silenced` asked of them too, so the
    # order branch lists their legs through the same test the selection's take.
    _carried_kits = ([k for k in (receipt or {}).get("kits") or []
                      if k not in selection and k in descs] if carry_out_of_scope else [])
    _silenced = {(eid, nm): bad for eid, nm, bad in
                 silenced_legs(descs, [*selection, *_carried_kits], target, deploy, have)}
    _silenced_found: list[str] = []
    if gr.get("kind") == "manifest":
        rf = target / gr["file"]
        _bad_runner = None
        try:
            existing = json.loads(rf.read_text(encoding="utf-8")) if rf.is_file() else []
        except json.JSONDecodeError:
            existing, _bad_runner = [], f"the declared runner file {gr['file']} is not valid JSON"
        if _bad_runner is None and not isinstance(existing, list):
            _bad_runner = f"the declared runner file {gr['file']} is not a JSON list"
        if _bad_runner is not None:
            # S5. THE ONE PLACE THE TWO VERBS CANNOT SHARE A DISPOSITION, for the reason the
            # docstring gives: `apply` has written nothing yet and `update` has written everything.
            # The residue S6's atomic write cannot reach is a runner malformed for some OTHER reason
            # — hand-edited, or truncated by a prior vintage of this code — and this is that case,
            # reported by name with both remedies rather than aborted over.
            if refuse_bad_runner:
                raise Refusal(_bad_runner)
            r.fail(f"{_bad_runner} — no gate leg was emitted this run. The bytes this run wrote are "
                   f"KEPT and the receipt is NOT re-stamped, so the next run reclassifies from the "
                   f"vintage these rows are actually at. Restore that file from this target's own "
                   f"history, or repair it by hand, and re-run")
            return prior, False
        owned = {e["name"] for e in prior}
        by_name = {e.get("name"): i for i, e in enumerate(existing)}
        # S1/S2. THE BAR RUNS AFTER THE CALLER'S OWN WRITE STEP AND NOWHERE EARLIER, and the
        # placement is load-bearing rather than incidental: the index `have` carries already
        # includes this run's own writes. The identical predicate at preflight would red every
        # first install at every adopter.
        #
        # THE FINDINGS ARE HELD AND RAISED AFTER THE WRITE-BACK, which is guarded by the
        # problem-count comparison below. Calling `r.fail` inside the loop suppressed the manifest
        # write for EVERY leg, so one defective leg silently took the healthy ones with it — the
        # install "stood" while the target's runner stayed empty.
        for eid in selection:
            d, _p = descs[eid]
            ctx = target_context(target, deploy, eid, d)
            for leg in d.get("gate_leg", []):
                nm = leg.get("name")
                argv, miss = [], []
                for a in leg.get("argv", []):
                    s, m = resolve_tokens(a, ctx)
                    argv.append(s)
                    miss += m
                if miss:
                    r.fail(f"leg '{nm}' argv still carries {miss[0]} after rendering — a leg wired "
                           f"to an unresolved token is broken forever; a dropped GUARD only costs "
                           f"an unnecessary run, which is why the two are not symmetric")
                    continue
                # S2. The SILENCED-LEG bar, doing exactly what the sibling branch below does: name
                # the kit, the leg and every offending element, then `continue` without writing the
                # row. NOT a `Refusal` — the condition is a defect in a GOV-authored descriptor, and
                # aborting the adopter's whole install over it hands them a failure with no local
                # fix. `r.fail` already yields a named problem and exit 1 with the install intact.
                _bad = _silenced.get((eid, nm))
                if _bad:
                    _silenced_found.append(
                        f"entry '{eid}' declares gate leg '{nm}' whose argv names "
                        f"{', '.join(_bad)}, which this target does not hold — emitting it would "
                        f"record coverage in the receipt for a leg that cannot run. The leg is "
                        f"NOT written; the rest of the install stands")
                    continue
                guards, dropped = [], []
                for g in leg.get("guard", []) or []:
                    s, m = resolve_tokens(g, ctx)
                    if m:
                        dropped.append((g, f"unresolved token '{m[0]}'"))
                    elif not any(t == s.rstrip("/") or t.startswith(s.rstrip("/") + "/")
                                 for t in have if t):
                        dropped.append((s, "matches no tracked path in the target"))
                    else:
                        guards.append(s)
                if nm in by_name and nm not in owned:
                    # DEPL-aRepatriatedFork-17 S8. A LEG GOV WROTE IS CLAIMED, NOT REFUSED. The same
                    # name AND the same resolved argv is gov's leg by construction, so ownership is
                    # recorded rather than the whole emission refused. Anything else still refuses,
                    # naming both argvs, so a target cannot launder a different command into the
                    # receipt under gov's name.
                    if check_leg_claimable(argv, existing[by_name[nm]]):
                        owned.add(nm)
                        print(f"  claimed   leg '{nm}' — the target's runner carries it with gov's "
                              f"own argv, so it is recorded as emitted")
                    else:
                        raise Refusal(
                            f"the target's runner already has a leg named '{nm}' and this target's "
                            f"receipt does not claim it — overwriting a leg the target wrote "
                            f"silently deletes their own coverage. The runner's argv is "
                            f"{json.dumps((existing[by_name[nm]] or {}).get('argv'))} and gov's is "
                            f"{json.dumps(argv)}")
                # SUBJECT TRAVELS. Without this the field never reaches an adopter and the whole
                # mechanism stops at this repo's edge — a target would receive every kit self-test as
                # an ordinary bar leg, which is the defect the unit exists to remove.
                # Defaulted to `repo`, because an undeclared leg belongs ON the bar: the other
                # default silently removes a leg the descriptor never spoke about.
                # SUBJECT IS EMITTED ONLY WHERE THE TARGET CAN READ IT. The leg manifest has a
                # PINNED key set, asserted by the `run-gates canary` leg that the run-gates
                # kit ships and that runs on every adopter's bar — and that pin did not carry
                # `subject` before this build. Writing the key into a tree whose run-gates predates
                # it reds their canary as a side effect of a routine scoped install, which is the
                # deployer breaking a target's gate while installing something else.
                # The floor is read from the TARGET's installed runner, not assumed.
                row = {"name": nm, "argv": argv}
                # THE TAG TRAVELS verbatim beside the name, and only into a runner whose canary's
                # `LEG_KEYS` admits it, at LEG_KEY_FLOORS' row for it (TOOL-dWitnessedBar-12 S5).
                if leg.get("tag") is not None and check_target_reads_subject(
                        target, deploy, descs, floor=LEG_KEY_FLOORS["tag"]):
                    row["tag"] = leg["tag"]
                if check_target_reads_subject(target, deploy, descs):
                    row["subject"] = leg.get("subject") or "repo"
                    # IMPURE TRAVELS under the same reader check (TOOL-aRoutedQuill-12 S5): the
                    # run-gates canary has carried the key since run-gates 1.0, so a runner that
                    # reads `subject` reads it too, and a leg graded on the commit graph is not cached.
                    # A descriptor's `reads` TRAVELS AS THE LEGACY `impure` (TOOL-aSparedSpawn-13 S1),
                    # its reasons joined: every runner reads `impure` as never-reuse, whatever its
                    # version, so an adopter's verdict keeps its meaning and no canary meets a key
                    # its pinned set predates. The `paths` member stays behind (TOOL-aLoweredFloor-7 S7):
                    # a set is proven against gov's tree alone, and joined in it would stop that leg's
                    # reuse in every adopter.
                    if leg.get("impure"):
                        row["impure"] = leg["impure"]
                    elif derive_impure_reason(leg.get("reads")):
                        row["impure"] = derive_impure_reason(leg.get("reads"))
                if guards:
                    row["guard"] = guards      # OMITTED, never `[]`, when everything dropped
                # DOC READS TRAVEL, all or nothing, and only into a runner that reads them: below
                # DOC_READS_FLOOR_RUN_GATES the target's canary pins a key set without it, and a
                # routine install would red their bar. TOOL-dThriftyLanding-4.
                _dr, _dr_why = derive_doc_reads(leg, ctx, have)
                if _dr is not None and check_target_reads_subject(
                        target, deploy, descs, floor=DOC_READS_FLOOR_RUN_GATES):
                    row["doc_reads"] = _dr
                elif _dr_why:
                    print(f"govkit {verb} — gate leg '{nm}': doc_reads omitted ({_dr_why}), so it "
                          f"runs on every doc-only push")
                # THE PURPOSE TRAVELS verbatim, and only into a runner whose canary's `LEG_KEYS`
                # admits it, at LEG_KEY_FLOORS' row for it (TOOL-dWitnessedBar-19 S8).
                if leg.get("purpose") is not None and check_target_reads_subject(
                        target, deploy, descs, floor=LEG_KEY_FLOORS["purpose"]):
                    row["purpose"] = leg["purpose"]
                # THE COMMIT-TIME ARGV TRAVELS, each element resolved as `argv`'s is, and only into a
                # runner whose `LEG_KEYS` admits it, at LEG_KEY_FLOORS' row (TOOL-dWitnessedBar-10 S1).
                # An element left unresolved is a named problem and the key is not written, so the hook
                # never runs a literal token at every commit; the row's bar half still lands.
                if leg.get("precommit") is not None and check_target_reads_subject(
                        target, deploy, descs, floor=LEG_KEY_FLOORS["precommit"]):
                    _pc, _pc_miss = [], []
                    for a in leg["precommit"]:
                        s, m = resolve_tokens(a, ctx)
                        _pc.append(s)
                        _pc_miss += m
                    if _pc_miss:
                        r.fail(f"leg '{nm}' precommit still carries {_pc_miss[0]} after rendering — a "
                               f"commit-time argv wired to an unresolved token fails every commit")
                    else:
                        row["precommit"] = _pc
                # THE CEILING TRAVELS where the descriptor declares one and the target's runner is
                # at CEILING_FLOOR_RUN_GATES or later, carried verbatim: the descriptor is
                # gov-authored and the leg factory's gate (`--conform`, its `ceiling` arm) grades its
                # shape. No fallback to gov's manifest, which would bound every leg rather than the
                # declaring ones. DEPL-aBenchedProbe-2.
                _ce = leg.get("ceiling") if check_target_reads_subject(
                    target, deploy, descs, floor=CEILING_FLOOR_RUN_GATES) else None
                if _ce is not None:
                    row["ceiling"] = _ce
                if nm in by_name:
                    prev = next((e for e in owned and prior if e["name"] == nm), None)
                    # DEPL-cMendedVintage-22. THE SUBJECT OF THIS COMPARISON IS THE TARGET, and for
                    # two vintages it was not: this compared `prev`, the receipt's record of what
                    # gov last wrote, against `argv`/`guards`, this run's fresh resolution of GOV's
                    # OWN descriptor. Both operands came from gov and the target's row was assigned
                    # on the line below and read by nothing, so the check was wrong in both
                    # directions at once and both were reproduced on scratch fixtures first.
                    #
                    # Wrong on the way IN: a target's hand-edit of a row gov owns went undetected
                    # and the line below silently overwrote it — the class this message reports.
                    #
                    # Wrong on the way OUT, and this is the one that wedged adopters: any gov-side
                    # argv change made the predicate true on a manifest BYTE-IDENTICAL to what gov
                    # wrote, the `continue` withheld the whole manifest for every healthy leg, the
                    # withheld path re-stamped the receipt with the same prior rows, and the next
                    # run compared identically. `apply` reaches this with the same operands, so the
                    # documented fallback did not clear it either. Measured, on both verbs.
                    #
                    # `prev` stays the OWNERSHIP record and stops being the comparison subject. A
                    # target that never touched the row compares equal however far gov's descriptor
                    # has moved, so the wedge cannot form and gov's fresh `row` lands — which is
                    # what a new vintage means. NOT all three operands: a run that refuses whenever
                    # any pair disagrees cannot tell a new vintage from a tampered row, which is
                    # this defect one level up rather than a stricter version of the fix.
                    tgt = existing[by_name[nm]]
                    if prev and (tgt.get("argv") != prev.get("argv")
                                 or tgt.get("guard", []) != prev.get("guard", [])
                                 # a hand-widened doc_reads is the adopter's coverage; overwriting it
                                 # with gov's narrower list skips their leg (TOOL-dThriftyLanding-12)
                                 or tgt.get("doc_reads") != prev.get("doc_reads")):
                        r.fail(f"leg '{nm}' in the target differs from what the receipt recorded — "
                               f"reporting drift rather than replacing it; ownership of the NAME is "
                               f"not ownership of the ROW")
                        continue
                    # THE KEEP RULE (DEPL-aBenchedProbe-2 S4). A ceiling on the target's row that
                    # differs from the one the receipt recorded is the adopter's own bound, so it
                    # is written back and reported, never refused: it sits outside the drift
                    # comparison above and cannot withhold the manifest. The receipt still records
                    # gov's value, so a kept bound keeps differing and stays kept, while a row the
                    # adopter never touched matches and takes gov's new value. WHAT IT DOES NOT DO:
                    # it does not preserve a DELETED key (an absent ceiling takes gov's value
                    # back), and it validates no value, kept or emitted.
                    if "ceiling" in tgt and tgt["ceiling"] != (prev or {}).get("ceiling"):
                        row["ceiling"] = tgt["ceiling"]
                        print(f"govkit {verb} — gate leg '{nm}': kept the target's ceiling "
                              f"{tgt['ceiling']!r} (gov's is {_ce!r}); a ceiling the receipt did "
                              f"not record is the target's own")
                    existing[by_name[nm]] = row
                else:
                    existing.append(row)
                # THE STAGE CLAIM TRAVELS like the ceiling, verbatim with no fallback and silent
                # below STAGE_FLOOR_RUN_GATES, and is set on the placed row after the keep rule,
                # which can append `ceiling`, so it stays the row's last key. TOOL-dDeclaredLoop-46.
                if leg.get("stage") is not None and check_target_reads_subject(
                        target, deploy, descs, floor=STAGE_FLOOR_RUN_GATES):
                    row["stage"] = leg["stage"]
                # THE RECEIPT CARRIES SUBJECT TOO, and not only so the caller's summary can count
                # it. The receipt is what a later run reads to decide what this deployer owns; a
                # field that reaches the target's manifest but not the receipt is a field no drift
                # check can ever see move. The first draft omitted it and the summary silently
                # counted zero — an `if n_kit:` that is never true prints nothing and reads exactly
                # like a kit with no self-tests. TOOL-dUnstalledConvoy-26.
                emitted.append({"name": nm, "kit": eid, "argv": argv, "guard": guards,
                                # .get, NOT a subscript. TOOL-aBoundedCeiling-5 S6: the key three
                                # lines up is set CONDITIONALLY on check_target_reads_subject, and
                                # was read here UNCONDITIONALLY -- so `govkit apply` raised
                                # KeyError against any target below the version floor. It survived
                                # because selftest.py exercises the predicate directly and never
                                # runs a full apply on a below-floor fixture. Found by the spec
                                # audit of a unit that was about to copy this seam verbatim.
                                "subject": row.get("subject"),
                                "doc_reads": row.get("doc_reads"),
                                # gov's computed value, never a kept one: the S4 keep rule above
                                # compares the target against THIS, so recording the kept value
                                # would let the next run overwrite the adopter's bound.
                                "ceiling": _ce,
                                "guard_dropped": [{"spec": a, "why": b} for a, b in dropped],
                                "history_depth": leg.get("history_depth")})
                if dropped and not guards:
                    print(f"govkit {verb} — gate leg '{nm}': UNGUARDED "
                          f"({len(dropped)} guard(s) dropped: {dropped[0][1]})")
        # A RETIRED KIT'S LEG LEAVES WITH THE KIT (TOOL-dHomeGraded-1 S5). The carry below keeps every
        # prior row whose kit is outside this run's scope, and a retired kit is outside every scope,
        # so its row stayed in the runner after its files were withdrawn and ran a deleted script:
        # agent-instructions' wiring leg exited 127 on every adopter that took its retirement. A row
        # is ORPHANED when its kit is in no descriptor gov reads AND no descriptor declares a leg of
        # its name, so a renamed kit whose successor carries the leg keeps it through the claim path
        # above. An orphan whose runner row still holds the recorded argv is gov's and is removed;
        # one the target changed is left in the runner as theirs. Either way the receipt stops
        # claiming it, since gov no longer ships anything that could stand behind it.
        _declared = {leg.get("name") for _d, _p in descs.values() for leg in _d.get("gate_leg", [])}
        _orphaned = {e.get("name") for e in prior
                     if e.get("kit") and e.get("kit") not in descs and e.get("name") not in _declared}
        for _e in (e for e in prior if e.get("name") in _orphaned):
            _at = next((i for i, row in enumerate(existing) if row.get("name") == _e.get("name")), None)
            if _at is not None and existing[_at].get("argv") == _e.get("argv"):
                del existing[_at]
                print(f"  dropped   leg '{_e.get('name')}' — kit {_e.get('kit')} is in no descriptor "
                      f"gov reads and no descriptor declares the leg")
            elif _at is not None:
                print(f"  released  leg '{_e.get('name')}' — kit {_e.get('kit')} is in no descriptor, "
                      f"and the runner's row differs from the one recorded, so it stays as the "
                      f"target's own")
        if len(r.problems) == _legs_problems_before:
            rf.parent.mkdir(parents=True, exist_ok=True)
            # S6, AND SINCE DEPL-cMendedVintage-21 IT IS ONE HELPER RATHER THAN THIS SITE'S OWN
            # THREE LINES. A crash mid-write leaves the PREVIOUS manifest rather than a truncated
            # one. Two verbs now write a file an adopter's whole bar reads, and the failure mode
            # disappears rather than gaining a recovery procedure.
            #
            # NOT A STYLE CHOICE, and this is the point of the extraction: written in place here,
            # the mitigation passes every byte-comparing criterion identically, so it could be
            # dropped and nothing would go red. `write_atomic` has the self-test's routing
            # assertion over it, which reds the moment this line becomes a direct write again.
            write_atomic(rf, json.dumps(existing, indent=2, ensure_ascii=False) + "\n")
            subprocess.run(["git", "-C", str(target), "add", "--", gr["file"]],
                           capture_output=True, check=False)
            print(f"govkit {verb} — gate legs: emitted {len(emitted)} into {gr['file']}")
            # S4, AND IT IS THE LAST THING THAT HAPPENS TO THIS LIST, so the count printed above
            # stays "what this run built". Keyed on the KIT and not on the leg name: a row whose kit
            # is outside this run's scope is carried through untouched, while keying on the name
            # would silently drop a leg whose kit was renamed between vintages — a rename this
            # engine handles elsewhere and must not undo here. A prior row with no `kit` at all is
            # carried too, which is the safe direction: this run cannot prove it owns one.
            if carry_out_of_scope:
                _scope = set(selection)
                emitted = [e for e in prior if e.get("kit") not in _scope
                           and e.get("name") not in _orphaned] + emitted
        else:
            # WITHHELD IS SAID OUT LOUD. Silence here is what let a target end up with no manifest
            # and a receipt claiming N emitted legs it never wrote.
            print(f"govkit {verb} — gate legs: WITHHELD from {gr['file']} — "
                  f"{len(r.problems) - _legs_problems_before} problem(s) were raised while "
                  f"resolving legs, so the {len(emitted)} leg(s) this step built are NOT written. "
                  f"Fix those problems and re-run; earlier steps' problems no longer suppress this.")
            # THE RECEIPT KEEPS THE PREVIOUS RUN'S ROWS, and does NOT get this run's discarded list
            # and does NOT get blanked. Both wrong answers were written before this comment was.
            #
            # `emitted` is OWNERSHIP OF A NAME, not a claim about this run: `owned` at the top of
            # this branch derives from it, and a leg name present in the target's runner but absent
            # from `owned` raises "the target's runner already has a leg named X and this target's
            # receipt does not claim it". So blanking it WEDGES the target permanently — every
            # later apply refuses the legs this deployer itself wrote, and `--re-adopt` carries the
            # blanked receipt forward. Caught by the aScouredKit closing review, one round after
            # the spec that asked for the blanking.
            #
            # Carrying THIS run's built list forward would be the other error: it would claim rows
            # that are not in any file. The manifest on disk is exactly what the last successful
            # run left, so the previous receipt's rows are the true ownership set.
            emitted = list(prior)
            _legs_withheld = True
    else:
        (target / ".governance" / "outbox").mkdir(parents=True, exist_ok=True)
        lines = ["# gate legs — ORDERED, not emitted", ""]
        _withheld: list[str] = []
        # THE SELECTION'S LEGS, THEN EVERY CARRIED KIT'S (TOOL-dRedressedBar-23 S2), because this
        # file is rewritten whole and a claimed kit's legs are still the adopter's to wire.
        for eid in [*selection, *_carried_kits]:
            d, _p = descs[eid]
            ctx = target_context(target, deploy, eid, d)
            for leg in d.get("gate_leg", []):
                nm = leg.get("name")
                _argv = ' '.join(resolve_tokens(a, ctx)[0] for a in leg.get("argv", []))
                # D7. The SAME bar the manifest branch runs. Writing a leg into an adopter's ORDER
                # is telling them to wire it by hand; doing that for a leg whose engine gov never
                # ships is worse than emitting it into a runner, because a human then does the work.
                _bad = _silenced.get((eid, nm))
                if _bad:
                    _withheld.append(f"- {nm}: {_argv}\n  WITHHELD — names {', '.join(_bad)}, "
                                     f"which this target does not hold and no kit ships here")
                    # A CARRIED kit's withheld leg is listed and raises nothing, for the reason the
                    # docstring's carry paragraph gives.
                    if eid in _carried_kits:
                        continue
                    _silenced_found.append(
                        f"entry '{eid}' declares gate leg '{nm}' whose argv names "
                        f"{', '.join(_bad)}, which this target does not hold — ordering it would "
                        f"tell the adopter to wire a leg that cannot run. It is listed under "
                        f"WITHHELD in the order rather than as an instruction")
                    continue
                lines.append(f"- {nm}: {_argv}")
        lines += ["", "Nothing in this target runs these yet."]
        if _withheld:
            # LISTED, never dropped. An order that silently omits a leg is indistinguishable from a
            # kit that declares none, and the adopter is the one who has to notice.
            lines += ["", "## WITHHELD — gov does not ship the engine these run", ""] + _withheld
        (target / ".governance" / "outbox" / "gate-legs.md").write_text(
            "\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        # S7. `apply` RECORDS THE ORDER AND `update` DOES NOT. The path is unchanged, so a row a
        # previous `apply` recorded stays true and this refresh costs the reader nothing; a second
        # writer on a list one verb owns would cost them the ability to tell who wrote it.
        if orders is not None:
            orders.append({"kind": "gate-legs", "id": "gate-legs",
                           "path": ".governance/outbox/gate-legs.md"})
        # OWNERSHIP IS CARRIED FORWARD HERE TOO. This branch writes no legs, so it must not
        # REVOKE the receipt's claim on legs a previous manifest-kind run wrote. `emitted` is
        # initialized empty, and leaving it empty means a target whose `[gate_runner].kind` is
        # flipped to `none` and back — an operator action, not a rare one — comes back with an
        # empty `owned` and refuses its own legs. That is the same wedge the withheld path had,
        # one branch over, and it was left standing when that one was fixed.
        emitted = list(prior)
        print(f"govkit {verb} — gate legs: ORDERED, not emitted — "
              + ("[gate_runner] declares kind = \"none\"" if gr.get("kind") == "none"
                 else "this target's deploy.toml declares no [gate_runner]")
              + " (see .governance/outbox/gate-legs.md)")

    # RAISED HERE, outside the kind split, so BOTH branches report. Deferred past the manifest
    # write-back deliberately: that write is guarded on the problem count, and failing inside the
    # loop suppressed the manifest for every leg — one defective leg silently taking the healthy
    # ones with it. The order branch has no such guard, but the findings belong in one place.
    for _f in _silenced_found:
        r.fail(_f)
    return emitted, _legs_withheld


def coverage_rows(root: pathlib.Path, target: pathlib.Path, deploy: dict,
                  descs: dict[str, tuple[dict, str]], selection: list[str],
                  r: Report, rows: list[dict] | None = None) -> list[dict]:
    """PARTIAL adoption: which files gov would write that this target does not hold
    (DEPL-dCarriedReceipt-4 S1).

    THE ONLY PARTIAL-ADOPTION SIGNAL THIS ENGINE HAD WAS WHOLE-KIT — `update`'s
    `available (not installed)` line, which needs a receipt. So a target that took 80 files of a kit
    and left 20 read exactly like one that took all 100. This is the read-only join that needs no
    receipt, writes nothing, and returns a number for a real adopter today.

    THE POPULATION IS `kind == "write"` AND NOTHING ELSE (S2). `order`, `side-effect`, `covered` and
    `blocked` are each a promise gov does NOT make, so counting one as a gap reports a target for a
    file gov never ships. The predicate is written against the kind rather than the role, over the
    whole `ROLE_KINDS` table, because a role added tomorrow gets its kind from that table and this
    join inherits the answer.

    A ROW WITH AN UNRESOLVED TOKEN IS NOT A COVERAGE ROW (S3). `planned_writes` has already turned
    that into an `r.fail`, and a destination still carrying a brace is not a path — reporting it as
    absent would say the target is missing a file whose name nobody knows.

    THE INDEX ANSWERS, NEVER THE WORKTREE. An untracked file sitting at the destination is not a
    file the target HOLDS, and this engine already decided that once, where a leg guard drops on
    tracked-ness rather than existence. Two answers to "does the target have this" is the class this
    file spends most of its comments on.

    ROWS, NEVER UNIQUE DESTINATIONS (S4). Two rules resolving to one `dest` are two triage items,
    and a destination-keyed tally is exactly what hid the one collision measured at NicoCares.

    `rows` IS AN OPTIONAL ALREADY-COMPUTED PLAN, and it exists so the spec's own perf line stays
    true. That line promises ONE `git ls-files` on top of the walk `planned_writes` already
    performs; the only caller is `cmd_plan`, which has just walked the descriptors for its own
    output, so without this the coverage flag would silently double the run's dominant cost on a
    181-row target. Called without it, this function is self-contained and does the walk itself —
    which is what any future caller gets, and what the arms exercise.
    """
    if rows is None:
        rows = planned_writes(root, target, deploy, descs, selection, r)
    have = set(tracked(target))
    return [{"kit": row["kit"], "dest": row["dest"], "src": row["src"]}
            for row in rows
            if row["kind"] == "write" and not row["missing"] and row["dest"] not in have]



# ------------------------------------------------------- the decline contract (DEPL-dCarriedReceipt-5)
# A coverage report with no way to say "we deliberately did not take that" is a report an operator
# reads ONCE. The live target's gap set contains rows the adopter took under another name or folded
# into another file, and a run that keeps naming them is crying wolf — the only way to quiet it is
# to stop running it, which loses the whole signal.
#
# THE DESIGN PROBLEM IS DISTINGUISHING "deliberately not taken" FROM "missed", and it must be solved
# without creating the thing it prevents: an exclusion list nobody grades is a fork with a friendlier
# name. So a row asks for two different things at once. `why` is for the human who reads the report
# next year and is graded ONLY FOR EXISTENCE, because grading prose is how a gate starts lying —
# every content predicate (length, an id, a pattern) is satisfiable by typing something. The evidence
# field is for the machine and is graded for truth.
#
# A row may carry `why` alone. That is the honest "we chose not to take it", and it is exactly the
# row the three staleness arms exist for: with no evidence field, the only thing keeping it from
# becoming permanent fiction is that it REDS the day the file arrives, and REDS the day gov stops
# shipping it.
DECLINE_EVIDENCE = ("taken_as", "consumed_into", "discharge")

# ---------------------------------------------------------------- the executing surface, DECLARED
# EVERY PLACE THIS ENGINE RUNS A SHELL COMMAND, keyed by enclosing function, with WHO CONTROLS the
# argv. Asserted in both directions by a selftest arm, AND — the half that matters — the `target`
# label is DERIVED from the call graph rather than typed here.
#
# THE FIRST VERSION OF THIS TABLE LABELLED BY WHO AUTHORED THE TEMPLATE, and that is the wrong
# question. It read `run_kit_check` and `cmd_check` as "gov" because gov writes their argv templates
# — and the VALUES substituted into those templates come from the TARGET's `deploy.toml`, through
# `target_context`. Several shipped templates are `bash -c` and `python -c` strings, so a
# metacharacter in a target's `prefix` becomes code. Both were REPRODUCED: a read-only `govkit check`
# created a file in a hostile target. The declaration written to make that class un-recurrable was
# green over it the whole time, because it never asked those two sites anything.
#
# So the rule is now: a site is TARGET-controlled when its function reaches `target_context` or
# `resolve_tokens`, and the arm DERIVES that and reds on any row typed `gov` that does. A label that
# a human maintains is a label that disagrees with the code exactly when it matters.
# M2, from ROUND 2: the census walked `resolve_shell_argv` CALLS, which is six of roughly forty-five
# spawn sites — while its header said "EVERY PLACE". A guarantee narrower than the sentence selling
# it is the false confidence that let the blocker ship, so the population is now every
# `subprocess.run`/`Popen`, minus an allowlist of literal `git` plumbing argv.
#
# `git hook run` IS NOT PLUMBING and is excluded from that allowlist by name. It wears a literal git
# argv and it executes a script the TARGET wrote, which is the same class one disguise over — and it
# is exactly what a coarser allowlist hid.
SHELL_EXEC_SITES = {
    "run_kit_check": "target",       # `[check].argv` — gov's template, the TARGET's token values
    # DEPL-aHalvedInstall-1 S4: the hole loop left `cmd_check` for this helper, which `check` and
    # `update` both call — the same probes, the same target tokens, the same exposure.
    "run_hole_probes": "target",     # `[[hole]].discharge.command` — same shape, same exposure
    # DEPL-aHalvedInstall-2. Selfcheck 6b runs GOV's own descriptors' probes, tokens resolved from
    # `canonical_ctx` before the call, in a fresh empty directory. Labelled `target` anyway: the
    # suite's H1 derivation counts every `resolve_shell_argv` caller as resolving target values, and
    # the conservative label is the one that cannot understate a site's exposure.
    "run_probe_in_empty_dir": "target",
    "exempt_leg": "target",          # a hole probe re-run to decide a leg exemption — same shape
    "_cmd_apply": "target",          # the configure-step adopter argv — same shape, writing verb
    "read_gate_verdicts": "target",  # the target's own `[gate_runner].command` — apply-only, printed
    "decline_findings": "target",    # `[[decline]].discharge.command` — opt-in, printed
    "hook_probe": "target-code",     # `git hook run pre-commit` — gov's ARGV, the TARGET's SCRIPT
    # TOOL-aRepatriatedFork-11 S3/S4. Both run the TARGET's installed `settings-merge.py`, found
    # through a receipt row, with an argv built from receipt rows: gov's argv, the target's program,
    # and reached only from `apply` and `update` — the `hook_probe` shape.
    "run_fragment_merges": "target-code",
    "remove_wired_fragments": "target-code",
    # DEPL-aRepatriatedFork-13 S4. A `[[contract]]` probe: gov's argv, the TARGET's program, and one
    # target value — the receipt row's `path`, re-graded strictly every run — substituted into it.
    # `target` and not `target-code`, because it is reached from the read-only `check` too.
    "measure_contract_parity": "target",
    "check_runs": "gov",             # a bash candidate probed with `-c :` — gov's own candidate list
    # ---- ROUND 4's M4 admitted these five. Each is a spawn whose SUBCOMMAND this census cannot
    # ---- resolve from the argv node, which is now a HIT rather than a silent allowlist entry: the
    # ---- old predicate read literal elements only, so gov's own `git` wrapper presented as
    # ---- `['git', '-C']` and was allowlisted unconditionally -- defeating the `git hook run`
    # ---- exclusion that IS the guarantee this table's header sells. Each was gov-controlled when
    # ---- its row was written, and each row exists so the next reader has to re-answer that when a
    # ---- caller changes.
    # DEPL-dRetiredFork-4. The pathspec-over-stdin runner. Its ARGV is gov's own literal in every
    # caller; what crosses from the target is the PATH LIST, and it crosses on STDIN rather than
    # the command line -- which is the whole point, since the argv form died at 32 KiB after a
    # partial write. Classified `gov` because no target value reaches the argv it builds.
    "git_pathspec": "gov",
    # TOOL-dLadderedRemote-2. The remote ladder's nested reader, inlined byte-identical from the gov
    # lib dir: `["git", "-C", str(root), *args]`, and every `*args` is a literal in that block —
    # `remote`, `symbolic-ref`, `config branch.<cur>.remote`. The two interpolated values are a branch
    # NAME and a remote NAME, each read back from the same repository and never a target token.
    "read": "gov",
    "git": "gov",                    # gov's own wrapper: `["git", "-C", str(root), *args]`, and the
                                     # `*args` is what the census cannot read. A future
                                     # `git(target, "hook", "run", ...)` must move this to
                                     # `target-code` -- that is the whole point of the row.
    "_names": "gov",                 # `["git", "-C", ..., *args, "--", *claimed]` inside
                                     # `dirty_claimed_paths`; the `*args` is what the census cannot
                                     # read. Gov's own verbs choose it. NOT `dirty_claimed_paths`:
                                     # the census keys on the INNERMOST enclosing function, which my
                                     # first cut got wrong by attributing nested calls to the outer
                                     # one too. Same reason `check_runs` above covers the bash probe
                                     # rather than its enclosing `resolve_bash`.
    # `_cmd_update` LOST ITS ROW AND EARNED A NEW ONE, one unit apart, which is the pair working
    # rather than churn. DEPL-dRetiredFork-4 moved its `git rm ... + deleted` BinOp to
    # `git_pathspec`, so the old row went stale and came out. DEPL-dRetiredFork-3 then gave the
    # verb its FIRST target-side execution -- the re-render and regenerate argv -- so it spawns
    # again, for a different reason, and is declared again.
    #
    # `target`, AND I LABELLED IT `gov` FIRST. The reasoning was that the argv is gov-authored
    # and never comes from the target's deploy.toml, which is true and is not the question this
    # table asks. The argv is resolved through `target_context`, so TARGET TOKEN VALUES are
    # interpolated into it -- and this table's own definition of `target` is that the target
    # influences the argv, whatever the template's provenance. A paired arm caught it by name.
    "_cmd_update": "target",
    # TOOL-aMendedFleet-65 gave `mint` the minted kits' `[[regenerate]]` argvs to run, and no row;
    # TOOL-aMeteredSweep-1 adds it. Gov's own descriptors, tokens from `canonical_ctx`, in gov's tree,
    # from a writing verb. `target` anyway, on `run_probe_in_empty_dir`'s reasoning: the argv passes
    # `resolve_tokens`, and the conservative label cannot understate a site's exposure.
    "cmd_mint": "target",
}
# THREE LABELS, because there are three things and two of them were being called one. `gov`: gov
# wrote the argv and gov controls every value in it. `target`: the target influences the ARGV, so a
# metacharacter would become code. `target-code`: the argv is entirely gov's and what it RUNS is the
# target's — `git hook run` executes their hook script. What bounds `target-code` is being reachable
# from a writing verb only.
#
# WHAT BOUNDS `target` IS `demand_safe_token`, AND SAYING ANYTHING ELSE HERE HAS ALREADY COST ONCE.
# This comment used to say a `target` site "owes an announcement and an opt-in", and round 2 measured
# both halves false: of the six `target` sites exactly ONE prints its resolved argv before spawning
# it, and `cmd_check` — which is on this list — is reachable from the read-only `check` verb with no
# opt-in at all, by design, because running `[check].argv` is what `check` DOES. The selftest arm
# that appeared to assert the announcement was a `print(` substring scan over the whole function
# body and could not red for any of them.
#
# So the guarantee is stated where it actually lives: every target-supplied value entering one of
# these argvs passes `demand_safe_token` at the boundary, which is armed, reproduced-against, and
# does not depend on six call sites each remembering to be careful. The announcement is a courtesy
# `decline_findings` pays and the others do not; the selftest names the five that do not, on every
# run, rather than implying coverage this table cannot deliver.
#
# `_cmd_update` is deliberately ABSENT: every spawn in it is literal `git` plumbing, so the widened
# census does not see it, and declaring a row the census cannot find would red the both-directions
# arm. That arm catching it is the arm working.
SHELL_EXEC_LABELS = ("gov", "target", "target-code")


def _sha_nocr(data: bytes | None) -> str | None:
    """A hash with `\\r` removed, so a CRLF checkout is not a different file (S3, AC6).

    Its own function rather than a flag on `_sha`, because the two answer different questions and a
    boolean parameter would let a caller ask the wrong one by accident. `_sha` hashes the bytes a
    receipt RECORDS; this hashes bytes for a comparison across two checkouts whose eol filters
    disagree. Deliberately NOT applied to `cmd_check`'s existing merged-block hash, which computes a
    value stored in receipts — re-spelling that is a different unit's risk for no gain here.
    """
    return hashlib.sha256(data.replace(CR.encode(), b"")).hexdigest() if data is not None else None


def decline_findings(root: pathlib.Path, target: pathlib.Path, deploy: dict,
                     descs: dict[str, tuple[dict, str]], selection: list[str],
                     commit: str, gaps: list[dict], r: Report,
                     run_discharge: bool = False) -> dict[tuple[str, str], str]:
    """Grade every `[[decline]]` and return `{(kit, dest): state}` for the rows it excuses (S6, S7).

    ONE PREDICATE, TWO CALL SITES — `cmd_check` and `plan --coverage`. **A decline may only hide a
    gap row in a run that also grades it**, which is why this returns the map rather than letting
    each caller decide: a reader that filtered on presence alone would be an exclusion list again.

    THE THREE STALENESS ARMS mirror the exemption hygiene `selfcheck` already runs over
    `[[exempt]]`, in the same words, because it is the same class one level out. An empty `why`
    reds. A `dest` now PRESENT in the target reds — the file arrived, and the message says so rather
    than calling the row malformed. A `dest` no claimed kit ships at the measured revision reds:
    that is the arm making the list self-cleaning when gov withdraws a file, and without it a
    decline outlives the thing it declined and quietly widens the surface it was written to narrow.

    `taken_as` MISMATCHING IS NOT A FAILURE, and that is the load-bearing choice. Redding it would
    red the honest adopter who relocated a file and then edited it, whose only route back to green
    is DELETING the decline — the exclusion list eating the evidence that made it trustworthy. The
    row reclassifies to `diverged` instead: it keeps the row, keeps the reason, and names the state
    `VERDICT_GRID` already has for exactly this.

    Returns `{(kit, dest): state}` where state is one of `declined`, `diverged`, `discharged`,
    `undischarged` or `probe-not-run`. A row that RED any arm is absent from the map, so a stale
    decline hides nothing.

    KEYED ON THE PAIR, not on `dest` alone (D8, from this build's closing review). `coverage_rows`
    returns ROWS carrying both `kit` and `dest`, and its own docstring insists on rows never unique
    destinations because a destination-keyed tally is what hid a collision at a live target. This
    function validated the `kit` field twice and then threw it away, so a `[[decline]]` naming kit A
    for a destination only kit B ships passed every arm -- `dest not in planned` cannot fire, since
    `planned` was itself dest-keyed and B's own gap row supplied it -- and then hid B's genuine gap
    and mis-attributed it in the per-kit tally.
    """
    out: dict[tuple[str, str], str] = {}
    declines = deploy.get("decline") or []
    if not declines:
        return out
    have = set(tracked(target))
    # WHAT GOV SHIPS AT THIS REVISION, derived from the same plan the caller measured rather than
    # re-walked: the gap list is a subset of it, so a `dest` outside the union of "planned" and
    # "already held" is one no claimed kit ships. Passing the gaps in keeps this function from
    # owning a second answer to "what would gov write here".
    # PAIR-KEYED for the gap half (D8): `dest not in planned` could not fire for a decline naming
    # kit A over a destination only kit B ships, because B's own gap row supplied the bare dest.
    # `have` stays dest-keyed on purpose -- "the target already tracks this path" is a fact about
    # the path and about no kit, and pairing it would red every decline for a file that IS present.
    planned = {(g["kit"], g["dest"]) for g in gaps}
    idx, _present = index_read(target, [str(d.get("taken_as") or "") for d in declines
                                        if d.get("taken_as")]) if declines else ({}, set())

    for row in declines:
        kit, dest = row.get("kit"), row.get("dest")
        why = str(row.get("why", "")).strip()
        if not kit or not dest:
            r.fail(f"a [[decline]] row carries no kit or no dest: {row!r}")
            continue
        # TWO DIFFERENT QUESTIONS ABOUT THE SAME FIELD, and collapsing them was a defect this
        # unit's own closing review found. A kit outside the REGISTRY is stale: nothing ships it,
        # the decline excuses a row that cannot exist, and it reds like the other staleness arms. A
        # kit inside the registry but outside THIS RUN's selection is simply not this run's
        # business — an operator narrowing `--kits` must not be redded over a decline for a kit
        # they did not ask about. It is announced rather than dropped, because a decline that
        # vanishes from the report without saying why is the failure mode the whole unit is
        # written against.
        if kit not in descs:
            r.fail(f"[[decline]] for '{dest}' names kit '{kit}', which is not a registry entry — "
                   f"nothing ships that kit, so this row excuses a gap that cannot exist. Delete it")
            continue
        if kit not in selection:
            print(f"govkit: [[decline]] {kit} '{dest}' is OUTSIDE this run's selection and was "
                  f"neither graded nor applied — narrow selections grade narrowly")
            continue
        if not why:
            r.fail(f"[[decline]] {kit} '{dest}' carries an empty reason — an exemption without one "
                   f"is an omission wearing a label")
            continue
        evidence = [k for k in DECLINE_EVIDENCE if row.get(k) is not None]
        if len(evidence) > 1:
            # BEFORE either is evaluated (S2, AC9). A row asserting two different things about one
            # destination is two rows, and a reader that has to pick between them picks wrong.
            r.fail(f"[[decline]] {kit} '{dest}' carries {len(evidence)} evidence fields "
                   f"({', '.join(evidence)}) and at most one is allowed — a row asserting two "
                   f"different things about one destination is two rows")
            continue
        if dest in have:
            r.fail(f"[[decline]] {kit} '{dest}' is STALE: the target now tracks that path, so the "
                   f"file arrived and the decline no longer describes anything. Delete the row")
            continue
        if (kit, dest) not in planned and dest not in have:
            r.fail(f"[[decline]] {kit} '{dest}' is STALE: that kit ships no such destination at "
                   f"{commit[:8]}, so gov has withdrawn it and the decline outlives what it "
                   f"declined. Delete the row")
            continue

        state = "declined"
        if row.get("taken_as"):
            ta = str(row["taken_as"])
            # THE SAME PAIR, so a two-kit collision cannot resolve the comparison source from
            # whichever gap row happened to be first.
            src = next((g["src"] for g in gaps
                        if g["dest"] == dest and g["kit"] == kit), None)
            theirs = blob_at(root, commit, src) if src else None
            ours = index_blob(target, idx[ta][1]) if ta in idx else None
            if ours is None:
                r.fail(f"[[decline]] {kit} '{dest}' declares taken_as '{ta}', which the target does "
                       f"not track — the evidence names a file that is not there")
                continue
            # CR-STRIPPED ON BOTH SIDES (AC6). A relocated file in a CRLF checkout is the same file,
            # and a plain hash comparison calls it a different one — which is the arm this helper
            # exists for.
            if _sha_nocr(theirs) != _sha_nocr(ours):
                state = "diverged"
        elif row.get("consumed_into"):
            ci = str(row["consumed_into"])
            # DELIBERATELY WEAK (S4). Gov cannot know what "folded into" means byte-wise, and a
            # predicate that pretended to would pass on everything — the could-not-fail shape. All
            # this asserts is that the named path exists in the target's index.
            if ci not in have:
                r.fail(f"[[decline]] {kit} '{dest}' declares consumed_into '{ci}', which the target "
                       f"does not track — a fold into a file that is not there is not a fold")
                continue
        elif row.get("discharge"):
            cmd = (row.get("discharge") or {}).get("command")
            if not cmd:
                r.fail(f"[[decline]] {kit} '{dest}' declares a discharge with no command, so "
                       f"'discharged' is undefined for it and this check cannot answer the question")
                continue
            if not isinstance(cmd, list):
                # A STRING IS NOT AN ARGV, and iterating one yields its CHARACTERS. `validate_gate_runner`
                # refuses exactly this shape by name for `[gate_runner].command`, and this branch had
                # no equivalent -- so a `command = "bash probe.sh"` resolved to a per-character argv.
                # Refused at the same boundary, in the same spirit.
                r.fail(f"[[decline]] {kit} '{dest}' declares discharge.command as a "
                       f"{type(cmd).__name__}; it must be an argv ARRAY. Splitting a string here "
                       f"would iterate its characters, which is how a probe becomes a spawn of 'b'")
                continue
            # ---- THE TRUST BOUNDARY, and it is the whole reason this branch has a flag.
            # This argv comes out of the TARGET's `.governance/deploy.toml` WHOLE — a file in a
            # repository gov does not own. That is a wider exposure than the other spawns, whose
            # templates are gov's, but it is a DIFFERENCE OF DEGREE and not of kind: those templates
            # interpolate target-supplied token values, so the target influences them too. Round 2
            # of this build's closing review reproduced a read-only `check` running target-chosen
            # text through exactly that route. `demand_safe_token` is the boundary that closes it;
            # this opt-in is the second layer, for the one argv the target writes end to end.
            #
            # The `-5` spec cleared this branch by asserting that `[[hole]].discharge` "already does
            # exactly this ... against the same file". A hole's TEMPLATE is gov's, so the sentence
            # was wrong about the file — and it was also the wrong comparison to be making, because
            # what mattered was not whose file it was but whose VALUES reach the shell.
            #
            # DEFAULT OFF, and the not-run row is a STATE rather than a silent skip: a decline whose
            # probe did not run must not be indistinguishable from one that passed.
            if not run_discharge:
                out[(kit, dest)] = "probe-not-run"
                continue
            # PRINTED BEFORE IT IS SPAWNED, the way `apply` already prints the one other
            # target-authored argv. An operator who opted in is still owed the chance to see what
            # they opted into.
            ctx = target_context(target, deploy, kit, descs[kit][0]) if kit in descs else {}
            resolved, unresolved = [], []
            for a in cmd:
                s, miss = resolve_tokens(a, ctx)
                resolved.append(s)
                unresolved += miss
            if unresolved:
                r.fail(f"[[decline]] {kit} '{dest}' probe needs answer(s) "
                       f"{', '.join(sorted(set(unresolved)))}, which the target descriptor lacks")
                continue
            print(f"govkit: [[decline]] {kit} '{dest}' RUNNING a target-authored probe "
                  f"(--run-discharge): {' '.join(resolved)}")
            try:
                rc = subprocess.run(resolve_shell_argv(resolved), cwd=str(target),
                                    capture_output=True, text=True).returncode
            except OSError as e:
                r.fail(f"[[decline]] {kit} '{dest}' probe could not run: {e}")
                continue
            state = "discharged" if rc == 0 else "undischarged"
        out[(kit, dest)] = state
    return out

def derive_seed_writes(rows: list[dict]) -> list[dict]:
    """The seed rows of a `planned_writes` list a plan previews as `write` or `KEEP`: kind `write`, role `seed`,
    no token missing. The one predicate `cmd_plan` and the self-test's `derive_seed_expected` read
    (TOOL-dBoundRoles-58 S31)."""
    return [x for x in rows if x["kind"] == "write" and x["role"] == "seed" and not x["missing"]]


def cmd_plan(root: pathlib.Path, target: pathlib.Path, mode: str, kits: list[str],
             coverage: bool = False, emit_declines: bool = False,
             run_discharge: bool = False) -> int:
    r = Report()
    reg = load_registry(root)
    descs = read_descriptors(root, reg, r)
    deploy = load_deploy(target)
    selection = resolve_selection(reg, descs, mode, kits, deploy)
    rows = planned_writes(root, target, deploy, descs, selection, r)

    print(f"govkit plan — target {target.as_posix()} · selection: {', '.join(selection)}")
    print(f"govkit plan — source commit {git(root, 'rev-parse', '--short', 'HEAD').strip()} "
          f"(bytes are taken from the git index at this commit, never from the working tree)")
    # THE LEGEND IS PART OF THE PROMISE. Only `write` says govkit puts bytes at that path; every
    # other mark says something else does, or nothing does. Printed before the rows because a mark
    # an operator has to infer is a mark that gets read as a write.
    print("govkit plan — marks: write = govkit writes it · SIDE = a step apply runs produces it · "
          "ORDER = something outside apply must supply it · COVER = a sibling rule writes that same "
          "path · BLOCK = apply refuses the install over it · FORK = gov's copy is a derivative of "
          "the target's, reported and never written · UNRES. = unresolved token, not a path")
    n_keep = 0
    seeds = {id(x) for x in derive_seed_writes(rows)}
    for row in rows:
        # A destination still carrying a brace is NOT a path, and printing it under `write` would
        # promise a write this tool cannot perform — the row is marked UNRESOLVED so the plan never
        # reads as a file set anyone can rely on.
        mark = "UNRES." if row["missing"] else KIND_MARKS.get(row["kind"], "?????")
        # DEPL-aRepatriatedFork-17 S6. `apply` leaves a seed that already exists in place, so the
        # plan says KEEP there rather than promising a write `apply` will not make.
        if id(row) in seeds and os.path.lexists(target / row["dest"]):
            mark = "KEEP  "
            n_keep += 1
        print(f"  {mark} [{row['role']:<13}] {row['dest']}   <- {row['kit']}")
    # DEPL-dCarriedReceipt-6 S3. The SAME predicate `apply` runs, over the union of what the target
    # already tracks and what THIS PLAN would write — because at plan time nothing has been written
    # and the tracked-only predicate reds every first install. That union IS the difference between
    # a preview that warns about a real gov defect and one that warns about being new.
    for _eid, _nm, _bad in silenced_legs(
            descs, selection, target, deploy,
            set(tracked(target)) | {x["dest"] for x in rows if x["kind"] == "write"}):
        print(f"  SILENT [{_eid:<13}] leg '{_nm}' names {', '.join(_bad)}, which no kit ships here")
    # ---- S4. THE SAME PREDICATE `apply` REFUSES ON, PRINTED. A preview that promises an apply which
    # ---- will then refuse is the defect class this unit exists for. It is a bare `print` and never an
    # ---- `r.fail`: `cmd_plan` returns `r.emit()`, so a finding here would move an exit code this unit
    # ---- is not moving, and `WIRE-INTO-PROJECT.md` states the convention — a gap never changes the
    # ---- exit code, it is a state of the world rather than a fault in the run. The `SILENT` row above
    # ---- is the precedent, and this row adds no refusal branch.
    _plan_receipt_path = target / ".governance" / "install.json"
    _plan_receipt = (json.loads(_plan_receipt_path.read_text(encoding="utf-8"))
                     if _plan_receipt_path.is_file() else None)
    for _eid, _dep in derive_unsatisfied_requires(selection, descs, _plan_receipt):
        print(f"  UNMET  [{_eid:<13}] requires '{_dep}', which is neither in this selection nor "
              f"claimed by the target's receipt — apply REFUSES this; add '{_dep}' to --kits, or "
              f"install it first")
    holes = [(eid, h.get("id")) for eid in selection for h in descs[eid][0].get("hole", [])]
    for eid, hid in holes:
        print(f"  ORDER  [hole         ] .governance/outbox/{hid}.md   <- {eid}")
    # `n` is derived from KIND_MARKS and the summary HAND-NAMES its kinds, so a kind added to the
    # table alone is counted here and never printed — measured, and DEPL-dCarriedReceipt-10 S2 is
    # the unit that met it. The clause below is derived from the same table for that reason: every
    # kind KIND_MARKS carries reaches the line, and a kind added tomorrow reaches it too.
    n = {k: sum(1 for x in rows if x["kind"] == k) for k in KIND_MARKS}
    named = {"write": "write(s)", "side-effect": "side-effect(s)", "order": "order(s)",
             "covered": "covered", "blocked": "blocked", "forked": "forked"}
    counts = {k: n[k] + (len(holes) if k == "order" else 0) for k in KIND_MARKS}
    counts["write"] -= n_keep
    print("govkit plan — "
          + ", ".join(f"{counts[k]} {named.get(k, k)}" for k in KIND_MARKS)
          + (f", {n_keep} seed(s) kept" if n_keep else "")
          + ". NOTHING was written.")

    # ---- DEPL-dCarriedReceipt-4 S4. ADDITIVE (§8 F2): the plan rows above are what a reader needs
    # ---- to interpret a gap row, and a mode that hid them would make the operator run the verb
    # ---- twice. REPORT-ONLY (§8 F1): a gap is a state of the world, not a fault in the run, and a
    # ---- first honest run that exits 1 reads as a broken tool.
    # `--emit-declines` IMPLIES `--coverage` rather than refusing without it. The skeletons are one
    # per GAP row, so without the join there is no gap set — and a flag that printed nothing in that
    # case is the skip-that-looks-like-a-pass shape this whole unit is written against. Implying it
    # is also why this adds no refusal branch, which is what §7 promises about `BRANCH_PIN`.
    if coverage or emit_declines:
        gaps = coverage_rows(root, target, deploy, descs, selection, r, rows)
        # DEPL-dCarriedReceipt-5 S7, call site one of two. A decline may only hide a gap row in a
        # run that ALSO GRADES it, which is why the map comes back from the grader rather than
        # being read off the descriptor here — filtering on presence alone would make this an
        # exclusion list again, which is the whole thing that unit exists to avoid becoming.
        commit_now = git(root, "rev-parse", "HEAD").strip()
        declined = decline_findings(root, target, deploy, descs, selection, commit_now, gaps, r,
                                    run_discharge=run_discharge)
        for g in gaps:
            if declined.get((g["kit"], g["dest"])) is None:
                print(f"  GAP    [{g['kit']:<13}] {g['dest']}   <- {g['src']}")
        # DECLINED ROWS PRINT, never vanish. A gap that disappears from a report without saying why
        # is the failure mode of every exclusion list, so each one prints with its state and its
        # reason and is counted apart rather than subtracted in silence.
        for row in (deploy.get("decline") or []):
            st = declined.get((row.get("kit"), row.get("dest")))
            if st is not None:
                print(f"  {st:<6} [{str(row.get('kit')):<13}] {row.get('dest')}   "
                      f"· {str(row.get('why', '')).splitlines()[0]}")
        gaps = [g for g in gaps if (g["kit"], g["dest"]) not in declined]
        per_kit = {k: sum(1 for g in gaps if g["kit"] == k) for k in selection}
        # `gap 0` PRINTS. A clean run that printed nothing is indistinguishable from a coverage
        # check that never ran, and this whole unit exists because an absent signal read as a
        # present one for two live targets.
        print(f"govkit plan — coverage: gap {len(gaps)} of {counts['write']} write row(s)"
              + (f", {len(declined)} declined" if declined else "")
              + (" · " + ", ".join(f"{k} {v}" for k, v in per_kit.items() if v) if gaps else "")
              + ". Coverage answers PRESENCE only: a present-but-hand-edited file reads as covered.")
        if emit_declines:
            # STDOUT, never the target's own file (§3). A deployer that edits the document carrying
            # the owner's decisions has made one for them. This is paste-ready text and nothing else.
            for g in gaps:
                print(f'\n[[decline]]\nkit = "{g["kit"]}"\ndest = "{g["dest"]}"\nwhy = ""')
    return r.emit()


# ---------------------------------------------------------------------------------------- check
#: One `KEY=VALUE` assignment line of a kit conf, `export` prefix admitted. DEPL-aHalvedInstall-1.
CONF_KEY_RX = re.compile(r"^\s*(?:export\s+)?([A-Z][A-Z0-9_]*)=(.*)$")


def parse_conf_assignment(line: str) -> tuple[str, str] | None:
    """One kit conf line -> `(key, value)` as bash reads it under `source`, or `None`.

    TOOL-aGraftedHelix-46. Every kit adopter SOURCES its conf, so a value read any other way grades a
    value the kit never sees: `K=""   # left blank` peeled one quote layer and kept its comment,
    which read as a non-empty value and hid an empty required key. The rule is the memory-tree kit's
    `parse_conf_line` (TOOL-aRepatriatedFork-38), COPIED rather than imported because govkit does
    not load a kit's engine to read a target; `check_conf_reader_parity` in the selftest pins both
    copies to bash. Whitespace right after `=` is an empty value; a quoted value, single or double,
    ends at its matching quote whatever follows; an unquoted value ends at a `#` that follows
    whitespace, so a `#` opening the word is data. An unterminated quote falls through to the
    unquoted scan, as `parse_conf_line` does."""
    m = CONF_KEY_RX.match(line)
    if not m:
        return None
    k, v = m.group(1), m.group(2)
    if v[:1].isspace():
        return k, ""
    v = v.strip()
    if v[:1] in ("'", '"'):
        end = v.find(v[0], 1)
        if end >= 0:
            return k, v[1:end]
    cut = next((i for i, ch in enumerate(v) if ch == "#" and i > 0 and v[i - 1].isspace()), -1)
    if cut >= 0:
        v = v[:cut].strip()
    return k, v.strip('"').strip("'")


def read_conf_key_gaps(target: pathlib.Path, desc: dict,
                       lists: tuple[str, ...] = ("required_keys_gate", "required_keys_render")
                       ) -> list[tuple[str, str]]:
    """Every key a kit's `[config]` DECLARES required and the target's conf does not carry.

    DEPL-aHalvedInstall-1. The two lists were declared by every kit with a conf and read by nothing
    in this file but check 7, as a name set — so a target conf missing a required key, or still
    holding the example's `<...>` value, was silent here until the kit's own adopter refused it
    mid-render. Returns `(key, state)` pairs, state `absent`, `empty` or `placeholder`, in declaration
    order; a key in `[config].defaults` is never absent, and a missing conf file makes every key
    absent. An assigned value that is empty or whitespace is `empty`, because every adopter reads
    `${KEY:-}` and cannot tell it from absent (rev-3, review M2). A conf that exists and cannot be
    read returns ONE pair, `(None, "unreadable: <error>")`, rather than raising: `update` reads it
    after its writes, where a traceback would skip the rollback (rev-3, review M8).

    WHAT IT DOES NOT CHECK. It asks whether a key is ASSIGNED and whether its value is the example's
    angle-bracket shape — never whether the value is right, which is the kit's own check. It reads
    the file and never sources it: the LAST assignment wins, as under `source`, and every value is
    `parse_conf_assignment`'s, which is bash's word rule (TOOL-aGraftedHelix-46). It does not read an
    unterminated quote, an escaped quote, adjacent concatenation such as `a"b"`, or any spelling bash
    itself rejects; those are outside the rule, as they are outside `parse_conf_line`'s. A key
    required only under another key's value is a hole's question, not this one's."""
    cfg = desc.get("config") or {}
    rel = str(cfg.get("file") or "").strip()
    if not rel:
        return []
    defaults = cfg.get("defaults") or {}
    want = [k for k in dict.fromkeys(k for kl in lists for k in (cfg.get(kl) or []))
            if k not in defaults]
    if not want:
        return []
    p = target / rel
    vals: dict[str, str] = {}
    if p.exists():
        try:
            _text = p.read_text(encoding="utf-8", errors="replace")
        except OSError as e:
            return [(None, f"unreadable: {e.__class__.__name__}: {e}")]
        for ln in _text.splitlines():
            a = parse_conf_assignment(ln)
            if a:
                vals[a[0]] = a[1]
    gaps: list[tuple[str, str]] = []
    for k in want:
        if k not in vals:
            gaps.append((k, "absent"))
        elif not vals[k].strip():
            gaps.append((k, "empty"))
        elif vals[k].startswith("<") and vals[k].endswith(">"):
            gaps.append((k, "placeholder"))
    return gaps


def run_probe_in_empty_dir(argv: list[str]) -> int | None:
    """Run one ALREADY-RESOLVED probe argv in a fresh empty directory; its exit, or None when it
    could not launch or ran past 120 s. Selfcheck 6b's only spawn (DEPL-aHalvedInstall-2), kept apart
    so the site that runs gov's own probes never reaches a target's tokens. `resolve_shell_argv` RAISES
    `Refusal` where a `bash` head finds no bash that runs; that is a probe that could not launch, so it
    is caught here and read as None, never let escape selfcheck (TOOL-dWitnessedBar-51 S25)."""
    with tempfile.TemporaryDirectory(prefix="govkit-6b-") as empty:
        try:
            return subprocess.run(resolve_shell_argv(argv), cwd=empty, capture_output=True,
                                  text=True, encoding="utf-8", errors="replace",
                                  timeout=120).returncode
        except (OSError, subprocess.TimeoutExpired, Refusal):
            return None


def run_hole_probes(eid: str, desc: dict, ctx: dict[str, str], target: pathlib.Path,
                    selection: list[str], owned: "set | frozenset") -> list[tuple[str, str, str]]:
    """Run one kit's `[[hole]]` discharge probes against `target`. ONE runner for two verbs.

    DEPL-aHalvedInstall-1 S4. Lifted out of `check`, which was the only caller, so `update` can name an
    undischarged hole BEFORE it runs a regenerate that is bound to refuse on it — the defect being a
    hole `check` would have named and `update` stayed silent about. Returns one `(hole id, verdict,
    detail)` per hole, verdict one of `no-probe`, `stood-down`, `needs-answer`, `no-launch`,
    `undischarged` or `discharged`; each caller decides what a verdict costs it."""
    out: list[tuple[str, str, str]] = []
    for h in desc.get("hole", []):
        hid = h.get("id")
        cmd = (h.get("discharge") or {}).get("command")
        if not cmd:
            out.append((hid, "no-probe", ""))
            continue
        by = resolve_stand_down(h, selection, owned, (desc.get("home") or "").rstrip("/"))
        if by:
            out.append((hid, "stood-down", by))
            continue
        resolved = []
        unresolved: list[str] = []
        for a in cmd:
            s, miss = resolve_tokens(a, ctx)
            resolved.append(s)
            unresolved += miss
        if unresolved:
            out.append((hid, "needs-answer", ", ".join(sorted(set(unresolved)))))
            continue
        try:
            rc = subprocess.run(resolve_shell_argv(resolved), cwd=str(target), capture_output=True,
                                text=True).returncode
        except OSError as e:
            out.append((hid, "no-launch", str(e)))
            continue
        out.append((hid, "undischarged" if rc != 0 else "discharged", str(rc)))
    return out


def run_kit_check(eid: str, desc: dict, ctx: dict[str, str], target: pathlib.Path,
                  r: "Report | None" = None) -> tuple[str, str, int | None]:
    """RUN one kit's own declared `[check]` and report the state it MEASURED (`-14` S1).

    ONE runner, and this is the whole of it: `check` calls it per claimed kit, and `update` calls it
    twice per TOUCHED kit — once before the first byte moves and once after the write loop. A second
    implementation is the duplicate-answer class this build spends units removing, and a verifier
    that graded a write by a different predicate than `check` uses would disagree with `check` the
    first time either one changed.

    RETURNS `(state, detail, rc)`. `state` is one of the three states a check that RAN can produce —
    `adopted`, `landed-but-inert`, `landed-unmeasured` — and NOTHING here returns `not-run`: a kit
    nothing executed has no check result, and that state is owned by the caller that decided not to
    call. `rc` is the exit code, or None wherever no subprocess ran, which is every
    `landed-unmeasured` spelling.

    `r` IS THE FINDING CHANNEL AND IT IS OPTIONAL, deliberately. `check` passes its own report and
    keeps every message it printed before this extraction, byte for byte. `update` passes None and
    owns its own disposition, because `-14` S6 turns on a distinction no single run can make: a kit
    red at BOTH runs is pre-existing red and must NOT `r.fail`, and a runner that reported for the
    caller would decide that question here, one call too early.
    """
    chk = (desc.get("check") or {})
    if chk.get("argv"):
        pairs = [resolve_tokens(a, ctx) for a in chk["argv"]]
        if any(m for _a, m in pairs):
            if r is not None:
                r.fail(f"kit '{eid}' check argv carries an unresolved token")
            return "landed-unmeasured", " (its check argv does not resolve)", None
        try:
            rc = subprocess.run(resolve_shell_argv([a for a, _m in pairs]), cwd=str(target),
                                capture_output=True, text=True).returncode
        except OSError as e:
            # A check that cannot LAUNCH is red, never unmeasured and never a traceback. The hole
            # loop below has had this shape since it was written; the check arm had not, so a
            # descriptor naming a binary the target does not have took `update` down mid-write
            # rather than reporting the kit. `landed-but-inert` is the honest state: something was
            # asked and it did not work.
            if r is not None:
                r.fail(f"kit '{eid}': its own adopter check arm could not run: {e}")
            return "landed-but-inert", f" (its check arm could not run: {e})", None
        # ---- DEPL-dRetiredFork-5 S1. THE EXIT CODE GOES THROUGH THE DECLARED PROBE -------------
        # `classify_outcome` exists to decide what an adopter's exit code MEANS, by asking the
        # filesystem rather than trusting the integer — and it had exactly ONE call site, inside
        # `_cmd_apply`. So every `[[outcome]]` block was dead code for `check`.
        #
        # MEASURED on an adopter: `adopt-lexicon.sh --check` exits 0 BY ABSENCE, so `check` printed
        # `lexicon: adopted` for a kit with no conf, no Skill and no importable module. This
        # function's own docstring says `adopted` means a check arm that ran and passed; the arm
        # passed because the kit was not there. TOOL-aFlaggedScaffold-5.
        #
        # S2 — AN ENTRY WITH NO `[[outcome]]` IS UNCHANGED. `classify_outcome` returns None both
        # when no block matches and when none is declared, so the fall-through below is today's
        # answer exactly. A descriptor that DID declare a probe now has it honoured; no descriptor
        # is retroactively broken, which is why this needed no per-kit authoring pass.
        # THE FIRST VERSION OF THIS BLOCK INVERTED ITS OWN VERDICT, and the closing review proved
        # it on a real descriptor. `classify_outcome` returns a block ONLY when that block's probe
        # is SATISFIED, so `_oc is not None` ALREADY MEANS SATISFIED; re-asking `_oc.get("ok")`
        # then answers a question five shipped descriptors never answer. `agent-instructions`,
        # `drift-audit`, `lexicon`, `memory-recall` and `run-gates` each declare
        # `code = 0, means = "adopted"` with NO `ok` key, so a CORRECT install came back
        # `landed-but-inert` carrying a message asserting the opposite of what the probe returned —
        # while the exit-0-by-absence case this whole change exists to catch still printed
        # `adopted`. The two arms were swapped.
        #
        # `ok` IS STILL MEANINGFUL, which is why it is not simply dropped: `memory-tree` declares
        # TWO blocks for code 1, `seed-and-stop` with `ok = true` and `refused-foreign-tree`
        # without, and only the first is an acceptable stop. So `ok` decides a NON-ZERO exit, and
        # a zero exit is decided by whether a declared probe for code 0 is satisfied. That is the
        # rc-first shape `_cmd_apply`'s CONFIGURE step already had; this copy simply lacked it.
        _oc = classify_outcome(target, desc, ctx, rc)
        _means = str((_oc or {}).get("means") or "").strip()
        _declared_here = declares_outcome_for(desc, rc)
        if rc == 0:
            if outcome_accepted(rc, _oc, _declared_here):
                # Either the declared probe holds, or the descriptor declares nothing for a zero
                # exit and the old unconditional `adopted` is still the right answer.
                return "adopted", (f" ({_means})" if _means else ""), rc
            # DECLARED AND NOT SATISFIED: exit 0 BY ABSENCE. This is the case
            # DEPL-dRetiredFork-5 was written for — an adopter that exits 0 because it is not
            # installed, reporting as `adopted` for a kit with no conf, no Skill and no module.
            if r is not None:
                r.fail(f"kit '{eid}': its adopter exited 0 but the probe declared for that code is "
                       f"NOT satisfied, so it exited zero BY ABSENCE rather than by working — "
                       f"landed but inert, surfaced rather than swallowed")
            return "landed-but-inert", "", rc
        if _oc is not None and _oc.get("ok"):
            # A DECLARED, ACCEPTED non-zero outcome. `memory-tree` seeds its conf and stops by
            # design, and that is a correct install rather than a failure.
            return "adopted", (f" ({_means})" if _means else ""), rc
        if r is not None:
            r.fail(f"kit '{eid}': its adopter exited {rc} and no declared outcome accepts that code"
                   + (f" — {_means}" if _means else "")
                   + " — landed but inert, surfaced rather than swallowed")
        return "landed-but-inert", (f" ({_means})" if _means else ""), rc
        if rc != 0 and r is not None:
            r.fail(f"kit '{eid}': its own adopter check arm exits {rc}, so the kit is landed "
                   f"but not working — surfaced rather than swallowed")
        return ("adopted" if rc == 0 else "landed-but-inert"), "", rc
    if "none" in chk:
        reason = str(chk.get("none", "")).strip()
        if not reason and r is not None:
            r.fail(f"kit '{eid}' declares `[check] = {{ none }}` with an empty reason")
        return "landed-unmeasured", (f" — {reason}" if reason else ""), None
    if r is not None:
        r.fail(f"kit '{eid}' declares neither `[check].argv` nor `[check] = {{ none = \"…\" }}`, "
               f"so nothing measured it and nothing said why — declare the absence with a "
               f"reason; silence is not a third option")
    return "landed-unmeasured", "", None


def check_argv_of(desc: dict, ctx: dict[str, str]) -> str:
    """The kit's check argv as the operator would type it, for an order to name (`-14` S7).

    Resolved through the same `resolve_tokens` the runner uses, so an order cannot name a different
    command than the one that ran. Unresolved tokens are left standing — an order about a check that
    could not resolve should show the brace that stopped it.
    """
    argv = (desc.get("check") or {}).get("argv") or []
    return " ".join(resolve_tokens(a, ctx)[0] for a in argv)


def cmd_check(root: pathlib.Path, target: pathlib.Path, run_discharge: bool = False) -> int:
    """Read-only verification of an installed target, over one owned state vocabulary.

    Every state is a MEASUREMENT and none is a placeholder. `not-landed` is a kit the receipt claims
    with zero rows for it while its descriptor declares a landable rule. `landed-unmeasured` is legal
    only where the descriptor DECLARES `[check] = { none = "<reason>" }` — an undeclared absence reds,
    because before this the engine printed one byte-identical string for "nothing was measured" and
    for "measured and broken", and exited 0 either way. `landed-but-inert` is reserved for a MEASURED
    failure. `adopted` is a check arm that ran and passed.

    A hole that is undischarged reds regardless of what the kit's adopter exited with, because exit 0
    from an adopter means "the adopter ran", never "the kit works".
    """
    r = Report()
    reg = load_registry(root)
    descs = read_descriptors(root, reg, r)

    receipt_path = target / ".governance" / "install.json"
    if not receipt_path.is_file():
        print(f"govkit check — {target.as_posix()}: NOT LANDED (no .governance/install.json)")
        r.fail("no receipt, so nothing here was installed by govkit. That is a state, not an error "
               "in the target — but `check` cannot verify an install that left no record")
        return r.emit()

    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    deploy = load_deploy(target)
    selection = receipt.get("kits") or []
    # TOOL-dSafePassage-3 S3: the per-step record, through its one parser; a malformed one is
    # reported here, where nothing is written, rather than by the walk mid-update.
    try:
        upgrade_steps.read_step_states(receipt)
    except Refusal as e:
        r.fail(f"{receipt_path.as_posix()}: the receipt's step record is malformed: {e}")

    # ---- DEPL-aRepatriatedFork-1 S5. `[charter]` is the render-only value class: `target_context`
    # ---- never reads it, so a key a selected kit needs as an argv or destination token, answered
    # ---- there, reaches no argv at all. The renderer grades its own descriptor's tokens; this is the
    # ---- whole-selection join, which only a verb holding every descriptor can make.
    _argv_keys = set(needed_answers(descs, [e for e in selection if e in descs]))
    for _k in sorted(deploy.get("charter") or {}):
        if _k.lower() in _argv_keys:
            r.fail(f"[charter] {_k} names a token a selected kit's argv or destination needs. "
                   f"[charter] never reaches an argv, so that value belongs in [answers]")

    # ---- DEPL-aRepatriatedFork-13 S2, closing review round 1 M4. The target's `[[own]]` rows,
    # ---- through the grader `apply` and `adopt` call, so `check` and `update` cannot answer the
    # ---- ownership question differently from them.
    try:
        _owned_ck = resolve_owned_rows(root, target, deploy, descs)
        for _msg in derive_owned_engine_refusals(receipt.get("files") or [], _owned_ck).values():
            r.fail(_msg)
    except Refusal as e:
        r.fail(str(e))

    # ---- DEPL-dCarriedReceipt-5 S7, call site two of two. The SAME predicate `plan --coverage`
    # ---- runs, so the two verbs cannot disagree about whether a decline is stale. The gap list is
    # ---- computed here rather than passed, because `check` has no plan of its own — and it is what
    # ---- the withdrawal arm needs: a `dest` outside the union of "planned" and "already held" is
    # ---- one no claimed kit ships any more. Every declined row prints; a stale one reds and hides
    # ---- nothing, which is the property that keeps the list from becoming a fork.
    if deploy.get("decline"):
        _dsel = [e for e in selection if e in descs]
        _dcommit = git(root, "rev-parse", "HEAD").strip()
        _dgaps = coverage_rows(root, target, deploy, descs, _dsel, r)
        for (_kit, _dest), _st in decline_findings(
                root, target, deploy, descs, _dsel, _dcommit, _dgaps, r,
                run_discharge=run_discharge).items():
            _why = next((str(x.get("why", "")).splitlines()[0] for x in deploy["decline"]
                         if x.get("dest") == _dest and x.get("kit") == _kit), "")
            print(f"govkit check — decline {_st}: {_kit} {_dest} · {_why}")

    # ---- EVIDENCE, role-scoped. Before this, `check` contained ONE
    # ---- filesystem test — on the receipt's own path — and never opened the file list, never read
    # ---- the sidecar it writes, and called no hash function. Measured: a target whose landed files
    # ---- were all deleted, whose every recorded commit was rewritten to zeros and whose every hash
    # ---- was rewritten to nonsense, exited 0.
    rows = receipt.get("files") or []
    n_engine = n_ok = n_prov = n_prov_ok = n_eol_only = 0
    for row in rows:
        role, path = row.get("role", "engine"), row.get("path")
        dp = target / path
        if role in ("engine", "seed", "project-owned", "generated") and not dp.exists():
            if row.get("written") is False and role in ("project-owned", "generated"):
                continue          # gov never wrote it; its absence is the target's business
            r.fail(f"'{path}' is in the receipt and not on disk")
            continue
        if role != "engine":
            # A `seed` carries an EXISTENCE claim only: the role's whole contract is that the target
            # owns the file after one copy, so hashing it would red every target that did what the
            # role exists to permit. That scoping is the contract's own unscoped-quantifier mistake,
            # not repeated here.
            continue
        n_engine += 1
        want = row.get("sha256")
        if want and _sha(dp.read_bytes()) != want:
            # DEPL-aRepatriatedFork-17 S2. THE TARGET'S OWN FILTERS DECIDE, not raw bytes. Both the
            # landing and the rollback write through `checkout-index`, so under `core.autocrlf=true`
            # a file `git status` calls clean hashes differently here. What the target's clean
            # filter makes of the file is compared against the blob the row recorded; a real byte
            # change still differs there, so this narrows a false red and hides no content change.
            _cl = subprocess.run(["git", "-C", str(target), "hash-object", f"--path={path}",
                                  "--", str(dp)], capture_output=True, text=True, encoding="utf-8", check=False)
            # `blob_oid(raw) != oid` IS THE HALF THAT KEEPS A TAMPERED `sha256` RED: where the
            # filter changes nothing, the raw bytes ARE the blob and the difference is the receipt's.
            if (row.get("oid") and _cl.returncode == 0 and _cl.stdout.strip() == row["oid"]
                    and blob_oid(dp.read_bytes()) != row["oid"]):
                n_ok += 1
                n_eol_only += 1
            else:
                r.fail(f"'{path}' does not match the receipt: expected {want[:12]}, "
                       f"found {_sha(dp.read_bytes())[:12]}")
        else:
            n_ok += 1
        src, commit = row.get("source"), row.get("commit")
        if src and commit:
            n_prov += 1
            blob = blob_at(root, commit, src)
            # DEPL-dCarriedReceipt-8 S6. THE PROVENANCE QUESTION IS "did gov ship these bytes at
            # this commit", and `gov_oid` is the field that answers it — the only one that does.
            # This loop used to read `sha256`, which is a hash of the bytes that LANDED, and the two
            # coincide only where the target holds gov's file untouched. On a merged row they never
            # do: the file legitimately holds gov's bytes plus the adopter's edit, and this loop
            # called that receipt corruption. Measured immediately after a successful three-way,
            # `provenance: 1/2 resolved` plus a named hash mismatch, on a target nothing was wrong
            # with. `sha256` still answers the INTEGRITY question above, unchanged; one field was
            # being asked two questions and this is the reader that had the wrong one.
            gov_oid = row.get("gov_oid")
            if blob is None:
                r.fail(f"'{path}': its recorded source '{src}' does not resolve at commit "
                       f"{commit[:12]} in the gov checkout at {root.as_posix()} — either this is a "
                       f"different clone than the receipt recorded, or that commit is not fetched here")
            elif gov_oid:
                if blob_oid(blob) != gov_oid:
                    r.fail(f"'{path}': the receipt's gov_oid does not name gov's own blob "
                           f"at {commit[:12]} — recorded {gov_oid[:12]}, gov has "
                           f"{blob_oid(blob)[:12]}. `gov_oid` is STORED, so this is a "
                           f"receipt that no longer matches its own evidence rather than a "
                           f"target that drifted")
                else:
                    n_prov_ok += 1
            elif want and _sha(blob) != want:
                # A receipt below schema 3 carries no `gov_oid` at all, and `check` does not migrate
                # — `update` does, once, from this same evidence. `sha256` is the only identity such
                # a row has, so the legacy comparison is what is available rather than what is
                # right, and it keeps its old message. A merged row in a schema-2 receipt therefore
                # still reds here, truthfully: nothing in it distinguishes gov's bytes from the
                # merge result until the migration runs.
                r.fail(f"'{path}': the receipt's hash does not match gov's own bytes at "
                       f"{commit[:12]} — recorded {want[:12]}, gov has {_sha(blob)[:12]}")
            else:
                n_prov_ok += 1

    # A DERIVED count, and a zero over a population the DESCRIPTORS say is non-empty is itself a
    # finding — a receipt that lost its rows and a target that is clean are otherwise the same output.
    r.note(f"integrity: {n_ok}/{n_engine} engine row(s) verified · eol-only {n_eol_only} · "
           f"provenance: {n_prov_ok}/{n_prov} resolved")
    if n_prov and n_prov_ok == 0:
        r.fail("DEAD PROBE: every engine row failed to resolve in this gov checkout, so the "
               "provenance loop measured nothing — a probe that cannot move is not a green one")

    # DEPL-aLevelledCopy-1 S5. A MODE DEFICIT IS A NOTE, NEVER A FAILURE (§8 F2): redding a target
    # on a state no release has yet let it clear hands it a failure it cannot act on. Measured
    # against gov's tree at the receipt's `gov_commit` (rev-2): a byte-identical row keeps the
    # `commit` its bytes came from, so after a carry its own commit still reads `100644`.
    _mrows = [w for w in rows if w.get("role", "engine") == "engine" and w.get("path")
              and w.get("source")]
    _mcommit = receipt.get("gov_commit")
    if _mrows and _mcommit:
        try:
            _midx, _ = index_read(target, [w["path"] for w in _mrows])
        except Refusal as _merr:
            r.note(f"mode: not measured — {_merr}")
            _midx = {}
        for w in _mrows:
            _ment = _midx.get(w["path"])
            if not _ment:
                continue
            _mto = resolve_landed_mode(_ment[0], gov_tree_mode(root, _mcommit, w["source"]))
            if _mto != _ment[0]:
                r.note(f"mode {w['path']}: the index holds {_ment[0]}, gov ships {_mto} at "
                       f"{str(_mcommit)[:8]} — `govkit update --write` carries it")

    # The sidecar and the receipt are asserted against EACH OTHER. They are two spellings written
    # from one list, and the sidecar — the artifact a target verifies with bash alone — is read by
    # nothing in this repo. Verifying one and trusting the other leaves it unasserted forever.
    sums_path = target / ".governance" / "install.sums"
    if sums_path.is_file():
        sums = set()
        for ln in sums_path.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                h, _, pth = ln.partition("  ")
                sums.add((h.strip(), pth.strip()))
        want_pairs = {(f["sha256"], f["path"]) for f in rows if "sha256" in f}
        for extra in sorted(sums - want_pairs):
            r.fail(f"install.sums carries {extra[1]} ({extra[0][:12]}) which the receipt does not")
        for missing in sorted(want_pairs - sums):
            r.fail(f"the receipt carries {missing[1]} ({missing[0][:12]}) which install.sums does not")
        r.note(f"sidecar: {len(sums)} line(s) compared against {len(want_pairs)} hashed row(s)")

    # ---- MERGED-BLOCK DRIFT. The receipt hashes the BLOCK, never the file, so an edit OUTSIDE the
    # ---- block is invisible here BY CONSTRUCTION — the extractor only ever reads the marked lines.
    # ---- That is both of the contract's clauses satisfied by one mechanism rather than two.
    # ---- DEPL-cMendedVintage-11. The `attributes` row is ADMITTED here rather than given a loop of
    # ---- its own: it carries `block_id`, `marker_style` and `block_sha256` exactly as a merged row
    # ---- does, and a second loop would spell the marker pair, the extraction, the CR strip and the
    # ---- digest compare a second time — this repo's named defect class. Before it was admitted, a
    # ---- target could delete gov's whole LF-pin region and `check` exited 0 with no finding at all;
    # ---- MEASURED on a scratch fixture, not reasoned about.
    # ---- The two roles are counted SEPARATELY. One counter over both populations would make the
    # ---- merged note report a total it does not describe — `2/2` over one merged block and one pin
    # ---- block is a false sentence, not a rounding.
    seen = {"merged": 0, "attributes": 0}
    intact = {"merged": 0, "attributes": 0}
    for row in rows:
        role = row.get("role")
        if role not in seen or row.get("marker_style") == "json-pointer":
            continue
        # PRESENCE of the key, never the truth of its value. `not row.get(...)` would also swallow a
        # legitimately empty digest and drop a real row out of the graded population silently, which
        # is the failure this branch exists to prevent wearing the costume of the fix. A row minted
        # before the field existed is an artefact of VINTAGE rather than of tampering, and comparing
        # a digest against `None` prints `expected None` and reads as an accusation.
        if "block_sha256" not in row:
            r.note(f"UNGRADEABLE {role} block '{row.get('block_id')}' in {row.get('path')}: the "
                   f"receipt row carries no block_sha256, so this row was REPORTED and not graded")
            continue
        seen[role] += 1
        dp = target / row["path"]
        if not dp.is_file():
            r.fail(f"the file carrying gov block '{row.get('block_id')}' is GONE: {row['path']}")
            continue
        om, cm = marker_pair(row.get("marker_style"), row["block_id"])
        try:
            span = find_block(dp.read_text(encoding="utf-8", errors="replace"), om, cm)
        except Refusal as e:
            r.fail(f"{row['path']}: {e}")
            continue
        if span is None:
            r.fail(f"gov block '{row['block_id']}' has been REMOVED from {row['path']}")
            continue
        i, j = span
        got = "\n".join(dp.read_text(encoding="utf-8", errors="replace").split("\n")[i:j + 1])
        h = hashlib.sha256(got.replace(CR, "").encode("utf-8")).hexdigest()
        if h != row.get("block_sha256"):
            # The role rides AFTER the block id, so the two loops are tellable apart without moving
            # the prefix two shipped arms assert verbatim.
            r.fail(f"DRIFT: gov block '{row['block_id']}' ({role}) in {row['path']} was edited "
                   f"(expected {str(row.get('block_sha256'))[:8]}, found {h[:8]})")
        else:
            intact[role] += 1
    if seen["merged"]:
        r.note(f"merged blocks: {intact['merged']}/{seen['merged']} intact")
    if seen["attributes"]:
        r.note(f"attributes blocks: {intact['attributes']}/{seen['attributes']} intact")

    # ---- THE OUTBOX. The contract names it as an arm and the verb never opened it. Every order the
    # ---- receipt records must exist; an order for a hole no selected kit declares is stale.
    declared_holes = {h.get("id") for eid in selection if eid in descs
                      for h in descs[eid][0].get("hole", [])}
    n_orders = 0
    for order in receipt.get("orders") or []:
        n_orders += 1
        op = target / order["path"]
        if not op.is_file():
            r.fail(f"the receipt records order '{order['path']}' and it is not on disk")
        if order.get("kind") == "hole" and order.get("id") not in declared_holes:
            r.fail(f"order '{order['path']}' is for hole '{order.get('id')}', which no selected kit "
                   f"declares — a stale order is an instruction nobody owns")
        if order.get("kind") == "machine":
            # NOT `landed-but-inert` and NOT a missing-file finding. The destination is outside the
            # repository, so a check running inside it cannot answer the question — the ORDER is the
            # only observable artifact, and its absence is what reds.
            print(f"govkit check — {order.get('kit')}: undischargeable — "
                  f"{order.get('destination')} is outside this repository")
    if n_orders:
        r.note(f"outbox: {n_orders} order(s) recorded")

    # ---- DEPL-aRepatriatedFork-13 S4/S5. The contract parity of every `adopter-owned` row, and the
    # ---- set of gov sources those rows stand for, which is what a hole's `when_owned` reads.
    for _ln in derive_parity_lines(target, receipt, descs, r):
        print(f"govkit check — {_ln}")
    _owned_src = {f.get("source") for f in rows if f.get("role") == "adopter-owned"}

    # TOOL-dSafePassage-1 S4. A claimed id a `[[retired]]` row names is a SUCCESSION, reported and
    # counted as no problem; `update` carries the claim. One with no succession row still reds.
    retired = upgrade_steps.read_retired(root, None, None)
    for eid in selection:
        if eid not in descs:
            try:
                _ret = upgrade_steps.resolve_claim(eid, descs, retired)
            except Refusal:
                r.fail(f"the receipt claims kit '{eid}', which is not a registry entry")
                continue
            print(f"govkit check — {eid}: retired, successor {_ret.successor}")
            continue
        d, _ = descs[eid]
        ctx = target_context(target, deploy, eid, d)

        # `not-landed` is decided per KIT against the receipt's own rows. The whole-target verdict it
        # replaces early-returned on an ABSENT receipt, so a kit whose files were all gone still
        # printed a landed state.
        landable = any(rule.get("role", "engine") in LANDABLE_ROLES
                       for rule in d.get("files", []))
        if landable and not [f for f in (receipt.get("files") or []) if f.get("kit") == eid]:
            print(f"govkit check — {eid}: not-landed")
            r.fail(f"kit '{eid}' is claimed by the receipt and has no rows in it, while its "
                   f"descriptor declares at least one landable rule")
            continue

        state, detail, _rc = run_kit_check(eid, d, ctx, target, r)
        print(f"govkit check — {eid}: {state}{detail}")

        # DEPL-aHalvedInstall-1 S2. The kit's DECLARED required keys, read against the target's conf.
        _conf = (d.get("config") or {}).get("file")
        for _k, _st in read_conf_key_gaps(target, d):
            if _k is None:
                r.fail(f"kit '{eid}' conf {_conf}: {_st} — its required keys cannot be read")
                continue
            r.fail(f"kit '{eid}' conf {_conf}: required key {_k} is "
                   + {"absent": "ABSENT", "empty": "EMPTY, which every adopter reads as absent"}.get(
                       _st, "still the example's <...> placeholder")
                   + " — the kit's [config] declares it required, so its adopter refuses or its "
                     "gate reds without a value")

        _whys = {h.get("id"): h.get("why", "") for h in d.get("hole", [])}
        for hid, verdict, detail in run_hole_probes(eid, d, ctx, target, selection, _owned_src):
            if verdict == "no-probe":
                r.fail(f"kit '{eid}' hole '{hid}' has no discharge probe, so 'discharged' is "
                       f"undefined for it and this check cannot answer the question")
            elif verdict == "stood-down":
                print(f"govkit check — {eid}: hole '{hid}' stood down — {detail}")
            elif verdict == "needs-answer":
                r.fail(f"kit '{eid}' hole '{hid}' probe needs answer(s) "
                       f"{detail}, which the target descriptor lacks")
            elif verdict == "no-launch":
                r.fail(f"kit '{eid}' hole '{hid}' probe could not run: {detail}")
            elif verdict == "undischarged":
                r.fail(f"kit '{eid}' hole '{hid}' is UNDISCHARGED (probe exit {detail}) — "
                       f"{_whys[hid].splitlines()[0] if _whys.get(hid) else 'no reason declared'}")
    return r.emit()


# ----------------------------------------------------------------------------------------- apply
# `LANDABLE_ROLES` used to be a hand-written `("engine", "seed")` HERE, beside the write loop, while
# `planned_writes` decided the same question with a different predicate. It is now DERIVED from
# `ROLE_KINDS` at the top of the roles section, so there is one table and one answer.
# LANDABLE_ROLES and UNLANDED_REASON live with the resolver, above: which roles land is a property of
# the resolution, not of the apply verb, and spelling it twice is the defect this file exists to end.


def render_order_slug(path: str) -> str:
    """One receipt path -> the filename component an outbox order is keyed on.

    DEPL-cMendedVintage-14 S1. The writers used to key on the path's BASENAME, so two conflicting
    rows both called `kit.toml` produced ONE order and the second write silently overwrote the
    first — observed as the missing order's CONTENT, never as an exit code, because overwriting a
    file is not an error.

    THE DIGEST IS WHAT MAKES THE KEY INJECTIVE, not the slug. A 60-character cap on the slug alone
    re-opens the same collision one level along: two deep paths sharing a 60-character prefix
    collapse exactly as two basenames do. The readable half in front of it is what keeps the file
    identifiable by a human reading the outbox listing, and is worth nothing on its own.

    WHAT IT STILL CANNOT DO, measured rather than reasoned: two paths differing only in case DO get
    distinct filenames, on a case-insensitive filesystem included — the digests differ, so the names
    differ by more than case and Windows keeps both. What survives is the 32 bits: two distinct
    paths whose lowercased 60-character slugs AND whose first 8 hex both agree still collide, and
    nothing here detects it. Widening the digest is the fix if that ever stops being theoretical.
    """
    slug = re.sub(r"[^A-Za-z0-9]+", "-", path).strip("-").lower()[:60]
    return f"{slug}-{hashlib.sha256(path.encode('utf-8')).hexdigest()[:8]}"


# ------------------------------------------------------------------------ the merged-region writer
CR = "\r"


def marker_pair(style: str, block_id: str) -> tuple[str, str]:
    """The ONE function that knows what a marker pair looks like.

    Neither merged SOURCE carries the markers its rule names — measured — so the pair cannot be
    found, only SYNTHESIZED, and the writer and the checker must synthesize the identical pair.
    Spelling it in two places is this repo's named defect class, so it is spelled here and nowhere.
    """
    if style != "hash-comment":
        raise Refusal(f"marker_style '{style}' has no synthesizer; the value is refused rather than "
                      f"defaulted, because a block written under a grammar the checker cannot "
                      f"reproduce is a block gov wrote and can never find again")
    return f"# {block_id}", f"# /{block_id}"


def find_block(text: str, open_m: str, close_m: str) -> tuple[int, int] | None:
    """Locate a marked region. REPRODUCES the shipped splice's refusal table, deliberately.

    Column 0, exact equality after stripping exactly ONE trailing CR; exactly one open and one
    close; close after open. It is REPRODUCED and not imported: the marker contract's own harness
    names a cross-kit edge as the forbidden shape and says the deliverable is agreement, proven.

    The ONE divergence: zero opens AND zero closes returns None rather than raising, because that is
    the first-apply case the shipped splice has no reason to support and this writer must.
    """
    lines = text.split("\n")

    def _is(line: str, mark: str) -> bool:
        # ONE trailing CR, not all of them — `rstrip("\r")` would accept a line ending in two CRs
        # that the other readers refuse. Asserted at SOURCE by the contract harness, because on an
        # MSYS node the runtime strips CR before a fixture can observe it.
        return (line[:-1] if line.endswith(CR) else line) == mark

    opens = [i for i, l in enumerate(lines) if _is(l, open_m)]
    closes = [i for i, l in enumerate(lines) if _is(l, close_m)]
    if not opens and not closes:
        return None
    if len(opens) != 1 or len(closes) != 1:
        raise Refusal(f"expected exactly one marker pair, found {len(opens)} open and "
                      f"{len(closes)} close")
    if closes[0] < opens[0]:
        raise Refusal("the closing marker precedes the opening one")
    return opens[0], closes[0]


def write_block(text: str | None, open_m: str, close_m: str, block: str,
                insert: str) -> tuple[str, str]:
    """Splice, append or create. Returns (new text, mode).

    The APPEND never joins two lines. MEASURED: appending to a file whose last line lacks a trailing
    newline produces a concatenated line that destroys the target's own final rule, makes git report
    an invalid attribute name on every attribute query in that repository, and leaves the block's
    open marker off column 0 — so every later apply refuses forever while the receipt claims a block
    that can never be found again.
    """
    if text is None:
        return block + "\n", "created"
    span = find_block(text, open_m, close_m)
    if span is not None:
        lines = text.split("\n")
        i, j = span
        return "\n".join(lines[:i] + block.split("\n") + lines[j + 1:]), "spliced"
    if insert == "refuse":
        raise Refusal("the destination exists and carries no marker pair, and this rule declares "
                      "insert = \"refuse\": its position is SEMANTIC, and guessing one in a file the "
                      "target owns is a behavioural change to their tooling")
    sep = "" if (not text or text.endswith("\n")) else "\n"
    return text + sep + block + "\n", "appended"


def fnmatchcase_path(path: str, pattern: str) -> bool:
    """Does a gitattributes-shaped pattern cover this path? Used ONLY to report a pin that governs
    nothing — never to decide what the renormalize touches, which is git's own answer."""
    import fnmatch
    if pattern.startswith("**/"):
        pattern = pattern[3:]
    pat = pattern.replace("/**/", "/*/")
    return (fnmatch.fnmatchcase(path, pattern) or fnmatch.fnmatchcase(path, pat)
            or fnmatch.fnmatchcase(pathlib.PurePosixPath(path).name, pattern))


GA_BLOCK_ID = "govkit:lf-pins"


def lf_pin_block(pins: list[tuple[str, str, str]]) -> tuple[str, str, str]:
    """(open-marker, close-marker, block text) for a resolved pin set.

    DEPL-dCarriedReceipt-2 S2. `apply` WRITES this block and `update` RECOMPUTES it to decide
    whether gov's pins have moved, so the construction lives in one place. Two copies would drift
    and the comparison would fail open -- reporting `pins-moved` forever, or `current` forever, and
    neither is distinguishable from a correct answer without reading both copies.
    """
    om, cm = marker_pair("hash-comment", GA_BLOCK_ID)
    body = [om, "# GENERATED by govkit apply. Edit the kits' descriptors, not this block."]
    for pat, claimant, why in pins:
        body.append(f"# {claimant}" + (f" — {why}" if why else ""))
        body.append(f"{pat} text eol=lf")
    body.append(cm)
    return om, cm, "\n".join(body)


def eol_population(target: pathlib.Path) -> dict[str, str]:
    """Which tracked paths resolve to which `eol` value, by git's own answer."""
    return read_attr_population(target, "eol")


def read_attr_population(target: pathlib.Path, attr: str) -> dict[str, str]:
    """Ask GIT which tracked paths resolve to which value of `attr`. Never a pattern match.

    An attributes PATTERN and a git PATHSPEC are different languages, and feeding one string to both
    is wrong in BOTH directions on the exact patterns this seeds: `memory/**/*.md` as an attribute
    matches a file at depth 1, as a pathspec it does not; `memory/*.md` as a pathspec crosses a
    directory separator, as an attribute it does not. So the population is git's own answer, and the
    literal paths it returns are what the renormalize touches and what the post-condition re-reads.
    """
    files = subprocess.run(["git", "-C", str(target), "ls-files", "-z"],
                           capture_output=True, text=True, encoding="utf-8").stdout.split("\0")
    files = [f for f in files if f]
    if not files:
        return {}
    out = subprocess.run(["git", "-C", str(target), "check-attr", "--stdin", "-z", attr],
                         input="\0".join(files), capture_output=True, text=True, encoding="utf-8")
    fields, res = out.stdout.split("\0"), {}
    for i in range(0, len(fields) - 2, 3):
        path, _attr, value = fields[i], fields[i + 1], fields[i + 2]
        if value not in ("unspecified", "unset", ""):
            res[path] = value
    return res


def lf_pins(descs: dict, selection: list[str], ctx_of) -> list[tuple[str, str, str]]:
    """(pattern, claimant, why-first-line) for the selection, deduped and sorted.

    Sorted so the block's bytes are stable at any selection order — otherwise the same install
    produces different bytes depending on the order kits were named.

    The registry's `[[gov_only_pin]]` rows are DELIBERATELY not here. They exist so every eol pin in
    gov's own attributes file is accounted for by something — the same completeness claim the path
    exemptions make — and emitting them would put gov-internal rules about gov's own shell scripts
    and its own deployer into a target that receives neither.
    """
    seen: dict[str, tuple[str, str]] = {}
    for eid in selection:
        d = descs[eid][0]
        for pin in d.get("lf_pin", []):
            pat, miss = resolve_tokens(pin.get("pattern", ""), ctx_of(eid, d))
            if miss or not pat:
                raise Refusal(f"entry '{eid}' declares an lf_pin whose pattern needs answer "
                              f"'{miss[0] if miss else '?'}' — a literal brace written into "
                              f"somebody's .gitattributes matches nothing, forever")
            seen.setdefault(pat, (eid, str(pin.get("why", "")).strip().split("\n")[0]))
    return sorted((p, c, w) for p, (c, w) in seen.items())


# ------------------------------------------------------------------- the gate runner declaration
# ONE vocabulary, owned here. `make`, `npm` and `shell` are REFUSED BY NAME: refusing three and doing
# one well beats half-writing four, because a splice into a Makefile that half-works ships a target a
# leg that never runs while this tool exits 0 — the silent-green direction.
GR_KINDS = ("none", "manifest")

# THE OBSERVED-STATE TABLE, and it is the ONE spelling of it. Three copies existed: the reader's
# state tuple, the validator's string-check tuple, and the seed writer's hardcoded key list — and
# they disagreed. `observed_reused` was declared by the run-gates kit, read by nobody and emitted by
# nobody, so the kit.toml comment claiming it made the reused outcome reachable was describing a
# path that did not exist. `observed_held` then arrived with TOOL-dUnstalledConvoy-26 and reached
# none of the three, which made every upgrading adopter's `apply` report its held legs as VANISHED.
#
# ORDER IS SEMANTIC. `read_gate_verdicts` scans in this order and `setdefault` keeps the FIRST
# state a line matches, so a more specific verb must never sit behind a prefix of itself.
OBSERVED_STATES = (
    ("green", "observed_ran"),
    ("red", "observed_failed"),
    ("skipped", "observed_skipped"),
    ("reused", "observed_reused"),
    ("held", "observed_held"),
)
OBSERVED_KEYS = tuple(k for _s, k in OBSERVED_STATES)
# A state that means the leg DID NOT EXECUTE. Neither is a failure and neither is evidence of a
# pass; the dead-probe refusal below rests on exactly this distinction.
NOT_EXECUTED = ("skipped", "held")
GR_REQUIRED = ("file", "grammar", "dedupe_key", "command", "run_all_env",
               "observed_ran", "observed_failed")


def validate_gate_runner(deploy: dict, r: Report) -> dict:
    """Validate the declaration in the PRE-WRITE pass. Legs are emitted last, so a bad declaration
    discovered at emission time would refuse after everything else had landed."""
    gr = deploy.get("gate_runner") or {}
    if not gr:
        return {"kind": "absent"}
    kind = gr.get("kind")
    if kind in ("make", "npm", "shell"):
        r.fail(f"[gate_runner].kind = '{kind}' — this unit implements ONE grammar and refuses the "
               f"others by name rather than half-writing them; a splice that half-works ships a leg "
               f"that never runs while this tool exits 0")
        return gr
    if kind not in GR_KINDS:
        r.fail(f"[gate_runner].kind = '{kind}' is outside the vocabulary {GR_KINDS}")
        return gr
    if "anchor" in gr:
        r.fail("[gate_runner].anchor is refused: it is meaningful only for a line grammar this unit "
               "does not implement, and a key that parses and is ignored looks exactly like one "
               "that works")
    if kind == "none":
        return gr
    missing = [k for k in GR_REQUIRED if not gr.get(k)]
    if missing:
        r.fail(f"[gate_runner] declares kind = 'manifest' and is a PARTIAL promotion: "
               f"{', '.join(missing)} absent. A complete promotion supplies {', '.join(GR_REQUIRED)}")
    # ---- B1's SECOND SITE, and the one that exits 0. `[gate_runner].file` is a TARGET-supplied
    # ---- path that `apply` joins onto the target root and WRITES (`_cmd_apply`, `target / gr["file"]`).
    # ---- Nothing checked it. REPRODUCED: a descriptor declaring `file = "../../ESCAPED.json"` made
    # ---- `apply` write that file outside the target repository and exit 0 — a clean success while
    # ---- writing into a tree the operator never named. The `prefix` escape B1 closed at least
    # ---- exited non-zero for unrelated reasons; this one reported nothing at all.
    # ----
    # ---- FOUND BY ENUMERATING, not by reading around the first fix. Every `target / <non-literal>`
    # ---- join in the engine was listed and classified; this was the one write among them fed
    # ---- straight from the target descriptor. Fixing the site B1 named and stopping there would
    # ---- have left the CLASS open at a site that fails silently, which is §7's `gate the CLASS,
    # ---- not the instance` — the rule this build has now broken twice in one review round.
    # ----
    # ---- HERE, in the PRE-WRITE pass, for the reason this function's own docstring already gives:
    # ---- legs are emitted last, so a bad declaration caught at emission time refuses after
    # ---- everything else has landed.
    if gr.get("file"):
        demand_contained_dest(str(gr["file"]), "[gate_runner].file in the target's deploy.toml")
    if gr.get("grammar") not in (None, "json-array"):
        r.fail(f"[gate_runner].grammar = '{gr.get('grammar')}' — only 'json-array' is implemented")
    if gr.get("dedupe_key") not in (None, "name"):
        r.fail(f"[gate_runner].dedupe_key = '{gr.get('dedupe_key')}' — only 'name' is implemented")
    # The observation templates are ITERATED by `read_gate_verdicts`, so a scalar is not a
    # near-miss — it is walked character by character and silently classifies every line green.
    # Refused BY NAME here rather than left to the reader, because the reader's failure is silent
    # and this one is not. The assertion is what stops the next kit repeating it.
    for _obs in OBSERVED_KEYS:
        if isinstance(gr.get(_obs), str):
            r.fail(f"[gate_runner].{_obs} is a STRING; it must be an array of templates. Its only "
                   f"consumer iterates it, so a string is walked character by character: the head "
                   f"becomes one character, no leg name is ever recovered, and every line is "
                   f"classified by whichever state is scanned first")
    if isinstance(gr.get("command"), str):
        r.fail("[gate_runner].command is a STRING; it must be an argv array. Splitting a shell "
               "string is a guess about quoting this tool has no way to check, so it refuses "
               "rather than splits")
    ci = gr.get("ci") or {}
    if ci and ci.get("system") != "github-actions":
        r.fail(f"[gate_runner.ci].system = '{ci.get('system')}' — the only CI grammar this repo has "
               f"ever measured is github-actions")
    return gr


# The run-gates version at which `subject` entered the manifest's pinned key set. Below it, the
# target's own canary refuses the key. TOOL-dUnstalledConvoy-26.
SUBJECT_FLOOR_RUN_GATES = (1, 1)
# The run-gates version at which `doc_reads` entered that key set, and the runner learned to read it.
# TOOL-dThriftyLanding-4, against the runner TOOL-dThriftyLanding-1 shipped as 1.25.
DOC_READS_FLOOR_RUN_GATES = (1, 25)
# The run-gates version that certainly admits `ceiling`. The canary's key set gained it in db3616531
# while the runner still read 1.1, and 836e4e27b is the first commit at 1.2, so 1.1 is ambiguous and
# 1.2 is the first version that cannot red a target's canary on the key. DEPL-aBenchedProbe-2.
CEILING_FLOOR_RUN_GATES = (1, 2)
# The run-gates version that first admits `stage`. TOOL-dDeclaredLoop-4 put the key in the canary's
# key set with no version move, and origin/main had already shipped 1.48 without it, so the first
# runner certainly carrying the admission is one above both. TOOL-dDeclaredLoop-46.
STAGE_FLOOR_RUN_GATES = (1, 49)
# ONE TABLE from a row key to the run-gates version whose canary admits it, read by the emitter the way
# the four constants above are, through `check_target_reads_subject`'s `floor`. A later key is a row
# here, never a fifth constant. `tag`: 1.51, where `LEG_KEYS` gained it (TOOL-dWitnessedBar-12 S5).
# `purpose`: 1.52, where `LEG_KEYS` gained it (TOOL-dWitnessedBar-19 S1).
# `precommit`: 1.53, where `LEG_KEYS` gained it and `--precommit` reads it (TOOL-dWitnessedBar-10 S1).
# `level`: 1.54, where `LEG_KEYS` gained it (TOOL-dWitnessedBar-9 S1). No descriptor row carries it, so
# the emitter writes none: a runner adapter's rows reach a manifest through the leg factory alone.
LEG_KEY_FLOORS = {"tag": (1, 51), "purpose": (1, 52), "precommit": (1, 53), "level": (1, 54)}


def derive_impure_reason(reads) -> str:
    """The legacy `impure` a descriptor's `reads` travels as into an adopter's row: its classes'
    reasons joined, the `paths` member left out, and an empty string when no class is left."""
    if not isinstance(reads, dict):
        return ""
    return "; ".join(f"{k}: {v}" for k, v in sorted(reads.items()) if k != "paths")


def derive_doc_reads(leg: dict, ctx: dict[str, str], have: set[str]) -> tuple[list[str] | None, str]:
    """The `doc_reads` list a target's manifest row carries for <leg>, or None, and why it is None.

    ALL OR NOTHING, which is the opposite of the guard rule beside it and for a reason. A guard that
    loses an element runs LESS often only when the rest also miss; a `doc_reads` list that loses one
    SKIPS on exactly the doc push that touches the lost path. So any element that does not resolve,
    or names nothing the target tracks, omits the key, and an omitted key runs the leg on every doc
    push. A declared EMPTY list is carried as `[]`: it says the leg reads no doc path.
    """
    spec = leg.get("doc_reads")
    if spec is None:
        return None, ""
    if not isinstance(spec, list):
        return None, "doc_reads is not a list"
    out: list[str] = []
    for g in spec:
        v, missing = resolve_tokens(str(g), ctx)
        if missing:
            return None, f"'{g}' carries an unresolved token '{missing[0]}'"
        if not any(t == v.rstrip("/") or t.startswith(v.rstrip("/") + "/") for t in have if t):
            return None, f"'{v}' matches no tracked path in the target"
        out.append(v)
    return out, ""


def derive_target_runner(target: pathlib.Path, deploy: dict,
                         descs: dict[str, tuple[dict, str]] | None = None) -> pathlib.Path | None:
    """The TARGET's run-gates runner, named through that entry's destination (TOOL-aRepatriatedFork-46).

    The run-gates entry lands its engine at `{kit}/<relpath>`, and `target_context` resolves `{kit}`
    from the target's own answers, a per-entry `prefix` or `kit` included. The probe used to join the
    kit's name to the top-level prefix, which is the class the carried-prefix ban counts and which
    missed a target that homed run-gates by a per-entry answer. None where gov declares no such entry.
    """
    if descs is None:
        root = repo_root()
        descs = read_descriptors(root, load_registry(root), Report())
    got = descs.get("run-gates")
    if not got:
        return None
    return target / target_context(target, deploy, "run-gates", got[0])["kit"] / "run-gates.sh"


def check_target_reads_subject(target: pathlib.Path, deploy: dict,
                               descs: dict[str, tuple[dict, str]] | None = None,
                               floor: tuple[int, ...] = SUBJECT_FLOOR_RUN_GATES) -> bool:
    """Can this target's installed run-gates parse a `subject` key without redding its own canary?

    Read from the TARGET, never assumed and never taken from gov's own tree: the question is what
    THEY have installed. A tree with no run-gates at all gets the key — there is no canary to red,
    and withholding it would silently deny them the feature. An unreadable version is treated as
    BELOW the floor, because the direction that costs a feature is recoverable and the direction
    that reds somebody else's bar is not.
    """
    runner = derive_target_runner(target, deploy, descs)
    if runner is None or not runner.is_file():
        return True
    try:
        txt = runner.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False
    m = re.search(r"^KIT_RUN_GATES_VERSION=([0-9]+(?:\.[0-9]+)*)", txt, re.M)
    if not m:
        return False
    try:
        got = tuple(int(x) for x in m.group(1).split("."))
    except ValueError:
        return False
    return got >= floor


def read_inert_kits(deploy: dict) -> set[str]:
    """The entry ids this target declared INERT: land the kit's bytes, do not run its adopter.

    THE ONE READER, which is the whole reason this is a function rather than two comprehensions.
    `update`'s re-render decline and `apply`'s CONFIGURE decline are two consumers of ONE
    declaration the target wrote down, and two spellings of one question is the defect this engine
    has paid for before: the moment either is edited they disagree, and the posture is then honoured
    by one verb and flipped by the other. That is not hypothetical — it is the state this function
    was written to end, in which the only reader was `update` and `apply` ran the adopter anyway.

    IT DOES NOT VALIDATE. A member naming an entry outside the selection never matches, and a
    non-list value raises exactly as it raised in the comprehension this replaced. Refusing a
    mistyped list is a judgement about the TARGET's descriptor and belongs beside the other
    descriptor refusals; widening it here would put a refusal inside a reader.
    """
    return {str(x) for x in (deploy.get("inert") or [])}


def run_fragment_merges(target: pathlib.Path, rows: list[dict], landed: set[str],
                        skip: set[str], verb: str) -> dict[str, list[str]]:
    """TOOL-aRepatriatedFork-11 S3: wire every hook fragment this run landed, BEFORE verify.

    The population is DERIVED — every receipt row in `landed` whose path ends `.fragment.json`,
    minus the kits in `skip` (inert, or not this run's) — never declared per kit: six kits ship
    fragments, and a `[[regenerate]]` line per kit is six places to forget. A kit whose `[check]`
    grades its wiring used to land a new hook as a bare file, red its own check, and roll back.

    It runs the TARGET's installed `settings-merge.py`, found through the receipt row that kit
    owns, with an argv built here from receipt rows and never from the target's `deploy.toml`. The
    settings file resolves as `check-wiring.sh` resolves it: a declared GOV_SETTINGS_JSON, else
    `.claude/settings.json`. One line per fragment. Returns {kit: [fragment]} for the entries this
    run ADDED — not the ones it found wired, and not a stale command it rewrote in place — which
    is exactly what a rollback of that kit may take back out (`remove_wired_fragments`).
    """
    frags = sorted((str(f["path"]), str(f.get("kit"))) for f in rows
                   if str(f.get("path", "")).endswith(".fragment.json")
                   and f.get("path") in landed and f.get("kit") not in skip)
    if not frags:
        return {}
    sm = next((str(f["path"]) for f in rows if f.get("kit") == "settings-merge"
               and str(f.get("path", "")).endswith("settings-merge.py")), None)
    declared = os.environ.get("GOV_SETTINGS_JSON") or ""
    settings = declared or ".claude/settings.json"
    why = ("the target's receipt names no settings-merge.py, so nothing here may write its settings "
           "file; select the settings-merge kit" if not sm or not (target / sm).is_file() else
           f"GOV_SETTINGS_JSON names {declared}, which is not a file" if declared
           and not (target / declared).is_file() else "")
    if why:
        for p, _k in frags:
            print(f"govkit {verb} — hooks: {p} landed UNWIRED — {why}")
        return {}
    added: dict[str, list[str]] = {}
    for p, kit in frags:
        if subprocess.run([sys.executable, sm, settings, "--fragment", p, "--check"],
                          cwd=str(target), capture_output=True,
                          text=True, encoding="utf-8").returncode == 0:
            print(f"govkit {verb} — hooks: {p} already wired")
            continue
        # TOOL-aRoutedQuill-5 S3. A fragment whose HOOK FILE this target does not hold — an opt-in hook
        # the target declined, as memory-recall's `recall-opened.js` — is a declined choice, not a
        # refusal: settings-merge would refuse it, and a REFUSED line on every default install is a
        # false alarm. The path is settings-merge's own resolution, so the two cannot disagree.
        hook = subprocess.run([sys.executable, sm, "--resolve-fragment", p], cwd=str(target),
                              capture_output=True, text=True, encoding="utf-8").stdout.strip()
        if hook and not (target / hook).exists():
            print(f"govkit {verb} — hooks: {p} not wired — {hook} is not installed here")
            continue
        # ABSENT OR STALE, asked of settings-merge itself on a scratch copy: `--check` reds on both,
        # and only an entry this run ADDED is one a rollback may remove.
        stale = False
        if (target / settings).is_file():
            with tempfile.TemporaryDirectory() as td:
                probe = pathlib.Path(td) / "settings.json"
                probe.write_bytes((target / settings).read_bytes())
                subprocess.run([sys.executable, sm, str(probe), "--unwire", "--fragment", p],
                               cwd=str(target), capture_output=True, text=True, encoding="utf-8")
                stale = probe.read_bytes() != (target / settings).read_bytes()
        out = subprocess.run([sys.executable, sm, settings, "--fragment", p],
                             cwd=str(target), capture_output=True, text=True, encoding="utf-8")
        if out.returncode != 0:
            print(f"govkit {verb} — hooks: {p} REFUSED by settings-merge (exit {out.returncode}): "
                  + ((out.stderr or out.stdout).strip().splitlines() or ["no output"])[-1])
            continue
        print(f"govkit {verb} — hooks: {p} wired" + (" (a stale command rewritten)" if stale else ""))
        if not stale:
            added.setdefault(kit, []).append(p)
    return added


def remove_wired_fragments(target: pathlib.Path, rows: list[dict], frags: list[str], verb: str,
                           cause: str = "rollback") -> list[str]:
    """TOOL-aRepatriatedFork-11 S4: a rolled-back kit takes back out exactly the settings entries
    `run_fragment_merges` added for it, through `settings-merge.py --unwire`, so no entry is left
    pointing at a hook file the rollback removed. Called BEFORE the kit's files are restored,
    because a landed fragment is deleted by that restore and `--unwire` reads the fragment.

    TOOL-dSafePassage-9 S1: `cause="withdrawn"` is `update`'s withdrawn arm taking out the entry of
    a fragment gov no longer ships, before any deletion. Returns the fragments it unwired."""
    sm = next((str(f["path"]) for f in rows if f.get("kit") == "settings-merge"
               and str(f.get("path", "")).endswith("settings-merge.py")), None)
    settings = os.environ.get("GOV_SETTINGS_JSON") or ".claude/settings.json"
    done = ("unwired, gov no longer ships it" if cause == "withdrawn" else "unwired by the rollback")
    unwired: list[str] = []
    for p in frags:
        out = subprocess.run([sys.executable, str(sm), settings, "--unwire", "--fragment", p],
                             cwd=str(target), capture_output=True, text=True, encoding="utf-8") if sm else None
        if out is not None and out.returncode == 0:
            unwired.append(p)
            print(f"govkit {verb} — hooks: {p} {done}")
        elif cause == "withdrawn":
            print(f"govkit {verb} — hooks: {p} could NOT be unwired, so its entry stays wired in "
                  f"{settings} and the fragment is kept; remove the entry by hand")
        else:
            print(f"govkit {verb} — hooks: {p} could NOT be unwired by the rollback; remove its "
                  f"entry from {settings} by hand")
    return unwired


def read_gate_verdicts(target: pathlib.Path, gr: dict, reuse: bool = False) -> dict[str, str]:
    """Parse the target's runner output into leg name -> one of the OBSERVED_STATES.

    Run WITHOUT the run-everything escape, deliberately. Running both reads with it doubles the
    target's whole bar AND makes the dead-probe check unreachable, because with every guard
    overridden no leg can report skipped — a liveness half the regime forbids is not one.

    TOOL-dQuietDisk-18 S1: with `reuse` the runner also gets `GATE_REUSE=1`, so a leg whose input key
    holds an `ok` in the target's reuse cache prints as `reused` rather than executing again.
    """
    cmd = gr.get("command") or []
    if not cmd:
        return {}
    # THROUGH THE RESOLVER, like every other leg argv. A [[hole]] discharge command is authored in a
    # kit descriptor and the shipped ones are `["bash", "-c", ...]` — the exact bare name that sends
    # this call to the WSL launcher on a Windows python, which is a different filesystem and a
    # different interpreter. Two sessions fixed this class independently and this was the one site
    # neither pass wired on its own: main resolved four, the merged branch found the fifth.
    # THE RUNNER'S GENERATED-OUTPUT PREFLIGHT IS SKIPPED (DEPL-aPrimedIndex-1). It exits 2 before any
    # leg line when a declared output is stale, and both reads then parsed an empty map, with which apply
    # could certify an install it never compared. Skipped, a stale output reads as its own leg's red.
    out = subprocess.run(resolve_shell_argv(list(cmd)), cwd=str(target), capture_output=True, text=True,
                         env=dict(os.environ, GATE_REGEN_CHECK="0", **({"GATE_REUSE": "1"} if reuse else {})))
    verdicts: dict[str, str] = {}
    for state, key in OBSERVED_STATES:
        for tmpl in (gr.get(key) or []):
            head = tmpl.split("{name}")[0]
            for line in (out.stdout + out.stderr).splitlines():
                # Line-anchored PREFIX, never whole-line equality: the runner's failure and skip
                # lines carry a variable tail — an exit code, a branch name — so a whole-line
                # literal matches NOTHING and every liveness half that rests on it is unreachable.
                if line.startswith(head) and len(line) > len(head):
                    verdicts.setdefault(line[len(head):].strip().split("  ")[0].strip(), state)
    return verdicts


def derive_leg_state(state: str | None) -> str | None:
    """TOOL-dQuietDisk-18 S3, S4: a leg the runner REUSED is a green one, and every other state is
    itself. The reuse cache holds only `ok` entries, so a reused leg was proven green under the same
    input key; every test of a before state, and the receipt's two maps, read through this."""
    return "green" if state == "reused" else state


def read_baseline_mode(target: pathlib.Path, gr: dict) -> str:
    """TOOL-dQuietDisk-18 S5: `reuse` when the target's `install.baseline` answers `reuse` and its
    `[gate_runner]` declares a non-empty `observed_reused`, else `run`, with one line naming why.

    A failed read costs a saving and never a verdict, so unlike `read_retired_edits_mode` nothing
    here refuses. The template is tested first: a runner whose reused legs cannot be parsed would
    drop them from both maps, and a leg skipped after a green one would no longer be refused."""
    if not gr.get("observed_reused"):
        print("govkit apply — the baseline reads in the `run` mode: this target's [gate_runner] "
              "declares no observed_reused, so a reused leg could not be parsed")
        return "run"
    try:
        value, source, reason = read_policy_value("install.baseline", target)
    except (LookupError, Refusal) as exc:
        why = (str(exc).strip().splitlines() or [""])[0]
        print(f"govkit apply — the baseline reads in the `run` mode: install.baseline could not be "
              f"read: {why}")
        return "run"
    if value == "reuse":
        return "reuse"
    print(f"govkit apply — the baseline reads in the `run` mode: install.baseline = {value!r} "
          f"({source}: {reason})")
    return "run"


def resolve_stand_down(hole: dict, selection: list[str], owned: frozenset | set = frozenset(),
                       home: str = "") -> str:
    """Why a hole stands down, or '' when its probe runs.

    DEPL-aRepatriatedFork-1 S4. A `[[hole]]` may declare `stands_down = { when_selected = [...],
    why = "..." }`: when another selected entry observes what the probe observes, and the probe is
    WRONG in that mode, the probe is not run. The playbook's placeholder probe reads the template in
    render mode, which always carries placeholders; the render's own `--check` is the observer.

    DEPL-aRepatriatedFork-13 S5. `when_owned = [<source>, ...]`, relative to the entry's `home`: when
    EVERY listed source is `adopter-owned` at the target, gov's probe would grade the adopter's own
    program, which is the pressure the role exists to remove. `owned` is the gov source paths of the
    receipt's `adopter-owned` rows; a caller with no receipt passes none and the probe runs.
    """
    sd = hole.get("stands_down") or {}
    for eid in sd.get("when_selected") or []:
        if eid in selection:
            return f"{eid} observes this"
    wo = sd.get("when_owned") or []
    if wo and all(f"{home}/{s}" in owned for s in wo):
        return f"{', '.join(wo)} adopter-owned here, so gov's probe would grade the target's program"
    return ""


def resolve_consumer_paths(descs: dict[str, tuple[dict, str]], eid: str, text) -> list[str]:
    """DEPL-aRepatriatedFork-13 S3. A clause's `consumer` words, as gov repo paths.

    Each word is a path relative to THIS entry's home, or `<entry>:<path>` relative to that entry's
    home, and never a repo-root literal: the descriptor SHIPS, and a kit file names nothing outside
    itself by literal. A word naming no entry comes back as written, so the tracked-file test that
    reads this refuses it rather than resolving it somewhere plausible.
    """
    out: list[str] = []
    for w in str(text or "").split():
        e, sep, rel = w.rpartition(":")
        d = descs.get(e if sep else eid)
        home = ((d[0].get("home") or "") if d else "").rstrip("/")
        out.append(w if d is None else (f"{home}/{rel}" if home else rel))
    return out


def measure_contract_parity(target: pathlib.Path, contract: dict,
                            own_path: str) -> list[tuple[dict, str]]:
    """DEPL-aRepatriatedFork-13 S4. The FAILING clauses of one contract against the target's file.

    An `imports` clause is graded STATICALLY — the names bound at the file's top level, `if`/`try`
    bodies included — so nothing of the adopter's is imported to answer it. A `probe` clause RUNS
    gov's argv with `{own}` replaced, in the target, and holds when `expect` finds a match in its
    stdout. `own_path` comes off the hand-editable receipt, so it is graded here and not trusted.
    A probe gets 60 s: every declared one is a print mode, and one still running after a minute is
    running something else — measured at inCMS, whose hygiene engine ignores two such flags.

    WHAT THIS DOES NOT CHECK: that an imported name has the SIGNATURE its consumer calls, or that a
    probe's exit code means what gov's does. It measures the surface, which is what a consumer
    breaks on first, and never the behaviour.
    """
    where = f"the adopter-owned row '{own_path}' of the target's receipt"
    demand_contained_dest(demand_safe_token("own.path", own_path, where), where)
    fp = target / own_path
    clauses = contract.get("clause") or []
    if not fp.is_file():
        return [(k, "the owned file is not on disk") for k in clauses]
    fails: list[tuple[dict, str]] = []
    bound: set[str] | None = None
    for k in clauses:
        if "imports" in k:
            if bound is None:
                bound = set()
                try:
                    todo = list(ast.parse(fp.read_bytes()).body)
                except (SyntaxError, ValueError):
                    todo = []
                while todo:
                    n = todo.pop()
                    if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                        bound.add(n.name)
                    elif isinstance(n, (ast.Assign, ast.AnnAssign)):
                        for t in (n.targets if isinstance(n, ast.Assign) else [n.target]):
                            bound.update(x.id for x in ast.walk(t) if isinstance(x, ast.Name))
                    elif isinstance(n, (ast.Import, ast.ImportFrom)):
                        bound.update((a.asname or a.name).split(".")[0] for a in n.names)
                    elif isinstance(n, (ast.If, ast.Try, ast.With)):
                        todo += list(n.body) + list(getattr(n, "orelse", [])) + list(
                            getattr(n, "finalbody", [])) + [
                            s for h in getattr(n, "handlers", []) for s in h.body]
            miss = [x for x in k["imports"] if x not in bound]
            if miss:
                fails.append((k, f"imports {', '.join(miss)}"))
            continue
        argv = [a.replace("{own}", own_path) for a in k.get("probe") or []]
        shown = " ".join(k.get("probe") or [])
        try:
            p = subprocess.run(resolve_shell_argv(argv), cwd=str(target), capture_output=True,
                               text=True, encoding="utf-8", errors="replace", timeout=60)
            if not re.search(k.get("expect") or "", p.stdout or ""):
                fails.append((k, f"probe `{shown}` printed nothing matching "
                                 f"/{k.get('expect')}/ (exit {p.returncode})"))
        except (OSError, subprocess.TimeoutExpired) as e:
            fails.append((k, f"probe `{shown}` could not run: {e}"))
    return fails


def derive_parity_lines(target: pathlib.Path, receipt: dict, descs: dict[str, tuple[dict, str]],
                        r: Report) -> list[str]:
    """DEPL-aRepatriatedFork-13 S4. One parity line per `[[contract]]` of every `adopter-owned` row.

    Both `update` and `check` print these and neither reds for a clause: the adopter owns the file.
    A failing clause whose consumer is installed as a receipt `engine` row is marked INSTALLED
    CONSUMER CANNOT RUN, and reds ONLY when that installed path is in the argv of a leg the receipt
    records as emitted (§8 F3). A gov `engine` row sharing the owned source at another path gets one
    line saying it stays installed (§8 F2).
    """
    rows = receipt.get("files") or []
    at: dict[str, list[str]] = {}
    for f in rows:
        if f.get("role", "engine") == "engine" and f.get("source"):
            at.setdefault(f["source"], []).append(f["path"])
    # WORDS, not substrings: a path is on a leg when one argv word IS it, quotes stripped, so a
    # `bash -c` string still counts and `x.py` does not match `x.py.orig`.
    leg_words = {w.strip("'\"") for g in ((receipt.get("gate_runner") or {}).get("emitted") or [])
                 for a in (g.get("argv") or []) for w in str(a).split()}
    out: list[str] = []
    for f in rows:
        if f.get("role") != "adopter-owned":
            continue
        path, src = f.get("path", ""), f.get("source", "")
        d = (descs.get(f.get("kit")) or ({}, ""))[0]
        home = (d.get("home") or "").rstrip("/")
        rel = src[len(home) + 1:] if home and src.startswith(home + "/") else src
        for p in (x for x in at.get(src, []) if x != path):
            run_by = p in leg_words
            out.append(f"{p} stays installed beside {path}, which the target declares stands in for "
                       f"it; " + ("a leg this receipt emitted runs it" if run_by else
                                  "no leg this receipt emitted runs it, so it is unwired"))
        cs = [c for c in d.get("contract", []) if c.get("source") == rel]
        if not cs:
            out.append(f"contract (none) <- {path}: gov declares no contract for {src}")
        for c in cs:
            fails = measure_contract_parity(target, c, path)
            n = len(c.get("clause") or [])
            out.append(f"contract {c.get('id')} <- {path}: {n - len(fails)}/{n} clauses hold")
            for k, why in fails:
                cons = resolve_consumer_paths(descs, f.get("kit"), k.get("consumer"))
                inst = [p for s in cons for p in at.get(s, [])]
                out.append(f"  FAILS {why} — needed by {', '.join(cons)}"
                           + (f" · INSTALLED CONSUMER CANNOT RUN: {', '.join(inst)} against {path}"
                              if inst else ""))
                for p in (x for x in inst if x in leg_words):
                    r.fail(f"contract {c.get('id')}: {p} is on a leg this receipt emitted and "
                           f"cannot run against the adopter-owned {path}: {why}")
    return out


def exempt_leg(descs: dict, selection: list[str], target: pathlib.Path, name: str,
               configure_skipped: set[str], deploy: dict) -> bool:
    """Is a leg that is red AFTER the install exempt? Two ways, and nothing else.

    The exemption is granted by RUNNING the hole's discharge probe, never by reading its flag. The
    measured defect next door is exactly that: `blocks_adopt` is read statically, so a kit is
    reported inert while its own hole's probe exits 0 in the landed tree.

    `red_after_land` is a WINDOW, scoped in BOTH consumers: it exempts only while that kit's
    configure phase was skipped THIS RUN. Unscoped it is a permanent exemption, under which an
    all-kits install can land a kit with its legs red forever and every criterion still pass.
    """
    for eid in selection:
        d, _p = descs[eid]
        for leg in d.get("gate_leg", []):
            if leg.get("name") != name:
                continue
            for h in d.get("hole", []):
                # A stood-down hole's probe is not run, so it grants no exemption either.
                if not h.get("blocks_gate") or resolve_stand_down(h, selection):
                    continue
                cmd = (h.get("discharge") or {}).get("command")
                if not cmd:
                    continue
                # TOOL-aScouredKit-12, third half, and the first two made this one URGENT.
                #
                # THE REAL CONTEXT, not a hardcoded four-key stand-in. This dict spelled `tools/`
                # and `memory` literally, so at any other prefix or memory root the probe ran
                # against paths the target does not have; and it carried none of the target's
                # ANSWERS, so `{manifest_path}` — which this build had just added to the kickoff
                # probe — resolved to nothing at all.
                #
                # AND THE MISSING LIST IS READ. `resolve_tokens(a, ctx)[0]` dropped it, so a command
                # holding an unresolved token was EXECUTED with a literal brace in its argv, exited
                # non-zero for that reason, and the function returned True — granting the leg a
                # standing exemption on the strength of a probe that never ran. That is the
                # dangerous direction: an exemption is not coverage, and this one silenced the
                # default-selection leg the same build had just fixed. The sibling defect, same
                # token, is documented as already-fixed at `rule_destinations`.
                #
                # A probe that cannot be resolved yields NO exemption. Fail closed: the leg stays
                # red, which is visible, rather than exempt, which is not.
                # TOOL-aScouredKit-32: `deploy` is REQUIRED, not defaulted. The `None` fallback
                # here rebuilt the very hardcoded `tools/` + `memory` context the paragraph above
                # condemns, and no caller ever passed None — a dead branch that preserved the
                # defect in case anyone reached it.
                ctx = target_context(target, deploy, eid, d)
                resolved, missing = [], []
                for a in cmd:
                    _s, _m = resolve_tokens(a, ctx)
                    resolved.append(_s)
                    missing += _m
                if missing:
                    # TOOL-aScouredKit-32: `continue`, not `return False`. This probe cannot grant
                    # an exemption — that half was right — but returning exited the WHOLE function,
                    # vetoing every later hole of this kit AND the independent `red_after_land`
                    # window below, neither of which has anything to do with an unresolvable token.
                    # One probe's inability to answer is not an answer about the others.
                    print(f"govkit: leg '{name}' — the hole probe for '{eid}' holds unresolved "
                          f"token(s) {', '.join(sorted(set(missing)))}, so it cannot be run and "
                          f"cannot grant an exemption. Other exemption routes are still checked.")
                    continue
                try:
                    if subprocess.run(resolve_shell_argv(resolved), cwd=str(target),
                                      capture_output=True).returncode != 0:
                        return True          # the hole is genuinely undischarged, right now
                except OSError:
                    return False
            if leg.get("red_after_land") and eid in configure_skipped:
                return True
    return False


def hook_probe(target: pathlib.Path) -> tuple[str, str]:
    """Would the OPERATOR's landing commit be refused? Answered without creating a commit.

    Three-valued because two states share an exit code: git's hook runner exits non-zero BOTH when
    the hook refuses and when no hook exists. `--ignore-missing` is refused — it maps missing onto
    the same code as PASS, trading a visible collision for the dangerous one.
    """
    ver = subprocess.run(["git", "-C", str(target), "version"], capture_output=True, text=True)
    m = re.search(r"(\d+)\.(\d+)", ver.stdout or "")
    if m and (int(m.group(1)), int(m.group(2))) < (2, 36):
        return "unsupported", "git predates `git hook run`; nothing was probed"
    p = subprocess.run(["git", "-C", str(target), "rev-parse", "--git-path", "hooks/pre-commit"],
                       capture_output=True, text=True)
    hp = (target / p.stdout.strip()) if p.returncode == 0 else None
    if not hp or not hp.exists():
        return "no-hook", "the target has no pre-commit hook"
    out = subprocess.run(["git", "-C", str(target), "hook", "run", "pre-commit"],
                         capture_output=True, text=True)
    if out.returncode == 0:
        return "pass", ""
    return "block", (out.stdout + out.stderr).strip()


def check_paths_never_lost(before, after, excused) -> bool:
    """DEPL-dSealedTally-3. The standing predicate over PATHS, which a count cannot express.

    `count_never_falls` grades a TOTAL, so since the relaxation to "never falls" a run that deletes
    one tracked file and lands another satisfies it and reports green. That is a real regression
    shape and a count cannot see it.

    THE OBVIOUS FIX IS WRONG AND IS RECORDED HERE SO IT IS NOT RE-PROPOSED. `set(before) <=
    set(after)` reds on a LEGAL rename, measured on `tools/demo/content.txt`: a rename removes the
    old path, so the subset never holds for a run that moved anything. An assertion that fires on
    correct work is worse than the gap it closes, because it teaches everyone to ignore the arm.

    So the third argument is the whole design. `excused` holds the paths a run LEGITIMATELY removed,
    and it must come from what the run REPORTED -- its own `renamed` verdict lines, or the receipt
    read before the run -- never from the difference being graded. Derived from that difference it
    would be a restatement of it, and the predicate could not fail.

    THE DIRECTION MATTERS AND rev-1 OF THE SPEC HAD IT BACKWARDS. What leaves `before` on a rename
    is the OLD path, so `excused` holds pre-rename paths. Excusing the destination excuses a path
    that was never lost, and the predicate would still red on every legal rename.
    """
    return set(before) - set(after) <= set(excused)


def count_never_falls(before: int, after: int) -> bool:
    """The standing predicate, as one testable value: a run without `--write-withdrawals` may raise
    the target's tracked-file count and may never lower it.

    EXTRACTED RATHER THAN INLINED, and the reason is a defect I wrote twice. `DEPL-dCarriedReceipt-11`
    asserted `before == after` inline in the suite; `DEPL-dRatifiedSeam-1` relaxed it to `>=` inline
    and then "armed" the removal direction with an arm that re-implemented the comparison in the
    test. That arm is a TAUTOLOGY — `len(x) - 1 >= len(x)` is false for every x, so it passes
    whatever the shipped code does, which is the same could-not-fail shape the closing review of
    `dRetiredFork` found in that build's BAN arms. A copy of a predicate grades the copy.

    With the decision here, the suite calls it and a truth table grades it, so mutating this line
    reds the suite. That is the whole difference.
    """
    return after >= before


def outcome_accepted(rc: int, oc, declared_for_rc: bool) -> bool:
    """Is an adopter's exit code an ACCEPTED outcome? The whole decision, as one testable value.

    Extracted because the first version of this logic was INVERTED and the arm that should have
    caught it asserted on a source SUBSTRING instead. A substring survives the mutation it is
    supposed to detect — measured: changing the guarded expression to `... or True` left the
    assertion passing. A pure function has no such escape; the arms below call it with all four
    input shapes and read the answer.

    `oc` is `classify_outcome`'s return, which is the matched block or None. It is None both when
    no block is declared for this code and when one is declared whose probe is NOT satisfied, so
    `declared_for_rc` is what tells those two apart — and telling them apart IS the feature:

      rc == 0, nothing declared          -> accepted (unchanged, pre-DEPL-5 behaviour)
      rc == 0, declared and satisfied    -> accepted
      rc == 0, declared and unsatisfied  -> REFUSED. Exit zero BY ABSENCE: the adopter returned 0
                                            because it is not installed. This is the case
                                            DEPL-dRetiredFork-5 exists for.
      rc != 0, block satisfied with ok   -> accepted (memory-tree seeds its conf and stops)
      rc != 0, anything else             -> REFUSED
    """
    if rc == 0:
        return (oc is not None) or (not declared_for_rc)
    return bool(oc is not None and oc.get("ok"))


def declares_outcome_for(desc: dict, rc: int) -> bool:
    """Does this descriptor declare ANY `[[outcome]]` block for exactly this exit code?"""
    return any(isinstance(b, dict) and b.get("code") == rc
               for b in (desc.get("outcome") or []))


def classify_outcome(target: pathlib.Path, desc: dict, ctx: dict[str, str], rc: int) -> dict | None:
    """The DECLARED meaning of an adopter's exit code, decided by a filesystem PROBE.

    The exit-code collision is per BRANCH, not per kit: one shipped adopter exits 1 for six unrelated
    outcomes, so a code-to-meaning table cannot tell them apart and parsing stdout is fragile. Each
    `[[outcome]]` therefore declares what must and must not exist, and this RUNS that probe. Six
    descriptors declared these blocks and nothing read them, so an integer was the whole report.

    Returns the matching BLOCK, or None when none matches — reported as unclassified, never
    invented. The block rather than its `means` string, because the caller needs `ok` too: a
    descriptor declares whether a classified outcome is an ACCEPTED STOP or a failure, and reducing
    it to a name here would throw that away.

    THE KEYS are `OUTCOME_PROBE_KEYS`, each a string or a list of strings, every one of which must
    hold. `must_exist` and `must_not_exist` hold when `target / <string>` exists, or does not.
    `must_not_resolve = "<here>/<home>/<anchor>"` (TOOL-dRedressedBar-11) holds when
    `resolve_kit_dir(<home>, <anchor>, target / <here>)` raises LookupError: the adopter's own
    question, asked with the adopter's own resolver, so a kit homed where only the install receipt
    records it reads as found. `<anchor>` is the last segment, `<home>` the one before it, `<here>`
    every earlier segment (none means the target root). With NO RECEIPT, or one that is unreadable
    or malformed, the resolver reads no rows, so the term reads the two static homes alone. A string
    of fewer than two segments, a `<home>` or `<anchor>` that is empty, `.` or `..`, and an
    unresolved token each fail the term, so the block does not match: deny by default.
    """
    for oc in desc.get("outcome", []):
        if oc.get("code") != rc:
            continue
        probe = oc.get("probe") or {}
        ok = True
        for key, want in OUTCOME_PROBE_KEYS.items():
            spec = probe.get(key)
            if not spec:
                continue
            for p in (spec if isinstance(spec, list) else [spec]):
                resolved, miss = resolve_tokens(p, ctx)
                if miss:
                    ok = False
                    break
                if key != "must_not_resolve":
                    found = (target / resolved).exists()
                else:
                    segs = resolved.split("/")
                    if len(segs) < 2 or any(s in ("", ".", "..") for s in segs[-2:]):
                        ok = False
                        break
                    try:
                        resolve_kit_dir(segs[-2], segs[-1], target.joinpath(*segs[:-2]))
                        found = True
                    except LookupError:
                        found = False
                if found is not want:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return oc
    return None


def resolve_dests(desc: dict, rule: dict, src: str, ctx: dict, home: str) -> list[tuple[str, list[str]]]:
    """Where one source lands under a rule, as `(destination, unresolved-answer-keys)` pairs.

    ONE spelling, called by `plan`, by the write loop, and by the wildcard exclusion — each has to
    ask the same question the writer will answer, and two computations of one thing is the class this
    repo keeps a record about. DEPL-dCarriedReceipt-1: that claim was false for `{relpath}`, which
    this function resolved as a BASENAME while `destinations_for` resolved it through
    `rule_relpath`. push-main's hook rule declares `to = "{relpath}"` over `.githooks/pre-push`, so
    the writer landed a bare `pre-push` at the target ROOT while the same rule's own `claims` spelled
    `.githooks/pre-push`. Both now call `rule_relpath`, and `selfcheck` asserts the CLASS: every
    rule declaring both `to` and `claims` must resolve into its own claims.

    THE `missing` LIST IS RETURNED, not dropped. An earlier cut called `resolve_tokens(...)[0]` and
    discarded it, so `apply --kits kickoff-manifest` with no `manifest_path` answer wrote a file
    named literally `{manifest_path}` and exited 0, while `plan` exited 1 refusing the same install.
    A destination with an unresolved token is not a destination.

    An explicit `to` WINS for every role. Defaulting engine files to the kit-relative form regardless
    is how a flat entry — one with no kit directory at all — silently lands under a directory it does
    not have. The default applies only where the rule declared no destination.
    """
    if rule.get("to"):
        rel = rule_relpath(desc, rule, src)
        return [resolve_tokens(x.replace("{relpath}", rel), ctx)
                for x in (rule["to"] if isinstance(rule["to"], list) else [rule["to"]])]
    rel = src[len(home) + 1:] if home and src.startswith(home + "/") else \
        pathlib.PurePosixPath(src).name
    return [(f"{ctx['kit']}/{rel}", [])]


def resolve_rule_pool(root: pathlib.Path, desc: dict, rule: dict, ctx: dict, home: str,
                      at: str | None = None) -> list[str]:
    """The source paths a rule actually lands. ONE spelling for `plan` AND `apply`.

    THIS SEAM EXISTS BECAUSE THE TWO DISAGREED. `plan` resolved sources through `rule_sources()`,
    which skips any include containing a glob character — so a `**` rule produced ZERO plan rows
    while `apply` pooled every tracked file under `home`. Measured on the lexicon kit: plan printed
    3 writes, apply landed 12. Ten of this repo's nineteen descriptors carry a `**` engine rule, so
    an operator approving a plan was approving a fraction of what would be written — and the files
    that went unlisted are exactly the ones a re-apply overwrites.

    A deployer whose preview disagrees with its action is worse than one that simply does the wrong
    thing, because the wrong thing is at least visible.
    """
    if derive_opted_out(rule, ctx):
        return []
    inc = rule.get("include")
    srcs = inc if isinstance(inc, list) else ([inc] if inc else [])
    if any(s == "**" for s in srcs):
        claimed = scan_claimed_paths(desc, rule, ctx, home)
        return [f for f in tracked(root, at)
                if home and f.startswith(home + "/")
                and not ({d for d, _m in resolve_dests(desc, rule, f, ctx, home)} & claimed)]
    return rule_sources(desc, rule)


def scan_claimed_paths(desc: dict, wildcard_rule: dict, ctx: dict, home: str) -> set[str]:
    """Every DESTINATION some other rule in this descriptor already owns.

    A `**` include means "everything not otherwise claimed" — which is how every descriptor author
    has read it, and what the engine did NOT implement. It pooled every tracked file under `home` and
    wrote each one unconditionally, so a rule declared LATER never got the chance to protect its own
    file. Measured against `drift-audit`: an adopter's edit to the `project-owned` `drift_signals.py`
    was destroyed by every re-apply, silently, with the descriptor reading exactly as intended.

    CLAIMED BY DESTINATION, NOT BY SOURCE, and the distinction was measured rather than reasoned.
    Excluding claimed SOURCES too is the obvious first cut and it UNDER-LANDS: `drift_signals.template.py`
    is the seed rule's source, its `**` destination is `{kit}/drift_signals.template.py`, and nothing
    else claims that path — so a source-based exclusion silently stopped shipping the adopter the
    template their own re-seed depends on. Measured: 8 files landed before, 6 after, and the two
    missing were not the two being protected.

    A destination claim covers both real cases. `project-owned` names `drift_signals.py`, which
    resolves to `{kit}/drift_signals.py` — the path it owns and, being non-landable, could not
    otherwise defend. `seed` names a different source but lands ON that same path, so its "copied
    ONCE, then the target owns it" guard is protected by the same test.
    """
    claimed: set[str] = set()
    for other in desc.get("files", []):
        if other is wildcard_rule:
            continue
        inc = other.get("include")
        srcs = inc if isinstance(inc, list) else ([inc] if inc else [])
        if any(s == "**" for s in srcs):
            continue  # two wildcards claim nothing FROM each other; neither is more specific
        for s in rule_sources(desc, other):
            claimed.update(d for d, _m in resolve_dests(desc, other, s, ctx, home))
    return claimed


# The one revision-blob reader moved to `upgrade_steps.py` (TOOL-dSafePassage-26 S14); a
# selftest patching `govkit.blob_at` still reaches every caller below, which reads this name.
blob_at = upgrade_steps.blob_at


# ---------------------------------------------------------------- the two identities (DEPL-dCarriedReceipt-7)
# `gov_oid` is the git blob GOV shipped at a row's `commit`. `oid` is the git blob the TARGET holds,
# read from its INDEX. One receipt field was being asked to be both: `classify_row` compared `sha256`
# against the target's WORKTREE bytes while `check` compared the same field against gov's blob, and
# both claims hold only where the target's worktree is byte-identical to what gov shipped — false for
# any adopter whose clone applies a line-ending filter. Measured on a `core.autocrlf=true` clone of a
# memory-tree install: 23 of 24 engine rows read `patched` with nothing edited.
def blob_oid(data: bytes) -> str:
    """Git's object name for these bytes — the string `git hash-object --stdin` would print.

    Computed rather than spawned, because both callers already hold the bytes: `apply` has gov's
    blob in hand and `update` has just read it through `blob_at`. The rule is git's own and not a
    hash of this tool's choosing — the header is `blob <byte-length>` and a NUL.

    WHAT THIS DOES NOT COVER, stated because a structural check reads as a semantic one: a
    repository on the sha256 object format names the same bytes differently, and gov is sha1 like
    every repo this deployer has met. A target on the other format would read every identity as
    DIFFERING, which is the safe direction — `differs` reaches only `patched` and `diverged`, and no
    raw write sits on either.
    """
    return hashlib.sha1(b"blob %d\0" % len(data) + data,  # noqa: S324 - git's object name, not a MAC
                        usedforsecurity=False).hexdigest()


def as_posix_p(p) -> str:
    return str(p).replace(chr(92), "/")


def git_pathspec(target: pathlib.Path, argv: list[str], paths: list[str],
                 text: bool = False) -> subprocess.CompletedProcess:
    """Run a git command whose PATHSPEC arrives over stdin instead of the command line.

    DEPL-dRetiredFork-4. Passing a derived population as argv blows the 32 KiB Windows command line:
    measured on an adopter whose `.gitattributes` is 28 KB, `apply` died with
    `FileNotFoundError: [WinError 206]` — AFTER the write loop and AFTER configure, leaving new files
    staged, a conf scaffolded, a Skill rendered, a stale write lock, and no receipt update. A verb
    whose failure mode is a half-applied install cannot fail that way for a reason as incidental as
    how long a list was.

    `--pathspec-from-file=-` REMOVES the bound rather than raising it. Chunking would leave the same
    class open at a larger size, and the failure would then be rarer and harder to attribute — which
    is worse than a bound you can name.

    `--pathspec-file-nul` because a path may contain any byte but NUL. The newline form would split a
    path whose name contains a newline into two pathspecs that match nothing, which is a silent
    wrong answer where this one is at least loud.

    AN EMPTY LIST IS NOT AN EMPTY PATHSPEC. `git` reads no pathspec at all from empty stdin and would
    then operate on the WHOLE TREE, so this refuses to run rather than widening the caller's
    intended population to everything — the difference between `add -- <nothing>` and `add -A`.
    """
    if not paths:
        raise ValueError("git_pathspec called with an empty path list: git would read no pathspec "
                         "and operate on the whole tree, which is never what the caller meant")
    # ONLY SOME SUBCOMMANDS TAKE THIS FLAG, AND THE REST FAIL SILENTLY-ENOUGH TO MATTER.
    # `git ls-files` and `git diff` REJECT `--pathspec-from-file` — measured on git 2.54:
    # `error: unknown option 'pathspec-from-file=-'`, exit 129, EMPTY STDOUT. This helper captures
    # output and passes `check=False`, so a caller reading `.stdout` gets "" and concludes the
    # population is clean. Two live checks were converted to this shape by DEPL-dRetiredFork-4 and
    # went vacuous: the pre-renormalize cleanliness guard and the LF-index verification, the second
    # of which then printed "0 not LF in the index" unconditionally. Found by the closing review.
    #
    # A DENYLIST WOULD BE THE WRONG SHAPE. The question is which subcommands SUPPORT it, and a new
    # caller is far likelier to name an unsupported one than to add support to git. So the set is
    # ALLOW-listed, and an unlisted verb refuses loudly rather than returning an empty answer.
    _verb = next((a for a in argv if not a.startswith("-")), "")
    if _verb not in {"add", "rm", "checkout", "restore", "reset", "commit", "stash"}:
        raise ValueError(
            f"git_pathspec cannot run `git {_verb}`: that subcommand does not accept "
            f"--pathspec-from-file, and git answers an unknown option with exit 129 and EMPTY "
            f"stdout — which a caller reading .stdout cannot tell from 'nothing matched'. "
            f"Read the whole set and filter in python instead; there is no command-line bound "
            f"on a command that takes no pathspec at all")
    return subprocess.run(
        ["git", "-C", str(target)] + argv + ["--pathspec-from-file=-", "--pathspec-file-nul"],
        input=(chr(0).join(paths) + chr(0)).encode("utf-8") if not text
              else chr(0).join(paths) + chr(0),
        capture_output=True, check=False, text=text)


def check_path_inside(path: str) -> bool:
    """Does a repo-relative path stay inside the tree it is relative to? LEXICAL, never resolved.

    DEPL-dSealedTally-4 S4's test, lifted out of `index_read` the day a SECOND batched reader turned
    out to need exactly it and did not have it. Git paths are repo-relative, so one escapes exactly
    when its normalised form climbs out or is absolute — and a drive letter counts as absolute,
    which only `ntpath` knows and `os.path` is on this node.

    A PREDICATE FOR A FILTER, NOT A REFUSAL, and that is the whole reason it returns a bool. A path
    outside the repository is definitionally absent from that repository's index, which is an
    ANSWER; raising here turns a graded containment refusal into a hard abort and changes the verb's
    exit code. `demand_contained_dest` owns the refusal, and the callers' own liveness assertions
    own everything else that can make a read fail.
    """
    norm = os.path.normpath(path).replace("\\", "/")
    return not (os.path.isabs(norm) or norm == ".." or norm.startswith("../"))


def index_read(target: pathlib.Path, paths: list[str]) -> tuple[dict[str, tuple[str, str]], set[str]]:
    """The TARGET's index, batched: `(path -> (mode, oid))` at STAGE 0, and every path at ANY stage.

    ONE `ls-files -s -z` over the receipt's whole path list rather than one read per row (§8 F2).
    Chunked, because a receipt can outgrow a command line and this one is measured in the hundreds
    on a live adopter.

    TWO return values because two questions need different populations. The map answers "what blob
    does the target hold", and only a stage-0 entry answers it: an unmerged path carries stages 1-3
    and no stage 0, and reading a merge stage as the target's blob answers a question nobody asked.
    The SET is every path with any entry at all, so `-7` S4's absent-from-the-index refusal does not
    fire on a path that is merely unmerged — that state is `-12` S3's refusal, one step earlier, and
    two units refusing one state hand the operator two different messages for it.
    """
    at_stage0: dict[str, tuple[str, str]] = {}
    present: set[str] = set()

    # DEPL-dSealedTally-4 S4. OUT-OF-TREE PATHS ARE FILTERED, NOT RAISED ON, and the difference
    # is the whole point of the liveness assertion below. `git ls-files` exits 128 for a path
    # outside the repository -- measured, with `fatal: ... is outside repository` on stderr --
    # and that is an ANSWER rather than a probe failure: such a path is definitionally absent
    # from THIS index. Raising on it turns a graded refusal into a hard abort and changes the
    # verb's exit code, which is exactly what the first cut of this unit did to the escape arm
    # in `<prefix>/govkit/selftest.py`: the rename-destination probe for a `prefix` that climbs out
    # of the tree stopped reaching its own containment refusal.
    #
    # Filtered HERE so all callers inherit it, using the same resolve/relative_to idiom the
    # rename-destination containment check already uses. A filtered path is simply left out of
    # both return values, which is what "absent" means to every caller.
    # F5. LEXICAL, NOT RESOLVED. `.resolve()` follows symlinks, so a TRACKED symlink that points
    # outside the tree resolved outside it and was filtered away -- reported absent from an index it
    # is really in, which is the same false-absent this whole unit exists to remove, reintroduced by
    # its own filter. The question here is about the PATH git was given, and git paths are
    # repo-relative: one escapes when its normalised form climbs out or is absolute. The test
    # itself now sits above, because the dirty-path precondition needs the same one.
    paths = [p for p in paths if check_path_inside(p)]

    for i in range(0, len(paths), 400):
        chunk = paths[i:i + 400]
        if not chunk:
            continue
        out = subprocess.run(["git", "-C", str(target), "ls-files", "-s", "-z", "--", *chunk],
                             capture_output=True, text=True, check=False)

        # THE LIVENESS ASSERTION. It sits INSIDE the loop body, so an empty `paths` still spawns
        # nothing -- the empty case is handled by this loop not executing at all, never by the
        # `if not chunk` guard above, which is unreachable for every input and which a spec
        # revision named as load-bearing without checking.
        #
        # `check=False` with no returncode read is the DEAD-PROBE shape: a chunk that fails
        # produces empty stdout, so every path in it parses as absent-from-index, and "absent"
        # is exactly the answer that lets a writing verb decide a path is free to write -- in a
        # repository gov does not own. So the refusal says what the caller would OTHERWISE have
        # concluded, because an operator who reads only "git failed" does not learn which
        # decision was about to be taken on the strength of it.
        #
        # Everything reaching here is INSIDE the tree, per the filter above, so a non-zero exit
        # now means the repository or the invocation is broken and nothing else.
        if out.returncode != 0:
            _idx_err = (out.stderr or "").strip() or "(nothing on stderr)"
            raise Refusal(
                f"reading the index failed: `git ls-files` exited {out.returncode} over a "
                f"chunk of {len(chunk)} path(s) starting at {chunk[0]!r}. Git said: "
                f"{_idx_err}. Refusing rather than reading the empty result as an answer: "
                f"every path in that chunk would have been reported ABSENT from the index, "
                f"and absent is what tells a writing verb a path is free to write here")

        for rec in out.stdout.split("\0"):
            if not rec.strip():
                continue
            meta, _tab, pth = rec.partition("\t")
            bits = meta.split()
            if len(bits) < 3 or not pth:
                continue
            mode, oid, stage = bits[0], bits[1], bits[2]
            present.add(pth)
            if stage == "0":
                at_stage0[pth] = (mode, oid)
    return at_stage0, present


def index_blob(target: pathlib.Path, oid: str) -> bytes | None:
    """The bytes behind an index entry, from the target's object database and never from its disk.

    Called ONLY where the bytes themselves are needed — the three-way merge, the order it writes on
    a conflict, and DEPL-dCarriedReceipt-9's rung ladder. Every VERDICT is still decided from the OID
    alone, and a byte-identical row still costs nothing; what the rungs added is one spawn per row
    whose index blob is NOT gov's own, because `eol` and `relocate` are questions about bytes and no
    oid comparison can answer either. The spec's perf line claimed "no new subprocess" and that is
    wrong on this arm — stated here rather than left for the next reader to discover.
    """
    out = subprocess.run(["git", "-C", str(target), "cat-file", "blob", oid],
                         capture_output=True, check=False)
    return out.stdout if out.returncode == 0 else None


@functools.lru_cache(maxsize=None)
def read_tree_modes(root: pathlib.Path, commit: str) -> dict[str, str]:
    """DEPL-aLevelledCopy-1 S2. `{path: mode}` for gov's WHOLE tree at a commit, from ONE
    `ls-tree -r -z`, memoised per (root, commit). The one reader of gov's file modes.

    A per-row read costs one git spawn per row, about 0.75 s each on a Windows node, so a 190-row
    receipt would pay minutes for a fact one spawn answers. Memoising on the commit string is sound
    because every caller passes a resolved sha, which names one tree forever. A failed read is an
    empty map, which every caller reads as "gov's mode unknown" and so carries nothing.
    """
    out = subprocess.run(["git", "-C", str(root), "ls-tree", "-r", "-z", commit],
                         capture_output=True, check=False)
    modes: dict[str, str] = {}
    if out.returncode != 0:
        return modes
    # `-z` MOVES THE TERMINATOR AND THE QUOTING, NOT THE FIELD ORDER — measured on git 2.55: the
    # record is still `<mode> blob <oid>\t<path>`, so field 0 is still the mode over a path carrying
    # a space. The flag is here so a quoted path can never reach this read, not for this field.
    for rec in out.stdout.decode("utf-8", "replace").split("\0"):
        meta, _tab, pth = rec.partition("\t")
        bits = meta.split()
        if pth and bits:
            modes[pth] = bits[0]
    return modes


def gov_tree_mode(root: pathlib.Path, commit: str, path: str) -> str | None:
    """The file mode gov's own tree records for a path at a commit — a lookup through
    `read_tree_modes`, so a whole run pays one spawn per commit rather than one per row.

    §8 F1: a row with no existing index entry in the target takes THIS mode rather than a literal
    `100644`. A hook that lands non-executable is a hook that does not run.
    """
    mode = read_tree_modes(root, commit).get(path)
    return mode if mode in ("100644", "100755", "120000") else None


def resolve_landed_mode(entry_mode: str | None, gov_mode: str | None) -> str:
    """DEPL-aLevelledCopy-1 S1. The mode a landed `engine` row takes: the ONE mode rule.

    No index entry: gov's mode, else `100644` (DEPL-dCarriedReceipt-7 §8 F1, unchanged). An entry
    keeps its mode, with one exception — `100644` where gov ships `100755` is carried UP, so a hook
    gov made executable runs on a POSIX node. Never down (§8 F1 of this unit): an adopter that set a
    bit gov lacks keeps it. A symlink on either side is left exactly as the entry has it.
    """
    if entry_mode is None:
        return gov_mode or "100644"
    if entry_mode == "100644" and gov_mode == "100755":
        return "100755"
    return entry_mode


def foreign_kit_present(target: pathlib.Path, descs: dict[str, tuple[dict, str]],
                        receipt: dict | None, deploy: dict) -> list[str]:
    """Registry entries resolvable in the target that THIS target's receipt does not claim.

    The unqualified form of this predicate refuses every re-run the unit designs for: after the
    first apply, a version constant resolves AND a receipt exists, so idempotency, `--resume` and
    a re-apply all become unreachable. The carve-out is the receipt: a kit this target's own receipt
    claims is the authorized path and proceeds.
    """
    claimed = set((receipt or {}).get("kits") or [])
    found = []
    for eid, (d, _p) in descs.items():
        if eid in claimed:
            continue
        # Probe the entry's DECLARED destinations, at the prefix THIS INTAKE declared and at the
        # root. An earlier form guessed a kit-relative path from the entry id, which missed every
        # FLAT entry — the ones with no kit directory at all — so a target already carrying one of
        # those was not detected as kitted. Caught by this file's own arm.
        #
        # THE PREFIX IS THE TARGET'S, per entry (TOOL-aRepatriatedFork-24 S7). This probed gov's
        # prefix and the root, so a foreign install at `scripts/`, where the intake itself puts
        # kits, was not detected. `target_context` is the ctx `apply` resolves the entry's
        # destinations with, so the probe asks where THIS install would write, per-entry overrides
        # included. The root stays as the second ctx, which the old pair also covered.
        #
        # AND GOV'S CANONICAL PREFIX STAYS TOO (closing review round 1 M5, TOOL-aRepatriatedFork-24
        # S7b). Replacing the old pair's `tools` with the target's own prefix traded one blindness
        # for another: a hand-copied kit at gov's prefix under a `scripts` intake read as a clean
        # target, and `apply` installed a second copy beside it. The probe is the UNION.
        probes: list[str] = []
        vf = d.get("version_from") or {}
        vf_name = pathlib.PurePosixPath(vf["file"]).name if vf.get("file") else None
        own = target_context(target, deploy, eid, d)
        canon = canonical_ctx(eid)
        for ctx in (own, {**own, "prefix": canon["prefix"], "kit": canon["kit"]},
                    {**own, "prefix": "", "kit": eid}):
            prefix = ctx["prefix"]
            for rule in d.get("files", []):
                # A `merged` destination is a file the TARGET owns and gov writes a region of, so its
                # existing is the normal case and not evidence of a foreign kit. Probing it made the
                # git hooks directory — which almost every repo has — read as a kit already
                # installed, and refused the install before writing anything.
                if rule.get("role") == "merged":
                    continue
                for dest in rule_destinations(d, rule):
                    resolved, missing = resolve_tokens(dest, ctx)
                    if missing:
                        continue
                    if vf_name is None or pathlib.PurePosixPath(resolved).name == vf_name:
                        probes.append(resolved)
            if vf_name:
                probes.append(f"{ctx['kit']}/{vf_name}")
            # A `sentinel` is relative to the entry's HOME in the target: the kit dir, or the
            # prefix for a flat entry, which has none. It used to be a path spelled at gov's prefix.
            if d.get("sentinel"):
                home = prefix if d.get("kind") == "flat" else ctx["kit"]
                probes.append(f"{home}/{d['sentinel']}" if home else d["sentinel"])
        for pr in dict.fromkeys(probes):
            if pr and (target / pr).exists():
                found.append(f"{eid} (at {pr})")
                break
    return found


# ------------------------------------------------ write preconditions and the outbox write lock
# DEPL-dCarriedReceipt-12. The FIRST gate a write passes, and it is SHARED because both writing
# verbs have the same exposure: `apply` lands bytes and rewrites `.gitattributes`, `update` lands
# bytes and re-stamps the receipt, and only one of them shipped a guard — a guard that was dead in
# the linked-worktree layout adopters are told to use. Every refusal here names the condition, the
# marker or path that tripped it, and what to do about it; there is deliberately no `--force`.

IN_PROGRESS_MARKERS = ("MERGE_HEAD", "REBASE_HEAD", "CHERRY_PICK_HEAD")

# One spelling of where the lock lives. Both verbs take it and the refusal prints it, so a second
# literal would be a second answer to the same question.
WRITE_LOCK_REL = ".governance/outbox/.update.lock"
# TOOL-dSafePassage-2 S7 and S8. Beside the lock: the guard a reclaim holds while it replaces a dead
# holder's lock, and the staging journal, one `{"path", "oid"}` line appended before each index write,
# so the run that reclaims a killed holder's lock can tell that holder's staging from an operator's.
RECLAIM_GUARD_SUFFIX = ".reclaim"
STAGING_JOURNAL_SUFFIX = ".staged"
STAGING_JOURNAL_REL = WRITE_LOCK_REL + STAGING_JOURNAL_SUFFIX
# S5. The order an `attended` step's stop writes, keyed by `render_order_slug` of the step id.
ATTENDED_ORDER_PREFIX = "update-attended-step-"

# The lock THIS process created, and nothing else. A run that REFUSED on somebody else's lock must
# never unlink the file it just refused over, which is the one way a lock becomes an amplifier.
_HELD_LOCK: pathlib.Path | None = None


def git_path(target: pathlib.Path, name: str) -> pathlib.Path:
    """Where git ACTUALLY keeps <name> for this working tree.

    Never `target/.git/<name>`. In a LINKED WORKTREE `.git` is a file and the per-worktree state
    lives under the host repo's `.git/worktrees/<id>/`, so the path stat resolves to nothing and
    every probe built on it reports a clean tree in the middle of a merge — reproduced live before
    this was written. `--git-path` is the form `hook_probe` already uses; this is that same answer
    rather than a second one. It returns a working-tree-relative path in a normal repo and an
    ABSOLUTE one in a linked worktree, and joining an absolute right-hand side yields it unchanged.
    """
    out = subprocess.run(["git", "-C", str(target), "rev-parse", "--git-path", name],
                         capture_output=True, text=True)
    if out.returncode != 0:
        raise Refusal(
            f"git could not resolve --git-path {name} in {target.as_posix()}: "
            f"{out.stderr.strip()} — refusing rather than falling back to .git/{name}, which is "
            f"the guess that is wrong in every linked worktree")
    return target / out.stdout.strip()


def demand_no_operation_in_progress(target: pathlib.Path, verb: str) -> None:
    """S1 + S2. Asked of BOTH verbs and conditioned on NOTHING.

    It used to sit inside `if pins:`, so a target declaring no `lf_pin` was unguarded even in the
    layout where the old path form happened to work.
    """
    for marker in IN_PROGRESS_MARKERS:
        p = git_path(target, marker)
        if p.exists():
            raise Refusal(
                f"the target has {marker} at {p.as_posix()} — a merge, rebase or cherry-pick is in "
                f"progress. `{verb}` writes gov-owned paths and STAGES them, and a `git add` over a "
                f"path carrying conflict stages collapses all three of them: both sides of your "
                f"merge become unrecoverable, and renormalizing mid-conflict rewrites index stages "
                f"nobody can reconstruct. Finish or abort that operation in the target, then re-run")


def demand_index_resolved(target: pathlib.Path, verb: str) -> None:
    """S3. `ls-files -u` asks the question directly — which paths carry more than one index stage."""
    out = subprocess.run(["git", "-C", str(target), "ls-files", "-u", "-z"],
                         capture_output=True, text=True)
    paths = sorted({row.split("\t", 1)[1] for row in out.stdout.split("\0") if "\t" in row})
    if paths:
        raise Refusal(
            f"{len(paths)} path(s) in the target's index carry unresolved merge stages: "
            + ", ".join(paths) +
            f" — `{verb}` stages what it writes, and one `git add` over such a path collapses its "
            f"three stages to one, with both sides of the merge unrecoverable afterwards. Resolve "
            f"them in the target (or `git merge --abort`), then re-run")


def dirty_claimed_paths(target: pathlib.Path, claimed: list[str],
                        landed_oids: dict[str, str] | None = None,
                        region_owned: dict[str, tuple[str, str]] | None = None,
                        journal: dict[str, str | None] | None = None) -> list[str]:
    """S4, and the DEFINITION of dirty for this whole build, implemented in one place.

    `journal` (TOOL-dSafePassage-2 S8) is a reclaimed dead holder's staging journal, `{path: the
    last oid it staged there, None for a deletion}`. It widens carve-out 3 by exactly those entries:
    an index blob equal to the journaled oid, or a staged deletion journaled as one, is that killed
    run's staging. A different blob at a journaled path stays dirty.

    A claimed path is dirty when it differs index-versus-HEAD or worktree-versus-index — `git diff
    --cached` and `git diff` over that path, and deliberately NOT `git status --porcelain`, which
    also flags `??`. FOUR carve-outs, and each of them is a state another unit owns:

    - Absent from BOTH the index and the worktree: dirty when HEAD still carries it, because that
      is a STAGED deletion and a staged deletion is an operator decision. NOT dirty when HEAD has
      no copy either — that is the COMMITTED deletion `-9` restores, and there is nothing left to
      diff.
    - An untracked file SHADOWING a claimed path that is absent from the index is NOT dirty here.
      That state is `-7` S4's refusal, which names the path and the risk, and two units refusing
      one tree would give the operator two different messages for it.
    - GOV'S OWN STAGING IS NOT SOMEBODY'S WORK IN PROGRESS. A path whose ONLY difference is
      index-versus-HEAD, and whose index blob is the exact oid the receipt recorded landing there,
      was staged by this tool and by nothing else. `landed_oids` supplies those, and a path absent
      from it takes no carve-out.
    - GOV OWNS A MARKED REGION OF SOME PATHS AND NOT THE PATH. `region_owned` names those and gives
      each one its marker pair; where every difference vanishes once that region is stripped from
      HEAD's blob, the index blob and the worktree bytes alike, nothing outside gov's own block
      moved and the path is not dirty. This is DEPL-cMendedVintage-24 S2, and without it S1's
      widened population would make every target refuse straight after `apply` over the one path
      that has no `oid` for the carve-out above to compare — the `-12` burden arriving through a
      different door.

    THAT THIRD ONE IS AN OWNER RULING (2026-08-26) AND IT CLOSES A HOLE S4 DUG UNDER ITSELF. `apply`
    STAGES everything it lands, so the instant a successful apply finished, every receipt-claimed
    path differed index-versus-HEAD and was dirty by this function's own definition. A second
    `apply` refused, `update --write` straight after `apply` refused, and `apply --resume` refused
    STRUCTURALLY — it needs a receipt, a receipt needs a completed apply, and a completed apply
    leaves the target dirty, so that path could not be reached without an unrelated commit in
    between. The unit parked it and shipped fixtures that commit at seven sites to model the flow.
    THE OID COMPARISON IS WHY THIS IS NOT A WEAKENING, and it is the whole reason the carve-out is
    written this way rather than as "skip paths this run staged": an operator's staged edit to a
    gov-owned path produces a DIFFERENT index blob and stays dirty, which is the case S4 exists for.
    An unstaged worktree edit is untouched by this and stays dirty too.

    THE FOURTH IS THE CALLER'S DECISION, not this function's. Nothing here knows what
    `.gitattributes` is, or that gov keeps a pin block in it; the caller supplies the paths and the
    markers, so a second region-owned path costs a dict entry rather than a branch in here. That
    placement is DEPL-cMendedVintage-24 Q1: this docstring calls itself the one definition of dirty
    for the build, and a post-filter in the caller would be a second definition living one call up.

    WHAT THE FOURTH DOES NOT BUY, because a structural carve-out reads as a semantic one to
    everybody who did not write it. It says nothing about the bytes INSIDE gov's region — gov
    rewrites those on every run, and an uncommitted edit there is not work this guard can preserve.
    It does NOT reach a path whose worktree copy is gone: a deletion is not a vanished difference,
    however little of the file was the operator's, and `check_region_only` refuses that side.
    It clears an operator whose only uncommitted change outside the region is a line ending, for the
    reason the fold below states. And it reaches only paths the caller named: a region-owned path
    the caller forgets to name is graded by the plain test, which is the safe direction.

    Four git calls over the whole population rather than four per path: a hundred-row receipt would
    otherwise pay four hundred process creations, and on the node that measured it every exec costs
    about 22 ms whatever it does. The fifth read only happens when a carve-out could apply, and the
    region reads only for a path that the plain test has ALREADY flagged and the caller named.
    """
    # OUT-OF-TREE PATHS COME OUT BEFORE THE READS, exactly as `index_read` takes them out and for a
    # reason measured here too. Round 2's B1. All four reads below share ONE pathspec, so a single
    # path outside the repository fails the WHOLE invocation — 128 from `ls-files`, 1 from `diff`,
    # both with empty stdout — every claimed path then reads as absent from the index, takes the
    # absent-from-the-index carve-out below, and this function returns the empty list that means a
    # clean tree. One hand-edited row in the target's own committed receipt therefore turned off the
    # guard standing in front of every write, and every containment refusal over receipt rows runs
    # LATER than this one. The escaping row itself is a receipt defect and `demand_contained_dest`
    # is what refuses it; here it is simply not a path this tree can be dirty at.
    claimed = [c for c in dict.fromkeys(claimed) if c and check_path_inside(c)]
    if not claimed:
        return []

    def _names(*args: str) -> set[str]:
        out = subprocess.run(["git", "-C", str(target), *args, "--", *claimed],
                             capture_output=True, text=True)
        # THE LIVENESS ASSERTION, and it is the second half of the same finding rather than a
        # belt on top of it: the filter above removes the one input that was measured, and every
        # OTHER way a read can fail still empties the population, which is the shape of a clean
        # tree. Nothing reaching here is out of tree any more, so a non-zero exit means the
        # repository or the invocation is broken and nothing else. The refusal says what the caller
        # would OTHERWISE have concluded, because an operator who reads only "git failed" does not
        # learn which decision was about to be taken on the strength of it.
        if out.returncode != 0:
            raise Refusal(
                f"reading the target's tree failed: `git {' '.join(args)}` exited "
                f"{out.returncode} over {len(claimed)} claimed path(s). Git said: "
                f"{(out.stderr or '').strip() or '(nothing on stderr)'}. Refusing rather than "
                f"reading the empty result as an answer: every claimed path would have been "
                f"reported CLEAN, and clean is exactly what tells a writing verb it may overwrite "
                f"them")
        return {n for n in out.stdout.split("\0") if n}

    in_index = _names("ls-files", "-z")
    has_head = subprocess.run(["git", "-C", str(target), "rev-parse", "--verify", "-q", "HEAD"],
                              capture_output=True).returncode == 0
    in_head = _names("ls-tree", "-r", "--name-only", "-z", "HEAD") if has_head else set()
    # index-versus-HEAD is unanswerable before the first commit, and calling every staged path an
    # addition there would report a fresh repository as entirely dirty. The worktree-versus-index
    # half still answers, so that is the half that runs.
    staged = _names("diff", "--cached", "--name-only", "-z", "HEAD") if has_head else set()
    unstaged = _names("diff", "--name-only", "-z")

    # Carve-out 3 needs the index BLOBS, not just the names, and only for paths that could take it:
    # staged, not unstaged, and carrying a recorded oid. Read once, and skipped entirely when the
    # caller passed no oids — which is every caller that has no receipt in hand.
    landed_oids, journal = landed_oids or {}, journal or {}
    ours = {p for p in staged
            if p not in unstaged and (landed_oids.get(p) or journal.get(p))}
    if ours:
        _idx, _ = index_read(target, sorted(ours))
        ours = {p for p in ours
                if _idx.get(p, (None, None))[1] in {landed_oids.get(p), journal.get(p)} - {None}}

    region = region_owned or {}

    def derive_outside_region(data: bytes | None, om: str, cm: str) -> str | None:
        """One side's text with gov's marked region taken out of it, line endings folded to LF.

        `None` says the region could NOT be located unambiguously — two marker pairs in one file, or
        a close before its open — and the caller reads that as "not eligible for the carve-out",
        never as "clean". That is the same direction the write path takes for the same state.

        AN ABSENT SIDE IS THE EMPTY STRING, AND THAT FOLD ANSWERS FOR THE HEAD SIDE ALONE: gov
        creating a file that never existed is the fresh-adopter shape, and the post-apply steady
        state depends on HEAD's missing copy reading as holding nothing of the operator's. Applied
        to the WORKTREE side the same sentence inverts — an uncommitted deletion is not an empty
        region, it is the operator removing the file — so the caller refuses that side before it
        gets here rather than this fold guessing which side it is on. Round 2 H2.

        A HEAD copy carrying a block under an older marker spelling strips to nothing, so that block
        counts as the operator's content and the path reads dirty rather than being guessed at.

        THE FOLD IS DELIBERATE AND IT HAS A CEILING. The HEAD and index blobs come out of the object
        database raw while the worktree copy has been through the target's own checkout filter, so
        on a CRLF clone the two differ by line endings alone and this carve-out would never fire for
        anybody on Windows — while `git diff`, which decided the path was dirty in the first place,
        applies those filters and sees nothing. What the fold gives up is the operator whose ONLY
        uncommitted change outside the region is a line ending; it is the same direction the `eol`
        carry rung takes across the whole receipt.
        """
        if data is None:
            return ""
        text = derive_lf(data).decode("utf-8", "replace")
        try:
            span = find_block(text, om, cm)
        except Refusal:
            return None
        if span is None:
            return text
        lines = text.split("\n")
        return "\n".join(lines[:span[0]] + lines[span[1] + 1:])

    def check_region_only(path: str, om: str, cm: str) -> bool:
        """Does every difference at this path vanish once gov's marked region is stripped?

        The index side is read through the ENTRY rather than off the disk, because the whole
        question is whether the operator's own bytes differ from what is staged. A path that reaches
        here is in the index by construction, so an index blob that will not read is a state to
        report DIRTY rather than to guess at.

        The HEAD side joins only where there IS a HEAD, for the reason the batched read above gives:
        index-versus-HEAD is unanswerable before the first commit, so the worktree-versus-index half
        is the half that answers there.
        """
        # AN ABSENT WORKTREE COPY IS A DELETION, NOT AN EMPTY REGION, and it is the one absence the
        # fold above must not swallow. Round 2 H2, reproduced on bytes: a `.gitattributes` gov made
        # and nobody else wrote to strips to "" on every side once the operator deletes it, so the
        # carve-out cleared the path, the pins arm read `is_file()` false, `write_block` recreated
        # the file and `git add` staged it — and the run printed only that it wrote the lf-pin
        # block. Nothing named the reverted deletion. Carve-out 1 above already calls a STAGED
        # deletion an operator decision and reports it dirty; this is the unstaged one, and the
        # asymmetry between them is what made this a hole rather than a policy. What the operator
        # loses is the ACTION rather than unique content, since the bytes are gov's own — that is
        # why it is not the refusal's job to explain them, only to stop.
        if not (target / path).is_file():
            return False
        idx_one, _ = index_read(target, [path])
        oid = (idx_one.get(path) or ("", ""))[1]
        data = index_blob(target, oid) if oid else None
        if data is None:
            return False
        # NO `else None` ARM HERE. The guard above returns False on an absent worktree file, so the
        # ternary this replaced could not reach its own fallback and only invited a reader to think
        # the fold still covered a case the guard now refuses (round 3, L3).
        sides = [derive_outside_region(data, om, cm),
                 derive_outside_region((target / path).read_bytes(), om, cm)]
        if has_head:
            sides.append(derive_outside_region(
                blob_at(target, "HEAD", path) if path in in_head else None, om, cm))
        return None not in sides and len(set(sides)) == 1

    dirty: list[str] = []
    for path in claimed:
        if path not in in_index:
            if (target / path).exists():
                continue                        # carve-out 2 — `-7` S4 owns this tree
            if path in in_head and not (path in journal and journal[path] is None):
                dirty.append(f"{path} (deleted from the index, still in HEAD)")
            continue                            # carve-out 1 — a committed deletion is not dirty
        if path in ours:
            continue                            # carve-out 3 — gov staged exactly this blob
        if path in staged or path in unstaged:
            if path in region and check_region_only(path, *region[path]):
                continue                        # carve-out 4 — only gov's own region differs
            dirty.append(path)
    return dirty


def derive_graded_rows(receipt: dict | None) -> list[dict]:
    """The receipt rows a writing verb can actually put bytes at — ONE definition, three readers.

    The dirty-path precondition below, `update`'s untracked-shadow refusal and that verb's closing
    tally all have to agree about this population, and two of the three used to spell the membership
    test for themselves. DEPL-cMendedVintage-24: that is how DEPL-cMendedVintage-10 could teach this
    verb to write `.gitattributes` while the guard standing in front of it went on grading a
    population that row was not in. The set is `WRITING_DISPOSITIONS` and it is declared beside the
    table it reads, not here.

    A row whose `role` is absent reads `engine`, and a role with no row in the dispatch grades as
    not-writing here — the refusal for that state is the dispatch's own, which names the role.
    """
    return [row for row in ((receipt or {}).get("files") or [])
            if UPDATE_ROLE.get(row.get("role", "engine")) in WRITING_DISPOSITIONS]


def demand_claimed_paths_clean(target: pathlib.Path, verb: str, receipt: dict | None,
                               journal: dict[str, str | None] | None = None) -> None:
    """S4's refusal, scoped to the receipt's own population.

    A deployer that refuses over an unrelated edit in a repository it does not own is a deployer
    people learn to work around, so a dirty path outside the receipt does not block.
    """
    # A ROW THIS VERB CANNOT WRITE CANNOT MEET S4'S HAZARD. S4 refuses because "a write onto an
    # uncommitted local change is indistinguishable afterwards from a change you made" -- so the
    # population is the rows a writing verb can actually write, and that question is answered ONCE,
    # by `derive_graded_rows` over the declared set, rather than by a membership test spelled here.
    #
    # ROUND 4's H2 and M1, which are one defect. This excluded `pins` ALONE, and every other
    # non-writing disposition fell through it. A `merged` row is the live case: `apply` stages its
    # destination and deliberately gives it no `oid` (`ROLE_KINDS["merged"]` is `blocked`, so neither
    # stamping loop reaches it), so carve-out 3 has nothing to compare and the row reads DIRTY
    # forever. REPRODUCED on two kits: `apply --kits pytest-parallel-guardrails` exits 0 staging
    # `pyproject.toml`, then `update --write` exits 2 calling that path dirty, and a second `apply`
    # does the same -- so `apply --resume` is blocked identically. The operator's only way back to
    # green is committing a file gov just wrote, which is verbatim the burden ruling A was taken to
    # remove. Three shipped descriptors declare `merged`; the ruling-A arms use `memory-tree`, which
    # declares none, so the class passed by finding nothing.
    #
    # DEPL-cMendedVintage-24. THE `attributes` ROW IS BACK IN, and the paragraph that argued it out
    # is DELETED rather than qualified. That paragraph read `UPDATE_ROLE["attributes"]` off the table
    # and concluded a `.gitattributes` row "can never be that write"; `DEPL-cMendedVintage-10` made
    # that false in the same diff by moving the pin write onto `update --write`, and `-17` added the
    # withdrawal beside it. What the exclusion then cost is not a refusal that failed to fire: gov
    # STAGED an operator's uncommitted `.gitattributes` on every ordinary run, and a green-to-red
    # rollback restored the pre-run index entry over it through `checkout-index -f`, which unlinks
    # first. The hole sat exactly where the new write landed.
    #
    # THE `-12` MEASUREMENT IS KEPT AND ITS CONCLUSION IS REPLACED. `-7` S9 requires an `attributes`
    # row to carry NEITHER identity, so it has no `oid`, so carve-out 3 has nothing to compare and
    # the row read DIRTY after every apply -- which is why excluding it looked like the cheap answer
    # at the time. That missing `oid` is the CONSTRAINT this unit designs around rather than a reason
    # to exclude the row: carve-out 4 compares what gov does NOT own in that file instead, so the
    # post-apply steady state stays clean and the burden ruling A removed stays removed. NOT by
    # stamping `oid` on the row -- making that stamp role-blind regressed `-7` S9's exactly-one-
    # identity shape and cost a round.
    #
    # THE REST OF THE NARROWING STANDS: `block`, `report`, `skip` and `adopter` can no more meet
    # S4's raw-write hazard than each other, and the same declared set scopes `_cmd_update`'s
    # untracked-shadow refusal, so the two carve-outs no longer point at each other across a row
    # neither one covers.
    #
    # DEPL-cMendedVintage-26. THAT LAST CLAUSE IS NOW HALF TRUE AND IS CORRECTED RATHER THAN LEFT.
    # The two guards share a ROLE set and no longer share a ROW population: this one reads the whole
    # receipt and that one reads the `--kits`-narrowed list, because it guards a WRITE ARM that reads
    # the narrowed list too. So on a SCOPED run they do point past each other across gov's own
    # `attributes` row -- carve-out 2 below hands the untracked case to that refusal, which no longer
    # covers the row on that run. It is not a hole and the asymmetry is the reason: the same
    # narrowing keeps the row out of the classification loop, so nothing writes it and there is
    # nothing to clobber. On an UNSCOPED run, which is the one that writes the block, the original
    # sentence holds unchanged.
    _rows = derive_graded_rows(receipt)
    # THE MARKERS ARE `lf_pin_block`'s OWN, recomputed over an empty pin set and never read off the
    # row -- that function derives the pair from `GA_BLOCK_ID` before it looks at a single pin, which
    # is the same construction the withdrawal uses. A row whose `block_id` an older vintage spelled
    # differently is one this carve-out should MISS rather than guess at.
    _om, _cm, _ = lf_pin_block([])
    dirty = dirty_claimed_paths(
        target, [row.get("path") for row in _rows],
        {row["path"]: row["oid"] for row in _rows if row.get("path") and row.get("oid")},
        {row["path"]: (_om, _cm) for row in _rows
         if row.get("path") and UPDATE_ROLE.get(row.get("role", "engine")) == "pins"},
        journal)
    if dirty:
        raise Refusal(
            f"{len(dirty)} path(s) this target's receipt claims are DIRTY: " + ", ".join(dirty)
            + f" — `{verb}` overwrites gov-owned paths, and a write onto an uncommitted local "
            f"change is indistinguishable afterwards from a change you made. Commit or stash those "
            f"paths in the target, then re-run. A dirty path OUTSIDE the receipt does not block")


def describe_write_lock(lock: pathlib.Path) -> str:
    """Who holds the lock, on which host and for how long — or the fact that the file cannot say.

    An unreadable lock is reported as unreadable rather than described as anonymous: a stale lock
    an operator cannot diagnose is indistinguishable from a live run they must wait for. A lock an
    older govkit wrote names no host, and is judged on this one (TOOL-dSafePassage-2 S6).
    """
    try:
        held = json.loads(lock.read_text(encoding="utf-8"))
        age = int(max(0.0, time.time() - float(held.get("started") or 0.0)))
        return (f"pid {held.get('pid', '?')} on host {held.get('host', '(unrecorded)')} running "
                f"`{held.get('verb', '?')}`, started {held.get('started_utc', '?')}, {age}s ago")
    except (OSError, ValueError, TypeError, AttributeError):
        return "its lock file records no readable pid or start time"


def take_write_lock(target: pathlib.Path, verb: str) -> dict[str, str | None] | None:
    """S5. `O_EXCL`, so the CREATION is the acquisition rather than a check followed by a create.

    Per TARGET, not per (target, verb): `apply` and `update` both write the receipt, so letting the
    two interleave is the case this exists for. The file records who holds it, where and since when,
    because a lock that refuses without saying who holds it is a mystery rather than an error.

    TOOL-dSafePassage-2 S7. A lock already there goes to `write_reclaimed_lock`, which takes it over
    only from a holder the process census proves dead on this host; then the take returns that
    holder's staging journal, for the dirty precondition to read its staging as gov's own (S8).
    A live, unjudgeable or contended holder refuses, naming the holder. A fresh take returns None
    and clears a journal no lock stands beside, so no stale line can vouch for anything.
    """
    global _HELD_LOCK
    lock = target.joinpath(*WRITE_LOCK_REL.split("/"))
    journal_path = target.joinpath(*STAGING_JOURNAL_REL.split("/"))
    lock.parent.mkdir(parents=True, exist_ok=True)
    record = upgrade_steps.add_boot_start({"pid": os.getpid(), "verb": verb, "started": time.time(),
                                           "started_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                                           "host": upgrade_steps.THIS_HOST})
    try:
        fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        held = describe_write_lock(lock)
        verdict, holder, why = upgrade_steps.write_reclaimed_lock(lock, record)
        if verdict != "reclaimed":
            remedy = {
                "live": "Wait for that run to finish. A lock whose holder has ended is reclaimed by "
                        "the next run on this host, by itself",
                "busy": "Re-run once it settles: a lock whose holder has ended is reclaimed by the "
                        "next run on this host, by itself",
            }.get(verdict, "Nothing proves its holder gone, so it is not reclaimed: once you know "
                           f"that run has ended, delete {lock.as_posix()} by hand. A lock whose "
                           f"holder is gone from this host's process table is reclaimed by the next "
                           f"run without that")
            raise Refusal(
                f"another govkit write holds {lock.as_posix()} — {held}. Two writing runs against "
                f"one target interleave on the receipt, which is exactly what this lock exists to "
                f"prevent, so `{verb}` is refusing rather than joining in: {verdict}, {why}. "
                f"{remedy}") from None
        print(f"govkit {verb} — reclaimed {lock.as_posix()}: its holder, {held}, {why}")
        _HELD_LOCK = lock
        return upgrade_steps.read_staging_journal(target)
    with os.fdopen(fd, "w", newline="\n") as fh:
        fh.write(json.dumps(record, indent=2) + "\n")
    _HELD_LOCK = lock
    journal_path.unlink(missing_ok=True)
    return None


def release_write_lock() -> None:
    """Run by every exit path of both writing verbs, refusals included — it is a `finally`, never a
    line at the bottom of a success branch. A lock only a clean run releases is a lock that survives
    the first refusal and then blocks every run after it. The staging journal goes first, so a
    release cut short leaves a lock with no journal, whose reclaim then vouches for nothing."""
    global _HELD_LOCK
    if _HELD_LOCK is None:
        return
    try:
        _HELD_LOCK.with_name(_HELD_LOCK.name + STAGING_JOURNAL_SUFFIX).unlink(missing_ok=True)
        _HELD_LOCK.unlink()
    except OSError:
        pass
    _HELD_LOCK = None


def demand_writable_target(target: pathlib.Path, verb: str, receipt: dict | None) -> None:
    """Steps 1 and 2 of the build's precondition order, for a run that WILL write.

    A read-only run does not come here, on purpose: taking the lock creates `.governance/outbox/`
    and a file inside it, and a read-only verb that leaves a byte behind is the whole risk
    `update`'s default guards against. There is nothing for these preconditions to protect on a run
    that writes nothing.

    THE LOCK IS TAKEN BEFORE THE DIRTY-PATH TEST since TOOL-dSafePassage-2 S8: a reclaimed dead
    holder's staging journal is that test's input, and the reclaim is what reads it. A refusal
    after the take still releases the lock, through the caller's `finally`.
    """
    demand_no_operation_in_progress(target, verb)
    demand_index_resolved(target, verb)
    journal = take_write_lock(target, verb)
    demand_claimed_paths_clean(target, verb, receipt, journal)


def demand_forward_vintage(root: pathlib.Path, base_commit: str | None, to_commit: str) -> None:
    """S7. `--to` must be a DESCENDANT of the vintage the receipt records.

    `--is-ancestor` holds reflexively, so a re-run at the same vintage stays legal, and a receipt
    carrying no `gov_commit` skips the question entirely — the same carve-out the resolve-check
    beside this one already makes. Asked of git rather than modelled here: a second model of the
    commit graph inside govkit is a second answer to a question git already owns.
    """
    if not base_commit:
        return
    ok = subprocess.run(["git", "-C", str(root), "merge-base", "--is-ancestor",
                         base_commit, to_commit], capture_output=True).returncode == 0
    if not ok:
        raise Refusal(
            f"--to resolves to {to_commit} and this target's receipt records {base_commit}, which "
            f"is not an ancestor of it. A DOWNGRADE IS NOT AN UPDATE: every clean row takes the raw "
            f"arm rather than the three-way, so it would be rewound to the older bytes, and the "
            f"receipt would be re-stamped backwards so that nothing afterwards records it happened. "
            f"Pass a --to that descends from {base_commit}, or roll back deliberately with "
            f"`update --rollback --to {to_commit}`, which runs each later upgrade step's down "
            f"first and records the rollback (TOOL-dSafePassage-4)")


def check_rollback_vintage(root: pathlib.Path, base_commit: str | None, to_commit: str,
                           reverse_rows: list) -> None:
    """TOOL-dSafePassage-4 S2. `demand_forward_vintage`'s place under `update --rollback`: `--to`
    must be an ANCESTOR of the vintage the receipt records, the ancestry test reversed. It refuses a
    receipt with no `gov_commit`, which names nothing to roll back from; a `--to` that is not an
    ancestor of it; and a `--to` equal to it with no step to down, which is nothing to roll back."""
    if not base_commit:
        raise Refusal("--rollback: this target's receipt records no gov_commit, so there is no vintage "
                      "to roll back from; a rollback moves an install back from the commit its receipt "
                      "names")
    ok = subprocess.run(["git", "-C", str(root), "merge-base", "--is-ancestor",
                         to_commit, base_commit], capture_output=True).returncode == 0
    if not ok:
        raise Refusal(f"--rollback: --to resolves to {to_commit}, which is not an ancestor of "
                      f"{base_commit}, the commit this target's receipt records. A rollback only "
                      f"moves an install back; `update` without --rollback moves it forward")
    if to_commit == base_commit and not reverse_rows:
        raise Refusal(f"--rollback: --to is the receipt's own commit {base_commit[:8]} and no upgrade "
                      f"step introduced after it is applied, so there is nothing to roll back")


def demand_published_vintage(root: pathlib.Path, to_commit: str) -> None:
    """S8. `--to` must be reachable from SOME ref in the gov checkout.

    `rev-parse --verify` accepts any object that EXISTS — a dangling commit, a fetched-but-unmerged
    tip — which is how a branch nobody shipped becomes an adopter's new baseline. It is the same
    class the read side refuses by declining `git log --all`, and refusing it on the write side too
    keeps one answer to the question of what vintage an adopter may be moved to.
    """
    out = subprocess.run(["git", "-C", str(root), "for-each-ref", "--contains", to_commit,
                          "--count=1"], capture_output=True, text=True)
    if out.returncode != 0 or not out.stdout.strip():
        raise Refusal(
            f"--to resolves to {to_commit}, which this gov checkout can reach from NO ref — a "
            f"dangling commit, a deleted branch tip, or something fetched and never merged. The "
            f"object existing is not the same as it having been shipped, and an adopter may only "
            f"be moved to a vintage some ref names. Point --to at a branch or tag containing it")


def cmd_apply(root: pathlib.Path, target: pathlib.Path, mode: str, kits: list[str],
              resume: bool) -> int:
    """The verb. Its BODY is `_cmd_apply`, and the split exists for the lock's release path.

    S5 wants the lock released on EVERY exit — the clean return, each report emit, and every
    refusal — and a `finally` around the whole body is the only shape that also covers a
    Refusal raised out of a helper three frames down. A release line at the bottom of the
    success branch is the shape that leaves a stale lock behind after the first refusal.
    """
    try:
        return _cmd_apply(root, target, mode, kits, resume)
    finally:
        release_write_lock()


def _cmd_apply(root: pathlib.Path, target: pathlib.Path, mode: str, kits: list[str],
               resume: bool) -> int:
    r = Report()
    reg = load_registry(root)
    descs = read_descriptors(root, reg, r)
    if r.problems:
        return r.emit()
    # Target IDENTITY first, before anything is read out of it. A refusal about WHICH repository
    # this is must not queue behind a complaint about that repository's contents.
    if pathlib.Path(root).resolve() == target.resolve():
        raise Refusal("--target resolves to the gov checkout itself; deploying into this repo is a "
                      "stated non-goal and would be indistinguishable from a self-overwrite")

    deploy = load_deploy(target)
    selection = resolve_selection(reg, descs, mode, kits, deploy)
    commit = git(root, "rev-parse", "HEAD").strip()

    receipt_path = target / ".governance" / "install.json"
    receipt = json.loads(receipt_path.read_text(encoding="utf-8")) if receipt_path.is_file() else None
    if resume and receipt is None:
        raise Refusal("--resume needs an existing receipt; there is no install here to resume")

    # ---- AC8: refuse a FOREIGN kit before writing anything. A kit this target's own receipt claims
    # ---- is the authorized re-run and proceeds.
    foreign = foreign_kit_present(target, descs, receipt, deploy)
    if foreign and not resume:
        raise Refusal(
            "the target already carries " + ", ".join(sorted(foreign)) + " and this target's "
            "receipt does not claim it. Converging a repo that already has kits is a stated "
            "non-goal; refusing before writing anything"
        )

    # ---- ARM B: a declared dependency that is neither selected nor installed. HERE, immediately
    # ---- after AC8 and before `demand_writable_target`, because nothing has been written yet and a
    # ---- refusal about the SELECTION must not queue behind one about the target's writability.
    # ---- `requires` bought install ORDER and nothing else, so a selection could name a kit whose
    # ---- declared dependency was absent, install it against a tree missing what it declares it
    # ---- needs, and exit 0. Refuse, never auto-expand: the owner ruled that the selection is the
    # ---- operator's statement of intent and widening it silently is a different verb.
    unmet = derive_unsatisfied_requires(selection, descs, receipt)
    if unmet:
        raise Refusal(
            "; ".join(f"'{eid}' requires '{dep}'" for eid, dep in unmet)
            + " — and that dependency is neither in this selection nor claimed by this target's "
            "receipt, so the kit would install against a tree without what its descriptor declares "
            "it needs. Add the missing id to --kits, or install it first and re-run; govkit does "
            "not widen a selection on your behalf"
        )

    # ---- THE WRITE PRECONDITIONS (DEPL-dCarriedReceipt-12), steps 1 and 2 of the build's
    # ---- declared order: is the target mid-operation, does its index carry unresolved merge
    # ---- stages, is any receipt-claimed path dirty, and can the lock be taken. All of it
    # ---- BEFORE the descriptor validation below, because a refusal about the state of the
    # ---- repository must not queue behind a complaint about a kit descriptor.
    demand_writable_target(target, "apply", receipt)

    # ---- DEPL-aRepatriatedFork-21 S1. The target's `[[own]]` rows, through the ONE grader `adopt`
    # ---- calls, before any write is computed: a malformed declaration is a finding naming the row,
    # ---- exit 1, exactly as it is there. Read from `deploy.toml`, never the receipt, so a first
    # ---- apply over an owning target lands nothing on an owned path either.
    try:
        owned = resolve_owned_rows(root, target, deploy, descs)
    except Refusal as e:
        r.fail(str(e))
        return r.emit()
    # S2, rev-2: only an owned path that IS one of gov's destinations for its source. A stand-in at
    # another path leaves gov's own copy landing, which `-13` §8 F2 ruled.
    owned_dests = {p: o for p, o in owned.items() if p in o["dests"]}

    # ---- validate every merged rule BEFORE writing. A source that cannot yield exactly one pair,
    # ---- or a marker style with no synthesizer, is a refusal — a block gov writes and can never
    # ---- find again is worse than one it never wrote.
    for eid in selection:
        d0 = descs[eid][0]
        for rule in d0.get("files", []):
            if rule.get("role", "engine") != "merged":
                continue
            style, bid = rule.get("marker_style"), rule.get("block_id")
            if not bid:
                r.fail(f"entry '{eid}' declares a merged rule with no block_id")
                continue
            if style == "json-pointer":
                if not (d0.get("adopt") or {}).get("argv"):
                    r.fail(f"entry '{eid}' declares a json-pointer merged rule and no adopter to "
                           f"delegate to — govkit does not write that document itself")
                continue
            try:
                om, cm = marker_pair(style, bid)
            except Refusal as e:
                r.fail(f"entry '{eid}': {e}")
                continue
            for src in rule_sources(d0, rule):
                blob = blob_at(root, commit, src)
                if blob is None:
                    continue
                try:
                    if find_block(blob.decode("utf-8", "replace"), om, cm) is None:
                        r.fail(f"entry '{eid}': its merged SOURCE {src} carries no '{bid}' marker "
                               f"pair, so there is no block to take — refusing rather than splicing "
                               f"the whole file into somebody's hook")
                except Refusal as e:
                    r.fail(f"entry '{eid}': merged source {src}: {e}")
    if r.problems:
        return r.emit()

    gr = validate_gate_runner(deploy, r)
    if r.problems:
        return r.emit()

    # ---- CONTAINMENT, HOISTED (round 4's H3). It used to run one entry above that entry's own
    # ---- write loop, so a refusal for entry N fired only after entries 1..N-1 were already written
    # ---- and staged. REPRODUCED: an escaping `[answers] memory_root` in the SECOND entry of a
    # ---- two-kit selection exited 2 having written the first entry's files, created and staged
    # ---- `.gitattributes`, made `.governance/outbox/` -- and written NO `install.json`, so a
    # ---- following `check` answered `NOT LANDED` across a half-installed tree the operator then
    # ---- cleans up by hand.
    # ----
    # ---- THE SIBLING IS THE ARGUMENT: `validate_gate_runner`, three lines up, is in this pass for
    # ---- exactly this reason and its own comment says so. That guard landed in the right pass and
    # ---- this one did not. Every entry is resolved and graded here, before the BASELINE runs and
    # ---- before ATTRIBUTES writes a byte.
    for _eid in selection:
        _d, _ = descs[_eid]
        _res = resolve_entry(root, _d, target_context(target, deploy, _eid, _d))
        demand_contained_rows(list(_res["writes"].values()) + _res["unlanded"],
                              _d.get("files", []), f"entry '{_eid}' (apply, pre-write)")

    # ---- BASELINE. The target's OWN runner, read before any write. It EXECUTES target-authored
    # ---- code: the command comes from a file committed in the target repo, so anyone with commit
    # ---- access there chooses what runs on the operator's machine. The argv and the descriptor it
    # ---- came from are printed and recorded, and a CHANGE to either re-prompts.
    before_map: dict[str, str] = {}
    baseline = {"kind": gr.get("kind", "absent")}
    # TOOL-dQuietDisk-18 S2: ONE mode, read once, for both reads, so the two maps stay comparable.
    reuse = False
    if gr.get("kind") == "manifest":
        print(f"govkit apply — the baseline will RUN, from this target's own .governance/deploy.toml:"
              f"\n                 {' '.join(gr.get('command') or [])}")
        reuse = read_baseline_mode(target, gr) == "reuse"
        if reuse:
            print("govkit apply — the baseline will RUN, reusing each leg the target's reuse cache "
                  "holds green")
        step(STEP_BASELINE, "reading the target's own runner")
        before_map = read_gate_verdicts(target, gr, reuse=reuse)
        # S4: the receipt's copy says `green` for a reused leg; `before_map` keeps the runner's word.
        baseline["legs"] = {n: derive_leg_state(v) for n, v in before_map.items()}
        # A map with nothing green or red carries no information — every leg after the install
        # would land in the row that carries the exemptions. `held` joins `skipped` here by being
        # absent from the green/red test, which is what makes an all-held baseline refuse rather
        # than sail through on an empty map. TOOL-dUnstalledConvoy-26. A REUSED leg is green
        # (TOOL-dQuietDisk-18 S3), so an all-reused baseline is no dead probe.
        if before_map and not any(derive_leg_state(v) in ("green", "red") for v in before_map.values()):
            raise Refusal(
                "DEAD PROBE: the baseline read parsed legs but not one of them is green or red — a "
                "map that is entirely skipped carries no information, and every leg after the "
                "install would land in the row that carries the exemptions. Refusing rather than "
                "rerouting the whole install into its most forgiving branch")
        reds = [n for n, v in before_map.items() if derive_leg_state(v) == "red"]
        if reds and (deploy.get("policy") or {}).get("on_baseline_red") == "refuse":
            raise Refusal(f"on_baseline_red = refuse and these legs are already red before this "
                          f"install: {', '.join(sorted(reds))}")
        if reds:
            print(f"govkit apply — {len(reds)} leg(s) were ALREADY red before this install: "
                  f"{', '.join(sorted(reds))} — reported, not fatal")
    else:
        step(STEP_BASELINE, "no runner declared" if gr.get("kind") == "none"
             else "this target's descriptor declares no [gate_runner] at all")

    rows: list[dict] = []       # every file gov is responsible for — the receipt, at derive_receipt_schema's schema
    staged: list[str] = []      # only what this run actually wrote

    # ---- ATTRIBUTES. The pin block is written EARLY — before any content — because it is what the
    # ---- renormalize and every later checkout read. The PROBE and the renormalize are NOT here:
    # ---- they run last, after configure, because on a first install the pinned population does not
    # ---- exist yet (the memory tree is scaffolded by an adopter, the confs are adopter outputs, the
    # ---- rendered artifacts appear at configure). One phase would either refuse every first install
    # ---- or report success over nothing.
    # The UNION of this selection and whatever the receipt already claims. A narrower later apply
    # must not un-pin files whose kit is still installed — that would be invisible until somebody
    # re-checked-out on a foreign platform and a byte-comparing gate went red for reasons nothing
    # records.
    pins = lf_pins(descs, sorted(set(selection) | set((receipt or {}).get("kits") or [])),
                   lambda e, dd: target_context(target, deploy, e, dd))
    ga_path = target / ".gitattributes"
    if pins:
        # The mid-operation probe that used to stand HERE moved to the preamble
        # (DEPL-dCarriedReceipt-12 S1/S2). It was twice unreachable: conditioned on this very
        # `if pins:`, so a target declaring no `lf_pin` was unguarded, and stat'ing
        # `target/.git/<marker>`, which resolves to nothing in a linked worktree. WHY it
        # existed is unchanged and still worth writing down: cleanliness must be established
        # before this block is written, because `git add --renormalize` rewrites a
        # DELIBERATELY STAGED blob, and a tracked path deleted in the worktree makes it abort
        # entirely — staging nothing, after gov's block is already in the file.
        om, cm, block_text = lf_pin_block(pins)
        cur = ga_path.read_text(encoding="utf-8", errors="replace") if ga_path.is_file() else None
        new, mode = write_block(cur, om, cm, block_text, "append")
        ga_path.write_text(new, encoding="utf-8", newline="\n")
        subprocess.run(["git", "-C", str(target), "add", "--", ".gitattributes"],
                       capture_output=True, check=False)
        rows.append({"path": ".gitattributes", "role": "attributes", "kit": "(govkit)",
                     "version": "(synthesized)", "block_id": GA_BLOCK_ID,
                     "marker_style": "hash-comment", "mode": mode, "normalized": "lf",
                     "block_sha256": hashlib.sha256(
                         block_text.encode("utf-8")).hexdigest(),
                     "patterns": [p for p, _c, _w in pins], "written": True})
        step(STEP_ATTRIBUTES, f"{len(pins)} pin(s) [{mode}]")
    else:
        step(STEP_ATTRIBUTES, f"0 pin(s) declared by {', '.join(selection)} — nothing to write")

    # ---- LAND. Kit content from the index at `commit`, through the ONE resolver `plan` also calls.
    step(STEP_LAND, f"from {commit[:8]} into {target.as_posix()}")
    for eid in selection:
        d, _p = descs[eid]
        ctx = target_context(target, deploy, eid, d)
        home = (d.get("home") or "").rstrip("/")
        written_here = scan_written_destinations(root, d, ctx, home)
        produced_here = scan_produced_destinations(d, ctx)
        for rule in d.get("files", []):
            role = rule.get("role", "engine")
            if derive_opted_out(rule, ctx):
                # AN OPT-IN NOT TAKEN is a skip like the ones below, and says so with the key that
                # takes it (TOOL-aRepatriatedFork-36 rev-3).
                for _s in rule_sources(d, rule):
                    for dest, _miss in resolve_dests(d, rule, _s, ctx, home):
                        print(f"govkit apply — SKIPPED [{'opt-in':<13}] {dest} <- {eid}: the target "
                              f"has not opted in; `[kit.{eid}] {rule['opt_in']} = \"yes\"` in "
                              f".governance/deploy.toml lands it")
                continue
            if role not in LANDABLE_ROLES or rule.get("scope") == "machine" or rule.get("link"):
                # A SKIP IS AN OUTCOME, NOT HOUSEKEEPING. This used to be a bare `continue`, so a
                # `plan` promising two playbook files was followed by `landed 0 file(s)` and exit 0
                # with neither skip named on either side. One line per rule, with the same kind the
                # preview printed, so the two verbs are legible against each other.
                for dest, _miss in _resolve_skip_destinations(root, d, rule, ctx, home):
                    kind = derive_rule_kind(eid, d, rule, dest, written_here, produced_here, r)
                    print(f"govkit apply — SKIPPED [{role:<13}] {dest} <- {eid}: "
                          f"{SKIP_REASONS.get(kind, 'not a role this verb lands')}")
        res = resolve_entry(root, d, ctx)
        # Containment is NOT re-checked here: it ran over every entry in the pre-write pass above,
        # which is the whole point of H3's fix. A second call would be two answers to one question.
        vers = entry_version(root, d)

        # Every rule that does NOT land says so, by role, naming who does produce it. The silent
        # skip this replaces swallowed thirteen rules across the shipped descriptors.
        # ---- MERGED. A gov-owned region inside a file the target owns. The block is taken from the
        # ---- SOURCE's own pair and written through the one region writer; an edit OUTSIDE it
        # ---- survives by construction, because replacement is by line index and never a regex.
        for rule in d.get("files", []):
            if rule.get("role", "engine") != "merged":
                continue
            style = rule.get("marker_style")
            if style == "json-pointer":
                continue          # delegated at CONFIGURE, below
            om, cm = marker_pair(style, rule["block_id"])
            for src in rule_sources(d, rule):
                blob = blob_at(root, commit, src)
                if blob is None:
                    continue
                st = blob.decode("utf-8", "replace")
                i, j = find_block(st, om, cm)
                block = "\n".join(st.split("\n")[i:j + 1])
                for dest_t in (rule.get("to") if isinstance(rule.get("to"), list)
                               else [rule.get("to")]):
                    dest, miss = resolve_tokens(dest_t, ctx)
                    if miss:
                        r.fail(f"entry '{eid}' merged destination needs answer '{miss[0]}'")
                        continue
                    dp = target / dest
                    cur = dp.read_text(encoding="utf-8", errors="replace") if dp.is_file() else None
                    try:
                        new, mode = write_block(cur, om, cm, block, rule.get("insert", "append"))
                    except Refusal as e:
                        r.fail(f"entry '{eid}' -> {dest}: {e}")
                        continue
                    dp.parent.mkdir(parents=True, exist_ok=True)
                    dp.write_text(new, encoding="utf-8", newline="\n")
                    staged.append(dest)
                    rows.append({"path": dest, "role": "merged", "kit": eid, "version": vers,
                                 "block_id": rule["block_id"], "marker_style": style,
                                 # The BLOCK's hash, never the file's, and normalized so a
                                 # re-checkout on another platform does not read as drift.
                                 "block_sha256": hashlib.sha256(
                                     block.replace(CR, "").encode("utf-8")).hexdigest(),
                                 "normalized": "lf", "mode": mode, "source": src,
                                 "commit": commit, "written": True})
                    print(f"govkit apply — merged [{mode}] {dest} <- block '{rule['block_id']}'")

        for u in res["unlanded"]:
            if u["role"] == "merged":
                continue          # written above, or delegated at configure
            why = UNLANDED_REASON.get(u["role"])
            if why is None:
                r.fail(f"entry '{eid}' declares role '{u['role']}', which is not in the role enum — "
                       f"refusing rather than skipping a rule this engine cannot classify")
                continue
            # THE ROW, NOT A SECOND PRINT. Schema 2 needs a receipt row for every file gov is
            # responsible for, which is what this loop is for. The announcement is already made
            # once, by the SKIPPED line the write path emits with the same role, destination, kit
            # and reason — printing it again here was two answers to one question in the output of
            # the verb built to end silent partial installs.
            _row = {"path": u["dest"], "role": u["role"], "kit": eid,
                    "version": vers, "written": False, "source": u["src"], "why": why}
            # DEPL-dCarriedReceipt-10 S4/S5. A forked row COPIES its two keys from the RULE that
            # produced it — the rule `resolve_entry` returned — and never from any measurement of
            # bytes. `forked` is a claim about provenance the descriptor makes, so the receipt
            # records what was declared and `update` re-reads the declaration on every run rather
            # than trusting this copy. Copied with `.get` because arm 3c is the thing that demands
            # them, and `apply` must not become a second, quieter place the same demand is written.
            if u["role"] == "forked":
                _rules = d.get("files", [])
                _i = u.get("rule")
                _rule = _rules[_i] if isinstance(_i, int) and 0 <= _i < len(_rules) else {}
                for _k in FORK_RULE_KEYS:
                    if _rule.get(_k):
                        _row[_k] = _rule[_k]
            rows.append(_row)

        # DEPL-dGaugedVintage-3 S1/S2/S3. AN ENTRY THAT LANDS NO PROGRAM MUST NOT READ AS ADOPTED.
        # `forked` means gov's copy is a DERIVATIVE of the target's (DEPL-dCarriedReceipt-10 S3), so
        # gov never sends those bytes. That is correct for an adopter who owns them and SILENT for a
        # fresh target that does not — and `memory-recall` is a registry DEFAULT in exactly that
        # shape: its rendered Skill lands and instructs an agent to run a CLI `apply` never wrote.
        #
        # SCOPED TO `forked`, and the other three non-landable roles are excluded for their own
        # stated reasons rather than by omission. `rendered` is produced in the target by its own
        # adopter after this loop, and the OBSERVE pass already reports one that did not appear;
        # `generated` is its tooling's; `project-owned` is the adopter's to author whenever they
        # choose. `forked` is the only role whose absence nothing else in this engine notices.
        #
        # It REPORTS. It does not refuse: DEPL-dCarriedReceipt-10 ratified that gov has no right to
        # send these bytes, so the install is as complete as gov is allowed to make it.
        _absent = [(u["dest"], UNLANDED_REASON.get(u["role"], ""))
                   for u in res["unlanded"]
                   if u["role"] == "forked" and not (target / u["dest"]).exists()]
        if _absent:
            print(f"govkit apply — INCOMPLETE {eid}: {len(_absent)} declared file(s) carry this "
                  f"kit's own behaviour and this target holds none of them")
            for _p, _why in _absent:
                print(f"govkit apply —   absent [forked       ] {_p} — {_why}")
            print(f"govkit apply —   supply them from your own copy; gov will not send them, and "
                  f"this entry is installed but not usable until they arrive")

        for dest, w in sorted(res["writes"].items()):
            if w["missing"]:
                r.fail(f"entry '{eid}' needs answer '{w['missing'][0]}' to resolve destination "
                       f"'{w['dest']}' — refusing before the write, naming the key")
                continue
            if w.get("scope") == "machine":
                continue
            rule = d.get("files", [])[w["rule"]]
            if rule.get("scope") == "machine" or rule.get("link"):
                continue
            _own = owned_dests.get(dest)
            if _own is not None and _own["entry"] == eid:
                # DEPL-aRepatriatedFork-21 S2. The target said these bytes are its own program, so
                # gov writes nothing here. The row stays `adopter-owned`: carried verbatim from the
                # receipt `adopt` wrote, or, on an apply with none, built in `adopt`'s shape.
                _prior = next((f for f in (receipt or {}).get("files") or []
                               if f.get("path") == dest and f.get("role") == "adopter-owned"), None)
                if _prior is None:
                    # Mid-write, so a failed index read disposes rather than raises (F4 below).
                    try:
                        _oidx, _ = index_read(target, [dest])
                    except Refusal:
                        _oidx = {}
                    _prior = build_owned_row(dest, eid, vers, w["src"], _own,
                                             (target / dest).read_bytes(),
                                             (_oidx.get(dest) or (None, None))[1])
                rows.append(_prior)
                print(f"govkit apply — SKIPPED [adopter-owned] {dest} <- {eid}: [[own]] implements "
                      f"'{_own['implements']}' — the target owns these bytes")
                continue
            data = blob_at(root, commit, w["src"]) if w["src"] else None
            if data is None:
                r.fail(f"entry '{eid}': {w['src']} does not resolve at {commit[:8]}")
                continue
            dp = target / dest
            # BOTH IDENTITIES, on this channel only (S1, S7). `gov_oid` is the blob gov shipped at
            # `commit` and means that forever; `oid` is the blob the TARGET's index holds and is
            # filled after the stage below, because it does not exist until this run stages it. The
            # other three producers — the `merged` row, the `attributes` row and the `unlanded`
            # rows — take NEITHER, and each for its own stated reason: there is no whole-file gov
            # blob at those destinations to name.
            row = {"path": dest, "role": w["role"], "kit": eid, "version": vers,
                   "sha256": hashlib.sha256(data).hexdigest(), "gov_oid": blob_oid(data),
                   "source": w["src"], "commit": commit}
            if w["role"] == "seed" and dp.exists():
                # seed: copied ONCE, then the target owns it. The ROW is recorded either way —
                # serializing the receipt from the write log alone is what made it shrink from one
                # apply to the next, taking every later evidence loop with it.
                row["written"] = False
                rows.append(row)
                continue
            dp.parent.mkdir(parents=True, exist_ok=True)
            dp.write_bytes(data)
            row["written"] = True
            rows.append(row)
            staged.append(dest)
    print(f"govkit apply — landed {len(staged)} file(s), {len(rows)} row(s) in the receipt")

    # ---- STAGE. Not housekeeping: every gate in this suite reads the INDEX, so an unstaged install
    # ---- is invisible to the verification that follows it.
    if staged:
        git_pathspec(target, ["add"], staged)
    # S7's second half: `oid` is read from each row's INDEX ENTRY, once the stage above has made one.
    # ONE batched read over the writes channel's paths, per row and not per stage — that one `git
    # add` covers every channel, and a seed the target already owned was never staged by this run at
    # all. A row whose path the target does not track gets no `oid`, which is a true statement about
    # a target that holds no index entry for it.
    _landed = [w["path"] for w in rows if w.get("role") in LANDABLE_ROLES]
    # F4. MID-WRITE, so it disposes rather than raises. `index_read` began raising a `Refusal`
    # in this build; uncaught here it aborts `apply` after files are on disk and before the receipt
    # is written, which is the half-install-with-no-receipt state this verb is built to avoid.
    try:
        _idx, _ = index_read(target, _landed) if _landed else ({}, set())
    except Refusal as _ap_idx_err:
        r.fail(f"could not read the index after writing: {_ap_idx_err}")
        _idx = {}
    for w in rows:
        if w.get("role") in LANDABLE_ROLES and w["path"] in _idx:
            w["oid"] = _idx[w["path"]][1]
    step(STEP_STAGE, f"{len(staged)} path(s)")

    # ---- HOOK PROBE. After the stage, because the question is whether the OPERATOR's landing commit
    # ---- is refused, and a staged-scope hook leg sees nothing until the install is staged.
    hook_state, hook_out = hook_probe(target)
    step(STEP_HOOKPROBE, hook_state)
    if hook_state == "block":
        (target / ".governance" / "outbox").mkdir(parents=True, exist_ok=True)
        (target / ".governance" / "outbox" / "hook-block.md").write_text(
            "# the target's pre-commit hook would refuse the landing commit\n\n"
            "`apply` never commits, so no hook fired during the install itself. This is a warning "
            "about the commit YOU are about to make, captured so you meet it here rather than by "
            "hand.\n\n```\n" + hook_out + "\n```\n", encoding="utf-8", newline="\n")
        if (deploy.get("policy") or {}).get("on_hook_block") == "refuse":
            r.fail("on_hook_block = refuse and the target's pre-commit hook refuses; the install is "
                   "on disk and staged, and nothing was rolled back")

    # ---- THE RECEIPT, WRITTEN AHEAD OF CONFIGURE (TOOL-dRedressedBar-14). The class: an adopter
    # ---- that finds a SIBLING kit through the receipt, by `resolve_kit_dir` — settings-merge finding
    # ---- agent-cap's hook, lexicon finding codebase-map, unattended finding memory-tree. Written only
    # ---- at RECEIPT, a first apply's adopters read no receipt and probed the two static homes alone,
    # ---- so a kit landed at a per-kit prefix was invisible to them. Measured: `[kit.agent-cap]
    # ---- prefix = "scripts"` landed the hook at agent-cap's `{prefix}/hooks/` hook file with
    # ---- `{prefix}` resolved to `scripts`, and settings-merge exited 2 for want of it on the
    # ---- first apply and wired it on the second. So the file is on
    # ---- disk before any adopter runs, from the lists RECEIPT writes: this run's selection and rows,
    # ---- unit 12's carry, and, for the three keys later steps fill, what the target holds now — the
    # ---- prior run's, or none. RECEIPT REWRITES IT from this same dict, and so does the write after
    # ---- the `oid` re-stamp when RENORMALIZE ran (TOOL-dRedressedBar-17), so an interrupt between
    # ---- the writes leaves a receipt a re-run of `apply` recovers from, except between
    # ---- `git add --renormalize` and that re-stamp write. `receipt` above stays the PRIOR one and
    # ---- is never rebound; what reads this file is target-side code, and unit 11's
    # ---- `must_not_resolve` term, which so reads the bytes the adopter read. Unit 12's carry is
    # ---- bound HERE, once, for every write.
    _carried_kits = [k for k in (receipt or {}).get("kits") or [] if k not in selection]
    _carried_rows = [f for f in (receipt or {}).get("files") or []
                     if isinstance(f, dict) and f.get("kit") in _carried_kits]
    # TOOL-dRedressedBar-23 S1. A carried kit's ORDERS too, which RECEIPT writes after this run's.
    # A hole order carries `kit` since that unit; one an earlier engine wrote carries none, and is
    # matched through the hole ids the carried kit's descriptor declares, so the first narrower
    # apply after the upgrade does not lose it. Either kind is carried verbatim, keyless or not, and
    # a carried kit gov's registry no longer declares keeps its keyed orders alone.
    _carried_orders = [o for o in (receipt or {}).get("orders") or []
                       if isinstance(o, dict)
                       and (o.get("kit") in _carried_kits
                            or (o.get("kind") == "hole" and "kit" not in o
                                and o.get("id") in {h.get("id") for k in _carried_kits
                                                    if k in descs
                                                    for h in descs[k][0].get("hole", [])}))]
    # TOOL-dSafePassage-3 S5: `schema` and `steps` from the receipt this run rewrites, `steps` last.
    _rs = derive_receipt_schema(receipt)
    _rcpt_doc = {
        "schema": _rs["schema"], "gov_source": str(root), "gov_commit": commit,
        "prefix": (deploy.get("prefix") or "tools"), "kits": selection + _carried_kits,
        "files": rows + _carried_rows,
        "orders": (receipt or {}).get("orders") or [], "baseline": baseline,
        "after": (receipt or {}).get("after") or {},
        "hook_block": {"state": hook_state},
        "gate_runner": (receipt or {}).get("gate_runner") or {
            "kind": gr.get("kind", "absent"), "file": gr.get("file"),
            "emitted": [], "legs_withheld": False},
        **({"steps": _rs["steps"]} if "steps" in _rs else {})}
    (target / ".governance").mkdir(exist_ok=True)
    write_atomic(receipt_path, json.dumps(_rcpt_doc, indent=2) + "\n")
    print(f"govkit apply — receipt written ahead of CONFIGURE: {len(_rcpt_doc['files'])} row(s), "
          f"{len(_rcpt_doc['kits'])} kit(s); RECEIPT rewrites it")

    # ---- CONFIGURE. A kit with a blocks_adopt hole lands and is NOT configured.
    outbox = target / ".governance" / "outbox"
    outbox.mkdir(parents=True, exist_ok=True)
    orders: list[dict] = []
    configure_skipped: set[str] = set()
    stopped_ok: set[str] = set()   # kits whose adopter stopped at a DECLARED, accepted outcome
    inert_declined: set[str] = set()   # kits whose adopter was NOT RUN, by the target's own posture
    inert = read_inert_kits(deploy)
    for eid in selection:
        d, _p = descs[eid]
        ctx = target_context(target, deploy, eid, d)
        blocked = [h for h in d.get("hole", []) if h.get("blocks_adopt")]
        for h in d.get("hole", []):
            (outbox / f"{h.get('id')}.md").write_text(
                f"# {h.get('id')} — {eid}\n\n{h.get('why', '').strip()}\n\n"
                f"Discharge is decided by RUNNING this hole's probe, never by deleting this file.\n",
                encoding="utf-8", newline="\n")
            orders.append({"kind": "hole", "id": h.get("id"),
                           "path": f".governance/outbox/{h.get('id')}.md", "kit": eid})

        # A machine-scoped RULE gets an ORDER, never a write. The population is the RULE and not the
        # entry: every descriptor declares an entry-level scope of `repo` and exactly one rule in the
        # tree is machine-scoped, so an entry-keyed state would have no instance while apply writes
        # per rule — the two sides would quantify over different populations and the state would be
        # permanently unreachable. The order's own name is `<entry>-<slug>.md`, because a rule has no
        # hole id and the outbox's other names are hole ids.
        for rule in d.get("files", []):
            if not (rule.get("scope") == "machine" or rule.get("link")):
                continue
            for dest in rule_destinations(d, rule):
                resolved, miss = resolve_tokens(dest, ctx)
                if miss:
                    continue
                slug = re.sub(r"[^A-Za-z0-9]+", "-", resolved).strip("-").lower()[:60]
                name = f"{eid}-{slug}.md"
                link = (f"mklink /J \"{resolved}\" \"<gov>/{'/'.join(rule_sources(d, rule)[:1])}\""
                        if os.name == "nt" else
                        f"ln -s \"<gov>/{'/'.join(rule_sources(d, rule)[:1])}\" \"{resolved}\"")
                other = (f"ln -s \"<gov>/…\" \"{resolved}\"" if os.name == "nt"
                         else f"mklink /J \"{resolved}\" \"<gov>/…\"")
                (outbox / name).write_text(
                    f"# {eid} — a MACHINE-scoped destination\n\n"
                    f"destination: {resolved}\n\n"
                    f"This lives OUTSIDE the repository, so `apply` writes nothing for it and "
                    f"`check` reports it undischargeable rather than missing — a check running "
                    f"inside the repo cannot answer a question about a path outside it.\n\n"
                    f"On this host:\n    {link}\n\nOn the other platform:\n    {other}\n",
                    encoding="utf-8", newline="\n")
                orders.append({"kind": "machine", "id": name[:-3], "path":
                               f".governance/outbox/{name}", "destination": resolved, "kit": eid})
        if eid in inert:
            # THE TARGET DECLARED THIS POSTURE and `apply` used to flip it. `apply` is the verb every
            # runbook recommends as the fallback, so "just run apply" re-ran the adopter of a kit its
            # owner had written down as inert — the one reader of that declaration was `update`, and
            # this phase never asked. AHEAD OF THE ARGV RESOLUTION, deliberately: a decline printed
            # after the adopter has already run reads green on stdout while the posture was flipped.
            #
            # BEFORE THE HOLE SKIP, because both reach the same place and the operator's own
            # declaration is the more informative of the two reasons to name.
            #
            # THE BYTES STILL LAND. `inert` has never meant "do not install" in this engine's output;
            # a target that wants none of the kit's bytes drops it from its selection.
            #
            # `configure_skipped` AND NOT A SECOND EXEMPTION SET. `exempt_leg` grants its exemption
            # only for a leg declaring `red_after_land` and only while that kit's configure was
            # skipped THIS RUN. An inert kit's configure was skipped this run, by the operator, so
            # the existing window is exactly the right one and a second set would be a second answer.
            print(f"govkit apply — CONFIGURE {eid}: DECLINED — the target holds this kit INERT, so "
                  "its adopter is not run and its bytes land unconfigured")
            configure_skipped.add(eid)
            inert_declined.add(eid)
            continue
        if blocked and not resume:
            print(f"govkit apply — CONFIGURE {eid}: skipped, blocked by hole "
                  f"'{blocked[0].get('id')}' — landed but inert")
            configure_skipped.add(eid)
            continue
        # The `via` entry's argv when this descriptor declares one, resolved in THAT entry's context
        # (TOOL-dRedressedBar-15). `d` and `ctx` stay this entry's, so its own descriptor classifies
        # the exit and the line below names it.
        resolved = resolve_adopter_argv(target, deploy, eid, descs)
        if not resolved:
            continue
        # BOUND, not reduced to its code (TOOL-dRedressedBar-11 S3): a refused exit below ends its
        # problem line with the adopter's own stderr, the regenerate site's shape, so the operator
        # reads the reason and not only an integer. UTF-8, never the host codepage, and REPLACED
        # where it cannot decode, the rule `run_target_argv` holds for this site, the regenerate
        # site and the gained loop alike (TOOL-dRedressedBar-13, TOOL-dRedressedBar-23).
        # This runs after the early receipt was written ahead of CONFIGURE (TOOL-dRedressedBar-14),
        # and RECEIPT rewrites it once every adopter has run. So a decode error raised here would
        # stop `apply` between the two writes. The landed bytes and the early receipt stay, the
        # receipt carrying the prior run's orders, `after` and gate runner, `install.sums` is not
        # rewritten, and the adopters after this kit never run: the interrupt the receipt comment
        # above says a re-run of `apply` recovers from.
        _cfg_run = run_target_argv(resolved, target)
        rc = _cfg_run.returncode
        outcome = classify_outcome(target, d, ctx, rc)
        means = outcome.get("means") if outcome else None
        accepted = bool(outcome and outcome.get("ok"))
        if accepted:
            stopped_ok.add(eid)
        print(f"govkit apply — CONFIGURE {eid}: adopter exit {rc}"
              + (f" — {means}" if means else "")
              + (" [accepted stop]" if accepted and rc != 0 else ""))
        if rc != 0 and accepted:
            # A DECLARED, ACCEPTED terminal state. `memory-tree` seeds `.memory-tree.conf` and stops
            # by design so a person edits it before anything renders; that is a correct first
            # install, and calling it a failure made `apply` exit non-zero on every one of them.
            # The arm asserting a default-selection apply returns 0 was therefore unsatisfiable, and
            # it landed red rather than being read as the contradiction it was.
            pass
        elif rc != 0 and means:
            # The `[[outcome]]` blocks were declared by six descriptors and read by ZERO code, so an
            # exit code shared by six unrelated branches was reported as an integer. A declared
            # meaning lets a fixture assert a MEANING, which is what the acceptance layer needs.
            r.fail(f"kit '{eid}': its adopter exited {rc} — {means}"
                   + (". Its stderr ended: " + " | ".join(
                       [ln.strip() for ln in _cfg_run.stderr.splitlines() if ln.strip()][-3:])
                      if (_cfg_run.stderr or "").strip() else ". It printed nothing to stderr"))
        elif rc != 0:
            # A non-zero adopter exit is a FINDING, not a printed integer. Measured before this:
            # `apply --resume` printed 'adopter exit 1' and exited 0, so an install whose configure
            # phase failed was indistinguishable from one that worked. WHICH failure it is needs the
            # `[[outcome]]` evaluator, which is a later unit's; until then it is unclassified and
            # says so rather than being interpreted.
            r.fail(f"kit '{eid}': its adopter exited {rc} — unclassified, because no `[[outcome]]` "
                   f"evaluator exists yet to say WHICH declared outcome that code means"
                   + (". Its stderr ended: " + " | ".join(
                       [ln.strip() for ln in _cfg_run.stderr.splitlines() if ln.strip()][-3:])
                      if (_cfg_run.stderr or "").strip() else ". It printed nothing to stderr"))

    # ---- TOOL-aRepatriatedFork-11 S3: WIRE the hook fragments this install landed, after every
    # ---- adopter ran — settings-merge's own adopter included, which is what created the file — and
    # ---- under `update`'s switch for running target-side code. Kits skipped above stay unwired.
    if os.environ.get("GOVKIT_RERENDER") != "0":
        run_fragment_merges(target, rows, {str(f.get("path")) for f in rows},
                            configure_skipped | {str(f.get("kit")) for f in rows
                                                 if f.get("kit") not in selection}, "apply")

    # ---- OBSERVE. apply does NOT render — the adopters do, and a second renderer would race the
    # ---- real one. What it does is look at what they produced, so `update` and `check` have
    # ---- something to reason about. A rendered destination that is ABSENT after configure is a
    # ---- FINDING: before this, every non-landable role vanished with no message at all.
    step(STEP_OBSERVE, "rendered destinations")
    n_rendered = 0
    for row in rows:
        if row.get("role") != "rendered":
            continue
        n_rendered += 1
        dp = target / row["path"]
        if not dp.is_file():
            if row.get("kit") in stopped_ok or row.get("kit") in inert_declined:
                # TWO LEGITIMATE REASONS A RENDER CAN BE ABSENT, ONE BRANCH, TWO SENTENCES.
                # `stopped_ok` means the adopter RAN and stopped at a declared, accepted outcome, so
                # it never reached the render; reporting the absence as a defect would report that
                # accepted stop a second time under a name that reads like a failure. An inert kit's
                # adopter did not run AT ALL, which is a different fact — folding the two would make
                # one message name an accepted stop that never happened. What they share is that the
                # absence is REPORTED and not failed, and that is the part worth writing once.
                why = ("stopped at an accepted outcome" if row.get("kit") in stopped_ok
                       else "is held INERT by this target, so its adopter never ran")
                print(f"govkit apply — OBSERVE {row['path']}: not rendered — "
                      f"'{row['kit']}' {why}")
                continue
            r.fail(f"'{row['path']}' is declared `rendered` by kit '{row['kit']}' and is absent "
                   f"after its adopter ran — the adopter owns those bytes and did not write them")
            continue
        row["output_sha256"] = hashlib.sha256(dp.read_bytes()).hexdigest()
        row["template"] = row.get("source")
        conf = (descs[row["kit"]][0].get("config") or {}).get("file")
        if conf and (target / conf).is_file():
            row["inputs"] = [{"path": conf,
                              "sha256": hashlib.sha256((target / conf).read_bytes()).hexdigest()}]
    print(f"govkit apply — observed {n_rendered} rendered destination(s)")

    _renormalized = False   # M3: set only where `git add --renormalize` actually runs
    # ---- RENORMALIZE, after CONFIGURE and not beside the block. This DEPARTS from the contract's
    # ---- stated order, deliberately and for a measured reason: before the adopters have run, the
    # ---- pinned population is empty.
    if pins:
        want = eol_population(target)
        lf_paths = sorted(p for p, v in want.items() if v == "lf")
        if lf_paths:
            # GOV'S OWN WRITES ARE NOT "SOMEBODY'S WORK-IN-PROGRESS". `git diff HEAD` covers the
            # index, and STAGE has already `git add`-ed everything this run landed — so on a normal
            # first install every pinned path gov just wrote came back dirty and the renormalize
            # refused itself. `staged` is the paths this run actually wrote; what remains after
            # subtracting them is a change gov did not make, which is the only thing this guard is
            # for. Measured: without this, a clean fixture target failed here on the DEFAULT
            # selection, naming two files gov had itself just landed.
            ours = set(staged)
            # NO PATHSPEC, FILTERED HERE. `git diff` does not take `--pathspec-from-file`, and
            # passing 25 KiB of paths as argv is what DEPL-dRetiredFork-4 was fixing. Asking for
            # the WHOLE diff and intersecting in python has neither bound: one process, no
            # command line, and the filter is visible instead of being git's.
            _lfset = set(lf_paths)
            # `-z` AND A NUL SPLIT. `.split()` splits on ARBITRARY WHITESPACE, and this answer is a
            # list of paths: a dirty `a b.txt` arrived as two tokens and a non-ASCII name arrived
            # C-quoted under git's default `core.quotePath`, so neither was ever a member of
            # `_lfset` — which `eol_population` fills from `git ls-files -z` and therefore holds
            # RAW. The guard passed and the renormalize below folded the operator's uncommitted
            # content into an index gov does not own, which is verbatim what the refusal refuses.
            # Measured on git 2.55: `-z` disables the quoting as well as the terminator, so
            # `core.quotepath=false` beside it would be inert and is deliberately not here.
            _alldiff = subprocess.run(["git", "-C", str(target), "diff", "--name-only", "-z",
                                       "HEAD"], capture_output=True, text=True, encoding="utf-8")
            dirty = [p for p in _alldiff.stdout.split("\0") if p and p in _lfset and p not in ours]
            missing_wt = [p for p in lf_paths if not (target / p).exists()]
            if dirty or missing_wt:
                r.fail(f"the pinned population is not clean relative to HEAD "
                       f"({', '.join(sorted(set(dirty + missing_wt))[:4])}) — refusing the "
                       f"renormalize rather than folding somebody's work-in-progress into an index "
                       f"gov does not own")
            else:
                git_pathspec(target, ["add", "--renormalize"], lf_paths)
                _renormalized = True   # M3: the re-stamp below keys on THIS, not on `staged`
        after = eol_population(target)
        # SAME FIX, AND THIS IS THE ONE THAT WENT FULLY VACUOUS: `git ls-files` rejects the flag,
        # so `idx` was "" on every run, `bad` was [] for every input, and the r.fail below became
        # unreachable while the step still printed its reassuring count. A green-by-absence hole
        # opened by the build whose subject was green-by-absence.
        # AND `-z` HERE, which the class arm in the harness does NOT reach: it grades a bare split
        # and a NUL split, and the path here is taken by a TAB split, which a space never breaks.
        # The hazard that reaches this one is the QUOTING half alone — measured, git prints
        # `"caf\303\251.txt"` for a non-ASCII name and `_lfset2` holds the raw bytes, so a pinned
        # path with one was silently dropped from `bad` and this post-condition went vacuous for
        # exactly the population the guard above exists to protect. `-z` also moves the record
        # terminator, hence the NUL split below; measured, the fields stay tab-separated.
        _idxr = subprocess.run(["git", "-C", str(target), "ls-files", "--eol", "-z"],
                               capture_output=True, text=True) if lf_paths else None
        if _idxr is not None and _idxr.returncode != 0:
            r.fail(f"`git ls-files --eol` exited {_idxr.returncode} in {as_posix_p(target)}, so the "
                   f"LF-index verification could not run. Refusing to report it clean")
        _lfset2 = set(lf_paths)
        idx = _idxr.stdout if (_idxr is not None and _idxr.returncode == 0) else ""
        bad = [ln.split("\t")[-1] for ln in idx.split("\0")
               if ln and ln.split("\t")[-1] in _lfset2 and "i/lf" not in ln.split()[0]]
        for b in bad:
            r.fail(f"'{b}' is pinned eol=lf and its INDEX blob is not LF after the renormalize")
        covers_nothing = [p for p, _c, _w in pins
                          if not any(fnmatchcase_path(f, p) for f in after)]
        for p in covers_nothing:
            claim = next(c for pp, c, _w in pins if pp == p)
            r.note(f"pin '{p}' (declared by {claim}) resolves to no tracked path in this target")
        step(STEP_RENORMALIZE, f"{len(lf_paths)} path(s) governed, {len(bad)} not LF in the index")
        for row in rows:
            if row.get("role") == "attributes":
                row["renormalized"] = lf_paths

    # ---- RE-STAMP `oid` AFTER THE RENORMALIZE, over every row the target tracks. Two defects close
    # ---- here and the second is the one worth the paragraph.
    # ----
    # ---- FIRST, the narrow one: the stamp above is restricted to `LANDABLE_ROLES`, so an
    # ---- `attributes` row -- `.gitattributes`, which this verb WRITES and STAGES -- carried no
    # ---- `oid` at all. `-12` S4's third carve-out reads that field to tell gov's own staging from
    # ---- an operator's, so the one path with no record was the one path that stayed DIRTY, and
    # ---- `update --write` straight after `apply` still refused over it. Found by that carve-out's
    # ---- own arm, which is the arm working.
    # ----
    # ---- SECOND, and it is a correctness bug rather than a burden: `git add --renormalize` REWRITES
    # ---- the index blob of every LF-pinned path, and it runs AFTER the stamp above. Every affected
    # ---- row therefore recorded a blob the target does not hold. Invisible in this tree because gov
    # ---- already ships LF, so the renormalize is a no-op here -- and squarely live at exactly the
    # ---- adopter `-7` exists for, the one whose checkout applies a line-ending filter. `oid` means
    # ---- "the blob actually written" (`-9` S12); a value stamped before the last thing that writes
    # ---- is not that.
    # ----
    # ---- STILL RESTRICTED TO `LANDABLE_ROLES`, and the first cut of this was NOT. Making it
    # ---- role-blind regressed `-7` S9: an `attributes` row must carry NEITHER identity -- that is
    # ---- its "exactly-one shape" -- and AC5 and AC11 both assert it. Stamping `oid` there broke two
    # ---- ratified criteria to reach one path. The arms caught it on the next run, which is the arms
    # ---- working; `.gitattributes` is unblocked at the dirty check instead, where the reason it is
    # ---- not a hazard is stated by the dispatch table rather than invented here.
    # ROUND 4's M3: this was gated on `if staged:` -- "the LAND step wrote something" -- while the
    # renormalize that invalidates the stamp is gated on `pins`, which is the union of this selection
    # and every kit the receipt already claims. Different conditions. A re-`apply` of an all-`seed`
    # selection whose files already exist lands nothing new, so `staged` is empty, while `pins` is not
    # and `git add --renormalize` still rewrites index blobs -- leaving rows claiming blobs the target
    # no longer holds, in the field ruling A's carve-out compares. Two shipped entries declare exactly
    # one seed rule each. The obvious refutation, that the dirty guard above the renormalize would
    # refuse first, was TESTED by the reviewer and fails: `git diff --name-only HEAD` prints nothing
    # for a committed CRLF file under a newly added `eol=lf` pin, which is precisely the population
    # the renormalize moves.
    if staged or _renormalized:
        _re = [w["path"] for w in rows if w.get("role") in LANDABLE_ROLES and w.get("path")]
        # F4. MID-WRITE, disposed for the reason the first reader above carries.
        try:
            _idx2, _ = index_read(target, sorted(set(_re))) if _re else ({}, set())
        except Refusal as _ap_idx_err2:
            r.fail(f"could not read the index after writing: {_ap_idx_err2}")
            _idx2 = {}
        for w in rows:
            if w.get("role") in LANDABLE_ROLES and w.get("path") in _idx2:
                w["oid"] = _idx2[w["path"]][1]
    # TOOL-dRedressedBar-17 S22. THE RECEIPT FOLLOWS THE RENORMALIZE TO DISK. The early write holds
    # STAGE's `oid`s, and `git add --renormalize` has just moved the index blob of every pinned row,
    # so an interrupt in LEGS or AFTER left a receipt naming blobs the index no longer holds, and the
    # re-run refused those paths as DIRTY. Rewritten here, a re-run recovers from an interrupt
    # anywhere but between the renormalize and this write, a stretch in which nothing is spawned.
    if _renormalized:
        _rcpt_doc["files"] = rows + _carried_rows
        write_atomic(receipt_path, json.dumps(_rcpt_doc, indent=2) + "\n")

    # ---- LEGS. The last CONTENT step of the hard order. Guards are RENDERED against the target's
    # ---- own prefix and memory root, and a guard is DROPPED on tracked-ness rather than existence:
    # ---- the runner's predicate is a diff over a pathspec, and a pathspec matching nothing diffs
    # ---- clean, so a guard naming an existing-but-UNTRACKED path skips its leg forever at exit 0.
    # ----
    # ---- THE BODY IS `write_gate_legs`, shared with `update` since DEPL-cMendedVintage-13. What
    # ---- stays here is what is this verb's alone: the step announcement, the index read, the
    # ---- kit-subject advice below, and the before/after verdict maps around them. `orders` is
    # ---- passed because the non-manifest branch's order row is `apply`'s to record, and the carry
    # ---- for the reason `write_gate_legs`' docstring gives (TOOL-dRedressedBar-16).
    # ----
    # ---- S6, and the index is read ONCE for this step and handed to both consumers inside it.
    # ---- `tracked(target)` is correct for BOTH kind branches: the stage step above has already
    # ---- run in either case. Round 2's L6 measured the cost of forgetting that — a second full
    # ---- `ls-files` walk standing beside a comment asserting there was only one.
    step(STEP_LEGS, gr.get("kind", "absent"))
    emitted, _legs_withheld = write_gate_legs(
        "apply", target, deploy, gr, descs, selection, receipt, set(tracked(target)), r,
        orders=orders, carry_out_of_scope=True)
    if gr.get("kind") == "manifest":
        # THE KIT-SUBJECT LEGS ARE HELD, and an adopter has to be told twice: once here, where
        # they can run them for the first time against the kit they just installed, and once as
        # the standing way to ask. Without this line the legs are simply absent from their bar
        # and nothing says they exist. TOOL-dUnstalledConvoy-26.
        #
        # AT THE `if`'s INDENT, not inside either branch. It was inside the write branch, and the
        # first draft of the withheld branch above silently captured it into the ELSE — so the
        # summary printed exactly when nothing was written and never when something was. Python
        # accepted it and three arms caught it.
        #
        # ON THE WITHHELD PATH THIS COUNTS CARRIED-FORWARD ROWS, and it is worded that way because
        # the previous wording said `emitted` was empty there — true of the first draft, false the
        # moment ownership started being carried forward, and false in the same commit that made it
        # so. The count is still CORRECT: those rows describe the legs the target's runner really
        # holds, which is exactly the population this advice is about. The sentence below says "in
        # your runner", not "just written", for that reason.
        n_kit = sum(1 for e in emitted if (e.get("subject") or "repo") == "kit")
        if n_kit:
            print(f"govkit apply — {n_kit} leg(s) in your runner are kit SELF-TESTS and are HELD by "
                  f"default: "
                  f"they test the kit's own source, which does not change in a repo that "
                  f"copy-installs it. Run them once now to verify this install, and afterwards "
                  f"whenever you edit a kit:")
            # THE TARGET'S OWN RUNNER COMMAND, not this repo's path. An adopter told to run a
            # script that does not exist in their tree has been told nothing, and `command` is
            # the declaration govkit already validated and already echoed at BASELINE.
            _cmd = " ".join(gr.get("command") or []) or "your gate runner"
            print(f"govkit apply —   GATE_SELFTESTS=1 {_cmd}")
            print(f"govkit apply — GATE_FULL=1 does NOT run them: it ignores every guard, and a "
                  f"kit's own tests are not a guard. A green bar without that variable says "
                  f"nothing about the kits themselves.")

    # ---- AFTER. The same function, the same regime, so the two maps are comparable.
    after_map: dict[str, str] = {}
    if gr.get("kind") == "manifest":
        step(STEP_AFTER, "re-reading the target's runner")
        after_map = read_gate_verdicts(target, gr, reuse=reuse)
        for nm in sorted(set(before_map) | set(after_map)):
            # TOOL-dQuietDisk-18 S3: a leg reused before is green before; the after side keeps the
            # runner's own word, so a reuse after still prints the carried note below.
            b, a2 = derive_leg_state(before_map.get(nm)), after_map.get(nm)
            if b == "green" and a2 == "red":
                r.fail(f"leg '{nm}' was green before this install and is red after")
            elif b == "green" and a2 == "held":
                # NOT A FAILURE, and this is the whole point of the state. A leg whose subject this
                # install set to `kit` is HELD afterwards BY DESIGN — that is what an adopter is
                # buying. Silent would be wrong too: the leg stops running and nothing else says so.
                print(f"govkit apply — leg '{nm}' ran before this install and is HELD after: it is "
                      f"a kit self-test now, and runs under GATE_SELFTESTS=1")
            elif b == "green" and a2 == "reused":
                print(f"govkit apply — leg '{nm}' was REUSED after this install rather than "
                      f"re-executed; its verdict is carried, not earned")
            elif b == "green" and a2 == "skipped":
                r.fail(f"leg '{nm}' was green before and did not execute after — the install broke "
                       f"its guard")
            elif b == "green" and a2 is None:
                r.fail(f"leg '{nm}' was green before this install and is gone after — a leg that "
                       f"vanished is not a leg that passed")
            elif b is None and a2 == "red" and not exempt_leg(descs, selection, target, nm,
                                                              configure_skipped, deploy):
                r.fail(f"leg '{nm}' did not exist before this install and is red after")

    # ---- RECEIPT. Tool-written only, plus the flat sidecar a target verifies with bash alone.
    # TOOL-dRedressedBar-12. A CLAIMED KIT THIS SELECTION DID NOT NAME KEEPS ITS CLAIM AND ITS ROWS,
    # verbatim and in the prior receipt's order, after this run's own — the `pins` union above, applied
    # to `kits` and `files`. Written from the selection alone, a narrower apply dropped them: the next
    # apply of a dropped kit was refused as foreign, and a hook home only the receipt records was gone,
    # so a refused settings-merge exit read as the accepted stop one run later. Keyed on the CLAIM,
    # never on "outside the selection": the `(govkit)` attributes row is claimed by no kit and is
    # rebuilt above, so a selection-keyed carry would write it twice. `receipt` is the prior one,
    # bound before anything was written and never rebound; the carry is bound once, ahead of CONFIGURE.
    # TOOL-dRedressedBar-14 S2. THE DICT WRITTEN AHEAD OF CONFIGURE, completed: `files` re-derived,
    # because OBSERVE and the `oid` re-stamp mutated rows after that write, and this run's `orders`,
    # `after` and `gate_runner` in place of the prior run's. ONE dict, so the writes cannot
    # disagree about a key, and the sidecar and the step's counts read the lists it writes.
    # TOOL-dRedressedBar-23 S1. ORDERS ARE CARRIED AS ROWS ARE: this run's first, then every prior
    # order of a carried kit, verbatim and in the prior receipt's order. Written from this run's
    # alone, a narrower apply dropped a carried kit's hole and machine orders while keeping its claim,
    # so `check` stopped reporting its machine destination and verifying its outbox files.
    _rcpt_doc.update({
        # TOOL-dQuietDisk-18 S4: `after` records a reused leg as `green`, so the receipt is the same
        # bytes whichever legs the runner's sample drew, and the same a `run` apply writes.
        "files": rows + _carried_rows, "orders": orders + _carried_orders,
        "after": {n: derive_leg_state(v) for n, v in after_map.items()},
        "gate_runner": {"kind": gr.get("kind", "absent"), "file": gr.get("file"),
                        "emitted": emitted, "legs_withheld": _legs_withheld}})
    # TOOL-dRedressedBar-19 S40: the sidecar first, the receipt last, each through `write_atomic`.
    _att = write_install_receipt(target, receipt_path, _rcpt_doc, attest=(root, commit))
    print(f"govkit apply — attestations: {len(_att)} kit(s) attested at {commit[:8]}")
    if _carried_kits:
        print(f"govkit apply — receipt KEEPS {len(_carried_kits)} kit(s) this selection did not "
              f"name, with their {len(_carried_rows)} row(s) verbatim: {', '.join(_carried_kits)}")
    step(STEP_RECEIPT, f"{len(_rcpt_doc['files'])} row(s), "
                       f"{len(_rcpt_doc['kits'])} kit(s), schema {_rcpt_doc['schema']}")
    return r.emit()


# ---------------------------------------------------------------------------------------- update
# The verdict GRID, as data so `selfcheck` can assert it is complete. Keyed
# (ours-vs-receipt, theirs-vs-base); `absent` on the THEIRS axis is evaluated as its own value across
# every OURS state, which is the correction the spec audit bought: as a value on the `equal` row only,
# an edited-and-withdrawn file routed to `diverged` and a file deleted on both sides routed to
# `missing` — a restore of a blob that does not exist.
OURS_STATES = ("equal", "differs", "absent")
THEIRS_STATES = ("equal", "differs", "absent")
VERDICT_GRID = {
    ("equal", "equal"): "current",
    ("equal", "differs"): "stale",
    ("equal", "absent"): "withdrawn",
    ("differs", "equal"): "patched",
    ("differs", "differs"): "diverged",
    # TOOL-dSafePassage-9 S2. Gov retired a file the target edited: kept, ordered as
    # `install.retired-edits` says, and never graded `patched` with no order nor `forked`.
    ("differs", "absent"): "retired-edited",
    ("absent", "equal"): "missing",
    ("absent", "differs"): "missing",
    ("absent", "absent"): "converged",
}

# DEPL-dCarriedReceipt-8 S4. The verdicts whose write arm takes GOV'S RAW BYTES, over whatever the
# target holds. Named HERE rather than spelled at the `if` in `_cmd_update`, because `selfcheck`
# asserts that no grid cell on the `differs` OURS row reaches one of these — and an assertion that
# retypes the set it grades stops grading it on the edit that widens the arm. One spelling, two
# readers. A row whose OURS axis says `differs` carries something the target changed, so a raw write
# over it destroys that change; the guarantee is STRUCTURAL — the cells simply do not map there —
# rather than a guard in front of the write, because a guard reading the field the bug corrupts is
# disabled by the bug it exists to catch.
RAW_WRITE_VERDICTS = ("stale", "missing")

# DEPL-dCarriedReceipt-14 S2 + S4. THE TOUCHED SET, decided from the CLASSIFICATION and therefore
# known before the first byte moves — which is the only place it can be decided, because the
# pre-write snapshot depends on the same fact. Every verdict the write loop acts on under
# `how == "table"` is here: the two raw-write words, `-11`'s `renamed`, and `diverged`, whose arm
# is the three-way that motivates this whole unit. `withdrawn` joins it only under
# `--write-withdrawals`, because without that flag its arm deletes nothing and writes only an order.
#
# WHAT THIS IS NOT, stated because a structural predicate reads as a semantic one to everybody who
# did not write it: it is what the loop will act on, not what the loop DID. A row that reaches its
# arm and is refused there — a conflicting three-way, an occupied rename destination — leaves its
# kit in this set, so that kit is checked twice and snapshotted for a byte that never moved. The
# restore is keyed on the snapshot, so rolling one of those back re-writes the entry it already
# has; the cost is a wasted check and the alternative is a post-hoc population the snapshot could
# not have been taken from.
TOUCHING_VERDICTS = tuple(RAW_WRITE_VERDICTS) + ("diverged", "renamed")

# TOOL-dSafePassage-9 §4. The verdicts the write loop's ordered arm takes, ahead of its `how` guard,
# so a first-time engine row, a retired seed row and a row already carrying the role all reach it.
# Neither moves a byte: each keeps the target's copy and writes one outbox order.
ORDERED_VERDICTS = ("retired-edited", "render-edited")

# TOOL-dSafePassage-9 S2. The verdicts the seed override passes through. `retired-edited` and
# `withdrawn` are the two the grid gives only where gov holds no blob at the row's `source`, so a
# seed row gov still ships keeps the override and a retired one keeps its own verdict.
SEED_KEPT_VERDICTS = ("missing", "renamed", "retired-edited", "withdrawn")

# DEPL-dCarriedReceipt-14 S3. The six fields `-11` S4 rewrites AS A SET, snapshotted together and
# restored together. `path` and `source` are in it because a rolled-back rename that kept its
# post-rename spelling beside pre-rename identities is exactly the split `-7` S9 refuses the whole
# next run on; `sha256` and `oid` because a row stamped forward over reverted bytes re-creates `-8`.
ROLLBACK_FIELDS = ("path", "source", "sha256", "commit", "gov_oid", "oid")


def write_kit_restore(target: pathlib.Path, eid: str, receipt: dict, snap_rows: list[dict],
                      written_paths: set[str], landed_new: list[str], withdrawn_rows: list[dict],
                      wired: list[str], unwired_withdrawn: list[str], r
                      ) -> tuple[list[str], list[str], list[tuple[str, str]], list[str], set[str]]:
    """Put one kit's writes from this `update` run back to their pre-run index entries.

    TOOL-dSafePassage-66 S1. The verify pass's per-kit restore (DEPL-aHalvedInstall-4,
    DEPL-cMendedVintage-2), lifted out at its second call site: `update` runs it for each HELD kit
    before the first upgrade step, so a walk killed inside a step leaves that kit at its pre-run
    bytes, and the verify pass runs it for a kit whose own check reds. It undoes the kit's wiring,
    puts each `snap_rows` path back, and puts the receipt row's `ROLLBACK_FIELDS` back with it.

    Returns the lists the verify pass prints and writes in its order: `restored`, `removed`
    (landed paths deleted), `unrestored` as (path, what refused), `untouched`, and the withdrawn
    paths whose row was kept, which picks the `NOT restored` sentence. It mutates `landed_new`,
    `withdrawn_rows` and `receipt["files"]` in place, as the inline restore did.
    """
    # TOOL-aRepatriatedFork-11 S4. FIRST, while the landed fragments are still on disk.
    remove_wired_fragments(target, receipt.get("files") or [], wired, "update")
    # NO ARM REACHES THE THREE PLUMBING FAILURES BELOW, and the skip announces itself
    # rather than passing for coverage. Each fires only when the TARGET's own git refuses a
    # call — an entry `update-index` will not take, a worktree file `checkout-index` cannot
    # replace, an index `git rm --cached` will not touch — and this suite manufactures none
    # of those modes; `land_through_index`'s post-`git mv` failure is in exactly the same
    # position and says so where it stands. What each of them leaves is a PART-restored
    # target, and each says that in its own message, because a silent partial restore is
    # worse than the write it was undoing.
    restored: list[str] = []
    # DEPL-dSealedTally-1 S7. A REMOVED LANDING PRINTS UNDER ITS OWN VERB. A landed
    # path had no index entry to restore, so reporting it as `restored` describes
    # something that did not happen -- and the order's "was restored to the index
    # entry it had" sentence is false of it.
    removed_landed: list[str] = []
    untouched: list[str] = []
    # DEPL-cMendedVintage-2 S1. EVERY FAILURE ABOVE NAMES ITSELF HERE, paired with the git
    # operation that refused. A failed path used to appear in NONE of the three lists below,
    # which reads as a path nothing touched -- while the tail reverted its receipt row
    # anyway. The list is (path, why) rather than a bare path because the order prints the
    # refusing operation, and a second lookup to recover it is a second place to get wrong.
    unrestored: list[tuple[str, str]] = []
    # DEPL-cMendedVintage-18 S3. THE WITHDRAWN PATHS WHOSE ROW WAS KEPT ANYWAY, so the order
    # can say what is true of them. The `unrestored` sentence below is written for a path
    # this run REWROTE; a path this run DELETED and could not put back is a different fact
    # and gets a different sentence, read off the same predicate that decided the row.
    kept_withdrawn: set[str] = set()
    # DEPL-cMendedVintage-10 S2. THE ATTRIBUTES ENTRY JOINS EVERY KIT'S ROLLBACK, because it
    # belongs to no kit: the block gov wrote is the UNION over every claimed kit, so there is
    # no one kit whose rollback owns it. A second restore is idempotent — the same pre-run
    # index entry, put back a second time — and each rolled-back kit's order then names the
    # file, which is what an operator reading one order needs to see.
    for s in [x for x in snap_rows
              if x["kit"] == eid or x["origin"] == "attributes"]:
        for p in s["paths"]:
            # B1's THIRD SITE, closed by enumeration rather than by symptom. `snap_rows` is
            # built from `acted` BEFORE the write loop's own containment check, and this
            # loop `unlink()`s and `checkout-index`es each path — so a receipt row spelling
            # `../../x` that the write loop refused could still be reached here, on the
            # rollback path, where the operation is a DELETE. Narrow (it needs a kit whose
            # check goes red after the run) and not reproduced, which is stated rather than
            # dressed up: it is guarded because the class is the same and the cost is one
            # condition, not because a fixture demonstrated it.
            try:
                demand_contained_dest(p, f"rollback of kit '{eid}'")
            except Refusal as _esc:
                r.fail(f"rolling back kit '{eid}': refusing to touch '{p}' — {_esc}")
                unrestored.append((p, "refused as outside the target"))
                continue
            if p not in written_paths:
                untouched.append(p)
                continue
            entry = s["index"].get(p)
            if entry is None:
                # `absent` before the write. The bytes at this path are ones this run put
                # there — a rename destination, or a `missing` restore — so unstaging and
                # unlinking returns the target to what it had, which was nothing.
                upgrade_steps.write_staging_line(target, p, None)
                rmv = subprocess.run(
                    ["git", "-C", str(target), "rm", "-q", "--cached", "--ignore-unmatch",
                     "--", p], capture_output=True, text=True, check=False)
                if rmv.returncode != 0:
                    r.fail(f"rolling back kit '{eid}': '{p}' was absent from the index "
                           f"before this run and `git rm --cached` would not unstage it: "
                           f"{rmv.stderr.strip()}. The target is now PART restored — say so "
                           f"rather than reporting a rollback that did not happen")
                    unrestored.append((p, "`git rm --cached` would not unstage it"))
                    continue
                if (target / p).is_file():
                    (target / p).unlink()
                restored.append(p)
                continue
            mode, oid = entry
            upgrade_steps.write_staging_line(target, p, oid)
            upx = subprocess.run(
                ["git", "-C", str(target), "update-index", "--add", "--cacheinfo",
                 f"{mode},{oid},{p}"], capture_output=True, text=True, check=False)
            if upx.returncode != 0:
                r.fail(f"rolling back kit '{eid}': `git update-index` would not restore "
                       f"{mode},{oid[:12]},{p}: {upx.stderr.strip()}. The target is now "
                       f"PART restored")
                unrestored.append((p, "`git update-index` would not take its pre-run entry"))
                continue
            (target / p).parent.mkdir(parents=True, exist_ok=True)
            cox = subprocess.run(
                ["git", "-C", str(target), "checkout-index", "-f", "--", p],
                capture_output=True, text=True, check=False)
            if cox.returncode != 0:
                r.fail(f"rolling back kit '{eid}': the index now names {oid[:12]} at '{p}' "
                       f"and `git checkout-index` could not write the worktree file: "
                       f"{cox.stderr.strip()}. The target is now PART restored — a silent "
                       f"partial restore is worse than the write it was undoing")
                # S4. THE ONLY HALF-DONE ONE, and the sentence is measured rather than
                # reasoned: `update-index` above already took the pre-run blob, and
                # `checkout-index -f` unlinks the existing file BEFORE it writes the
                # replacement -- so when it refuses, the worktree file is GONE rather than
                # holding this run's bytes. Index and worktree disagree; which bytes sit on
                # disk is git's business at that point and this line does not promise any.
                unrestored.append(
                    (p, "`git checkout-index` could not write the worktree file, and the "
                        "index was ALREADY reverted to the pre-run blob, so the index and "
                        "the worktree now disagree at this path"))
                continue
            restored.append(p)

        # DEPL-dSealedTally-1 S3. A LANDED ENTRY IS REMOVED, NOT RESTORED, and the two
        # halves the table branch below performs are both WRONG for it: restoring
        # `ROLLBACK_FIELDS` would write receipt fields onto a row that should cease to
        # exist, and the `withdrawn_rows` removal is about rows this run withdrew,
        # which has nothing to say about a row this run MINTED.
        if s.get("origin") == "landed":
            # F3. THE ROW GOES ONLY IF THE FILE WENT. This branch ran once per ENTRY, after
            # the per-path loop, and dropped the receipt row whatever that loop decided --
            # so a path whose removal was REFUSED by containment, or whose `git rm --cached`
            # failed, left a gov-written file staged in a repository gov does not own,
            # named in no line of the rollback order and withdrawable by nothing, because
            # the row that would have named it was gone.
            _left_landed = [p for p in s["paths"] if p not in restored]
            for _lp in [p for p in s["paths"] if p in restored]:
                while _lp in landed_new:
                    landed_new.remove(_lp)
                restored.remove(_lp)
                removed_landed.append(_lp)
            if _left_landed:
                r.fail(f"rolling back kit '{eid}': the landed path(s) "
                       f"{', '.join(sorted(_left_landed))} could not be removed, so their "
                       f"receipt row is KEPT. The target is PART restored and those bytes "
                       f"are still staged; the row is what a later `update` needs in order "
                       f"to see them at all")
            else:
                try:
                    receipt["files"].remove(s["row"])
                except ValueError:
                    pass
            continue

        # DEPL-cMendedVintage-2 S2. THE ROW GOES BACK ONLY IF THE FILE DID. This is
        # `_left_landed` thirty lines up, one level out: the landed branch already refuses
        # to drop a row whose path it could not remove, and the block below reverted a row
        # whatever the path loop decided. A failed restore therefore left the file holding
        # this run's bytes while its row claimed the pre-run `sha256`, and the run persisted
        # that -- the exact disagreement `-7` and `-8` were built to prevent, arriving
        # through the failure path instead of the success one.
        #
        # `p in written_paths` IS LOAD-BEARING. An entry's path this run never wrote is
        # collected into `untouched`, and reverting the row is correct for it; without the
        # filter a single untouched path in a renamed entry would pin that row forward and
        # invert the fix. The row that stays forward describes the bytes actually on disk,
        # which costs the operator a re-offer they will not get -- stated in the order,
        # because a receipt that agrees with the tree beats one that re-offers work over an
        # unrepaired path.
        # DEPL-cMendedVintage-18 S1. THE REMOVAL IS NOT THE REVERT, and `-2` gated the two
        # together on the assumption that no snapshot entry is also a withdrawn row.
        # `_touching` admits `withdrawn` whenever `--write-withdrawals` is passed, so on
        # those runs the assumption is false. `withdrawn_rows` is the DELETE list — the
        # filter far below STRIPS every row still in it from the receipt — so taking the row
        # OUT of it is what SAVES the row, and the gate that is right for the revert is
        # exactly wrong for this. MEASURED on a `--write-withdrawals` run whose rollback
        # `checkout-index` a required smudge filter refused: the row vanished from the
        # receipt while `update-index` had just re-staged the pre-run blob at that path, so
        # the target carried gov's bytes and its receipt admitted to none of them. It now
        # runs for every entry that reached this tail, whatever the path loop decided.
        _was_withdrawn = s["row"] in withdrawn_rows
        if _was_withdrawn:
            withdrawn_rows.remove(s["row"])

        _left = [p for p in s["paths"] if p in written_paths and p not in restored]
        if _left:
            if _was_withdrawn:
                kept_withdrawn.update(_left)
            continue

        # DEPL-cMendedVintage-10 S2. THE SYNTHESIZED ROW GOES BACK WHOLE. The three fields
        # the pin write refreshes are `mode`, `block_sha256` and `patterns`, and none of
        # them is in ROLLBACK_FIELDS — so the field-by-field revert below would put the
        # bytes back and leave the row describing the block that was just removed. Cleared
        # and re-filled in place rather than replaced, because `receipt["files"]` holds this
        # dict by identity and rebinding the name would leave the receipt at this run's
        # values.
        if s["origin"] == "attributes":
            # DEPL-cMendedVintage-17 S3. AND IT COMES BACK OUT OF THE WITHDRAWAL SET FIRST.
            # The withdrawal path drops this row by appending it here, and the filter that
            # consumes the list runs long after this loop — so restoring the dict's contents
            # without also un-dropping it would put the block back on disk and still delete
            # the row that says gov owns it. DEPL-cMendedVintage-18 hoisted that un-drop
            # above the `_left` gate, where one statement now serves this branch and the
            # table one alike; this branch carried its own copy of it until then.
            s["row"].clear()
            s["row"].update(s["fields"])
            continue

        # S3 + S5. THE ROW'S OWN FIELDS, restored TOGETHER. Restoring bytes and leaving the
        # row stamped forward re-creates `-8` exactly — the next run reads the row as
        # `equal` against bytes that were reverted — and restoring only some of the six is
        # the split `-7` S9 refuses the whole next run on.
        for k in ROLLBACK_FIELDS:
            if k in s["fields"]:
                s["row"][k] = s["fields"][k]
            else:
                s["row"].pop(k, None)

    # TOOL-dSafePassage-9 S1. WHAT THIS RUN UNWIRED COMES BACK WITH THE BYTES: the withdrawn
    # fragments of this kit are wired again now that its files are restored.
    if unwired_withdrawn:
        run_fragment_merges(target, receipt.get("files") or [], set(unwired_withdrawn),
                            set(), "update")

    return restored, removed_landed, unrestored, untouched, kept_withdrawn


def raw_write_cells(grid: dict) -> list[tuple[str, str, str]]:
    """Every cell of a verdict grid that would hand a DELTA row to the raw-write arm.

    A function rather than a loop inside `selfcheck` so the harness can drive it over a hand-edited
    COPY of the grid and watch it SPEAK. A structural assertion nobody has ever seen fire is an
    assertion about nothing, and re-implementing the rule in the test to make it fire would leave
    two spellings of it — the class this whole file is about.
    """
    return sorted((o, t, v) for (o, t), v in grid.items()
                  if o == "differs" and v in RAW_WRITE_VERDICTS)


def derive_dispatch_gaps(update_role: dict, unlanded_reason: dict, landable_roles, grid: dict) -> list[str]:
    """Selfcheck arm 7g's two completeness loops (TOOL-dSafePassage-9 S3): every known role has a
    dispatch row, and every (ours, theirs) pair has a grid cell. A function so a fixture can drive it
    over a copy of the tables and watch it speak; selfcheck calls it with the module's own."""
    gaps: list[str] = []
    known_roles = set(unlanded_reason) | set(landable_roles) | {"attributes", "gate-leg", "ci"}
    for role in sorted(known_roles):
        if role not in update_role:
            gaps.append(f"role '{role}' has no row in `update`'s dispatch — a role a later unit adds and "
                        f"leaves out of the table is one `update` will meet and cannot classify")
    for o in OURS_STATES:
        for t in THEIRS_STATES:
            if (o, t) not in grid:
                gaps.append(f"the verdict grid has no cell for (ours={o}, theirs={t}) — every pair must "
                            f"name a verdict, including the one where both sides are gone")
    return gaps


# What `update` does per ROLE. A role whose row is a refusal is still a ROW: silence is what lets a
# later unit add a role and leave it behind, and `selfcheck` asserts this covers the role enum.
UPDATE_ROLE = {
    "engine": "table",          # the full verdict table
    "seed": "report-reseed",    # never written; a moved template is reported
    "project-owned": "skip",    # gov supplied no bytes, so there is no base to compare
    "generated": "skip",
    "rendered": "adopter",      # re-run the adopter, compare, CAP at report
    "merged": "block",          # compare the BLOCK hash; never a three-way
    # `-2` wrote this row as `recompute, compare, report; never write` and DEPL-cMendedVintage-10
    # made the last clause false: under `--write` the pin block is rewritten and staged, and `-17`
    # added the withdrawal beside it. Corrected here rather than left standing, because that gloss
    # is what the dirty-path guard's own header read to argue this row out of its population.
    "attributes": "pins",       # recompute, compare, report; REWRITE or WITHDRAW under --write
    "gate-leg": "report",       # DEPL-dCarriedReceipt-2: one row each, tallied, no r.fail
    "ci": "report",             # DEPL-dCarriedReceipt-2: ditto -- `-6` owns emitting them
    # DEPL-dCarriedReceipt-10 S4, the `report` disposition's SECOND consumer. A forked row prints
    # one counted line and is written in NEITHER direction: gov's copy is a derivative of the
    # target's, so sending gov's bytes over the target's is the destruction this role exists to
    # stop, and `direction` is a LABEL on that report rather than an instruction to anything.
    # NOT `refuse`, which `-2` exists to remove: one forked row would make every future `update` on
    # that target exit non-zero and never re-stamp its receipt.
    "forked": "report",
    # DEPL-aRepatriatedFork-13 S2. Written in neither direction and graded by NO byte comparison: the
    # target declared it owns these bytes, so `update` counts the row and reports the contract parity
    # other kits call it by. Never `r.fail`, so the row never withholds the re-stamp.
    "adopter-owned": "contract",
    # TOOL-dSafePassage-9 S3. Classified every run, and its `retired-edited` verdict takes the write
    # loop's ordered arm: the target's bytes are kept and one order is written, never a write.
    "retired-edited": "order",
}

# DEPL-cMendedVintage-24 S1. THE DISPOSITIONS A WRITING VERB CAN PUT BYTES AT, declared once, beside
# the table it selects from, and read by every guard that has to know. It is DECLARED rather than
# derived because nothing in this module states which arm of the dispatch writes — the answer is in
# the shape of the write loop, not in a value — and `selfcheck` arm 7g asserts every member is a
# disposition the table above actually maps a role to, because a typo here would empty the graded
# population of two preconditions and of the closing tally at once and all three would report a
# clean run.
#
# WHY THESE AND NOT MORE, measured off the write loop rather than reasoned. Every row whose `how` is
# not `table` leaves that loop at its `!= "table"` guard without writing, so `table` IS the raw-write
# arm. The pin block's rewrite and its withdrawal are the only other bytes this verb puts at a path a
# receipt CLAIMS, and both are the `pins` disposition. `adopter` is deliberately OUTSIDE: a kit's
# declared `[[regenerate]]` argv writes under its own authority, keyed on the kit rather than on a
# receipt row, and its destinations are outside `written_paths` for the same reason — so this set
# does not reach them and the tally below cannot see them either.
WRITING_DISPOSITIONS = ("table", "pins")

# DEPL-cMendedVintage-27 S4. THE OTHER HALF OF THE SAME QUESTION, and the reason it is a SECOND name
# rather than two more members of the set above: these dispositions put bytes at a destination in
# this run WITHOUT any receipt row's write, so every guard that reads `WRITING_DISPOSITIONS` to mean
# "rows this verb wrote" must keep excluding them, while the role-move branch — which asks the
# opposite question, "will anything in this run write here anyway" — must include them.
#
# `adopter` is the whole membership today and the reason is the sentence directly above: a kit's
# declared `[[regenerate]]` argv is keyed on the kit, not on a row, and standing back from the row
# does not stand back from the argv. So a row whose descriptor has moved it to a role served by that
# argv keeps the disposition it LANDED under: gov reconciles the operator's copy first and refuses
# when it cannot, instead of skipping the row and letting its own regenerate overwrite the edit with
# nothing in the run naming it. `skip`, `block`, `report` and the rest write nothing, so standing
# back from those really does leave the file alone, which is what DEPL-cMendedVintage-19 built the
# branch for.
#
# `selfcheck` arm 7g asserts every member is a disposition the dispatch maps a role to, for the same
# reason it does above and with a sharper failure: a typo here matches no role, every moved row
# stands back again, and the restored reconciliation disappears in silence on a run that reports
# clean.
KIT_WRITING_DISPOSITIONS = ("adopter",)


def _sha(b: bytes | None) -> str | None:
    return hashlib.sha256(b).hexdigest() if b is not None else None


# ------------------------------------------------------------ the carry rungs (DEPL-dCarriedReceipt-9)
# A row whose two identities differ is NOT automatically a local delta. The difference may be a
# CARRY — a transformation gov already knows about — and there are exactly three rungs: `verbatim`
# (there is nothing to explain), `eol` (the target's checkout committed CRLF where gov ships LF), and
# `relocate` (the adopter installed at a different `prefix`, so every file that SPELLS a path differs
# on every line that spells one). The motivating measurement is NOT this tree's and cannot be
# reproduced from it, so it is attributed rather than asserted: DEPL-dCarriedReceipt-9 §4 records
# that on inCMS at 2cff5855, of the 52 rows whose recorded gov commit resolves, 21 are byte-identical,
# 6 differ only in line endings and 5 differ only by the prefix relocation. Eleven rows carrying no
# local edit at all, and the two-identity predicate on its own calls every one of them a local delta —
# so the raw-write arm is closed to all of them forever and each is handed to a three-way whose
# `base` still spells gov's prefix where the target's own copy does not.
#
# THE RUNG IS RECOMPUTED BY PROOF ON EVERY RUN AND IS NEVER READ BACK OFF THE RECEIPT (S2). A stored
# rung is a claim about bytes that have moved since; the whole point of the two identities is that no
# stored boolean stands between this tool and the blobs. `carry` is written into the row for
# REPORTING, and the print loop is its only reader — asserted by an arm over this file's source
# rather than left to discipline.
#
# WHAT A PROVEN RUNG DOES NOT BUY, stated here because a structural guarantee reads as a semantic one
# to everybody who did not write it: it does NOT move `o_state`, does NOT touch `VERDICT_GRID`, and
# CANNOT put a row on the raw-write arm. What it buys is the MERGE path — applied to `base` and to
# `theirs` it cancels in the base-to-theirs diff, `git merge-file` sees only gov's semantic change,
# and the row reconciles to the CARRIED bytes with no operator turn.
CARRY_RUNGS = ("verbatim", "eol", "relocate")


def derive_lf(data: bytes) -> bytes:
    """CRLF to LF — the `eol` rung's whole transformation, spelled once because two spellings of one
    rule is the class this file spends most of its comments on."""
    return data.replace(b"\r\n", b"\n")


def derive_carry_map(pairs) -> tuple[dict[str, str], dict[str, str], list[tuple[str, list[str]]]]:
    """The needle map, DERIVED from a sequence of `(gov source, target destination)` pairs.

    A SEQUENCE OF PAIRS rather than a receipt, because the derivation has two callers and only one
    of them has a receipt to read. `cmd_update` feeds it the receipt's rows — the record of where
    the target actually TOOK each file, which is what `update`'s whole job is to move. `adopt`
    (DEPL-dCarriedReceipt-13 S4a) feeds it the planned `(src, dest)` pairs of its own run, because at
    bootstrap there is no receipt yet.

    THERE IS NO AUTHORED FORM AND NO OVERRIDE KEY. A hand-written map is a second answer to a
    question the caller's own pairs already answer.

    NOT re-resolved from the descriptors, and that is the reuse RESULT rather than an oversight.
    `resolve_dests` and `rule_relpath` already know how a source maps to a destination and calling
    them here would look like reuse — but they answer for the descriptor as it reads TODAY, while
    this map must answer for what the target actually installed, possibly at a different gov commit
    and a different `prefix`. Reusing them would make the map drift the moment a descriptor's `to`
    changes, which is the two-spellings-of-one-fact class `-1` exists to close, re-created one layer
    down.

    THE LIFT IS ONE DIRNAME PAIR PER ROW. Stripping EQUAL TRAILING SEGMENTS was measured and is
    wrong: it collapses `<prefix>/unattended` into the bare gov directory `tools`, which then collides
    with the hooks kit's `tools` and is dropped as ambiguous — taking the whole unattended kit's
    relocation with it. The comparison is the spec's, over a population this tree does not hold, and
    is cited rather than restated: DEPL-dCarriedReceipt-9 §4 measured both lifts against each other
    and the dirname one yields strictly more surviving pairs. What THIS file's arms grade is the lift
    itself, over a fixture they build.

    A gov directory that yields two DIFFERENT target directories names no single destination and
    cannot be a needle, so it is DROPPED and returned BY NAME (§8 F1 — drop loudly). Refusing would
    make a perfectly installable target unupdatable over a map entry it never asked for, and a silent
    drop is indistinguishable from a target that relocated nothing.

    Needles emit in BOTH the `/` form and the `~` form, because gov flattens paths into fixture
    filenames: `<prefix>/unattended/check-playbook.test.sh` spells `tools~` while an adopter's own
    fixture records are named `scripts~unattended~…`. The two forms COINCIDE for a directory with no
    slash and the map then holds one of them, so the needle count is not two per pair and is not
    written down anywhere — the caller prints what this returns.

    WHAT THIS DOES NOT COVER: a gov directory whose own NAME contains a literal `~` can flatten onto
    another directory's `~` form. The map is built in sorted order so the later one wins
    deterministically. No arm exercises it, because nothing in this tree names a directory that way
    and an arm nobody has ever seen fail is an assertion about nothing.

    Returns `(needles, pairs, dropped)` — the substitution map, the surviving directory pairs, and
    `(gov directory, [destinations])` for every one dropped.
    """
    lifted: dict[str, set[str]] = {}
    for src, dest in pairs:
        if not src or not dest:
            continue                       # a row with no `source` contributes no pair, and is not
        gd = str(src).rsplit("/", 1)[0] if "/" in str(src) else ""   # a reason to refuse the run
        td = str(dest).rsplit("/", 1)[0] if "/" in str(dest) else ""
        if not gd or not td:
            continue                       # a root-level file lifts to the EMPTY needle, which would
        lifted.setdefault(gd, set()).add(td)                    # match at every position in a file
    dropped = [(gd, sorted(ds)) for gd, ds in sorted(lifted.items()) if len(ds) > 1]
    pairs_out: dict[str, str] = {gd: next(iter(ds)) for gd, ds in sorted(lifted.items())
                                 if len(ds) == 1}
    needles: dict[str, str] = {}
    for gd, td in pairs_out.items():
        needles[gd] = td
        needles[gd.replace("/", "~")] = td.replace("/", "~")
    # ---- S3b (DEPL-dRetiredFork-1). EVERY DERIVED NEEDLE IS GRADED, and a degenerate one is
    # ---- refused rather than used. A needle is a path fragment substituted over FILE CONTENT, so
    # ---- its width is the blast radius: an empty fragment matches at every position in every file,
    # ---- and a single character matches almost as widely. Section 5 calls this the highest-severity
    # ---- path in the build, because a wrong needle writes gov's bytes over a target's real edit.
    # ---- The values come from a target-supplied receipt, so "it cannot happen" is not available.
    # THE THRESHOLD IS EMPTINESS, and it was measured down to that. A first cut refused anything
    # shorter than two characters, which is the wider rule the risk argues for -- and it broke 16
    # arms belonging to other units, because gov's own fixtures legitimately use single-letter
    # directory names (`a/x.txt` -> `b/x.txt`). Refusing those would have made this grade a tax on
    # every fixture author to buy protection against a receipt shape nobody has produced.
    #
    # So the refusal covers the case section 5 actually names, an empty or whitespace fragment, and
    # the residual risk is stated rather than papered over: a ONE-character needle is permitted and
    # would match widely if a real receipt ever produced one. What contains it is the same thing
    # that contains every other wrong needle -- the rung is proved by WHOLE-FILE equality before any
    # write, so a row whose bytes are not exactly the carried form falls to three-way regardless.
    bad = sorted(k for k in needles if not k.strip())
    if bad:
        raise Refusal(
            "the carry needle map derived an EMPTY fragment from this receipt: "
            + ", ".join(repr(b) for b in bad)
            + ". A needle is substituted over file CONTENT, so an empty fragment matches at every "
              "position in every file and would rewrite bytes the target never relocated. "
              "Refusing rather than carrying it")
    return needles, pairs_out, dropped


def resolve_row_needles(needles: dict[str, str], row: dict) -> dict[str, str]:
    """The global needle map, overlaid with THIS row's own pair.

    DEPL-dGaugedVintage-11. `derive_carry_map` lifts one destination per gov directory and DROPS any
    that fans into more than one, so the `relocate` rung went silent for every kit shipping a
    rendered artifact to a different tree than its engine files — which is every kit that ships a
    Skill. The drop is right for the shape a single global map can hold; this overlay changes the
    shape instead, per row.

    Rooted on the receipt's own `(source, path)`, NEVER on a descriptor re-resolution:
    `derive_carry_map`'s docstring forbids the latter, because the map must describe the target as
    INSTALLED rather than as the descriptors read today. The single-pair call is the same one the
    seed-override arm already makes.
    """
    one, _pairs, _dropped = derive_carry_map([(row.get("source"), row.get("path"))])
    if not one:
        return needles
    merged = dict(needles)
    merged.update(one)
    return merged


def derive_carried(data: bytes, needles: dict[str, str]) -> bytes:
    """Gov's bytes rewritten through the needle map — ONE left-to-right pass, longest needle first.

    THE OUTPUT IS NEVER RESCANNED, and that is the property that keeps this a function of its input.
    Rescanning, or matching longest-anywhere rather than leftmost, lets one substitution feed
    another, so rewriting `tools` inside a path already rewritten to `scripts` becomes reachable.
    `re.sub` over an alternation sorted longest-first is exactly the required pass: the alternation
    is ORDERED, so the longest needle wins at each position, and `sub` takes the leftmost match and
    resumes AFTER the replacement it just wrote.

    A PROOF INSTRUMENT, NOT A WRITE-TIME TRANSFORM (§3). It is applied to gov's bytes to COMPARE
    them, never to produce bytes landed on the strength of the map alone. Measured on
    `<prefix>/unattended/adopt-unattended.test.sh` at ce5dca99, landing the rewritten form corrupts six
    lines: four `bash <prefix>/land.sh` occurrences at lines 34, 63, 83 and 91, which name no prefix at
    all, and lines 132-133, where the fixture builds a directory literally named
    `my <prefix>/unattended` and the bare needle turns it into `my scripts`. Under the proof gate that
    row simply matches no rung, and none of those six lines is ever written. The ONE bounded
    exception is the `missing` restore (S11), where the target holds no bytes to prove anything
    against and the alternative is writing gov's prefix into a target that does not use it.

    A blob that is not valid UTF-8 comes back UNCHANGED rather than being mangled into a false rung.
    """
    if not needles:
        return data
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return data
    pat = "|".join(re.escape(n) for n in sorted(needles, key=lambda n: (-len(n), n)))
    return re.sub(pat, lambda m: needles[m.group(0)], text).encode("utf-8")


def derive_carry_rung(base: bytes, needles: dict[str, str], read_ours,
                      known_equal: bool = False) -> str | None:
    """THE LADDER: `verbatim`, `eol`, `relocate`, tried in that order, and the first proof wins (S1).

    A LADDER AND NOT A LATTICE (§8 F2). The rungs do not compose, so `relocate` is proved on RAW
    bytes and never on eol-normalised ones. The spec's grounds, attributed, as measured when this
    was written at 1f84f5841 (2026-08-25): on the live target every `relocate` row proved on raw
    bytes and none needed the composition, so composing bought nothing then
    and adds a fourth rung's worth of surface. The cost is stated rather than hidden: an adopter whose
    checkout is CRLF and whose prefix is ALSO non-default falls to local delta on those rows and gets
    the three-way instead of a raw write.

    WHOLE-FILE EQUALITY DECIDES A RUNG (S5). One residual byte and the rung does not match, the row
    keeps exactly the verdict it would have had, and nothing is written. The residual risk runs the
    other way and is accepted by design: a row like `adopt-unattended.test.sh` will never take an
    automatic write, and that is the correct outcome rather than a gap.

    `read_ours` is a THUNK, and that is a perf shape rather than a style. `verbatim` is settled from
    the OIDs the caller already holds, so a byte-identical row never pays a blob read at all — and on
    a real adopter that is most of the receipt. `known_equal` says the caller has already proved that
    `ours` and `base` name the
    same git blob — in which case `base` IS `ours`, byte for byte. The fall-through still re-proves
    equality ON BYTES, so a target whose object format is not gov's (where no oid ever matches) still
    reaches `verbatim` rather than being mislabelled `eol` by the rung below it.
    """
    ours = base if known_equal else read_ours()
    if ours is None:
        return None
    if ours == base:
        return "verbatim"
    if derive_lf(ours) == derive_lf(base):
        return "eol"
    if ours == derive_carried(base, needles):
        return "relocate"
    return None


def derive_carried_by_rung(rung: str | None, data: bytes, needles: dict[str, str]) -> bytes:
    """The rung's own transformation, for S6: applied to BOTH `base` and `theirs` before the
    three-way, so it CANCELS in the base-to-theirs diff and `git merge-file` sees only gov's semantic
    change — which is how a carried row reconciles to the carried bytes with no operator turn.

    WHAT EACH RUNG ACTUALLY DOES HERE, because two of the three are no-ops and a reader is owed that
    rather than left to infer it. `relocate` is the load-bearing one. `eol` normalises GOV's own
    bytes, which is a no-op wherever gov ships LF — it is written for the rung rather than for the
    one rung that needs it, and an `eol` row's merge is therefore exactly what it would be with no
    rung at all. `verbatim` is identity by construction and never reaches a three-way in any case:
    `ours == base` means `o_state` is `equal`, which the grid routes to `current`, `stale` or
    `withdrawn` and never to `diverged`.
    """
    if rung == "relocate":
        return derive_carried(data, needles)
    if rung == "eol":
        return derive_lf(data)
    return data


# ------------------------------------------------ rename detection (DEPL-dCarriedReceipt-11 S1/S7)
# THE SIMILARITY THRESHOLD, DECLARED. git's own default is 50% and this is that number — named here
# rather than left implicit at the call site, because an undeclared default is a value nobody can
# review, and this one decides whether an adopter's file is MOVED or REPORTED WITHDRAWN. Below it
# there is no `R` pair, the verdict stays `withdrawn`, and nothing is invented (S7): a low-similarity
# pair landed anyway would be attribution by guess — the new file has no receipt row, so its
# `gov_oid` would be invented, which is the inversion DEPL-dCarriedReceipt-13 refuses.
RENAME_SIMILARITY_PERCENT = 50


def derive_rename_map(root: pathlib.Path, base_commit: str | None, to_commit: str) -> dict[str, str]:
    """Gov's own renames between two vintages, as `old source -> new source`. ONE diff per run.

    UNSCOPED, and that is the whole design rather than an omission. Pathspec-limiting the diff to the
    receipt's own sources hides the DESTINATION half of every rename pair: git needs both sides in
    the same diff to pair a deletion with an addition at all, so a scoped diff sees the delete and
    reports it as a delete. Measured on this unit's own fixture, where gov moves a claimed file to
    `docs/gone.txt` — outside the kit's `home` entirely, and invisible to any scope the receipt could
    supply.

    `-z` because a rename pair is three NUL-separated fields and the non-`-z` form QUOTES a path
    containing a space or a quote — a quoted spelling matches no receipt row, so the rename silently
    degrades to a withdrawal for exactly the paths hardest to notice.

    ONLY the `R` rows. A `C` (copy) row means gov still ships the old source, so the row's `theirs`
    resolves and there is nothing here to reconcile; taking one would move a file gov did not move.
    A receipt carrying no `gov_commit` gets an empty map rather than a diff against a guessed base.
    """
    if not base_commit:
        return {}
    out = git(root, "diff", f"--find-renames={RENAME_SIMILARITY_PERCENT}%", "--name-status", "-z",
              base_commit, to_commit)
    fields = out.split("\0")
    renames: dict[str, str] = {}
    i = 0
    while i < len(fields):
        st = fields[i]
        if not st:
            i += 1
            continue
        if st[0] in ("R", "C") and i + 2 < len(fields):
            if st[0] == "R":
                renames[fields[i + 1]] = fields[i + 2]
            i += 3
            continue
        i += 2
    return renames


def classify_row(root: pathlib.Path, target: pathlib.Path, row: dict, to_commit: str,
                 index: dict[str, tuple[str, str]],
                 needles: dict[str, str] | None = None,
                 rename=None, *, gov_absent: bool = False, batch=None) -> dict:
    """One receipt row's verdict, from three identities. TWO of them are git blob OIDs.

    `gov_absent` reads gov's side absent whatever gov holds at the row's `source`: a `seed` row whose kit
    no longer lands its destination (PLAY-dOrderedCharter-31 S9), so the grid gives it the retired verdicts.

    OURS is the blob the TARGET's index holds, compared to the row's STORED `gov_oid` — the blob gov
    shipped at this row's `commit`. Not to `sha256`, and not to the target's WORKTREE: `sha256` is a
    hash of bytes at write time, the worktree is whatever that target's own filters produced from
    the blob, and asking either of them "did the operator change this file" answers a different
    question. On a `core.autocrlf=true` clone the worktree read called 23 of 24 untouched engine
    rows `patched`.

    Both fields are STORED and only the COMPARISON is live: `gov_oid` is read back off the receipt
    and never recomputed here — S9's preamble asserts it instead — while the target's oid is read
    fresh on every run. No boolean anywhere stores the answer.

    A row carrying no `gov_oid` cannot be called equal to anything, so a present index entry reads
    `differs`. That is the SAFE direction by construction: `differs` reaches only `patched` and
    `diverged`, and `diverged` additionally needs a THEIRS that moved, which needs the `source` and
    `commit` such a row does not have. No raw write sits on this state.

    `ours` BYTES are fetched only where they are actually consumed — the three-way merge, the order
    it writes on a conflict, and DEPL-dCarriedReceipt-9's rung ladder. That last one moves the cost:
    a row whose index blob is not gov's own now pays one `cat-file` to find out WHY, which the
    verdict alone could never answer. A byte-identical row still pays nothing, because `verbatim` is
    settled from the two oids.

    `carry` (DEPL-dCarriedReceipt-9 S1) is computed here and is OUTPUT: it explains the difference
    the verdict reports, and it changes neither `o_state` nor the verdict nor which arm the row takes
    (S9). It is recomputed by PROOF on every run and a stored one is never read.

    `renamed` (DEPL-dCarriedReceipt-11 S2) is the one verdict that does NOT come from the grid, and
    it is decided before the grid is consulted rather than after — a row gov MOVED must never take
    the `withdrawn` cell, whose write arm exists to remove files. `renamed_to` carries the new gov
    source and the destination the caller resolved for it, and `theirs_new` gov's blob there; all
    three are `None` on every other verdict.
    """
    src, base_commit = row.get("source"), row.get("commit")
    theirs = None if gov_absent else (blob_at(root, to_commit, src, batch=batch) if src else None)
    base = blob_at(root, base_commit, src, batch=batch) if (src and base_commit) else None
    entry = index.get(row["path"])
    ours_oid = entry[1] if entry else None
    gov_oid = row.get("gov_oid")

    t_state = "absent" if theirs is None else ("equal" if _sha(theirs) == _sha(base) else "differs")
    if ours_oid is None:
        o_state = "absent"
    elif gov_oid and ours_oid == gov_oid:
        o_state = "equal"
    else:
        o_state = "differs"

    # ---- DEPL-dCarriedReceipt-9 S1. The rung, over the SAME two blobs the verdict came from, and
    # ---- it is computed here so there is one classifier rather than a second one beside it. The
    # ---- fetch is memoised because two readers want the same bytes: the ladder, and the three-way
    # ---- on a `diverged` row. A row with no `base` — no `source`, no `commit`, or gov holding no
    # ---- blob there — can prove nothing, and gets no rung rather than a guessed one.
    fetched: list[bytes | None] = []

    def read_ours() -> bytes | None:
        if not fetched:
            fetched.append(index_blob(target, ours_oid))
        return fetched[0]

    carry = None
    if base is not None and ours_oid is not None:
        # S1 — THE ROW'S OWN NEEDLES, not the run-level map. `resolve_row_needles` has existed since
        # DEPL-dGaugedVintage-11 and is applied on the REWRITE paths, but the rung PROOF read the
        # global map — so for a gov directory that fans into several destinations, and is therefore
        # dropped from that map, the proof had no needle to prove with and every row under it
        # returned rung=None. Seven such directories at one measured adopter.
        #
        # The overlay is per row and cannot collide: it derives one pair from this row's own
        # `(source, path)`, which is exactly the fact the global map could not hold for a fanned
        # directory.
        carry = derive_carry_rung(base, resolve_row_needles(needles or {}, row), read_ours,
                                  known_equal=(ours_oid == blob_oid(base)))

    # ---- DEPL-dCarriedReceipt-11 S2. THE RENAME, DECIDED BEFORE THE GRID IS CONSULTED, so the
    # ---- `("equal","absent")` cell never sees a row gov MOVED and answers `withdrawn` for it — the
    # ---- cell whose write arm unlinked the adopter's file, `git rm`-ed it and dropped its row, at
    # ---- exit 0, with the replacement never landed.
    #
    # THREE CONDITIONS, and each is load-bearing rather than defensive. `t_state == "absent"` is what
    # a rename LOOKS like from a receipt row — gov holds no blob at the old source any more — and
    # asking it keeps a stale map from stealing a row whose source still resolves. `o_state !=
    # "absent"` is the target's half: it deleted its copy, so there is nothing to move, and both
    # `absent` cells already grid to a verdict this verb acts on (`missing`, `converged`) rather than
    # to a `git mv` of a file that is not there. And the CALLER's resolver has to name exactly one
    # destination for the new source — a rename OUT of the kit's claimed surface is a withdrawal from
    # the target's point of view, not a move, and inventing a destination for it is the class
    # DEPL-dCarriedReceipt-1 closed.
    #
    # `rename` is a THUNK for the reason `read_ours` is one: the destination costs a full
    # `resolve_entry` over the descriptor, and asking it per row for rows that did not move would pay
    # that on every run. It is also where the descriptor knowledge lives — this classifier has no
    # registry and no target descriptor, and giving it one would make it a second resolver.
    moved = rename(row) if (rename is not None and src
                            and t_state == "absent" and o_state != "absent") else None
    theirs_new = blob_at(root, to_commit, moved[0], batch=batch) if moved else None
    if moved and theirs_new is None:
        moved = None          # git named the pair and gov's tree has no blob there: not actionable
    if moved and carry != "verbatim" and read_ours() is None:
        # The one input the move's byte decision cannot be taken without. `verbatim` is settled from
        # the two oids and needs no read; every other outcome is a three-way, and merging against a
        # `b""` this verb could not obtain would drop the operator's whole side. Degrading to the
        # grid leaves `withdrawn`, which after S8 is a report and an order — it deletes nothing.
        #
        # THIS IS ALSO WHAT MAKES THE WRITE ARM'S `ours` NON-NONE, and it is stated here because
        # the guarantee is STRUCTURAL rather than a guard in front of the merge: a row that says
        # `renamed` has either proved `verbatim` — which never reaches `three_way` — or read its
        # bytes back successfully on this line. The `diverged` arm below carries an explicit
        # `ours is None` refusal instead, because nothing degrades ITS verdict: the two are the
        # same question answered at the two different places it can be answered.
        moved = None
    verdict = "renamed" if moved else VERDICT_GRID[(o_state, t_state)]

    if ours_oid and verdict == "diverged":
        read_ours()
    ours = fetched[0] if fetched else None
    return {"verdict": verdict, "ours": ours, "ours_oid": ours_oid, "theirs": theirs,
            "base": base, "o_state": o_state, "t_state": t_state, "carry": carry,
            "renamed_to": moved, "theirs_new": theirs_new if moved else None}


def land_through_index(root: pathlib.Path, target: pathlib.Path, path: str, src: str | None,
                       data: bytes, to_commit: str,
                       index: dict[str, tuple[str, str]],
                       entry_path: str | None = None) -> tuple[str | None, str | None]:
    """Put bytes into the target THROUGH ITS OWN INDEX, and let its filters decide the worktree (S5).

    Three plumbing calls, in this order and for this reason. `hash-object -w --stdin` puts the blob
    in the TARGET's object database unchanged — no clean filter runs, so what lands is what gov
    shipped, byte for byte. `update-index --cacheinfo` names it at the row's path. `checkout-index
    -f` materialises the worktree file, which is the ONLY step that runs the target's smudge filter.

    The replaced `write_bytes` had this exactly backwards: it decided the WORKTREE bytes from here
    and left the index to catch up, so on a clone with a line-ending filter every file gov landed was
    immediately `modified` in the target's own `git status`.

    MODE from `resolve_landed_mode`, which is where the mode rule lives (DEPL-aLevelledCopy-1 S1):
    the existing entry's, carried up to gov's `100755` at `to_commit`, and gov's own for a row with
    none — a hook that lands non-executable is a hook that does not run. No receipt field records a
    file mode; gov's tree answers it at any recorded commit.

    `entry_path` (TOOL-aLevelledCopy-9 S4) names the index key that entry is read from, and
    defaults to `path`. The renamed arm passes the path it moved FROM: `index` was read before
    `git mv`, so it holds no entry at the new path, and reading one there handed an adopter's
    100755 row gov's lower mode while the mode-carry line, which reads the old entry, said otherwise.

    Returns `(oid, None)` on success and `(None, why)` on failure. A failure LEAVES the index entry
    rather than half-writing; rolling one back is `-14`'s.
    """
    out = subprocess.run(["git", "-C", str(target), "hash-object", "-w", "--stdin"],
                         input=data, capture_output=True, check=False)
    if out.returncode != 0:
        return None, f"git hash-object refused the bytes: {out.stderr.decode('utf-8', 'replace').strip()}"
    oid = out.stdout.decode("utf-8", "replace").strip()
    entry = index.get(entry_path or path)
    mode = resolve_landed_mode(entry[0] if entry else None,
                               gov_tree_mode(root, to_commit, src) if src else None)
    upgrade_steps.write_staging_line(target, path, oid)  # TOOL-dSafePassage-2 S8, before the index write
    up = subprocess.run(["git", "-C", str(target), "update-index", "--add", "--cacheinfo",
                         f"{mode},{oid},{path}"], capture_output=True, text=True, check=False)
    if up.returncode != 0:
        return None, f"git update-index refused {mode},{oid[:12]},{path}: {up.stderr.strip()}"
    (target / path).parent.mkdir(parents=True, exist_ok=True)
    co = subprocess.run(["git", "-C", str(target), "checkout-index", "-f", "--", path],
                        capture_output=True, text=True, check=False)
    if co.returncode != 0:
        return None, (f"the index now names {oid[:12]} at '{path}' and `git checkout-index` could "
                      f"not write the worktree file: {co.stderr.strip()}")
    return oid, None


def three_way(ours: bytes, base: bytes, theirs: bytes) -> tuple[bytes | None, str]:
    """Delegate to `git merge-file`, which is this repo's structural merge primitive.

    The row-keyed merge driver already hands its structure lines to exactly this call. A wrong
    argument order does NOT error here — it emits a plausible file with one side silently dropped —
    which is why every arm asserts merged CONTENT and never the exit code.

    DEPL-aRepatriatedFork-17 S3. A CONFLICT RETURNS ITS CONFLICT-MARKED BYTES, never None. The pull
    that motivated it rebuilt 59 hunks by hand from the hashes an order carried. `--diff3` and the
    three fixed labels are what make the candidate reproducible from the three files
    `write_conflict_candidate` puts beside it: the default labels are these temp paths, which no
    later run can spell. Callers branch on the SECOND field.
    """
    import tempfile as _tf
    with _tf.TemporaryDirectory() as td:
        d = pathlib.Path(td)
        (d / "ours").write_bytes(ours)
        (d / "base").write_bytes(base)
        (d / "theirs").write_bytes(theirs)
        out = subprocess.run(["git", "merge-file", "-p", *MERGE_FILE_ARGS,
                              str(d / "ours"), str(d / "base"), str(d / "theirs")],
                             capture_output=True, check=False)
        return out.stdout, ("merged" if out.returncode == 0 else "conflict")


def read_worktree_status(target: pathlib.Path) -> dict[str, tuple[str, str | None]]:
    """DEPL-aRepatriatedFork-17 S1. `{path: (XY, sha256 of the worktree bytes)}` for every path
    `git status` lists. The hash is what tells a second write to an already-dirty path from none."""
    out = subprocess.run(["git", "-C", str(target), "status", "--porcelain=v1", "-z",
                          "--untracked-files=all"], capture_output=True, check=False)
    got: dict[str, tuple[str, str | None]] = {}
    ents = out.stdout.decode("utf-8", "replace").split("\0")
    i = 0
    while i < len(ents):
        e = ents[i]
        i += 1
        if len(e) < 4:
            continue
        xy, p = e[:2], e[3:]
        if "R" in xy or "C" in xy:
            i += 1                     # a rename's ORIGINAL path rides as the next NUL field
        dp = target / p
        got[p] = (xy, _sha(dp.read_bytes()) if dp.is_file() else None)
    return got


def measure_lone_cr(data: bytes | None) -> int:
    """DEPL-aRepatriatedFork-17 S4. CR bytes NOT followed by LF — the ones a CR-normalising
    reconstruction strips silently, and which an awk program can carry as a literal."""
    return 0 if not data else data.count(b"\r") - data.count(b"\r\n")


# S3's reproduction line. ONE spelling, read by `three_way` and printed into every conflict order.
MERGE_FILE_ARGS = ("--diff3", "-L", "ours", "-L", "base", "-L", "theirs")


def write_conflict_candidate(outbox: pathlib.Path, row: dict, base: bytes, ours: bytes,
                             theirs: bytes, candidate: bytes) -> tuple[str, str]:
    """DEPL-aRepatriatedFork-17 S3. The four byte-exact files an operator resolves a conflict from.

    `write_bytes` and nothing else: the pull that motivated this lost 20 lone CR bytes to a
    text-mode reconstruction. The directory shares the order's slug, which `render_order_slug`
    keeps injective and contained. Returns `(directory, reproduction line)` for the order.
    """
    rel = ".governance/outbox/" + render_row_order_key("conflict", row["path"])
    d = outbox / pathlib.Path(rel).name
    d.mkdir(parents=True, exist_ok=True)
    for name, data in (("base", base), ("ours", ours), ("theirs", theirs),
                       ("candidate", candidate)):
        (d / name).write_bytes(data or b"")
    return rel, (f"cd {rel} && git merge-file -p {' '.join(MERGE_FILE_ARGS)} "
                 f"ours base theirs > candidate")


def measure_rendered_rows(root: pathlib.Path, target: pathlib.Path, rows: list[dict],
                          to_commit: str, resolve_version, batch=None) -> list[tuple[dict, str | None]]:
    """Re-measure each `rendered` receipt row from the bytes its render left on disk, in place.

    DEPL-dRemeasuredRender-1 S1. `update` caps a rendered row at `re-rendered` and lets the kit's
    `[[regenerate]]` argv rewrite the file, so without this the row's `sha256`, `oid`, `commit` and
    `version` — and the `install.sums` line derived from it — keep naming the bytes from before the
    run. Measured at an adopter: a lexicon Skill whose row named one blob while git stored another.

    The stamping rule is the written rows' own: `sha256` hashes the raw bytes that landed, and
    `commit` and `version` name the vintage this run rendered from. `oid` is the blob the TARGET's
    clean filter makes of those bytes (`git hash-object --path`), NOT the index entry, because the
    regenerate may leave its output unstaged and the entry would then name the pre-render blob.
    `gov_oid` stays gov's: its blob of the row's `source` at that vintage. A source that does not
    resolve there moves neither `commit`, `version` nor `gov_oid`, because they are one stamp.

    The caller decides WHICH rows reach here — only a kit whose render ran, was accepted and was not
    rolled back. Returns `(row, None)` per re-measured row and `(row, why)` per row it KEPT, whose
    record it leaves untouched: an absent file, or a hash git would not compute."""
    out: list[tuple[dict, str | None]] = []
    for row in rows:
        path = str(row.get("path"))
        dp = target / path
        if not dp.is_file():
            out.append((row, "its file is absent after the render"))
            continue
        cl = subprocess.run(["git", "-C", str(target), "hash-object", f"--path={path}", "--",
                             str(dp)], capture_output=True, text=True, encoding="utf-8",
                            check=False)
        oid = cl.stdout.strip()
        if cl.returncode != 0 or not oid:
            out.append((row, f"`git hash-object` would not hash it ({cl.stderr.strip()[:120]})"))
            continue
        row["sha256"] = _sha(dp.read_bytes())
        row["oid"] = oid
        tmpl = blob_at(root, to_commit, str(row["source"]), batch=batch) if row.get("source") else None
        if tmpl is not None:
            row["gov_oid"] = blob_oid(tmpl)
            row["commit"] = to_commit
            row["version"] = resolve_version(row)
        out.append((row, None))
    return out


def check_render_edited(target: pathlib.Path, row: dict) -> bool:
    """TOOL-dSafePassage-9 S5: is a `rendered` row's working file no longer the blob its receipt
    recorded at its last render? The working file is cleaned by the target's own filters, as
    `measure_rendered_rows` stamped `oid`; the index is not read, because a regenerate may leave its
    output unstaged. A row with no `oid` but the `output_sha256` `apply` recorded (TOOL-dSafePassage-63
    S1) is edited when that hash names none of the file's raw bytes, those bytes with CRLF folded to
    LF, or the folded bytes written as CRLF: a line-ending-only difference reads unedited, as it does
    through a clean filter. A row with neither field, or no file, cannot prove an edit: False. A
    clean hash that exits non-zero or prints nothing cannot prove it unedited: True."""
    path, rec = str(row.get("path")), row.get("oid")
    dp = target / path
    if not dp.is_file():
        return False
    if not rec:
        out = row.get("output_sha256")
        if not out:
            return False
        lf = (raw := dp.read_bytes()).replace(b"\r\n", b"\n")
        return out not in {_sha(raw), _sha(lf), _sha(lf.replace(b"\n", b"\r\n"))}
    cl = subprocess.run(["git", "-C", str(target), "hash-object", f"--path={path}", "--", str(dp)],
                        capture_output=True, text=True, encoding="utf-8", check=False)
    # TOOL-dSafePassage-76 S6: a hash git cannot take, a failing required clean filter say, proves
    # nothing unedited, so it reads edited and the kit is held rather than the bytes re-rendered.
    return cl.returncode != 0 or not cl.stdout.strip() or cl.stdout.strip() != rec


def read_retired_edits_mode(target: pathlib.Path) -> str:
    """TOOL-dSafePassage-9 S6: the target's `install.retired-edits`, `order` or `keep`, as gov's
    policy reader answers it at the target's landed revision; an unset key reads the catalogue
    default. A value outside the two, a reader refusal or no policy kit is a Refusal naming the key."""
    try:
        value, source, reason = read_policy_value("install.retired-edits", target)
    except (LookupError, Refusal) as exc:
        raise Refusal(f"install.retired-edits could not be read: {exc}") from None
    if value not in ("order", "keep"):
        raise Refusal(f"install.retired-edits = {value!r} is neither `order` nor `keep` "
                      f"({source}: {reason})")
    return value


def read_unit_drift(root: pathlib.Path, target: pathlib.Path, from_rev: str | None, to_rev: str,
                    write: bool) -> tuple[dict, str]:
    """PLAY-dOrderedCharter-33 S3, S7: the playbook kit's `drift` verb over the target's pinned edges,
    run as a subprocess since govkit imports no kit, under the target's committed
    `instructions.stale` at its HEAD. -> (the verb's report, the mode). A mode outside the three, a
    reader refusal, no playbook kit or a report that does not parse is a Refusal naming the key."""
    try:
        value, source, reason = read_policy_value("instructions.stale", target, rev="HEAD")
    except (LookupError, Refusal) as exc:
        raise Refusal(f"instructions.stale could not be read: {exc}") from None
    if value not in ("order", "refuse", "warn"):
        raise Refusal(f"instructions.stale = {value!r} is none of order, refuse, warn ({source}: {reason})")
    try:
        kit = resolve_kit_dir("playbook", "pins.py", GOVKIT_DIR)
    except LookupError as exc:
        raise Refusal(f"instructions.stale = {value}, and the drift verb is not found: {exc}") from None
    argv = [sys.executable, str(kit / "pins.py"), "drift", "--target", str(target), "--gov", str(root),
            "--to", to_rev, "--stale", value, *(["--from", from_rev] if from_rev else []),
            *(["--write"] if write else [])]
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    p = subprocess.run(argv, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       stdin=subprocess.DEVNULL, env=env)
    try:
        report = json.loads(p.stdout)
    except ValueError:
        report = None
    if p.returncode not in (0, 1) or not isinstance(report, dict):
        why = (p.stderr or p.stdout).strip().splitlines()
        raise Refusal(f"instructions.stale = {value}: the drift verb exited {p.returncode}: "
                      f"{why[-1] if why else 'it printed nothing'}")
    return report, value


def render_row_order_key(kind: str, path: str) -> str:
    """THE ONE SPELLING of a row-keyed order's name, `update-<kind>-<slug>`, the slug
    `render_order_slug` of a row's path or a step's id (TOOL-dSafePassage-35 S39): `write_row_order`
    names the order by it and `write_conflict_candidate` its candidate directory, so the two share
    one key."""
    return f"update-{kind}-{render_order_slug(path)}"


def write_row_order(outbox: pathlib.Path, kind: str, key: str, text: str) -> pathlib.Path:
    """THE ONE WRITER of a row-keyed outbox order (TOOL-dSafePassage-9 S4, TOOL-dSafePassage-26
    S18): `update-<kind>-<slug>.md`, the slug `render_order_slug` of `key`, a row's path or a step's
    id, holding `text`. The conflict, withdrawn, retired-edited and render-edited arms and the
    attended step's order all write through it, so no two keys collide on a basename. Returns the
    path."""
    order = outbox / (render_row_order_key(kind, key) + ".md")
    order.parent.mkdir(parents=True, exist_ok=True)
    order.write_text(text, encoding="utf-8", newline="\n")
    return order


def render_row_order(kind: str, row: dict, to_commit: str, body: str) -> str:
    """The text of a row verdict's order (TOOL-dSafePassage-9 S4): its title, the row's source,
    commit and vintage lines, then `body`."""
    title = (f"{row['path']} was edited since its last render" if kind == "render-edited"
             else f"gov no longer ships {row['path']}")
    return (f"# {title}\n\n"
            f"source {row.get('source')}\n"
            f"last gov commit {row.get('commit')}\n"
            f"vintage asked for {to_commit}\n\n"
            f"{body}")


def render_retired_edited_line(row: dict, mode: str, order_path: str | None) -> str:
    """The report line of a row the ordered arm kept (TOOL-dSafePassage-9 S4): the order's path
    under `order`, the mode that kept it under `keep`, so neither value leaves the row silent."""
    if mode == "keep":
        return (f"  kept, no order  [{row.get('role')}] {row['path']} · kept, no order "
                f"(install.retired-edits = keep)")
    return f"  ordered          [{row.get('role')}] {row['path']} · order {order_path}"


def render_hole_verdict(eid: str, hid: str, verdict: str, detail: str, why: str,
                        rolled: bool) -> str:
    """The one line `update` prints for a hole re-probed after its kit's render.

    DEPL-dRemeasuredRender-4 S2. Pure, so every verdict kind has an arm without a fixture run. The
    still-failing line keeps the spelling the early probe printed before DEPL-dRemeasuredRender-2,
    because that is the line operators already read as undischarged; `rolled` says the probe read
    the bytes a rollback restored, not the render's."""
    head = f"govkit update — HOLE {eid}: '{hid}'"
    after = "after the rollback restored the pre-render bytes" if rolled else "after the render"
    if verdict == "undischarged":
        return (f"{head} is undischarged (probe exit {detail}) — {why}" if not rolled else
                f"{head} is undischarged (probe exit {detail}) {after} — {why}")
    if verdict == "discharged":
        return f"{head} is discharged {after}; the early verdict does not stand"
    return (f"{head} re-probed {after} reads {verdict} ({detail}), so neither verdict is "
            f"confirmed — {why}")


def test_source_target(root: pathlib.Path, target: pathlib.Path) -> bool:
    """True where `target` resolves to `root`, the gov checkout running the verb: SOURCE MODE
    (TOOL-dSafePassage-8 S1). An adopter cannot reach it, since its target is never gov's own tree."""
    return pathlib.Path(root).resolve() == pathlib.Path(target).resolve()


def read_plan_destinations(root: pathlib.Path) -> dict[str, dict]:
    """TOOL-dSafePassage-21 S1. Each `write` destination `planned_writes` derives for gov's own deploy file
    and selection over gov's own tree `root`, keyed in plan order to the source receipt's `files` row
    for it, the first row per destination. The ONE derivation source mode's receipt writer and the
    step gate's `file` class both read. WRITES NOTHING; a plan with problems is a Refusal naming them."""
    root = pathlib.Path(root)
    r = Report()
    reg = load_registry(root)
    descs = read_descriptors(root, reg, r)
    deploy = load_deploy(root)
    plan = [] if r.problems else planned_writes(
        root, root, deploy, descs, resolve_selection(reg, descs, "default", [], deploy), r)
    if r.problems:
        raise Refusal("gov's plan over its own tree refuses: " + "; ".join(r.problems))
    out: dict[str, dict] = {}
    for pw in plan:
        # TOOL-dSafePassage-35 S1: the population `apply` lands, under its consumers' filter, so an
        # `order` pin row (`.gitattributes:<pattern>`) or a `side-effect` row never joins.
        if pw["kind"] == "write" and not pw["missing"]:
            out.setdefault(pw["dest"], {"path": pw["dest"], "kit": pw["kit"], "role": pw["role"],
                                        "source": pw["src"]})
    return out


def cmd_update(root: pathlib.Path, target: pathlib.Path, to_rev: str, write: bool,
               write_withdrawals: bool = False,
               kits: list[str] | None = None, accept_role_moves: bool = False,
               rollback: bool = False) -> int:
    """The verb. Its BODY is `_cmd_update`; see `cmd_apply` for why the split exists. One gov blob
    handle serves every receipt-row read the run makes, and the `finally` that releases the lock
    stops its process (TOOL-dQuietDisk-16 S3)."""
    batch = upgrade_steps.build_blob_batch(root)
    try:
        return _cmd_update(root, target, to_rev, write, write_withdrawals, kits, accept_role_moves,
                           rollback, batch=batch)
    finally:
        batch.remove_process()
        release_write_lock()


def _cmd_update(root: pathlib.Path, target: pathlib.Path, to_rev: str, write: bool,
                write_withdrawals: bool = False,
                kits: list[str] | None = None, accept_role_moves: bool = False,
                rollback: bool = False, *, batch=None) -> int:
    """Move an installed target forward to a newer gov commit. READ-ONLY unless `--write`.

    The default is read-only because this verb's failure mode is silent data loss in a repository the
    operator owns and gov does not, and the muscle-memory invocation must not be the destructive one.

    `rollback` (TOOL-dSafePassage-4) moves it BACK to an ancestor: `check_rollback_vintage` in
    `demand_forward_vintage`'s place, each later step's down before any file row moves, the
    ordinary write loop toward `--to`, and a stamp that keeps the `schema` the downs left.
    """
    if rollback and kits:
        raise Refusal("--rollback moves the whole receipt back, every kit and every step with it, so "
                      "it takes no --kits; run it unscoped")
    r = Report()
    reg = load_registry(root)
    descs = read_descriptors(root, reg, r)
    if r.problems:
        return r.emit()
    if test_source_target(root, target):
        # ---- TOOL-dSafePassage-8 S1. SOURCE MODE: gov's own tree, as the lander runs it at every
        # ---- landing. The receipt records gov's planned destinations and its steps and grades no
        # ---- row: gov's files are their own sources. No vintage: the merge it lands in is rewritten
        # ---- after the walk, so the `steps` list is the vintage, a step pending until listed applied.
        if rollback or kits:
            raise Refusal("on gov's own tree `update` walks every declared step in source mode, so it "
                          "takes no --kits and no --rollback")
        receipt_path = target / ".governance" / "install.json"
        prior = (json.loads(receipt_path.read_text(encoding="utf-8")) if receipt_path.is_file()
                 else None)
        if prior is not None and (not isinstance(prior, dict) or prior.get("mode") != "source"):
            raise Refusal(f"{receipt_path.as_posix()} is on gov's own tree and is not a source-mode "
                          f"receipt (\"mode\": \"source\"); refusing to walk over it")
        out = subprocess.run(["git", "-C", str(root), "rev-parse", "--verify", f"{to_rev}^{{commit}}"],
                             capture_output=True, text=True, encoding="utf-8")
        if out.returncode != 0:
            raise Refusal(f"--to '{to_rev}' does not resolve in this gov checkout")
        to_commit = out.stdout.strip()
        if not write:
            _src_pending = upgrade_steps.derive_pending_steps(root, prior or {}, to_commit)
            print(f"govkit update — source mode on gov's own tree · steps: {len(_src_pending)} pending")
            for _sw_row in _src_pending:
                print(f"govkit update —   would walk {_sw_row.id}")
            print("govkit update — read-only. NOTHING was written; re-run with --write to perform it.")
            return r.emit()
        # The write preconditions apply. No file row is claimed: source mode writes none, so the
        # dirty-path test, which guards a row write, has no population here.
        demand_writable_target(target, "update", None)
        deploy = load_deploy(target)
        _files = read_plan_destinations(root)
        receipt = {"schema": RECEIPT_SCHEMA, "mode": "source", "gov_source": ".",
                   "prefix": str(deploy.get("prefix") or "tools"), "kits": list(deploy.get("kits") or []),
                   "files": list(_files.values()), **derive_receipt_schema(prior)}
        _text = json.dumps(receipt, indent=2) + "\n"
        if prior is None or json.dumps(prior, indent=2) + "\n" != _text:
            receipt_path.parent.mkdir(parents=True, exist_ok=True)
            write_atomic(receipt_path, _text)
        print(f"govkit update — source mode on gov's own tree · {len(receipt['files'])} file row(s) "
              f"recorded, never graded · {to_commit[:8]}")
        _src_pending = upgrade_steps.derive_pending_steps(root, receipt, to_commit)
        _sw_walk = upgrade_steps.run_step_walk(root, target, receipt_path, receipt, _src_pending)
        print(f"govkit update — steps: {_sw_walk['pending']} pending · {_sw_walk['applied']} applied "
              f"· {_sw_walk['skipped']} skipped · stopped at {_sw_walk['stopped'] or 'none'}")
        if _sw_walk["stopped"]:
            r.fail(f"the upgrade-step walk stopped at {_sw_walk['stopped']} on gov's own tree: "
                   f"{_sw_walk['failure']}")
        _declared = upgrade_steps.read_steps(root, to_commit, None)
        for _miss in upgrade_steps.check_gov_first(receipt, _declared, target):
            r.fail(f"gov first: {_miss}")
        return r.emit()

    receipt_path = target / ".governance" / "install.json"
    if not receipt_path.is_file():
        raise Refusal(f"no receipt at {receipt_path.as_posix()} — `update` moves an install forward "
                      f"and there is no record of one here")
    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    schema = receipt.get("schema", 1)
    base_commit = receipt.get("gov_commit")

    out = subprocess.run(["git", "-C", str(root), "rev-parse", "--verify", f"{to_rev}^{{commit}}"],
                         capture_output=True, text=True)
    if out.returncode != 0:
        raise Refusal(f"--to '{to_rev}' does not resolve in this gov checkout")
    to_commit = out.stdout.strip()

    # DEPL-dGaugedVintage-10. The measurer's OWN currency, observed before anything is graded. It
    # WARNS rather than refuses: S3 concedes the probe cannot always run, and a guard that blocks a
    # disconnected operator is one they will route around. The observation is the point.
    _cur, _cur_detail = resolve_measurer_currency(root, to_commit)
    if _cur == "current":
        print(f"govkit update — measurer: this gov checkout IS the remote's advertised head "
              f"({_cur_detail[:8]})")
    elif _cur == "ahead":
        print(f"govkit update — measurer: ahead of the remote — {_cur_detail}. Nothing is missing "
              f"from this clone")
    elif _cur in ("behind", "diverged"):
        print(f"govkit update — measurer WARNING: {_cur} — {_cur_detail}. Every verdict below is "
              f"measured against these bytes, so fetch before trusting a green read")
    else:
        # NOT the word `current`: an arm elsewhere asserts that string appears nowhere in an
        # update run, and this repo's `absence-assertion-over-whole-file-text` gotcha is exactly
        # about a new message colliding with somebody else's absence assertion.
        print(f"govkit update — measurer: currency UNVERIFIED — {_cur_detail}. That is not the same "
              f"fact as being up to date")

    # DEPL-dGaugedVintage-9 S1. Defined ONCE and called from all three mutating branches, because
    # three copies of "what version did we just land" is three places for it to drift. Before this,
    # `version` was written by `apply` and `adopt` only and `update` never touched it, so a row
    # refreshed to new bytes kept the version it landed at — reproduced by aTetheredConvoy F6.
    def _resolve_ver_at(_row: dict) -> str:
        _d = descs.get(_row.get("kit") or "")
        return resolve_entry_version_at(root, _d[0], to_commit, batch=batch) if _d else _row.get("version", "")

    if base_commit:
        chk = subprocess.run(["git", "-C", str(root), "cat-file", "-e", f"{base_commit}^{{commit}}"],
                             capture_output=True)
        if chk.returncode != 0:
            raise Refusal(
                f"the receipt records gov commit {base_commit}, which does not resolve in this "
                f"checkout. REFUSING rather than treating the target as a fresh install: that "
                f"fallback classifies every file as missing and overwrites every local edit in a "
                f"repository gov does not own"
            )

    # ---- THE WRITE PRECONDITIONS (DEPL-dCarriedReceipt-12), in the build's declared order.
    # Steps 1 and 2 — mid-operation, unresolved index, dirty claimed paths, the lock — guard a
    # WRITE, so a read-only run does not pay them and does not create the lock file. Step 3,
    # the two vintage questions, runs on EVERY run: it grades the ARGUMENT rather than the
    # tree, it sits beside the two resolve-checks it completes, and a read-only preview of a
    # downgrade is a preview of something that will never be allowed to happen.
    if write:
        demand_writable_target(target, "update", receipt)
    # TOOL-dSafePassage-4 S2, S3. Under --rollback the ancestry test is reversed and the reverse
    # set is read here, so a refusal of it lands before any write; only this one refusal is lifted.
    _rb_rows: list = []
    if rollback:
        _rb_rows = upgrade_steps.derive_reverse_steps(root, receipt, to_commit)
        check_rollback_vintage(root, base_commit, to_commit, _rb_rows)
    else:
        demand_forward_vintage(root, base_commit, to_commit)
    demand_published_vintage(root, to_commit)

    claimed = receipt.get("kits") or []
    # ---- TOOL-dSafePassage-1 S4. SUCCESSION, read through the one reader. A claimed kit that is no
    # ---- longer a registry entry and carries a `[[retired]]` row is CARRIED to its successor — the
    # ---- claim and every row attributed to it move to that entry, whose descriptor classifies them
    # ---- below — or RELEASED when the successor is `none`, its rows routed to the `withdrawn` arm:
    # ---- a report and an outbox order, deleted only under `--write-withdrawals`. A claimed id with
    # ---- no succession row is `resolve_claim`'s refusal, before anything is written. A row whose
    # ---- kit an earlier release already dropped from the claim is carried or released the same way,
    # ---- so a released kit's rows never fall back into the verdict table as an unknown kit's.
    retired = upgrade_steps.read_retired(root, None, None)
    successors: dict[str, str] = {}
    for eid in claimed:
        _ret = upgrade_steps.resolve_claim(eid, descs, retired)
        if _ret is not None:
            successors[eid] = _ret.successor
    for _ret in retired:
        if _ret.id not in successors and any(w.get("kit") == _ret.id for w in receipt.get("files") or []):
            successors[_ret.id] = _ret.successor
    for _old, _new in successors.items():
        print(f"govkit update — retired {_old}: " + (
            f"claimed by its successor {_new}" if _new != "none" else
            "released, its successor is none, so each of its rows reads withdrawn"))
    released = {e for e, s in successors.items() if s == "none"}
    if successors:
        claimed = list(dict.fromkeys(successors.get(e, e) for e in claimed if e not in released))
        receipt["kits"] = claimed
        for _w in receipt.get("files") or []:
            if successors.get(_w.get("kit"), "none") != "none":
                _w["kit"] = successors[_w["kit"]]
    # ---- TOOL-aRoutedQuill-5 S4, owner F1: an entry that JOINED the registry's default set after
    # ---- this receipt's vintage is installed by `update`, as `apply --kits` would install it. The
    # ---- widening is the owner's, recorded in the registry; a `--kits`-scoped run gains nothing,
    # ---- because its scope is the operator's narrower statement. A gained entry whose `requires`
    # ---- this target cannot satisfy is named and left out, never pulled in after it.
    gained, _gained_why = ([], "") if kits else derive_default_gained(root, base_commit, to_commit,
                                                                      receipt, descs)
    # TOOL-dDeclaredLoop-73 S3, S4: the `requires` graded are each kit's AT `to_commit`, the bytes this
    # run installs, and a claimed kit whose requires that vintage cannot answer is refused, never read as
    # none. TOOL-dDeclaredLoop-79 S19: the one read feeds the gained prune too, so it grades the vintage
    # the refusal grades; a gained kit that vintage cannot answer is left out by name, never pulled in.
    _req_at, _unknown_at = read_requires_at(root, to_commit, list(claimed) + list(gained), batch=batch)
    _unknown_claimed = {k: why for k, why in _unknown_at.items() if k in claimed}
    if _unknown_claimed:
        raise Refusal("; ".join(f"'{k}' requires are unknown at {to_commit[:8]}: {why}"
                                for k, why in sorted(_unknown_claimed.items())))
    for _ge in [g for g in gained if g in _unknown_at]:
        gained.remove(_ge)
        print(f"govkit update — default-gained {_ge} NOT installed: its requires are unknown at "
              f"{to_commit[:8]}: {_unknown_at[_ge]}")
    while True:
        _unmet_g = derive_unsatisfied_requires(gained, _req_at, receipt)
        if not _unmet_g:
            break
        for _ge, _gd in _unmet_g:
            if _ge in gained:
                gained.remove(_ge)
                print(f"govkit update — default-gained {_ge} NOT installed: it requires '{_gd}', which "
                      f"this receipt does not claim and the default did not gain; `apply --kits` "
                      f"both is the route")
    # TOOL-dDeclaredLoop-57 S1: the CLAIMED kits' edges too, on every non-source run, before any
    # gain line prints and before anything is written, so a refused run reports no gain it never made.
    demand_claimed_requires(claimed, gained, _req_at, receipt, _gained_why)
    if _gained_why:
        print(f"govkit update — default-gained: none computed — {_gained_why}")
    for _ge in gained:
        print(f"govkit update — {'default-gained' if write else 'would gain'} {_ge}: the registry's "
              f"default set holds it at {to_commit[:8]} and did not at {str(base_commit)[:8]}")
    if gained and write:
        # THE RECEIPT CLAIMS THEM FROM HERE, so the landing below takes every declared destination as
        # an unclaimed source and the verify pass baselines them as touched. A failed run that rolls
        # them back leaves the claim and no rows, and the next run lands them as unclaimed sources.
        receipt["kits"] = list(claimed) + gained
        claimed = receipt["kits"]
        _deploy_w = add_deploy_kits(target, gained)
        if _deploy_w:
            upgrade_steps.write_staging_line(target, _deploy_w)  # S8: each index write journals first
            subprocess.run(["git", "-C", str(target), "add", "--", _deploy_w], capture_output=True)
            print(f"govkit update — default-gained: appended {', '.join(gained)} to {_deploy_w}'s kits")
    elif gained:
        claimed = list(claimed) + gained
    available = [e for e in all_kits(descs) if e not in claimed]

    # ---- THE PRECONDITIONS THIS UNIT ADDS (DEPL-dCarriedReceipt-7), steps 4 and 5 of the build's
    # ---- declared preamble order: after `-12`'s three and before any row is classified.
    # THE WHOLE LIST, unfiltered. A row with no `path` key is malformed and has always raised out of
    # the classification loop; filtering it out here would turn that into a silent drop, which is a
    # skip that looks like a pass — one row of a receipt quietly ungraded and nothing saying so.
    rows_all = receipt.get("files", [])

    # ---- S5b. THE SCOPE BINDS. `--kits` narrows the population to the named entries' rows; an
    # entry this receipt does not claim is a REFUSAL, because `update` moves an INSTALLED set
    # forward and widening it is `--add-kits` and an owner decision.
    if kits:
        _claimed = set(receipt.get("kits") or [])
        _unknown = sorted(k for k in kits if k not in _claimed)
        if _unknown:
            raise Refusal(
                "--kits names " + ", ".join(_unknown) + ", which this receipt does not claim. "
                "`update` moves an INSTALLED set forward; widening it is `--add-kits` and an owner "
                "decision. Refusing rather than silently classifying an entry the target never took")
        _want = set(kits)
        # ---- THE SCOPE CARRIES A SHARED VERSION MARKER, which NicoCares' scoped pull split on
        # ---- 2026-09-13. A kit the receipt claims that shares a marker with a kit in scope moves
        # ---- WITH it, closed transitively, and each one is named. It only ever adds a kit this
        # ---- receipt already claims, so it widens nothing the refusal above guards: splitting the
        # ---- pair is not a narrower pull, it is a tree whose parity leg reds on the first bar.
        _coupled = derive_marker_coupling(root, descs)
        _added: dict[str, str] = {}
        _todo = sorted(_want)
        while _todo:
            _via = _todo.pop()
            for _other in sorted(_coupled.get(_via, set())):
                if _other in _claimed and _other not in _want:
                    _want.add(_other)
                    _added[_other] = _via
                    _todo.append(_other)
        for _other in sorted(_added):
            print(f"govkit update — scope: {_other} moves with {_added[_other]}, because one ships a "
                  f"file carrying the other's version marker (`marker_carriers`); a pull moving only "
                  f"one lands a marker its own constant does not match")
        kits = list(kits) + sorted(_added)
        rows_all = [w for w in rows_all if str(w.get("kit") or "") in _want]
        print(f"govkit update — scope: --kits {', '.join(sorted(_want))} -> "
              f"{len(rows_all)} of {len(receipt.get('files') or [])} receipt row(s)")

    # ---- SCHEMA MIGRATION, and it runs before S9 because S9's third arm grades a field this fills.
    # A receipt written before schema 3 carries no `gov_oid` at all, so every engine row in one would
    # read as S9's half-populated pair. Fill it ONCE, from EVIDENCE — gov's own blob at the row's
    # recorded `commit` — and never from `sha256`, which hashes the bytes that landed and is not an
    # object name. SCOPED TO `schema < 3`, never `schema < RECEIPT_SCHEMA` (TOOL-dSafePassage-3 S4):
    # schema 3 is the one that introduced `gov_oid`, so a receipt at 3 or above is NEVER back-filled,
    # because such a row carrying `commit` and no `gov_oid` is exactly the corruption S9 exists to
    # catch, and filling it in is how a text-merged receipt gets laundered into a plausible one. Tied
    # to the constant, the pin moved with every schema bump and laundered every schema-3 receipt.
    # Scoped to LANDABLE_ROLES for S1's reason: those are the only rows whose destination holds a
    # whole-file gov blob. A `merged` row's gov bytes are a BLOCK inside a file the target owns and
    # an `attributes` row's are a block `lf_pins` composes — neither has a blob to name, and neither
    # gets one invented for it here.
    if schema < 3:
        for row in rows_all:
            if row.get("role", "engine") not in LANDABLE_ROLES or row.get("gov_oid"):
                continue
            if not (row.get("source") and row.get("commit")):
                continue
            was = blob_at(root, row["commit"], row["source"], batch=batch)
            if was is not None:
                row["gov_oid"] = blob_oid(was)

    # ---- S9. THE RECEIPT'S OWN INTEGRITY, over EVERY row, before any of them is classified.
    # `gov_oid` is a STORED field and this is what a stored field costs. `install.json` is committed,
    # `-11` rewrites `path`, `source`, `commit` and `gov_oid` together on a rename, and a TEXT merge
    # of that file can pair `commit` from one side with `gov_oid` from the other. A stale `gov_oid`
    # that happens to equal the target's live index blob reads the delta predicate FALSE and opens
    # the raw-write arm on a row carrying a local edit.
    # SCOPED BY FIELD PRESENCE, in three arms, plus ONE exemption by ROLE.
    for row in rows_all:
        # §8 F4, RATIFIED. A row whose `role` is `merged` is passed over BY ROLE, whatever `commit`
        # it carries: that commit names the vintage the BLOCK was taken from, `UPDATE_ROLE['merged']`
        # is its reader, and S9 has no whole-file gov blob to assert against. The arm reads `role`
        # rather than `evidence` deliberately — `role` is on every row `apply` and `adopt` write, so
        # it needs no later precondition to have run. Without it the FIRST update against any target
        # that ever applied a hash-comment merged rule refuses everything: measured on a `push-main`
        # receipt, whose merged row carries `commit`, `source` and `block_sha256` and NEITHER
        # identity — which is the exactly-one shape two arms below.
        if row.get("role") == "merged":
            continue
        has_commit, has_gov = bool(row.get("commit")), bool(row.get("gov_oid"))
        if not has_commit and not has_gov:
            # Nothing to compare, so this is not a failed integrity check. NOTE WHAT THIS ROW IS
            # NOT: it is not necessarily `-13` S7's `evidence: "unattributed"` state. Every row
            # `apply` writes through the `unlanded` channel carries neither field, and so does the
            # synthesized `attributes` row. What happens to it next is its ROLE's business, in the
            # classification loop, not this preamble's.
            continue
        if has_commit and has_gov:
            was = blob_at(root, row["commit"], row["source"], batch=batch) if row.get("source") else None
            now = blob_oid(was) if was is not None else None
            if now != row["gov_oid"]:
                raise Refusal(
                    f"receipt row '{row['path']}' records gov_oid {row['gov_oid']} for "
                    f"'{row.get('source')}' at {str(row.get('commit'))[:12]}, and gov's blob there "
                    f"is {now or '(no such blob)'}. REFUSING the whole run rather than classifying "
                    f"this row against an identity the file no longer earns: `gov_oid` is stored, "
                    f"and a stored identity that disagrees with its own evidence is how a "
                    f"text-merged receipt opens the raw-write arm on a locally edited file"
                )
            continue
        raise Refusal(
            f"receipt row '{row['path']}' carries "
            + ("`commit` and no `gov_oid`" if has_commit else "`gov_oid` and no `commit`")
            + ". The two are written together and are meaningless apart, so this pairing is the "
              "corruption shape a text merge of `install.json` produces — REFUSING the whole run "
              "rather than acting on half of it. "
              "A receipt below schema 3 has `gov_oid` filled from gov's blob at the row's own "
              "`commit` before this check, so a row that still lacks it either could not be "
              "upgraded — gov has no blob for that source at that commit — or was written at "
              "schema 3 or above and has since been split"
        )

    # ---- S4. A claimed path PRESENT IN THE WORKTREE and ABSENT FROM THE INDEX, over the same
    # ---- batched read S2 classifies from. Without this, the index read's own `absent` routes to
    # ---- `missing` and then to the write arm, which would overwrite whatever untracked file the
    # ---- operator has there. Evaluated HERE, in the preamble: it is a whole-run refusal and must
    # ---- not depend on which rows the loop has already reached.
    #
    # ---- SCOPED TO ROWS THE DISPATCH SENDS TO A WRITING ARM, by owner ruling (2026-08-26). The
    # ---- predicate was unqualified by role and this unit parked that: the raw-write hazard the
    # ---- paragraph above NAMES is reachable only from a writing disposition, so a `generated`,
    # ---- `project-owned`, `rendered` or `gate-leg` row whose destination happened to be present
    # ---- but untracked refused the ENTIRE run for a write that could never have happened — and
    # ---- the operator's only route back to green was `git add` on a file gov will never write.
    # ---- Nothing in this build's fixtures tripped it, so nothing would have warned first.
    # ----
    # ---- This is a NARROWING and it is worth being plain about what it gives up: an untracked file
    # ---- shadowing a non-writing row now passes unremarked, exactly as it did before `-7` landed.
    # ---- What it buys is that the refusal fires only where the hazard is, which is the difference
    # ---- between a guard and a tax.
    # ----
    # ---- DEPL-cMendedVintage-24 S3. THE SAME DECLARED SET AS THE DIRTY-PATH PRECONDITION, through
    # ---- the same derivation, because this predicate and that one were two spellings of one rule
    # ---- and only one of them was widened when `update` learned to write the pin block. Left narrow
    # ---- this would keep the two carve-outs pointing at each other across a row neither covers:
    # ---- `dirty_claimed_paths` hands the untracked case to THIS refusal by name, and the rollback's
    # ---- absent-entry arm unlinks a file the operator wrote.
    # ---- DEPL-cMendedVintage-26 S1. THE ROWS THIS GRADES ARE THE ROWS THE READ ABOVE COVERS.
    # ---- `-24` moved the membership test onto the declared set and left the comprehension walking
    # ---- the WHOLE receipt, while the read takes its path list from the `--kits`-narrowed
    # ---- `rows_all`. So `index_present` only ever held scoped paths, `not in index_present` was
    # ---- true for every out-of-scope writing row BY CONSTRUCTION, and a scoped `update` refused
    # ---- naming files the target has tracked all along -- sending the operator to `git add` a file
    # ---- that was already added. Measured at the commit boundary on a two-kit target: the parent
    # ---- exits 0 over the same tree and `-24`'s own commit exits 2 over two committed paths.
    # ----
    # ---- NARROWING IS THE CORRECT DIRECTION AND NOT MERELY THE CHEAP ONE. The classification loop
    # ---- below iterates `rows_all` too, so an out-of-scope row is never classified, never
    # ---- dispatched and never written. This refusal asks whether the WRITE ARM would clobber an
    # ---- untracked file, and the write arm cannot reach a row this list does not carry. Widening
    # ---- the read instead would pay a second chunked `ls-files` on every scoped run to refuse over
    # ---- a hazard that run cannot create, which is the tax the header above argues against.
    # ----
    # ---- WHAT IT GIVES UP, plainly: the `attributes` row carries the `(govkit)` attribution and so
    # ---- is in NO `--kits` scope, so a scoped run no longer refuses over an untracked file at that
    # ---- path. The same narrowing keeps the pin write out of that run, so the relaxation and the
    # ---- write arm move together; the dirty-path precondition, which grades the whole receipt,
    # ---- deliberately does NOT narrow with them.
    # ----
    # ---- `derive_graded_rows` IS STILL THE ONE DEFINITION: it is handed a receipt VIEW over the
    # ---- scoped rows, never a fourth membership test spelled inline.
    # ---- DEPL-cMendedVintage-28 S1. CONTAINMENT IS ASKED FIRST, over the SAME rows the shadow
    # ---- refusal below grades, and that order is the whole unit. A path that ESCAPES the target
    # ---- root is in no index BY CONSTRUCTION, so once `DEPL-cMendedVintage-24` widened the shadow
    # ---- population to every writing disposition the `attributes` row joined it, the shadow
    # ---- predicate matched an escaping path, and the run died here with a remedy the operator
    # ---- cannot run: `git add ../x` answers "outside repository". MEASURED rather than reasoned —
    # ---- the collision needs the escaping path to be PRESENT on disk, which is the shadow
    # ---- predicate's own `is_file()` term, and that is the withdrawal fixture's shape exactly.
    # ----
    # ---- TWO GUARDS, TWO QUESTIONS, AND ONLY ONE OF THEM IS ANSWERABLE HERE. An escaping path is a
    # ---- defect in the RECEIPT, which is committed, hand-editable and text-merged; an untracked
    # ---- shadow is a state of the operator's WORKTREE. A path outside the repository has no index
    # ---- membership to report, so the shadow predicate's inputs are undefined for it, which is why
    # ---- this is an ordering and not a preference.
    # ----
    # ---- THE POPULATION IS `derive_graded_rows`' AND NOT THE WHOLE RECEIPT. `DEPL-cMendedVintage-23`
    # ---- argued a receipt-wide preamble guard out on the ground that a row whose role is not
    # ---- landable may legitimately name a destination outside the target; that argument holds and
    # ---- is not overturned — it simply does not reach this set, whose members are the rows a
    # ---- writing disposition puts gov's bytes at, and one of those escaping is a defect by
    # ---- definition. Same derivation as the shadow refusal below, so the two cannot disagree about
    # ---- which rows they are talking about.
    # ----
    # ---- THE `where` NAMES THE ROW, in the spelling the helper's caller in the classification loop
    # ---- already uses, because the helper's own text blames a `prefix` in the target's descriptor
    # ---- and that is the wrong file for this caller.
    for _cw in derive_graded_rows({"files": rows_all}):
        _cwhere = f"the `{_cw.get('role', 'engine')}` row of the target's own receipt"
        demand_contained_dest(_cw["path"], _cwhere)
    index0, index_present = index_read(target, [w["path"] for w in rows_all])
    shadowed = sorted(w["path"] for w in derive_graded_rows({"files": rows_all})
                      if w["path"] not in index_present and (target / w["path"]).is_file())
    if shadowed:
        raise Refusal(
            "these receipt-claimed path(s) are present in the target's WORKTREE and absent from its "
            "INDEX: " + ", ".join(shadowed) + ". `update` reads ours from the index, so an untracked "
            "file there classifies as `missing` and the write arm would overwrite it with gov's "
            "bytes. REFUSING: track it (`git add`) if it is meant to be gov's, or move it aside if "
            "it is yours"
        )

    print(f"govkit update — {target.as_posix()}")
    print(f"govkit update — {base_commit[:8] if base_commit else '(none)'} -> {to_commit[:8]} · "
          f"receipt schema {schema} · {'WRITE' if write else 'read-only'}")

    # ---- DEPL-dCarriedReceipt-9 S3 + S7. The needle map, DERIVED from the receipt's own
    # ---- (source, path) pairs, and PRINTED before the first row is classified. A map that silently
    # ---- collapsed is indistinguishable from a target that genuinely relocated nothing, and that is
    # ---- the failure mode that would waste the most time. Neither number is written down anywhere:
    # ---- both come off the derivation, on this run, over this receipt.
    needles, carry_pairs, carry_dropped = derive_carry_map(
        [(w.get("source"), w.get("path")) for w in rows_all])
    # S3 (DEPL-dRetiredFork-1). AN EMPTY NEEDLE MAP REFUSES. A run with no needles reports every row
    # as unattributed, which is byte-for-byte what a run over a target that relocated nothing looks
    # like — and one of those is a broken derivation. The receipt has rows, so an empty map means the
    # lift failed, not that the target is tidy.
    # THE REFUSAL NEEDS A ROW THAT COULD HAVE LIFTED. An empty map is legitimate when every row is
    # a root-level file: those lift to the empty needle and are skipped by design, so "no needles"
    # there is the right answer and not a broken derivation. A first cut refused on emptiness alone
    # and broke 16 arms whose fixtures are exactly that shape.
    #
    # What is NOT legitimate is an empty map over rows that DO name a gov directory: the lift had
    # subjects and produced nothing, and that reads identically to a target that relocated nothing.
    _liftable = [w for w in rows_all
                 if "/" in str(w.get("source") or "") and "/" in str(w.get("path") or "")]
    if _liftable and not needles and not carry_dropped:
        raise Refusal(
            f"the carry needle map is EMPTY over {len(_liftable)} row(s) that name a gov directory, "
            f"and nothing was dropped as ambiguous either. The lift had subjects and produced no "
            f"needle, so every row would classify as unattributed — which is indistinguishable from "
            f"a target that relocated nothing. Refusing rather than reporting a verdict it did not "
            f"earn")
    for _gd, _dests in carry_dropped:
        # DEPL-dGaugedVintage-11 S1. Still dropped from the GLOBAL map, which can hold one
        # destination per gov directory and nothing else — but no longer silent for the rows
        # themselves: each is rewritten through `resolve_row_needles`, which overlays that row's own
        # `(source, path)` pair. The global map is a run-level summary; the rewrite is per row.
        print(f"govkit update — carry map DROPPED the ambiguous gov directory '{_gd}': this receipt "
              f"puts it at {', '.join(_dests)}, so it names no single destination and cannot be a "
              f"needle. Rows under it now resolve against their own destination instead "
              f"(DEPL-dGaugedVintage-11)")
        # S2 (DEPL-dRetiredFork-1). NAME THE ROWS, not only the directory. An operator reading
        # "dropped <prefix>/memory-tree" cannot tell which files that freezes; the answer is the rows
        # whose source sits under it, and this run already holds them.
        _frozen = sorted(str(w.get("path")) for w in rows_all
                         if str(w.get("source", "")).rsplit("/", 1)[0] == _gd)
        if _frozen:
            print(f"govkit update —   the {len(_frozen)} row(s) under it: "
                  + ", ".join(_frozen[:6]) + (", …" if len(_frozen) > 6 else ""))
    # S2. The DROPPED COUNT, printed at zero as well. A run that dropped nothing and a run whose
    # drop report never executed used to look identical, which is the green-by-absence shape.
    print(f"govkit update — carry map: {len(carry_pairs)} directory pair(s), "
          f"{len(needles)} needle(s), {len(carry_dropped)} fanned-out director(y|ies)")

    deploy = load_deploy(target)
    # ---- DEPL-aRepatriatedFork-13 S2, closing review round 1 M4. The declaration is read here as
    # ---- `apply` reads it, before any row is dispatched: an `engine` row the target has declared its
    # ---- own is refused below by name rather than three-way merged into the adopter's program.
    try:
        _owned_refusals = derive_owned_engine_refusals(
            rows_all, resolve_owned_rows(root, target, deploy, descs))
    except Refusal as e:
        r.fail(str(e))
        return r.emit()

    # ---- DEPL-dCarriedReceipt-11 S1 + S3. GOV'S OWN RENAMES, once per run, and the resolver that
    # ---- turns one into a destination. PRINTED before the first row is classified, for the reason
    # ---- the carry map above is: a run that silently found nothing is indistinguishable from a gov
    # ---- that renamed nothing, and the difference is whether an adopter's files are about to move.
    renames = derive_rename_map(root, base_commit, to_commit)
    print(f"govkit update — rename map: {len(renames)} gov source(s) moved between these two "
          f"vintages, at >= {RENAME_SIMILARITY_PERCENT}% similarity")
    rename_dests: dict[str, dict[str, list[str]]] = {}

    def resolve_rename_dests(eid: str) -> None:
        """Resolve ONE kit's source-to-destination map into `rename_dests`, idempotently.

        DEPL-dSealedTally-2. Extracted so the eager loop below and `resolve_renamed`'s own guard
        call ONE implementation. The body is what `resolve_renamed` used to inline.
        """
        if eid in rename_dests or eid not in descs:
            return
        _d, _p = descs[eid]
        _res = resolve_entry(root, _d, target_context(target, deploy, eid, _d))
        _by_src: dict[str, list[str]] = {}
        for _dest, _w in _res["writes"].items():
            if _w.get("src"):
                _by_src.setdefault(_w["src"], []).append(_dest)
        for _u in _res["unlanded"]:
            if _u.get("src"):
                _by_src.setdefault(_u["src"], []).append(_u["dest"])
        rename_dests[eid] = {k: sorted(set(v)) for k, v in _by_src.items()}

    # DEPL-dSealedTally-2. EAGERLY, before the walk, over the same population the unclaimed-source
    # landing iterates. The fill used to live inside `resolve_renamed`, which is reached only from
    # the `classify_row` call at 6091 and only on the rename branch -- so a kit whose rows all take
    # one of the SEVEN `continue`s above that call (6004, 6015, 6018, 6022, 6041, 6065, 6089) left
    # `rename_dests[eid]` empty, the landing's `_decided` set was empty for that kit, and its rename
    # DESTINATION was landed as a new source. Two copies of one gov file, in a tree gov does not own.
    #
    # WRAPPED, and that is not defensive habit. Before this hoist `resolve_entry` ran only for kits
    # that HAVE a rename and are in `descs`; running it for every kit moves any Refusal it raises
    # onto a path that previously never reached it, so an unresolvable descriptor would abort a run
    # that used to skip it. The landing block below makes the same call under the same `except`.
    for _eid_pre in (kits or claimed):
        try:
            resolve_rename_dests(_eid_pre)
        except Refusal:
            continue

    def resolve_renamed(row: dict) -> tuple[str, str] | None:
        """gov's new source for this row, and the ONE destination the descriptor puts it at.

        S3: the destination is RECOMPUTED through `resolve_entry`, never derived by string-editing
        the old one. A rename that crosses a rule boundary changes the descriptor's answer — gov's
        own fixture moves a file from a `**` engine pool into a rule with an explicit `to` — and a
        string edit would land it where the descriptor does not declare it. `resolve_entry` is the
        answer `apply` uses, and DEPL-dCarriedReceipt-1 exists because this file already paid once
        for a second spelling of it.

        DROPS LOUDLY, in the shape DEPL-dCarriedReceipt-9's carry map drops an ambiguous directory.
        Every `return None` here degrades the row to `withdrawn`, which after S8 deletes nothing —
        so the cost of dropping is a report, and the cost of guessing is a file in the wrong place.
        Both `writes` and `unlanded` are searched: a `rendered` or `forked` source is never written
        by this verb, but its row still gets a verdict, and a role's disposition decides what happens
        NEXT rather than whether the row moved.

        WHAT IT DOES NOT ANSWER, because a structural check reads as a semantic one to everybody
        who did not write it: it resolves the descriptor as it stands in THIS CHECKOUT, not as it
        stood at `to_commit`. That is the same approximation `apply` makes — `read_descriptors`
        reads the working tree — and it fails in the safe direction here: a new source this
        checkout's descriptor does not claim resolves to nothing, the row degrades to `withdrawn`,
        and after S8 a `withdrawn` row is a report and an order rather than a deletion.
        """
        old, eid = row.get("source"), row.get("kit")
        new = renames.get(old or "")
        if not new:
            return None
        if eid not in descs:
            print(f"  rename NOT taken  {row['path']}: gov moved '{old}' to '{new}', and this row "
                  f"names kit '{eid}', which no registry entry claims")
            return None
        resolve_rename_dests(eid)
        dests = rename_dests[eid].get(new) or []
        if len(dests) != 1:
            print(f"  rename NOT taken  {row['path']}: gov moved '{old}' to '{new}', which kit "
                  f"'{eid}' now resolves to "
                  + (f"{len(dests)} destinations ({', '.join(dests)}) — one row cannot move to "
                     f"several, and picking one would be a guess"
                     if dests else "no destination at all: it has left this kit's claimed surface, "
                                   "which from this receipt's side is a withdrawal and not a move"))
            return None
        return new, dests[0]

    tally: dict[str, int] = {}
    acted: list[dict] = []
    # DEPL-cMendedVintage-10 S1. WHAT THE WRITE PHASE NEEDS, collected here because the recomputation
    # happens here and nowhere else: `(receipt row, open marker, close marker, block text, patterns)`
    # for a row reading `pins-moved`, or None. It replaces `-2`'s `pins_order`, which carried the
    # block text alone because an order only ever printed it.
    pins_write: tuple[dict, str, str, str, list[str]] | None = None
    # DEPL-cMendedVintage-17 S1/S2. THE OTHER HALF OF THE SAME QUESTION: the receipt row whose pin
    # set has been WITHDRAWN, or None. Two names rather than a flag on one, because the two states
    # have opposite remedies — one rewrites the block, one deletes it — and a single carrier read by
    # a `len(...) == 0` test is the ambiguity this unit exists to remove, re-introduced one layer
    # down. They are mutually exclusive by construction: one `attributes` row, one arm, one exit.
    pins_drop: dict | None = None
    # DEPL-cMendedVintage-23 S2. THE ONE JOIN, carried. This row's path was joined onto the target
    # root THREE times in this verb — once to classify, once to rewrite, once to withdraw — and two
    # of the three were unguarded. The duplication was the defect's carrier rather than an
    # incidental untidiness: a containment check added at one join says nothing about the other two.
    # The classification arm below grades the path and joins it exactly once, here; both write sites
    # read this name. Non-None whenever `pins_write` or `pins_drop` is, because all three are set in
    # that one arm below the one guard.
    pins_path: pathlib.Path | None = None
    # DEPL-cMendedVintage-19 S1. THE RE-RESOLUTION'S MEMO, one entry per kit, because un-gating it
    # below moves the call from "once per row of a schema-1 receipt" to "once per row of every
    # receipt". The resolution depends on the kit and on nothing else in the row, and a target with
    # ninety rows across a dozen kits would otherwise pay ninety glob expansions for twelve answers.
    # ---- HOLD REGION BEGIN (DEPL-aHalvedInstall-5). Every row refusal from here to the END marker
    # ---- DECIDES whether it holds its kit back, and a selftest arm grades that every one did: it
    # ---- calls `_add_held`, sits in a span whose hold is generic (the write loop's problem count, the
    # ---- landing loop's decision after it), or says `# hold-exempt:` and why it splits no kit.
    # ---- Round 1 of this build's closing review found two channels unit 4 had not routed (H1).
    # NOT `_held`: the lf-pin block below binds that name to a string, and the collision crashed
    # `update` at every target with an `attributes` row (found by the whole govkit selftest).
    _held_kits: dict[str, list[str]] = {}

    def _add_held(kit, path) -> None:
        if kit:
            _held_kits.setdefault(str(kit), []).append(str(path))

    _role_res: dict[str, dict] = {}
    _head_commit = git(root, "rev-parse", "HEAD").strip()
    for row in rows_all:
        role = row.get("role", "engine")
        how = UPDATE_ROLE.get(role)
        if how is None:
            r.fail(f"receipt row '{row['path']}' carries role '{role}', which has no row in the "
                   f"update dispatch — refusing rather than classifying it from an absent field")
            _add_held(row.get("kit"), row["path"])
            continue
        # Closing review round 1 M4. Never dispatched, so it reaches no write, no rename, no role
        # move and no `acted` entry; the refusal withholds the re-stamp until `adopt` agrees.
        if row["path"] in _owned_refusals:
            r.fail(_owned_refusals[row["path"]])
            _add_held(row.get("kit"), row["path"])
            continue
        # DEPL-aRepatriatedFork-13 S2. ABOVE the re-resolution, deliberately: gov's descriptor
        # resolves this path as `engine`, and the role-move branch below would stand the row back as
        # `role-moved`. The role is the TARGET's declaration, which no descriptor can move.
        if how == "contract":
            tally[role] = tally.get(role, 0) + 1
            print(f"  {role:<18} [{role:<13}] {row['path']}")
            continue

        # DEPL-cMendedVintage-19 S1. THE RE-RESOLUTION RUNS AT EVERY SCHEMA. It used to be gated on
        # `schema < 2`, so a schema-3 row whose descriptor had since moved its destination to
        # another role kept the RECORDED role and took that role's whole disposition — which for a
        # row recorded `engine` against a rule now declaring `project-owned` means the full verdict
        # table runs against a rule that supplies no bytes, and the adopter's own copy is graded
        # `missing` and restored. The role a row landed under is a fact about the past; what gov
        # claims about that destination NOW is a fact about this run, and only the second one can
        # decide what this run may do.
        if row.get("kit") in descs:
            if row["kit"] not in _role_res:
                # TOOL-dSafePassage-65 S3. A `--to` other than the checkout's HEAD (a rollback, a
                # fetched tip) resolves each role from the descriptor and pool AT `--to`, the vintage
                # whose bytes this run moves to; a kit gained after it resolves as the working tree does.
                d, dpath = descs[row["kit"]]
                d_at = (read_descriptor_at(root, to_commit, dpath, batch=batch)
                        if to_commit != _head_commit else None)
                at = to_commit if d_at is not None else None
                d = d_at if d_at is not None else d
                _role_res[row["kit"]] = resolve_entry(
                    root, d, target_context(target, deploy, row["kit"], d), at=at)
            res = _role_res[row["kit"]]
            w = res["writes"].get(row["path"])
            now = w["role"] if w else next(
                (u["role"] for u in res["unlanded"] if u["dest"] == row["path"]), None)
            # TOOL-dSafePassage-64 S1. `retired-edited` IS NO DESCRIPTOR'S ROLE: the write loop sets
            # it because gov held no blob at the row's source, so once gov ships the path again the
            # state's one premise is false and the row takes back the role gov now declares, in this
            # run and with no flag. Its `commit`, `source` and `gov_oid` stay, so the verdict grid
            # grades it from the vintage it landed at (`patched` keeps the edit, a moved gov side
            # reaches the three-way). Never into a kit-writing disposition, whose regenerate would
            # write over the edit with no conflict (DEPL-cMendedVintage-27 S1).
            if (role == "retired-edited" and now
                    and UPDATE_ROLE.get(now) not in KIT_WRITING_DISPOSITIONS):
                row["role"] = role = now
                how = UPDATE_ROLE.get(now)
            if now and now != role:
                # S3. TWO BRANCHES, NEVER ONE WIDENED. A schema-1 receipt's ROLE is untrusted for a
                # different reason: unit 1 measured that such a receipt stamps `engine` on a file
                # its descriptor declares project-owned, so NEITHER answer may be acted on and
                # refusing the row is still the correct handling. Merging the two would demote that
                # refusal into a report and let the run act on a role the receipt is known to get
                # wrong. From schema 2 the recorded role is trustworthy, both answers are, and they
                # describe two different vintages — which is a transition, not a corruption.
                if schema < 2:
                    r.fail(f"row '{row['path']}' is recorded as '{role}' and its descriptor now "
                           f"resolves it as '{now}' — refusing this row rather than acting on a "
                           f"role a schema-1 receipt cannot be trusted about")
                    _add_held(row.get("kit"), row["path"])
                    continue
                # DEPL-cMendedVintage-27 S1. STANDING BACK ONLY PROTECTS BYTES NOTHING ELSE IN THIS
                # RUN TOUCHES, and whether anything does is a property of the NEW role's own
                # machinery rather than of the transition. `project-owned` and `generated` map to
                # `skip`, so the file really is left alone; `rendered` maps to `adopter`, whose
                # declared `[[regenerate]]` argv rewrites that same destination later in this run
                # under the kit's authority. Skipping the row there does not save the operator's
                # edit — it only removes gov's half of the run, the half that reconciles the edit and
                # REFUSES when it cannot, so the edit is destroyed with no conflict, no order and no
                # line naming it. Read off `UPDATE_ROLE` rather than written over role NAMES: a
                # second role routed to the same argv would otherwise silently not follow, and a role
                # whose disposition is `skip` would fall through and get gov's bytes put back at a
                # destination gov's own rule says it never supplies.
                # Closing review round 1 M2: ONLY a move whose new disposition writes nothing in this
                # run. A move into `rendered` is written by the kit's own regenerate later in this
                # run, so taking the flag there skipped the reconcile below and the edit was lost.
                if (write and accept_role_moves
                        and UPDATE_ROLE.get(now) not in KIT_WRITING_DISPOSITIONS):
                    # DEPL-aRepatriatedFork-17 S6. THE MOVE IS RESOLVED WHERE IT IS REPORTED, and
                    # NO BYTE MOVES in this run: `apply` was the named remedy and it writes every
                    # engine destination raw. A move INTO a writing disposition takes `adopt`'s own
                    # attribution walk, so the next run grades it through the verdict table from a
                    # vintage the bytes really descend from, or skips it as `unattributed`.
                    _moved_from = role
                    row["role"] = now
                    if UPDATE_ROLE.get(now) in WRITING_DISPOSITIONS:
                        _src6 = (w or {}).get("src") or row.get("source")
                        _ent6 = index0.get(row["path"])
                        _ours6 = index_blob(target, _ent6[1]) if _ent6 else None
                        _hit6 = (derive_attribution(root, _src6, _ours6, to_commit, needles, batch=batch)
                                 if (_src6 and _ours6 is not None) else None)
                        if _src6:
                            row["source"] = _src6
                        for _k6 in ("commit", "gov_oid", "carry"):
                            row.pop(_k6, None)
                        if _ent6:
                            row["oid"] = _ent6[1]
                            _dp6 = target / row["path"]
                            row["sha256"] = _sha(_dp6.read_bytes() if _dp6.is_file() else _ours6)
                        if _hit6 is None:
                            row["evidence"] = "unattributed"
                        else:
                            row["commit"], row["gov_oid"], row["carry"] = _hit6
                            row["evidence"] = "vintage-match"
                        row.pop("written", None)
                        row.pop("why", None)
                    tally["role-recorded"] = tally.get("role-recorded", 0) + 1
                    print(f"  {'role-recorded':<18} [{_moved_from:<13}] -> {now:<13} "
                          + (f"evidence {row['evidence']} " if row.get("evidence") else "")
                          + row["path"])
                    continue
                if UPDATE_ROLE.get(now) not in KIT_WRITING_DISPOSITIONS:
                    # S2. A DESCRIPTOR TRANSITION IS NOT A BYTE QUESTION. Nothing is written for this
                    # row, it is not counted as a change, and it never reaches `acted` — so no
                    # snapshot entry, no rollback field and no re-stamp of its role. The role stays
                    # as recorded until the operator's next `apply` re-records it, which is the verb
                    # that owns a role change. The path is the line's LAST field, because the row
                    # shape is parsed by name elsewhere and a trailing clause there has broken a
                    # reader before.
                    tally["role-moved"] = tally.get("role-moved", 0) + 1
                    print(f"  {'role-moved':<18} [{role:<13}] -> {now:<13} {row['path']}")
                    continue
                # S2/S3. IT FALLS THROUGH ON THE ROLE IT LANDED UNDER, and the move is said ONCE, on
                # a note rather than on a row. Routing it to the NEW role's disposition would lose
                # the conflict just as surely — the write loop caps `adopter` at report, so
                # `diverged` and `stale` become `re-rendered` and nothing is written or named — and
                # the recorded role is also the one whose inputs still resolve, since the row's
                # `commit`, `source` and `gov_oid` are what the three-way reads. A second ROW line
                # here would shadow the row's own verdict for every reader keying on the path
                # suffix, which is how `read_verdict` and the suite arm beside it read a run.
                r.note(f"row '{row['path']}' landed under role '{role}' and gov's descriptor now "
                       f"declares that destination '{now}', whose own machinery writes it in this "
                       f"run — so it is reconciled as '{role}', the role it landed under, rather "
                       f"than stood back from. `--accept-role-moves` does not take this move, "
                       f"because this run writes that destination either way")

        if how == "block":
            # The block's own hash, not the file's. `check` owns the drift verdict; `update` reports
            # whether gov's block MOVED, and never merges: a gov-owned region has an owner.
            src2 = row.get("source")
            theirs2 = blob_at(root, to_commit, src2, batch=batch) if src2 else None
            base2 = (blob_at(root, row.get("commit"), src2, batch=batch)
                     if (src2 and row.get("commit")) else None)
            v = "current" if _sha(theirs2) == _sha(base2) else "block-moved"
            tally[v] = tally.get(v, 0) + 1
            print(f"  {v:<18} [{role:<13}] {row['path']}")
            continue
        if how in ("skip",):
            tally[role + ":skipped"] = tally.get(role + ":skipped", 0) + 1
            continue
        if how == "refuse":
            r.fail(f"row '{row['path']}' has role '{role}', which no unit has taught `update` to "
                   f"move yet — refusing by name rather than guessing")
            _add_held(row.get("kit"), row["path"])
            continue

        # DEPL-dCarriedReceipt-2 S3. REPORT, never refuse: these roles have no writer yet, but a
        # role without a writer is not a reason to strand the whole receipt. `r.fail` here set
        # `r.problems`, which permanently skips the re-stamp at the end of this function, so one
        # such row froze a target's `gov_commit` forever.
        if how == "report":
            tally[role + ":reported"] = tally.get(role + ":reported", 0) + 1
            # DEPL-dCarriedReceipt-10 S4. `direction` is an OPTIONAL TRAILING FIELD on the one
            # printed row, never a second line and never a second row — the `report` disposition's
            # shape is `-2`'s and is not re-specified here. READ WITH `.get`, deliberately: `how` is
            # resolved from the RECEIPT's role a few lines above, so this printer meets rows this
            # unit never wrote — one stamped before the role existed, one whose descriptor has since
            # changed its keys — and `row["direction"]` would raise `KeyError` on exactly those,
            # turning the report disposition into a traceback on the one path that exists to avoid
            # acting. The missing-key refusal is selfcheck arm 3c's, and it fires on DESCRIPTORS.
            _dir = row.get("direction")
            print(f"  {'report':<18} [{role:<13}] {row['path']}"
                  + (f" · direction {_dir}" if _dir else ""))
            continue

        # DEPL-dCarriedReceipt-2 S2. The pins row is SYNTHESIZED by `apply`, not shipped by a kit,
        # so it has no gov blob and `classify_row` has nothing to compare. Recompute what `apply`
        # would write now, and compare it against the block the target actually holds. This arm still
        # never merges, and it still writes NOTHING: DEPL-cMendedVintage-10 moved the write to the
        # write phase, where `--write` has already been tested. A write here would put bytes on disk
        # during a read-only preview, which is the one thing this verb's default exists to prevent.
        if how == "pins":
            # DEPL-cMendedVintage-23 S1. GRADED FIRST, above every line that reads or joins, and
            # above the empty-pin exit two branches down. `row["path"]` comes off the target's own
            # committed, hand-editable, text-merged receipt, and this verb joins it onto the target
            # root and WRITES there. With `../../evil` in that field `find_block` finds no marker
            # pair, the verdict reads `pins-moved`, and `write_block` creates a file outside the
            # repository the operator named, at exit 0. The rollback for this exact row already
            # calls this helper, so the engine guarded the undo of a write it did not guard.
            #
            # HERE AND NOT AT THE JOIN. The withdrawal branch sets its carrier and `continue`s
            # ABOVE the join, so a guard written where the join sits — the obvious placement —
            # covers the rewrite and misses the withdrawal entirely. And not in the receipt-wide
            # preamble either: a rule whose role is not landable takes a receipt row whose
            # destination legitimately sits outside the target, so grading every row would refuse an
            # adopter whose configuration is correct. The `pins` disposition is the narrowest scope
            # that holds the whole defect.
            #
            # DEPL-cMendedVintage-28. THE PREAMBLE NOW GRADES CONTAINMENT TOO, and the paragraph
            # above is corrected rather than deleted because its reasoning is still right: what the
            # preamble grades is the WRITING population and not every row, so the adopter it worried
            # about is still not refused. That guard is the one an escaping path meets first, and it
            # exists because the untracked-shadow refusal was answering ahead of this one and
            # sending the operator to `git add` a path git calls outside the repository. This call
            # stays: it is the narrowest scope, it is the one that survives a `--kits` narrowing of
            # the preamble's own list, and a guard removed because another one covers it today is
            # how the next reordering reopens the hole.
            #
            # BEFORE THE CLASSIFICATION READ, not merely before the write, and on the read-only
            # preview as well. The read below is what DECIDES whether a write happens; a guard that
            # lets the decision be computed from bytes in another tree and only stops the
            # consequence is placed one step too late, and the preview an operator approves would
            # still report a confident verdict about a file gov was never pointed at.
            #
            # THE `where` NAMES THE RECEIPT. The helper's own refusal text ends by blaming a
            # `prefix` in the target's deploy.toml, which is false for this caller; this argument is
            # the part that sends the operator to the file actually carrying the value.
            demand_contained_dest(row["path"], "the `attributes` row of the target's own receipt")
            pins_path = target / row["path"]
            _pins = lf_pins(descs, [e for e in claimed if e in descs],
                            lambda e, dd: target_context(target, deploy, e, dd))
            # DEPL-cMendedVintage-17 S1/S2. THE EMPTY PIN SET LEAVES HERE, above every line that
            # builds a marker, and that placement IS the gate rather than a tidy early return.
            # `-10` put a WRITE under `pins-moved`, and BASE fell through to it with
            # `("", "", "")`: `find_block`'s marker test compares a line against the empty string,
            # so every blank line in the target's file is an open marker AND a close marker.
            # MEASURED on this unit's fixture, because the spec's first table reasoned it wrong in
            # two of three rows. A `.gitattributes` any writer here produced ends in a newline, so
            # `split("\n")` always yields a trailing empty field and every such file already holds
            # one blank line. With that one alone the splice replaces an empty line with an empty
            # line — the bytes do not move, the run exits 0, and the receipt row is rewritten to
            # `mode: spliced`, `patterns: []` and the sha256 of the empty string while gov's real
            # block sits on disk claimed by nothing. With one more blank line anywhere, the marker
            # test finds two pairs and the run dies mid-write with the "expected exactly one marker
            # pair" Refusal, after the snapshot and before the re-stamp.
            #
            # GATED ON THE PIN SET, never on the verdict word. `pins_write` is assigned below this
            # exit and `lf_pin_block` over a non-empty list always emits both markers, so renaming
            # the verdict cannot reopen the empty-marker call.
            if not _pins:
                v = "pins-withdrawn"
                tally[v] = tally.get(v, 0) + 1
                print(f"  {v:<18} [{role:<13}] {row['path']}")
                if not write:
                    # REMOVED, not rewritten. `pins-moved` promises `--write` will fix the block;
                    # of a withdrawal that sentence is false, and an operator told a rewrite is
                    # coming when a deletion is has been told the wrong thing by a correct tool.
                    print(f"govkit update — no kit this receipt claims declares an lf_pin any "
                          f"more, so gov's block in {row['path']} would be REMOVED rather than "
                          f"rewritten and its receipt row dropped with it: "
                          f"{len(row.get('patterns') or [])} pin(s) go away")
                pins_drop = row
                continue
            _om, _cm, _text = lf_pin_block(_pins)
            _cur = pins_path.read_text(encoding="utf-8", errors="replace") \
                if pins_path.is_file() else ""
            # LINE indices, inclusive of both markers -- not character offsets. Slicing the string
            # with them silently produced a prefix that never matched, so the `current` arm could
            # not fire and every target read `pins-moved` forever. Caught by observing the arm on a
            # target whose block was known to be correct.
            _span = find_block(_cur, _om, _cm)
            _held = "\n".join(
                _cur.split("\n")[_span[0]:_span[1] + 1]) if _span else None
            v = "current" if (_held is not None and _held.strip() == _text.strip()) else "pins-moved"
            tally[v] = tally.get(v, 0) + 1
            print(f"  {v:<18} [{role:<13}] {row['path']}")
            if v == "pins-moved":
                pins_write = (row, _om, _cm, _text, [p for p, _c, _w in _pins])
            continue

        # DEPL-dCarriedReceipt-13 S7. A BOOTSTRAPPED row that matched no gov vintage has no base,
        # and every writing disposition needs one — so it is printed, counted and skipped HERE:
        # after `how` resolves, before the verdict table it would otherwise feed. Written in
        # neither direction until an operator supplies a base with
        # `adopt --re-adopt --pin <path>=<rev> --write` (D14: the bare `--pin` form always refuses,
        # because such a row exists only in a receipt and adopt refuses over one).
        #
        # SCOPED TWO WAYS, and both halves are load-bearing rather than defensive. The predicate is
        # `evidence == "unattributed"` and NEVER field-absence: every row `apply` writes through the
        # unlanded channel carries neither `commit` nor `gov_oid`, and so does the synthesized
        # `attributes` row, so a field-absence reading would swallow all of them ahead of the
        # dispatch and silently delete four dispositions that exist for exactly those roles. And it
        # is scoped to `table`, the ONLY disposition that can put bytes on disk: `seed` still
        # reaches its reseed override and `attributes` still reaches `-2`'s pins arm, each of which
        # reports against a `base` of `None` rather than needing one. AC14 grades both halves.
        # THE ROW SHAPE IS `-2`'s AND ENDS AT THE PATH. The remedy sentence goes in the tally line
        # below, once, rather than onto every row: the printed row is PARSED by name elsewhere —
        # `-7`'s AC9 arm reads the verdict off a line whose last field is the path — and a trailing
        # clause here made that arm read "(no row)" for a row this branch had just printed.
        # TOOL-dSafePassage-1 S4. A RELEASED kit's row reads `withdrawn` without the classifier: gov
        # retired the kit with no successor, so no vintage of it is gov's to land, and the existing
        # arm is the disposition — under `--write` a report and an outbox order, a deletion only under
        # `--write-withdrawals`; a role `update` never writes is reported only, as every row is.
        if row.get("kit") in released:
            tally["withdrawn"] = tally.get("withdrawn", 0) + 1
            print(f"  {'withdrawn':<18} [{role:<13}] {row['path']}")
            acted.append({"row": row, "c": {"verdict": "withdrawn", "renamed_to": None},
                          "verdict": "withdrawn", "how": how})
            continue

        if how == "table" and row.get("evidence") == "unattributed":
            tally["unattributed"] = tally.get("unattributed", 0) + 1
            print(f"  {'unattributed':<18} [{role:<13}] {row['path']}")
            continue

        # PLAY-dOrderedCharter-31 S9. A `seed` row whose kit is still an entry and whose destination the
        # role re-resolution above finds no rule for is read with gov's side absent, so an edited copy
        # reads `retired-edited` and an unedited one `withdrawn`, as TOOL-dSafePassage-9 rules for a
        # retired seed row, while gov still ships the bytes at its `source` for another kit. What it does
        # not see: a seed row whose recorded path an answer has since moved also finds no rule.
        seed_gone = role == "seed" and row.get("kit") in descs and now is None
        c = classify_row(root, target, row, to_commit, index0, needles, resolve_renamed, gov_absent=seed_gone,
                         batch=batch)

        # DEPL-aRepatriatedFork-17 S4. LONE-CR LOSS IS A FINDING. Counted against gov's blob at the
        # row's own `commit`, on the target's worktree copy. Not a ROW line: this is a second line
        # about a path whose verdict line is parsed by its trailing path, so it ends in the counts.
        if how == "table" and c["base"] is not None and (target / row["path"]).is_file():
            _g_cr = measure_lone_cr(c["base"])
            _t_cr = measure_lone_cr((target / row["path"]).read_bytes())
            if _t_cr < _g_cr:
                _lcr = (f"lone-CR {row['path']}: gov holds {_g_cr} lone CR byte(s) at "
                        f"{str(row.get('commit'))[:8]}, the target copy holds {_t_cr} · gov {_g_cr} "
                        f"· target {_t_cr}")
                if write:
                    # hold-exempt: the row still lands with the rest of its kit, so the kit is not
                    # split; the finding names a loss, and withholding the re-stamp surfaces it.
                    r.fail(_lcr + " — a write over a copy that lost them makes the loss permanent")
                else:
                    print(f"govkit update — {_lcr}")

        # DEPL-dCarriedReceipt-9 S2. `carry` is OUTPUT. It was recomputed from the blobs one line
        # above and is written back for REPORTING; a stale one left by an older run is DROPPED
        # rather than believed, so the field can never be a claim about bytes that have moved since.
        # No branch in either verb reads it back — asserted over this file's SOURCE by an arm,
        # because "nobody will read it" is a discipline and this is a gate.
        if c["carry"]:
            row["carry"] = c["carry"]
        else:
            row.pop("carry", None)

        v = c["verdict"]
        if how == "seed" or how == "report-reseed":
            if c["t_state"] == "differs":
                v = "reseed-available"
            elif v not in SEED_KEPT_VERDICTS:
                # DEPL-dCarriedReceipt-11 S0c. `renamed` IS EXEMPT FROM THIS OVERRIDE, beside
                # `missing`, and the exemption is the sharpest thing in that unit. This line rewrites
                # any surviving verdict on a seed row to `current`/`patched` — which for a row whose
                # gov SOURCE gov renamed means printing `current` over a source that no longer
                # exists. Measured at 9ddcc5c9 on this unit's own fixture: the seed row read
                # `t_state = "absent"`, gridded to `withdrawn`, and came out of this line as
                # `current` while the file behind it had moved. That is a silent-green of exactly
                # the kind the comment at the reported-only branch below records an incident for.
                v = "current" if c["o_state"] == "equal" else "patched"
        # TOOL-dSafePassage-9 S5. AN EDITED RENDER IS HELD, never capped at `re-rendered`: the kit's
        # regenerate would run over the edit, so the whole kit is held back and the row ordered.
        if how == "adopter" and check_render_edited(target, row):
            v = "render-edited"
            _add_held(row.get("kit"), row["path"])
        if how == "adopter" and v in ("diverged", "stale"):
            v = "re-rendered"          # CAP at report; the adopter owns these bytes
        if v == "patched" and c["carry"] in ("eol", "relocate"):
            # DEPL-dCarriedReceipt-9 S10. `("differs","equal")` grids to `patched`, which is a LIE
            # for a carried row: the target edited NOTHING, it installed at a different prefix or
            # committed different line endings. Sourced from `carry` and from nothing else, and the
            # tally counts it under the label it printed rather than under the one it replaced.
            v = f"carried ({c['carry']})"
        tally[v] = tally.get(v, 0) + 1
        print(f"  {v:<18} [{role:<13}] {row['path']}")
        acted.append({"row": row, "c": c, "verdict": v, "how": how})

        # DEPL-aLevelledCopy-1 S3. A MODE IS NOT A BYTE QUESTION, so it is not a verdict: the grid
        # keys on blob identity and reads a mode-only delta as `current`. The carry is decided here,
        # from the `index0` read the classifier already used, and rides the acted entry as
        # `mode_to`. Its line is a SECOND line about the path, outside the row shape, because the
        # row line is parsed by its trailing path (the lone-CR line's precedent above).
        _ment = index0.get(row["path"])
        _msrc = c["renamed_to"][0] if c.get("renamed_to") else row.get("source")
        if how == "table" and _ment and _msrc:
            _mto = resolve_landed_mode(_ment[0], gov_tree_mode(root, to_commit, _msrc))
            if _mto != _ment[0]:
                acted[-1]["mode_to"] = _mto
                print(f"govkit update — mode-carry {row['path']} · {_ment[0]} -> {_mto} · "
                      f"gov at {to_commit[:8]}")

    # PLAY-dOrderedCharter-33 S3, S7. THE UNIT DRIFT, after the per-file verdicts and before the write
    # loop: the playbook kit's drift verb walks each pinned edge of the target's overlay under its
    # committed `instructions.stale`. Its lines join the verdicts and the tally, its orders are written
    # once the outbox exists, and `refuse` holds the whole update below, before any write.
    _unit_orders: list[dict] = []
    _unit_refuse = False
    # PLAY-dOrderedCharter-49 S62: the gov tags the drift report printed a line for, so the composition relay
    # below prints a gov unit's `stale` or `orphaned` line once, never again from a regenerate's stdout.
    _drift_tags: set[str] = set()
    if "playbook" in (kits or claimed):
        try:
            _drift, _stale_mode = read_unit_drift(root, target, base_commit, to_commit, write)
        except Refusal as _ud_err:
            r.fail(f"the unit drift is refused — {_ud_err}")
            _add_held("playbook", ".governance/instructions.toml")
            _drift, _stale_mode = {}, None
        for _ln in _drift.get("lines") or []:
            print(_ln)
            _drift_tags.add(derive_delta_tag(_ln))
            if not _ln.lstrip().startswith("held"):
                _uv = f"unit:{_ln.split()[0]}"
                tally[_uv] = tally.get(_uv, 0) + 1
        for _red in _drift.get("reds") or []:
            r.fail(f"the unit drift is red — {_red}")
            _add_held("playbook", ".governance/instructions.toml")
        if _drift:
            print(f"govkit update — unit drift: {_drift.get('rows')} · instructions.stale = {_stale_mode}")
        _unit_orders = _drift.get("orders") or []
        _unit_refuse = bool(_drift.get("refuse"))

    for line in (f"  available (not installed): {e}" for e in available):
        print(line)
    if available:
        print("govkit update — the entries above are registry entries this receipt does not claim. "
              "`update` does not install them: widening a target's governance surface is an owner "
              "decision, and `--add-kits` is the flag that would")
    print("govkit update — " + " · ".join(f"{k} {v}" for k, v in sorted(tally.items())))
    if _unit_refuse:
        # hold-exempt: `refuse` holds the whole update, which returns here before any write
        r.fail("instructions.stale = refuse holds this update: re-pin or re-point each edge held above "
               "through instructions.edit, then re-run. NOTHING was written")
        return r.emit()
    if tally.get("adopter-owned"):
        for _ln in derive_parity_lines(target, receipt, descs, r):
            print(f"govkit update — {_ln}")
    # DEPL-dCarriedReceipt-13 S7's remedy, said ONCE and only when it applies. An operator who sees
    # `unattributed` rows and no next step concludes the tool is broken; one who sees the sentence
    # repeated per row learns to scroll past the whole block.
    if tally.get("unattributed"):
        # D14, from this build's closing review: the remedy named an invocation `adopt` ALWAYS
        # refuses. An `evidence: "unattributed"` row exists only inside a receipt, so any target
        # holding one has `install.json` on disk by construction — and `adopt` refuses over an
        # existing receipt before `--pin` is ever consulted. The working form needs `--re-adopt`
        # and `--write`. This is the one sentence that exists to stop an operator concluding the
        # tool is broken, so it naming a command that cannot work was the worst place for it.
        print(f"govkit update — {tally['unattributed']} row(s) matched no gov vintage at adoption, "
              f"so there is no base to write against and none was written. "
              f"`govkit adopt --re-adopt --pin <path>=<rev> --write` supplies one")

    # DEPL-cMendedVintage-19 S2. The operator-facing half of `role-moved`, said ONCE. The row above
    # names the two roles and the path; a reader who has only ever seen the other verdicts would
    # reasonably assume a verdict means something is pending, and the whole point of this one is
    # that nothing is. So it says what happened, what is true of their tree afterwards, and which
    # verb ends it — rather than naming a disposition and stopping.
    if tally.get("role-moved"):
        print(f"govkit update — {tally['role-moved']} row(s) landed under one role and gov's "
              f"descriptor now declares that destination under another. NOTHING was written for "
              f"them and their receipt rows are unchanged: the two rules disagree about who owns "
              f"those bytes, and choosing between them is not gov's to do on your behalf. Those "
              f"files are exactly as you left them and there is nothing to undo. "
              f"`govkit update --target <this target> --write --accept-role-moves` re-records each "
              f"row under the role its descriptor declares today and writes no byte; a row moved "
              f"into `engine` takes adopt's attribution walk first")

    # DEPL-dGaugedVintage-9 S2/S3/S4. THE PER-KIT VERSION DELTA, which nothing in gov reported.
    # Every row has carried a `version` since schema 2 and no reader ever joined it to gov's own
    # constant, so "which of my kits are behind" — the question an adopter asks BEFORE an update —
    # had no answer in any verb.
    #
    # EQUALITY, never ordering. `entry_version` returns the constant's whole SOURCE LINE, not a
    # number, so two of them compare for identity and nothing else; a parse into comparable versions
    # would need its own stated failure mode and is not this unit's.
    #
    # FOUR non-level states, none collapsed into level: a row with no `version` key at all (a
    # receipt older than the field), and the two sentinels `entry_version` itself returns.
    _numv = re.compile(r"([0-9]+(?:\.[0-9]+)+)")
    _by_kit: dict[str, set[str]] = {}
    for _f in receipt.get("files", []):
        _by_kit.setdefault(_f.get("kit") or "(no kit)", set()).add(_f.get("version", "__ABSENT__"))
    if _by_kit:
        print("govkit update — per-kit version delta (stored in the receipt vs gov at "
              f"{to_commit[:8]}); EQUALITY, not ordering:")
        for _k in sorted(_by_kit):
            _d = descs.get(_k)
            _live = (resolve_entry_version_at(root, _d[0], to_commit, batch=batch) if _d
                     else "(unresolvable)")
            _stored = _by_kit[_k]
            # DEPL-aRepatriatedFork-17 S7. THE TARGET'S OWN CONSTANT DECIDES, where it can be read. A
            # pinned row carries its BASE vintage's version, so a kit merged forward read MIXED
            # while every file held the new constant. Row versions stay as base attribution.
            _tv = read_target_kit_version(target, _d[0], receipt) if _d else None
            _bases = sorted(s for s in _stored if s != "__ABSENT__")
            if _tv is not None:
                _stored = {_tv}
            if _stored == {"__ABSENT__"}:
                _verdict = "unknown — this receipt predates the version field"
            elif len(_stored) > 1:
                _verdict = f"MIXED across rows: {sorted(s for s in _stored if s != '__ABSENT__')}"
            else:
                _s = next(iter(_stored))
                if _s == "__ABSENT__":
                    _verdict = "unknown — this receipt predates the version field"
                elif _s in ("(none declared)", "(unresolvable)"):
                    _verdict = f"{_s.strip('()')} — no comparison is possible"
                elif _live in ("(none declared)", "(unresolvable)"):
                    _verdict = f"gov side {_live.strip('()')} — no comparison is possible"
                else:
                    # COMPARE THE VERSION, DISPLAY THE LINE. Found at build time by running this
                    # report against a live adopter: `entry_version` returns the constant's whole
                    # SOURCE LINE, so `DEPL-dGaugedVintage-5` adding a marker COMMENT to three
                    # constants made all three read DIFFERS at an identical version. That is a false
                    # "behind" — the same class B1 was about, one field over. When both sides yield
                    # a dotted number the comparison is on the NUMBER; when either does not, it
                    # falls back to the line and SAYS which it used, because a silent fallback is
                    # how a comparison stops meaning what its output claims.
                    _ms, _ml = _numv.search(_s), _numv.search(_live)
                    if _ms and _ml:
                        _verdict = ("level" if _ms.group(1) == _ml.group(1)
                                    else f"DIFFERS — {'target has' if _tv is not None else 'stored'} "
                                         f"{_ms.group(1)}, gov has {_ml.group(1)}")
                    else:
                        _verdict = ("level (whole-line compare: no version number in one side)"
                                    if _s == _live
                                    else f"DIFFERS by whole line — gov has {_live!r}")
            if _tv is not None:
                _verdict += f" · read from the target's own copy · row base versions {_bases}"
            print(f"  {_k:<28} {_verdict}")

    def derive_unclaimed_candidates(_withdrawn_paths):
        """Which declared destinations the receipt has never named — the decision, with no writes.

        DEFINED ONCE AND CALLED TWICE, by the read-only preview and by the write loop, so the two
        cannot drift. The preview passes an empty withdrawal set because `withdrawn_rows` is not
        computed until later in a write run; it says so in its own output rather than pretending.
        """
        _claimed = {str(f.get("path")) for f in (receipt.get("files") or [])}
        # DEPL-dSealedTally-1. NARROWED THE SAME WAY THE LANDING BLOCK IS, and this was a live
        # defect rather than tidiness. `DEPL-dSealedTally-2` narrowed the landing's copy of this
        # loop and left THIS one alone, so once the rename map was filled eagerly the classifier
        # treated every declared destination of every kit as already-decided and answered ZERO.
        # The read-only preview is this function; the write path had its own inline loop. So the
        # preview reported "0 would land" on a run that landed one -- a preview disagreeing with
        # the write, which is the exact failure the preview was built to prevent.
        #
        # The two copies are still two, and that is recorded rather than hidden: the landing loop
        # below is not yet routed through this function. `[-ST1] AC9` asserts they AGREE, so the
        # next divergence reds instead of shipping.
        _dec = set(_withdrawn_paths)
        for _m in rename_dests.values():
            for _new_src in renames.values():
                _dec.update(_m.get(_new_src) or [])
        _land, _ref = [], []
        for _eid in (kits or claimed):
            _d0 = descs.get(_eid)
            if not _d0:
                continue
            _dd = _d0[0]
            try:
                _res0 = resolve_entry(root, _dd, target_context(target, deploy, _eid, _dd))
            except Refusal:
                continue
            for _dest, _row0 in sorted((_res0.get("writes") or {}).items()):
                if _dest in _claimed or _dest in _dec:
                    continue
                if not str(_row0.get("src") or ""):
                    continue
                if _row0.get("missing"):
                    _ref.append((_dest, "its source carries unresolved token(s) "
                                        + ", ".join(sorted(_row0.get("missing") or []))))
                    continue
                if _row0.get("scope") == "machine":
                    continue
                try:
                    _rule0 = (_dd.get("files") or [])[_row0["rule"]]
                except (KeyError, IndexError, TypeError):
                    _rule0 = {}
                if _rule0.get("scope") == "machine" or _rule0.get("link"):
                    continue
                _abs0 = target / _dest
                try:
                    _res_abs = _abs0.resolve()
                    _res_abs.relative_to(target.resolve())
                except (ValueError, OSError):
                    _ref.append((_dest, "it resolves outside the target repository"))
                    continue
                try:
                    _res_abs.relative_to((target / ".git").resolve())
                    _ref.append((_dest, "it resolves inside the target's .git directory"))
                    continue
                except ValueError:
                    pass
                if os.path.lexists(_abs0):
                    _ref.append((_dest, "the target already holds this path and the receipt does "
                                        "not name it, so gov did not put it there"))
                    continue
                _land.append((_dest, _eid, _row0))
        # DEPL-dSealedTally-1 S1. THE TRIPLES ARE RETURNED WHOLE. This function already
        # built `(dest, kit, row)` and then threw two thirds of it away at the return, so
        # the write path could not learn WHICH KIT a landing belongs to -- which is exactly
        # what `touched_kits` needs in order to baseline a landed-only kit before the write
        # loop. The spec asked for pairs; triples are that plus the resolved row the landing
        # writes from. THE ROW IS CURRENTLY UNCONSUMED: the write path reads only the kit id,
        # and an earlier version of this comment claimed the row saved a second resolve,
        # which nothing does. It is kept because the landing loop below is the caller that
        # will want it when it is finally routed through this function, and dropping it now
        # would change the shape twice. Stated rather than implied, so the next reader does
        # not go looking for the saving.
        return _land, _ref

    def derive_walk_hold(findings: int) -> str | None:
        """Why this run walks no step forward, or None when it walks. TOOL-dSafePassage-84.

        DEFINED ONCE AND CALLED TWICE, by the read-only preview and by the write run's walk branch, so
        the preview cannot list a step the write run would not walk for `--kits` or for the schema. The
        preview passes no findings (TOOL-dSafePassage-84 §8 F1), so a write run's findings hold is its
        own."""
        if kits:
            return ("a --kits run walks no step, since a subset would run a later step before an "
                    "earlier one")
        if findings:
            return f"this run already has {findings} finding(s)"
        if schema < 3:
            return (f"the receipt is at schema {schema}, and its first step starts from 3: a clean "
                    "`update --write` lifts it to 3, and the next one walks them")
        return None

    # ===================== THE UNCLAIMED-SOURCE PREVIEW, ON THE READ-ONLY PATH ==================
    # THE `would land` BRANCHES WERE DEAD CODE. The landing block sits far below this return, so on
    # a read-only run it never executed: `unclaimed sources` appeared in no output, and the ternaries
    # that say `would land` could only ever take the `landed` branch. This verb is read-only BY
    # DEFAULT — its own docstring says so, because its failure mode is silent data loss in a
    # repository gov does not own — and the one thing this build added was the one thing an operator
    # could not preview. That is the inverse of the safety the default exists to provide.
    #
    # ONE IMPLEMENTATION, TWO CALLS. `derive_unclaimed_candidates` is defined once and used here and by
    # the write path, so the preview cannot drift from what actually lands. What it CANNOT know yet
    # is withdrawals: `withdrawn_rows` is computed further down, after this return. So the preview
    # says so rather than quietly listing a row a withdrawal would remove — a preview that overstates
    # by one row and admits it beats one that is silently wrong.
    if not write:
        _pv_land, _pv_ref = derive_unclaimed_candidates(set())
        print(f"govkit update — unclaimed sources: {len(_pv_land)} would land · "
              f"{len(_pv_ref)} would be refused  [preview: withdrawals are decided later in a "
              f"write run, so a row here may yet be withdrawn]")
        for _p0, _e0, _r0 in _pv_land:
            print(f"govkit update —   would land {_p0}")
        for _p0, _why0 in _pv_ref:
            print(f"govkit update —   would REFUSE {_p0}: {_why0}")
        # TOOL-dSafePassage-2 S4, F2. The pending steps are NAMED and nothing is spawned, a witness
        # included: a witness is step code over the target, and this run writes no byte. Under
        # --rollback the steps named are the reverse set's, in down order (TOOL-dSafePassage-4 S5).
        _sw_pending = [] if rollback else upgrade_steps.derive_pending_steps(root, receipt, to_commit)
        if rollback:
            print(f"govkit update — steps: {len(_rb_rows)} to roll back")
            for _sw_row in _rb_rows:
                print(f"govkit update —   would roll back {_sw_row.id}")
        # ponytail: the preview's findings are not the write run's at the walk, so it passes none
        # (TOOL-dSafePassage-84 §8 F1).
        elif _sw_hold := derive_walk_hold(0):
            print(f"govkit update — steps: not walked — {_sw_hold} · {len(_sw_pending)} pending")
        else:
            print(f"govkit update — steps: {len(_sw_pending)} pending")
            for _sw_row in _sw_pending:
                print(f"govkit update —   would walk {_sw_row.id}")
        print("govkit update — read-only. NOTHING was written; re-run with --write to perform it.")
        return r.emit()

    # ======================= TOOL-dSafePassage-4 S5, S6 — THE REVERSE WALK ========================
    # HERE, after the preview and before the pre-write snapshot, so every down meets the tree its up
    # left and no file row moves before the downs; the write loop below then moves the rows to --to
    # as for any --to. The record is begun before the first down, so a killed rollback leaves what
    # it began, and `_write_rb_finish` rewrites it at each return below. A stopped reverse walk ends the
    # run here with its finding, gov_commit unmoved; a re-run resumes at the row it stopped at.
    def _write_rb_finish(stamp: str) -> None:
        if rollback:
            upgrade_steps.write_rollback_record(
                target, base_commit, to_commit, _rb_started, _rb_walk["downs"],
                (len(changed), len(renamed) // 2, len(deleted), withheld, conflicts), stamp)

    if rollback:
        _rb_started = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        _rb_record = upgrade_steps.write_rollback_record(target, base_commit, to_commit, _rb_started)
        print(f"govkit update — rollback: {len(_rb_rows)} step(s) to roll back · record "
              f"{_rb_record.relative_to(target).as_posix()}")
        _rb_walk = upgrade_steps.run_reverse_walk(root, target, receipt_path, receipt, _rb_rows, to_commit)
        if _rb_walk["stopped"]:
            r.fail(f"the rollback's reverse walk stopped at {_rb_walk['stopped']}: {_rb_walk['failure']}. "
                   f"No file row moved and gov_commit is unmoved; the next `update --rollback --to "
                   f"{to_commit[:8]} --write` resumes there")
            upgrade_steps.write_rollback_record(
                target, base_commit, to_commit, _rb_started, _rb_walk["downs"], (0, 0, 0, 0, 0),
                f"not moved, the reverse walk stopped at {_rb_walk['stopped']}")
            return r.emit()

    # DEPL-dSealedTally-1 S1. THE WRITE PATH'S OWN CALL, and it has to be here rather than
    # reusing the preview above: that call sits inside `if not write:` and the branch RETURNS,
    # so a `--write` run never reaches it. rev-2 of this spec named the preview call as the
    # source and round 2 of the audit caught that it is unreachable from here.
    #
    # THE WITHDRAWAL SET IS EMPTY, because `withdrawn_rows` is not built until the write loop
    # below. For this purpose that is safe in the direction it errs: it can only NAME a kit
    # that turns out not to need a baseline, and baselining a kit the run does not touch costs
    # one `run_kit_check` and grades nothing wrongly. It cannot MISS a kit, which is the
    # direction that would leave a landed-only kit with no baseline and no rollback.
    _land_pre, _ = derive_unclaimed_candidates(set())
    _landed_kits_pre = {_e for _d0, _e, _r0 in _land_pre}

    outbox = target / ".governance" / "outbox"
    outbox.mkdir(parents=True, exist_ok=True)
    # PLAY-dOrderedCharter-33 S7: each order the drift verb returned, keyed on its overlay row's path,
    # its text the verb's whole order, title included.
    for _uo in _unit_orders:
        _uop = write_row_order(outbox, "unit", _uo["path"], _uo["body"])
        print(f"  {'ordered':<18} [{'unit':<13}] {_uo['path']} · order {_uop.relative_to(target).as_posix()}")
    # The target-code switch, read once ABOVE the write loop (TOOL-dSafePassage-9 S1), so the
    # withdrawn arm's unwire and the re-render and wiring steps below read the one value.
    _rerender_on = os.environ.get("GOVKIT_RERENDER") != "0"
    # TOOL-dSafePassage-9 S1. Per kit, the withdrawn fragments this run unwired, which a rollback of
    # that kit wires again once its files are restored. And the mode, read once per run.
    _unwired_withdrawn: dict[str, list[str]] = {}
    _retired_mode: str | None = None
    changed, deleted, conflicts = [], [], 0
    # DEPL-dCarriedReceipt-11 S6. BOTH SPELLINGS of every performed rename, in the shape `changed`
    # and `deleted` already take. `git mv` stages both ends, so this is not a second `git add` and
    # nothing below re-adds it: it exists because DEPL-dCarriedReceipt-14's pre-write snapshot and
    # its touched-kit predicate read these lists, and a renamed row is invisible to both through
    # `changed` and `deleted` alone.
    renamed: list[str] = []
    withheld = 0
    # DEPL-cMendedVintage-10 S5. THE ORDER IS GONE AND A STALE ONE IS REAPED. `-2` wrote an order
    # here whose entire body was one remedy: re-run the other verb. That remedy is destructive —
    # it overwrites engine bytes unconditionally and reads `deploy["inert"]` nowhere, so it
    # destroys exactly the local forks this verb's unattributed skip declined to touch — and with
    # the write performed below there is nothing left for the order to say.
    #
    # THE UNLINK IS UNCONDITIONAL, never keyed on this run having written the block. Keying it on
    # that is never true once the order stops being written, so every order left by an earlier
    # govkit vintage would survive forever, on disk, instructing the operator to run the verb this
    # unit exists to stop recommending.
    #
    # THE INDEX IS UNSTAGED WITH THE FILE, and it is not tidiness: a target that COMMITS its outbox
    # leaves an index entry behind an unlinked path, and the renormalize at the end of this verb
    # reads git's tracked set — so the order gov just reaped comes back as a pinned path missing from
    # the worktree and refuses the renormalize this unit exists to perform. Measured on a scratch
    # fixture whose own attributes pin `*.md`, which is the shape any target with a docs pin has.
    # `--ignore-unmatch`, because an UNCOMMITTED outbox is the ordinary case and is not an error.
    _reaped: set[str] = set()
    # DEPL-cMendedVintage-14 S3. EVERY CONFLICT ORDER THIS RUN WRITES, collected at the write sites
    # and read once by the reap at the end of the verb. It is the run's own output and not a
    # listing of the outbox: keying the reap on the orders that EXIST would make nothing ever stale.
    _orders_written: set[pathlib.Path] = set()
    _stale_order = outbox / "update-pins.md"
    if _stale_order.is_file():
        _stale_order.unlink()
        _reaped.add(f".governance/outbox/{_stale_order.name}")
        # `-f`, because the unlink above already removed the worktree copy: `git rm --cached` refuses
        # a path whose index blob differs from BOTH HEAD and the worktree, and a stale order that was
        # re-staged after its commit is exactly that path. Refusing silently here leaves the index
        # entry standing and hands the renormalize below a pinned path missing from the worktree —
        # the failure this whole unstage exists to prevent, arriving through the one input that
        # cannot be tested by the absence of a diff. The file is gov's own output and gov has just
        # deleted it, so there is nothing of the operator's to lose.
        upgrade_steps.write_staging_line(target, f".governance/outbox/{_stale_order.name}", None)
        subprocess.run(["git", "-C", str(target), "rm", "-q", "-f", "--cached", "--ignore-unmatch",
                        "--", f".governance/outbox/{_stale_order.name}"],
                       capture_output=True, check=False)
        print("govkit update — removed a stale .governance/outbox/update-pins.md: its remedy named "
              "a verb that overwrites engine bytes, and the block is written by this verb now")
    # ---- DEPL-dCarriedReceipt-14 S2 + S3 + S4. THE PRE-WRITE SNAPSHOT AND THE BASELINE, in that
    # ---- order and BEFORE the first byte of any kit path moves. Everything below this block is a
    # ---- write; everything in it is a read.
    #
    # THE SNAPSHOT IS KEYED ON THE ROW, never on a path string. A `renamed` row occupies TWO
    # spellings — the old one it is about to leave and the new one it is about to land at — and the
    # new one's pre-write index state is `absent`, which under a path key sits behind a key the old
    # spelling never reaches. So a path-keyed snapshot cannot restore a rename at all: it would put
    # the old path back and leave gov's bytes staged at the new one, which is both halves of the
    # rename standing at once.
    _touching = set(TOUCHING_VERDICTS) | ({"withdrawn"} if write_withdrawals else set())
    snap_rows: list[dict] = []
    for a in acted:
        # DEPL-aLevelledCopy-1 S4: a mode carry is a write, so its row is snapshotted like one and
        # a rolled-back kit puts the pre-run entry back, mode included.
        if a["how"] != "table" or (a["verdict"] not in _touching and not a.get("mode_to")):
            continue
        _paths = [a["row"]["path"]]
        # TOOL-dSafePassage-91: an in-place row's destination is its own path, so it is recorded once
        # and the rollback restores it once.
        if a["verdict"] == "renamed" and a["c"].get("renamed_to") and a["c"]["renamed_to"][1] != _paths[0]:
            _paths.append(a["c"]["renamed_to"][1])
        # DEPL-dSealedTally-1. `origin` DECLARED, so the restore branch can tell a receipt
        # row it must put back from a row this run MINTED and must remove.
        snap_rows.append({"kit": a["row"].get("kit"), "row": a["row"], "paths": _paths,
                          "origin": "table",
                          "fields": {k: a["row"][k] for k in ROLLBACK_FIELDS
                                     if k in a["row"]}})

    # DEPL-cMendedVintage-10 S2. THE `.gitattributes` ROW ENTERS THE SNAPSHOT BEFORE ITS BYTES MOVE,
    # and the ordering is the whole point rather than tidiness: the write sits BELOW this block, so
    # what is recorded here is the block the TARGET held. Taken after the write, the snapshot would
    # record gov's new block as the state to restore — and the rollback would then put gov's block
    # back, report a successful restore, and have restored nothing. This is the first row in this
    # verb that can trigger that class, because it is the first write not keyed to a receipt verdict.
    #
    # `origin` IS ITS OWN VALUE, not `table`. The restore branch reverts a `table` row field by
    # field over ROLLBACK_FIELDS, and NONE of the three fields this write refreshes — `mode`,
    # `block_sha256`, `patterns` — is in that tuple, so the generic branch would put the bytes back
    # and leave the row describing the block that was just removed. The whole row is snapshotted
    # instead, which is also cheaper than enumerating a second field tuple that would go stale the
    # first time the synthesized row gains a key.
    #
    # `kit` IS None. `"(govkit)"` is the row's own value and is not in `claimed`, so carrying it here
    # would make `orphan_kits` below report a govkit-attributed kit as unverifiable on every run that
    # moves a pin — a printed finding about a kit that does not exist.
    #
    # DEPL-cMendedVintage-17 S3. THE WITHDRAWAL IS SNAPSHOTTED BY THE SAME LINE, because a deletion
    # needs a pre-run state at least as badly as a rewrite does. The two carriers are exclusive, so
    # one entry covers both and there is no ordering between them to get wrong.
    _pins_snap: dict | None = None
    _pins_row = pins_write[0] if pins_write is not None else pins_drop
    if _pins_row is not None:
        _pins_snap = {"kit": None, "row": _pins_row, "paths": [_pins_row["path"]],
                      "origin": "attributes", "fields": dict(_pins_row)}
        snap_rows.append(_pins_snap)

    # THE INDEX SIDE IS `-7`'s READER, not a second one. `index0` is the batched read the preamble
    # already took over every receipt path; a rename DESTINATION is by definition not one of those,
    # so the only paths that need a second call are those, and they go through the same
    # `index_read`. A path with no entry is stored as None — the marker `absent` — and that is a
    # DIFFERENT fact from "not looked up", which is why the lookup is materialised per row here
    # rather than deferred to a `.get` at restore time.
    _receipt_paths = {w["path"] for w in rows_all}
    # DEPL-cMendedVintage-26 S3. THE CLOSING TALLY'S GRADED SIDE IS TAKEN HERE, beside the snapshot
    # it is compared against, so both sides of that comparison speak ONE vintage of the receipt.
    # `-24` derived it below the write loop, off the receipt as that loop left it. The rename arm
    # rewrites `row["path"]` in place and puts BOTH spellings into `written_paths`, so the OLD path
    # sat in this snapshot, in the written set, and absent from a post-run derivation -- which is
    # precisely the conjunction the tally reports, so every renaming vintage exited 1 on a finding
    # the run invented about itself. The precondition this tally grades AGAINST ran before the loop:
    # asking it about a path the loop invented is asking a question it has no answer to.
    _graded_paths = {row.get("path") for row in derive_graded_rows(receipt)}
    _extra = sorted({p for s in snap_rows for p in s["paths"] if p not in _receipt_paths})
    _index_extra: dict[str, tuple[str, str]] = {}
    if _extra:
        _index_extra, _ = index_read(target, _extra)
    for s in snap_rows:
        s["index"] = {p: (index0.get(p) if p in _receipt_paths else _index_extra.get(p))
                      for p in s["paths"]}

    # S4's POPULATION, and the reason the baseline is affordable: exactly the kits this run is about
    # to write to, which is exactly the set the after-pass will check. Baselining every CLAIMED kit
    # would run checks for kits the run never touches, which is the whole-bar behaviour §3 refuses.
    # DEPL-dSealedTally-1 S1. WIDENED BY THE LANDED SET. A kit whose ONLY change is a landed
    # source has no acted row, so no snapshot entry, so without this it gets no baseline --
    # and the verify pass below would either skip it entirely or raise on a missing key.
    touched_kits = [e for e in claimed
                    if any(s["kit"] == e for s in snap_rows) or e in _landed_kits_pre]
    # DEPL-cMendedVintage-10 S2. SCOPED TO `table`, which is the only origin this line was ever
    # about: a RECEIPT row attributed to a kit the receipt's own `kits` list does not claim. The
    # synthesized attributes row is attributed to no kit at all, so without the filter it would
    # print `(no kit)` as an unverifiable kit on every run that moves a pin.
    orphan_kits = sorted({(s["kit"] or "(no kit)") for s in snap_rows
                          if s["origin"] == "table" and s["kit"] not in claimed})
    baseline: dict[str, tuple[str, str, int | None]] = {}
    for _eid in touched_kits:
        _d, _ = descs[_eid]
        baseline[_eid] = run_kit_check(_eid, _d, target_context(target, deploy, _eid, _d), target)

    # ---- DEPL-cMendedVintage-10 S1. THE PIN BLOCK, WRITTEN. The same four calls `apply` makes, in
    # ---- `apply`'s order and through `apply`'s helpers, so there is one construction and one
    # ---- splice rather than a second spelling that drifts from it.
    # ----
    # ---- BELOW THE SNAPSHOT AND BELOW THE BASELINE, both deliberately. Above the snapshot, a
    # ---- rollback restores gov's own new block and reports success (S2). Above the baseline, a kit
    # ---- whose check reds BECAUSE of this write is recorded as already-red and its writes are then
    # ---- kept — the verify pass keys on the TRANSITION, so a baseline taken after a write cannot
    # ---- see one. Above the write loop, because that is where `apply` puts it and for `apply`'s
    # ---- reason: the block is what every later checkout filter reads.
    # DEPL-cMendedVintage-17 S3. HOISTED, one block early. The withdrawal below drops its receipt
    # row through this list — the mechanism `update` already owns for a row it removes — and the
    # rollback's un-drop reads the same list, so declaring it here is what lets the deletion reuse
    # both instead of minting a second removal channel beside them.
    withdrawn_rows: list[dict] = []
    # TWO FLAGS, and the second is not a synonym. `_ga_written` means "gov put a pin block on disk",
    # which is the only state the renormalize below may run for; `_ga_removed` means "the file's
    # bytes moved", which is what the rollback's `written_paths` needs. Folding the withdrawal into
    # the first would renormalize a population the target no longer pins — §3 refuses exactly that,
    # and a target carrying eol rules of its OWN outside gov's block is where it would bite.
    _ga_written = False
    _ga_removed = False
    if pins_write is not None:
        _pw_row, _pw_om, _pw_cm, _pw_text, _pw_pats = pins_write
        # DEPL-cMendedVintage-23 S2. `pins_path`, not a second join. The classification arm above
        # graded this row's path and joined it once; re-joining it here is how this write site came
        # to be unguarded while the rollback for the same row was not.
        _pw_cur = pins_path.read_text(encoding="utf-8", errors="replace") \
            if pins_path.is_file() else None
        _pw_new, _pw_mode = write_block(_pw_cur, _pw_om, _pw_cm, _pw_text, "append")
        pins_path.write_text(_pw_new, encoding="utf-8", newline="\n")
        upgrade_steps.write_staging_line(target, _pw_row["path"])
        subprocess.run(["git", "-C", str(target), "add", "--", _pw_row["path"]],
                       capture_output=True, check=False)
        # THE RECEIPT ROW FOLLOWS THE BYTES. `mode` and `block_sha256` describe what is on disk, and
        # a row left at `apply`'s values would claim a block this run just replaced — which is the
        # receipt-disagrees-with-the-tree class every other write on this verb is built to avoid.
        # `patterns` comes from the same `pins` value the block was rendered from, so the two cannot
        # describe different pin sets.
        _pw_row["mode"] = _pw_mode
        _pw_row["block_sha256"] = hashlib.sha256(_pw_text.encode("utf-8")).hexdigest()
        _pw_row["patterns"] = _pw_pats
        _ga_written = True
        print(f"govkit update — wrote the lf-pin block [{_pw_mode}] into {_pw_row['path']}: "
              f"{len(_pw_pats)} pin(s)")

    # ---- DEPL-cMendedVintage-17 S3. THE WITHDRAWAL, PERFORMED. A block gov wrote for a claim gov
    # ---- no longer makes is gov's to take back, and the two halves go together or not at all: the
    # ---- marked region leaves the file and the receipt row leaves the receipt. Dropping the region
    # ---- alone leaves gov's bytes in a repository gov no longer claims; dropping the row alone
    # ---- leaves the next run reading a block that is not there.
    # ----
    # ---- THE MARKERS ARE `lf_pin_block`'s OWN, recomputed rather than read off the row. They do
    # ---- not depend on the pin set — that function derives them from `GA_BLOCK_ID` before it looks
    # ---- at a single pin — so recomputing them is the one construction rather than a second, and a
    # ---- row whose `block_id` an older vintage spelled differently is one this deletion should
    # ---- miss rather than guess at.
    # ----
    # ---- NOTHING OUTSIDE THE REGION IS READ OR REWRITTEN, and nothing is normalized: the surviving
    # ---- lines are the file's own, rejoined. `find_block` raising here is left to raise, exactly
    # ---- as it does for `apply`: two gov blocks in one file is a state to refuse over, not to pick
    # ---- a winner from.
    if pins_drop is not None:
        # DEPL-cMendedVintage-23 S2. The withdrawal's own join is gone for the same reason as the
        # rewrite's, and this is the branch that made the guard's PLACEMENT load-bearing: the arm
        # above sets `pins_drop` and leaves before it would have reached a guard written at a join.
        _pd_om, _pd_cm, _ = lf_pin_block([])
        _pd_cur = pins_path.read_text(encoding="utf-8", errors="replace") \
            if pins_path.is_file() else None
        _pd_span = find_block(_pd_cur, _pd_om, _pd_cm) if _pd_cur is not None else None
        if _pd_span is not None:
            _pd_lines = _pd_cur.split("\n")
            pins_path.write_text("\n".join(_pd_lines[:_pd_span[0]] + _pd_lines[_pd_span[1] + 1:]),
                                 encoding="utf-8", newline="\n")
            upgrade_steps.write_staging_line(target, pins_drop["path"])
            subprocess.run(["git", "-C", str(target), "add", "--", pins_drop["path"]],
                           capture_output=True, check=False)
            _ga_removed = True
        # THE ROW GOES EITHER WAY. A target whose markers are already gone — hand-deleted, or lost
        # with the whole file — still holds a receipt row claiming a block, and leaving that row
        # standing because there were no bytes to remove is the half-done state this block exists to
        # prevent, arriving through the empty case instead of the full one.
        withdrawn_rows.append(pins_drop)
        print(f"govkit update — "
              + (f"removed gov's lf-pin block from {pins_drop['path']} and dropped its receipt row"
                 if _pd_span is not None else
                 f"dropped the lf-pin receipt row for {pins_drop['path']}: gov's markers were "
                 f"already gone from the file, so there was nothing to remove")
              + f"; no kit this receipt claims declares an lf_pin any more "
                f"({len(pins_drop.get('patterns') or [])} pin(s) withdrawn)")

    # DEPL-aHalvedInstall-4 S1. WHICH KITS A REFUSED ROW HOLDS BACK. A row this loop refuses — a
    # three-way conflict, a rename that conflicts, a merge it cannot land, any of the `r.fail`s below —
    # used to leave that row old while every sibling row of the same kit landed new, and the kit's
    # regenerate then ran over the mixture: measured at an adopter as a new script calling an old
    # sibling for a flag it did not have, under `[check] none`, so nothing rolled it back. A row
    # REFUSED is one that added a finding; that is read as the problem count moving across the row,
    # so every refusal in the body counts, including one added after this was written. The count is
    # taken at the TOP of the next iteration, and once after the loop, because the body's `continue`s
    # skip anything placed at its foot. A row with no kit — the synthesized attributes row — holds
    # nothing back.
    _held_prev: tuple[str, str, int] | None = None
    # ---- HOLD BY COUNT BEGIN — every refusal in this loop holds by the problem count, unmarked.
    for a in acted:
        if _held_prev is not None and len(r.problems) > _held_prev[2] and _held_prev[0]:
            _add_held(_held_prev[0], _held_prev[1])
        _held_prev = (str(a["row"].get("kit") or ""), str(a["row"].get("path")), len(r.problems))
        row, c, v = a["row"], a["c"], a["verdict"]

        # A receipt path is TARGET-SUPPLIED data. Joining it onto the target root and writing is a
        # traversal away from the repository the operator named, which is the one boundary this whole
        # tool is built around. Resolve and contain before any write.
        dp = (target / row["path"]).resolve()
        try:
            dp.relative_to(target.resolve())
        except ValueError:
            r.fail(f"receipt row '{row['path']}' resolves outside the target repository — refusing "
                   f"it: a path that escapes the tree the operator named is not a path this verb "
                   f"may write, whatever the verdict says")
            continue

        # TOOL-dSafePassage-9 §4, THE ORDERED ARM, ahead of the `how` guard so an engine row, a
        # retired seed row and a row already carrying the role all reach it. No byte moves: the
        # target's copy is kept, `--write-withdrawals` included, and one order is written unless
        # `install.retired-edits = keep`. An edited render is always ordered, whatever the mode.
        if v in ORDERED_VERDICTS:
            if v == "retired-edited" and _retired_mode is None:
                try:
                    _retired_mode = read_retired_edits_mode(target)
                except Refusal as _rm_err:
                    r.fail(f"'{row['path']}' is retired-edited and its order mode is unknown — {_rm_err}")
                    continue
            _mode = _retired_mode if v == "retired-edited" else "order"
            _ord_rel = None
            if _mode == "order":
                _ord = write_row_order(outbox, v, row["path"], render_row_order(
                    v, row, to_commit,
                    (f"gov no longer ships this file, and the copy here carries the target's edit. "
                     f"Nothing was deleted. Once the edit has moved where it belongs, delete the "
                     f"file and the next `update` closes the row.\n"
                     if v == "retired-edited" else
                     f"The target edited this rendered file since its last render, so its kit "
                     f"'{row.get('kit')}' was HELD BACK and its regenerate did not run over the "
                     f"edit. Move the edit into the kit's template or conf, restore the rendered "
                     f"file, and re-run `update`.\n")))
                _ord_rel = _ord.relative_to(target).as_posix()
            _rl = render_retired_edited_line(row, _mode, _ord_rel)
            if _rl:
                print(_rl)
            if v == "retired-edited" and row.get("role") != "retired-edited":
                row["role"] = "retired-edited"
            continue

        # THE ROLE DECIDES, not the verdict. `how` is what the role dispatch computed; branching on
        # the verdict alone writes gov's RAW bytes for a role declared never-written — measured, a
        # `rendered` row on a `missing` verdict landed an unrendered template, placeholders and all,
        # into an adopter tree at exit 0, and a `seed` the target had deleted was silently restored
        # from gov rather than left to the target that owns it.
        if a["how"] != "table":
            # DEPL-dCarriedReceipt-11 S0b. `renamed` joins this tuple, and it has to: a verdict word
            # absent from it falls through to the bare `continue` below, so a `rendered` or `seed`
            # row whose gov source MOVED would get its verdict line and then nothing at all from the
            # verb that just decided not to write it. The line is a SECOND line rather than the only
            # one — every row in `acted` already printed its verdict above — and what it adds is the
            # disposition: this role is reported, never moved.
            if v in ("missing", "stale", "withdrawn", "diverged", "renamed"):
                print(f"  reported only   [{row.get('role')}] {row['path']} — {v}; this role is "
                      f"never written by `update`")
            continue

        # DEPL-aLevelledCopy-1 S4. THE MODE ARM, for a verdict that lands no bytes. A touching
        # verdict takes its mode inside `land_through_index` from the same rule, so this arm skips
        # those. The entry keeps the blob the target already holds; only its mode moves, and the
        # working file gains the execute bits so a POSIX `git add` does not take them away again.
        if a.get("mode_to") and v not in TOUCHING_VERDICTS:
            upgrade_steps.write_staging_line(target, row["path"], c["ours_oid"])
            _mup = subprocess.run(["git", "-C", str(target), "update-index", "--cacheinfo",
                                   f"{a['mode_to']},{c['ours_oid']},{row['path']}"],
                                  capture_output=True, text=True, check=False)
            if _mup.returncode != 0:
                r.fail(f"'{row['path']}': `git update-index` would not carry its mode to "
                       f"{a['mode_to']}: {_mup.stderr.strip()}")
                continue
            if a["mode_to"] == "100755" and dp.is_file():
                os.chmod(dp, dp.stat().st_mode | 0o111)
            changed.append(row["path"])

        if v in RAW_WRITE_VERDICTS:
            data = c["theirs"]
            # ---- DEPL-dCarriedReceipt-9 S11. THE `missing` RESTORE CARRIES TOO, and it is the ONE
            # ---- arm in this verb that writes bytes gov does not hold WITHOUT a bytes-proof —
            # ---- because there are no `ours` bytes to prove a rung against: the target DELETED the
            # ---- file. `classify_row` returns `o_state = "absent"`, both `absent` cells grid to
            # ---- `missing`, and `missing` shares the raw arm right here, so without this a
            # ---- rung-carrying row the target deleted comes back in gov's un-carried spelling.
            # ---- Bounded twice over: it fires only on `missing`, and it applies the row's OWN
            # ---- (dirname(source), dirname(path)) pair rather than the derived map — which needs
            # ---- no bytes and is exactly S3's derivation over one pair — so a literal inside the
            # ---- restored file can only be rewritten by that one row's own relocation. That
            # ---- residual is accepted: the alternative on this arm is writing gov's prefix into a
            # ---- target that demonstrably does not use it.
            restored_carry = None
            if v == "missing" and row.get("source"):
                _one, _, _ = derive_carry_map([(row["source"], row["path"])])
                _carried = derive_carried(data, _one)
                if _carried != data:
                    data, restored_carry = _carried, "relocate"
            oid, why = land_through_index(root, target, row["path"], row.get("source"),
                                          data, to_commit, index0)
            if oid is None:
                r.fail(f"'{row['path']}' could not be landed: {why}")
                continue
            # DEPL-dCarriedReceipt-9 S12, which NARROWS one cell of `-8`'s write table rather than
            # contradicting it. ONE stamping rule: `oid` records the blob ACTUALLY WRITTEN, and
            # `gov_oid` keeps the meaning `-8` gives it — gov's blob at the row's `commit`, which
            # this write advances to `to_commit` two lines below.
            #
            # On the UN-CARRIED raw arm the two agree BY CONSTRUCTION, which is `-8`'s stamp
            # unchanged: gov's blob went into the target's object database untouched, so the name the
            # target gave it is the name gov's tree gives it. On a CARRIED restore they DIFFER, and
            # that is the point — `oid != gov_oid` afterwards reads "this row carries a rung", not
            # "local delta", because `carry` is re-proved from the blobs on the next run and
            # re-explains the difference. Taking the un-narrowed stamp there is the corrupt pairing:
            # two identities recorded EQUAL over bytes gov never shipped, which the next run reads as
            # a clean gov-owned row and raw-overwrites straight back to gov's prefix.
            #
            # `sha256` follows the bytes that LANDED, because that is what `install.sums` lists and
            # what a target verifies with bash alone. It decides nothing here.
            row["gov_oid"] = blob_oid(c["theirs"])
            row["oid"] = oid
            row["sha256"] = _sha(data)
            row["commit"] = to_commit
            row["version"] = _resolve_ver_at(row)
            if restored_carry:
                row["carry"] = restored_carry
            changed.append(row["path"])
        elif v == "renamed":
            # ---- DEPL-dCarriedReceipt-11 S4 / S5 / S11. GOV MOVED THIS FILE, so the target's copy
            # ---- moves with it. Everything that decides bytes happens BEFORE the move, and that
            # ---- ordering is the unit rather than a style: `git mv` moves bytes unchanged, so a
            # ---- post-move comparison would ask "does the target's copy match gov's blob at the new
            # ---- source" of a file nobody has written yet, answer no, and freeze it at pre-rename
            # ---- content while printing `patched` — the grid's word for an adopter edit that never
            # ---- happened. Deciding first also means a conflict leaves the row EXACTLY as it was,
            # ---- rather than half-applied at a new path.
            new_src, new_dest = c["renamed_to"]
            ndp = (target / new_dest).resolve()
            # TOOL-dSafePassage-88: the target's descriptor answers this row's own path, as it does for
            # every row when gov moves its tool root, so the file stays and only its source changes.
            # TOOL-dSafePassage-90: only the exact spelling is the row's own path. A case-only rename on
            # a case-insensitive filesystem names the row's own file under a second spelling, and the
            # rollback restores a row's spellings as separate paths, so the move is refused, by name.
            _own = target / row["path"]
            in_place = new_dest == row["path"]
            try:
                ndp.relative_to(target.resolve())
            except ValueError:
                r.fail(f"gov moved '{row.get('source')}' to '{new_src}', which this target's own "
                       f"descriptor resolves to '{new_dest}' — a path OUTSIDE the repository the "
                       f"operator named. Refusing the move: the destination is composed from that "
                       f"target's answers, so a `prefix` that climbs out of the tree is a write "
                       f"this verb may not perform whatever the verdict says")
                continue
            # ASKED OF THE INDEX AND OF THE DISK, both. The preamble's batched read covers the
            # RECEIPT's paths and a rename destination is by definition not one of them, so a
            # tracked file there whose worktree copy the operator removed is invisible to `exists()`
            # — and `git mv` would take its index entry without a word.
            # DEPL-dSealedTally-4. A MID-WRITE CALLER, and one of THREE that catch: this one,
            # the pre-landing read below, and the two in `_cmd_apply`. An earlier version of
            # this comment said "THE ONE", which stopped being true the moment the landing
            # gained a reader of its own.
            # Every other `index_read` runs before this verb has written anything, so letting
            # the refusal reach the verb boundary costs nothing there. This one runs INSIDE the
            # write walk: raising here would abort a part-written target and never reach the
            # verify-and-rollback pass, which is the harm this build is otherwise closing. So it
            # fails the ROW and continues, and the run reaches its own rollback.
            try:
                _, _at_dest = index_read(target, [new_dest])
            except Refusal as _idx_read_err:
                r.fail(f"could not read the index for the rename destination {new_dest!r}, so "
                       f"whether this target already holds it is UNKNOWN. Skipping this row "
                       f"rather than moving onto a path that may be occupied: {_idx_read_err}")
                continue
            if not in_place and (new_dest in _at_dest or ndp.exists()):
                _alias = ndp.exists() and _own.exists() and ndp.samefile(_own)
                _case = _alias and new_dest.casefold() == row["path"].casefold()
                r.fail(f"gov moved '{row.get('source')}' to '{new_src}', which resolves to "
                       f"'{new_dest}' — this row's own file '{row['path']}' under a second spelling, "
                       f"as a case-only rename is on a case-insensitive filesystem. Refusing the move: "
                       f"a rollback cannot restore one file held under two spellings. The file is "
                       f"untouched, so do not move or remove it; run `update` from a checkout on a "
                       f"case-sensitive filesystem, where the new spelling is a second path" if _case else
                       f"gov moved '{row.get('source')}' to '{new_src}', which resolves to "
                       f"'{new_dest}' — the row's own file '{row['path']}' under another name (a link "
                       f"or a filesystem alias). Refusing the move: a rollback cannot restore one file "
                       f"held under two names. The file is untouched. If '{new_dest}' is a link you "
                       f"made, remove the link and re-run" if _alias else
                       f"gov moved '{row.get('source')}' to '{new_src}', which resolves to "
                       f"'{new_dest}' — and this target ALREADY holds a file there. Refusing rather "
                       f"than overwriting it: `update` moves one row and would be destroying "
                       f"another file's bytes to do it. Move or remove '{new_dest}' and re-run")
                continue

            # THE BYTES, decided here and written after the move. `carry == "verbatim"` IS S4's
            # no-delta question — the ladder proves it on BYTES, which is the same question the
            # spec asks of the pre-move `oid` and strictly better than an oid comparison on a target
            # whose object format is not gov's. No delta means gov's blob at the NEW source, raw,
            # with `commit` and `gov_oid` advancing together beneath it.
            #
            # EVERYTHING ELSE TAKES THE THREE-WAY, and that includes a row DEPL-dCarriedReceipt-9
            # proved a rung for (S11): a carried row's bytes never equal gov's blob at the old
            # source, so it lands here by construction, and a proven rung must never open the raw
            # arm or the target's own spelling is replaced by gov's at the new path. The rung is
            # applied to BOTH sides exactly as the `diverged` arm below applies it, at the two
            # vintages and the two sources this unit names: the OLD source at the row's own
            # `commit`, and the NEW source at `to_commit`. It cancels in the base-to-theirs diff,
            # so `git merge-file` sees only gov's semantic change.
            byte_arm = "gov" if c["carry"] == "verbatim" else "merged"
            if c["carry"] == "verbatim":
                data = c["theirs_new"]
            else:
                _b3 = derive_carried_by_rung(c["carry"], c["base"] or b"",
                                             resolve_row_needles(needles, row))
                _t3 = derive_carried_by_rung(c["carry"], c["theirs_new"],
                                             resolve_row_needles(needles, row))
                merged, _how = three_way(c["ours"], _b3, _t3)
                if _how == "conflict":
                    conflicts += 1
                    _cdir, _cline = write_conflict_candidate(outbox, row, _b3, c["ours"], _t3,
                                                             merged)
                    _orders_written.add(write_row_order(
                        outbox, "conflict", row["path"],
                        f"# update conflict — {row['path']} (gov RENAMED this file)\n\n"
                        f"gov moved  {row.get('source')} -> {new_src}\n"
                        f"carry  {c['carry'] or '(none — the difference is a local delta)'}\n"
                        f"base   {row.get('commit')} sha {_sha(c['base'])}\n"
                        f"ours   target index  sha {_sha(c['ours'])} oid {c['ours_oid']}\n"
                        f"theirs {to_commit} sha {_sha(c['theirs_new'])}\n\n"
                        f"NOTHING was moved and the file was left BYTE-IDENTICAL at its old path.\n"
                        f"Resolve by hand, then re-run `update`.\n\n"
                        f"candidate {_cdir}/candidate\n"
                        f"files     {_cdir}/base {_cdir}/ours {_cdir}/theirs\n"
                        f"reproduce {_cline}\n"))
                    r.fail(f"'{row['path']}' was renamed by gov to '{new_src}' and the three-way "
                           f"conflicts — left untouched at its old path, order written")
                    continue
                data = merged

            # THE MOVE. The parent is created here because `git mv` does NOT create one — measured:
            # a rename into a new subdirectory fails with `destination directory does not exist`,
            # which would make every into-a-subdir rename a reported failure. Both failure modes are
            # ONE report: the row is left exactly as it was, and nothing about it is rewritten.
            old_path = row["path"]
            mv_err: str | None = None
            if not in_place:
                try:
                    ndp.parent.mkdir(parents=True, exist_ok=True)
                    upgrade_steps.write_staging_line(target, old_path, None)
                    upgrade_steps.write_staging_line(target, new_dest,
                                                     (index0.get(old_path) or (None, "worktree"))[1])
                    mv = subprocess.run(["git", "-C", str(target), "mv", "--", old_path, new_dest],
                                        capture_output=True, text=True, check=False)
                    if mv.returncode != 0:
                        mv_err = mv.stderr.strip() or f"git mv exited {mv.returncode}"
                except OSError as e:
                    mv_err = str(e)
            if mv_err:
                r.fail(f"'{row['path']}' could not be moved to '{new_dest}': {mv_err} — the row is "
                       f"left exactly as it was, at its old path and its old vintage")
                continue

            oid, why = land_through_index(root, target, new_dest, new_src, data, to_commit, index0,
                                          entry_path=old_path)
            if oid is None:
                # NO ARM REACHES THIS, and the skip announces itself rather than passing for
                # coverage. `land_through_index` fails only when the TARGET's own git refuses —
                # a rejected blob write, a mode `update-index` will not take, a worktree file
                # `checkout-index` cannot replace — and this suite manufactures none of those; the
                # two older call sites above are in exactly the same position. What it leaves is a
                # moved file whose bytes are still the pre-move ones, reported and not re-stamped.
                r.fail(f"'{row['path']}' could not be landed in place: {why}. The row is NOT advanced, "
                       f"and a re-run retries it" if in_place else
                       f"'{row['path']}' was moved to '{new_dest}' and the bytes could not be "
                       f"landed: {why}. The move is staged and the row is NOT advanced, so a re-run "
                       f"sees the file at its new path with its old vintage")
                continue
            # THE FOUR FIELDS, REWRITTEN TOGETHER. `path` and `source` carry the new spelling, which
            # is what makes the NEXT run's classification correct; `commit` advances to `to_commit`
            # and `gov_oid` becomes gov's blob at the NEW source there, because those two are
            # meaningless apart and DEPL-dCarriedReceipt-7's preamble refuses a receipt that pairs
            # one vintage's `commit` with another's `gov_oid`. `oid` records what the target now
            # holds — equal to `gov_oid` on the raw arm by construction, and deliberately different
            # on the merge arm, where it reads "this row carries something gov did not ship".
            row["path"], row["source"] = new_dest, new_src
            row["gov_oid"] = blob_oid(c["theirs_new"])
            row["oid"] = oid
            row["sha256"] = _sha(data)
            row["commit"] = to_commit
            row["version"] = _resolve_ver_at(row)
            if in_place:
                changed.append(new_dest)
            else:
                renamed.extend([old_path, new_dest])
            # The DESTINATION line. The verdict row above names the old path, which is the only
            # spelling the receipt had when it was printed; where the file went is the other half,
            # and it ends in the byte arm rather than in a path so that nothing parsing this output
            # for a row's verdict can mistake this line for one.
            if in_place:
                print(f"  in place         [{row.get('role')}] {new_dest} · source {new_src} · "
                      f"bytes {byte_arm}")
            else:
                print(f"  moved            [{row.get('role')}] {old_path} -> {new_dest} · "
                      f"bytes {byte_arm}")
        elif v == "withdrawn":
            # ---- DEPL-dCarriedReceipt-11 S8 + S9. THE ENGINE'S ONLY UNGUARDED DELETE, CLOSED. What
            # ---- stood here removed a tracked file from a repository gov does not own — unlinked
            # ---- it, `git rm`-ed it and dropped its row — with no flag, no order and no way for
            # ---- anything downstream to notice, and it did so on the same verdict a gov RENAME
            # ---- produces, which is how the replacement was never landed either.
            #
            # The report and the ORDER are unconditional under `--write`; the DELETION needs
            # `--write-withdrawals`, which defaults OFF. That flag is a SCOPE flag and not a
            # `--force`: it enables a narrower class of action and overrides no refusal. The order is
            # written either way, because a deletion that happened and a deletion that was withheld
            # are both things the operator has to be able to read afterwards.
            # TOOL-dSafePassage-9 S1. A WITHDRAWN HOOK FRAGMENT IS UNWIRED FIRST, before any
            # deletion, because `--unwire` reads the fragment. Declined by the target-code switch or
            # failed, the entry stays wired, one line says so, and the fragment is not deleted.
            _frag_kept = False
            if str(row["path"]).endswith(".fragment.json"):
                if not _rerender_on:
                    _frag_kept = True
                    print(f"govkit update — hooks: {row['path']} left WIRED — GOVKIT_RERENDER=0 is "
                          f"exported, and unwiring runs the target's own settings-merge.py; the "
                          f"fragment is kept")
                elif remove_wired_fragments(target, receipt.get("files") or [], [row["path"]],
                                            "update", cause="withdrawn"):
                    _unwired_withdrawn.setdefault(str(row.get("kit")), []).append(row["path"])
                else:
                    _frag_kept = True
            _why = ("NOTHING was deleted: its hook entry could not be taken out of the settings "
                    "file first, and the line naming it says why."
                    if write_withdrawals and _frag_kept else
                    "It WAS deleted: this run carried --write-withdrawals."
                    if write_withdrawals else
                    "NOTHING was deleted. `update` no longer removes a tracked file from a "
                    "repository gov does not own on the strength of a verdict alone. Re-run with "
                    "--write-withdrawals if this file really should go.")
            # RE-KEYED WITH THE OTHER TWO, and NOT collected into `_orders_written`: this writer had
            # the identical basename collision, and the reap below can never reach its output.
            write_row_order(outbox, "withdrawn", row["path"], render_row_order(
                "withdrawn", row, to_commit,
                f"gov's tree holds no blob for that source at the requested vintage, and "
                f"no rename pair at >= {RENAME_SIMILARITY_PERCENT}% similarity names a "
                f"replacement for it.\n\n{_why}\n"))
            if not write_withdrawals or _frag_kept:
                withheld += 1
                continue
            if dp.is_file():
                dp.unlink()
            deleted.append(row["path"])
            # And DROP the row. Keeping it leaves the receipt and the sidecar claiming a file gov no
            # longer ships and the target no longer has, which unit 5's integrity loop then reports
            # forever — every updated target permanently red, from a successful update.
            withdrawn_rows.append(row)
        elif v == "diverged":
            if c["ours"] is None:
                # OURS is now read from the target's object database rather than off its disk, so
                # this is the one new way it can be missing: the index names a blob the odb does not
                # hold. NO ARM REACHES THIS, and the skip announces itself rather than passing for
                # coverage — manufacturing a corrupt object database is not something this suite
                # does, and merging against a silent `b""` would drop the operator's whole side.
                r.fail(f"'{row['path']}' is diverged and its index blob {str(c['ours_oid'])[:12]} "
                       f"does not read back from the target's object database — refusing to merge "
                       f"against bytes this verb could not obtain")
                continue
            # DEPL-dCarriedReceipt-9 S6. A row that PROVED a rung and has since diverged is
            # reconciled rather than raw-written, and what makes that work is WHAT THE THREE-WAY IS
            # HANDED: the rung applied to BOTH `base` and `theirs`, so it cancels in the
            # base-to-theirs diff and `git merge-file` sees only gov's semantic change. `ours` is
            # left alone — it is already in the target's own spelling, which is the spelling the
            # merged result must come out in. Without this, a `relocate` row hands the merge a base
            # that spells gov's prefix where the target's copy does not, so every line naming a path
            # reads as an operator edit and the whole file conflicts.
            _b3 = derive_carried_by_rung(c["carry"], c["base"] or b"",
                                         resolve_row_needles(needles, row))
            _t3 = derive_carried_by_rung(c["carry"], c["theirs"],
                                         resolve_row_needles(needles, row))
            merged, how = three_way(c["ours"], _b3, _t3)
            if how == "conflict":
                conflicts += 1
                # S3. THE FOUR FILES ARE THE ONES THE MERGE WAS HANDED, carried rung included, so
                # the printed line reproduces `candidate` byte for byte.
                _cdir, _cline = write_conflict_candidate(outbox, row, _b3, c["ours"], _t3, merged)
                _orders_written.add(write_row_order(
                    outbox, "conflict", row["path"],
                    f"# update conflict — {row['path']}\n\n"
                    f"carry  {c['carry'] or '(none — the difference is a local delta)'}\n"
                    f"base   {base_commit} sha {_sha(c['base'])}\n"
                    f"ours   target index  sha {_sha(c['ours'])} oid {c['ours_oid']}\n"
                    f"theirs {to_commit} sha {_sha(c['theirs'])}\n\n"
                    f"The file was left BYTE-IDENTICAL. Resolve by hand, then re-run `update`.\n\n"
                    f"candidate {_cdir}/candidate\n"
                    f"files     {_cdir}/base {_cdir}/ours {_cdir}/theirs\n"
                    f"reproduce {_cline}\n"))
                r.fail(f"'{row['path']}' diverged and the three-way conflicts — left untouched, "
                       f"order written")
            else:
                oid, why = land_through_index(root, target, row["path"], row.get("source"),
                                              merged, to_commit, index0)
                if oid is None:
                    r.fail(f"'{row['path']}' merged cleanly and could not be landed: {why}")
                    continue
                # DEPL-dCarriedReceipt-8 S1. THE TWO IDENTITIES SPLIT HERE, and this is the one
                # branch where they must. `gov_oid` is GOV's blob at the row's `commit`, and
                # `commit` advances to `to_commit` two lines below, so the only bytes that can name
                # it are gov's own at that vintage — `c["theirs"]`, which `classify_row` already
                # read through `blob_at`. `oid` is what the TARGET now holds, which is the merge
                # result. Nothing the target produced may reach `gov_oid`, ever.
                #
                # WHY THIS IS THE WHOLE UNIT. Stamping the merge result into gov's identity made the
                # NEXT run read `ours == gov_oid` — the target does hold the merged bytes — so
                # `o_state` came back `equal`, the grid's `("equal", "differs")` cell said `stale`,
                # and the raw arm above overwrote the adopter's edit and reported it as a clean
                # write with zero conflicts. Reproduced end to end at 9ddcc5c9: local line count 1
                # after the merge, 0 after the update that followed it, rc 0 and no finding printed.
                # After `-7` the same stamp instead disagrees with its own evidence, so S9's
                # preamble refuses the WHOLE run for good and the target can never be updated
                # again — a different symptom of one defect, measured on `-7`'s tip before this.
                #
                # The permanence falls out rather than being flagged: these two now differ, so the
                # row's OURS axis reads `differs` on every later run, and `differs` reaches only
                # `patched` and `diverged` — neither of which is in `RAW_WRITE_VERDICTS`. An adopter
                # who later reverts the edit by hand puts the index blob back to `gov_oid` and the
                # row rejoins the raw arm on its own — what a stored boolean would get wrong.
                #
                # DEPL-dCarriedReceipt-9 S12, on the other arm that writes bytes gov does not hold.
                # `c["theirs"]` here is gov's UN-CARRIED blob — S6 rewrote only what was handed to
                # `three_way`, never the row's evidence — so `gov_oid` still names a blob gov's own
                # tree holds at `to_commit`, and a carried row's `oid != gov_oid` afterwards reads
                # "carries a rung" for the same reason the restore arm's does.
                row["gov_oid"] = blob_oid(c["theirs"])
                row["oid"] = oid
                row["sha256"] = _sha(merged)
                row["commit"] = to_commit
                row["version"] = _resolve_ver_at(row)
                changed.append(row["path"])
    if _held_prev is not None and len(r.problems) > _held_prev[2] and _held_prev[0]:
        _add_held(_held_prev[0], _held_prev[1])
    # ---- HOLD BY COUNT END

    # NO `git add` OVER `changed`. S5 already staged every one of those paths from gov's own bytes;
    # re-adding them would re-CLEAN what the smudge filter just produced, and a filter pair that does
    # not round-trip exactly would replace gov's blob with a near-miss nobody asked for. The staging
    # this verb owes is done, and it is done from the blob rather than from the disk.
    if deleted:
        for _sw_p in deleted:
            upgrade_steps.write_staging_line(target, _sw_p, None)
        git_pathspec(target, ["rm", "-q", "--ignore-unmatch"], deleted)

    # ---- DEPL-dSealedTally-1 S2. MOVED HERE, AND THE BLOCK IS SPLIT ------------------------
    # This half decides and WRITES. It used to sit ~400 lines below, after the whole
    # verify-and-rollback pass, which meant its `snap_rows` entries were appended to a
    # structure nothing read again: the pass reads `snap_rows` at `touched_kits` and at the
    # restore loop, and both are finished before the old position. So the landing was the one
    # write in this verb outside the guard that rolls a failed target back.
    #
    # IT MOVES NO EARLIER THAN THIS. It needs `withdrawn_rows`, which the write loop above
    # builds, so the end of that loop is the earliest position available.
    #
    # AND IT RUNS BEFORE THE RE-RENDER BELOW, which is build dPolishedVitrine's round-1 F2 and a
    # measured defect rather than tidiness. A kit whose `[[regenerate]]` reads a template the
    # receipt has never named gets that template ONLY through this landing. With the re-render
    # first, the introducing update ran the render against a tree that did not hold its input:
    # `missing shipped copy`, exit 1, an `r.fail`, and on the next run no row touched the kit, so
    # the regenerate never fired again and no sequence of updates produced the render. Reproduced
    # on a `review-harness` install at prefix `scripts` taken from 24f8c712 to that unit's tip.
    # Nothing here reads anything the re-render writes, so the two blocks swap without a cost.
    #
    # THE TALLY DID NOT COME WITH IT. Its `unclaimed sources:` summary stays below the pass,
    # because a rolled-back landing is removed from `_landed_new` DURING the pass -- printing
    # the list up here would report a landing the rollback is about to undo.
    # ======================= DEPL-dRatifiedSeam-1 S3 — THE UNCLAIMED SOURCE =====================
    # WHY `update` COULD NOT DO THIS. Its whole row walk starts at `rows_all = receipt.get("files")`
    # — the RECEIPT's rows. A destination gov's descriptor declares and the receipt has never named
    # is not in that list, so it was invisible to every verdict, every write arm and every count.
    # Not refused, not reported: absent from the question. An adopter's only route was to land it
    # by hand in a repository gov does not own, which is where a mistake costs most.
    #
    # THE OWNER RULED THIS IN (`DEPL-dRetiredFork-13`), over this run's own recommendation of a
    # separate verb. The standing predicate that forbade it is relaxed by S1, and S4 arms the
    # direction that still binds, so the destructive half is not what moved.
    #
    # THE DECLARED SET IS `resolve_entry`'s, NOT A SECOND WALK. `apply` already resolves exactly
    # this — every landable destination a descriptor declares for this target — and a second
    # enumeration would be two answers to one question about which files a kit owns.
    _claimed_paths = {str(f.get("path")) for f in (receipt.get("files") or [])}
    # A DESTINATION THE WALK ALREADY DECIDED ABOUT IS NOT UNCLAIMED — IT IS DECIDED, and the first
    # cut of this block did not know the difference. It landed `tools/demo/twin-a.txt` and
    # `twin-b.txt`, which are the two destinations of a rename the walk had just REFUSED as
    # ambiguous ("one row cannot move to several, and picking one would be a guess"). Landing both
    # manufactures the very ambiguity the refusal exists to preserve, and it broke four arms of the
    # fixture that grades that refusal. Found by the suite, which is what S5 predicted a cascade
    # would look like and why it asked for each arm to be dispositioned rather than counted.
    #
    # `rename_dests` is the walk's own map of every destination the rename machinery considered, so
    # excluding it needs no second opinion about what a move is. Withdrawn rows are excluded for the
    # same reason: this run decided to remove them, and re-landing them in the same run would be the
    # verb arguing with itself.
    _decided = {str(f.get("path")) for f in withdrawn_rows}
    # DEPL-dSealedTally-2. NARROWED TO ACTUAL RENAME DESTINATIONS, and this is the half the
    # eager fill made mandatory. `rename_dests[eid]` is the kit's FULL source-to-destination
    # map, not a rename-only one, so taking every value made `_decided` the whole declared
    # surface of every kit the map held. That was latent while the fill was lazy: it only ran
    # for a kit with a rename that reached it, and a run with NO renames left the map empty,
    # which is why the landing worked at all. Filling eagerly turned the latent bug live and
    # the `-RS1` arms caught it -- nothing could ever land as unclaimed again.
    #
    # So the set is built from the sources gov actually RENAMED, which is what its name and
    # its comment always claimed. `renames` maps old source to new source; the destination of
    # a new source is what the rename machinery decided, and nothing else is.
    for _m in rename_dests.values():
        for _new_src in renames.values():
            _decided.update(_m.get(_new_src) or [])
    _landed_new: list[str] = []
    _refused_new: list[tuple[str, str]] = []
    # DEPL-aHalvedInstall-5 S3. Which kit, and which gov source, each destination this loop CONSIDERS
    # belongs to — recorded before any refusal can fire, so the decision after the loop covers every
    # `_refused_new` entry without a branch at each of its eight sites.
    _refused_from: dict[str, tuple[str, str]] = {}
    # ---- HOLD BY LANDING DECISION BEGIN — refusals here are decided once, after the loop.
    # F4 — `--kits` BINDS THIS LOOP TOO. It narrows `rows_all` and does not touch `claimed`, so a
    # scoped run landed sources for kits the operator EXCLUDED — and because `rename_dests` is only
    # populated over the scoped walk, `_decided` was empty for those kits, so the block re-landed a
    # rename destination it is specifically written not to touch. Measured: `--kits demoa` landed
    # two `demob` paths, one of them a rename target, leaving two copies of one gov source.
    for _eid in (kits or claimed):
        _d0 = descs.get(_eid)
        if not _d0:
            continue
        _dd = _d0[0]
        try:
            # `resolve_entry`'s FIRST argument is GOV's root, not the target — its rule walk
            # reads gov's tree to expand the globs. I passed `target`, so it expanded the
            # ADOPTER's files against gov's descriptor and declared nothing new, and the
            # landing silently found zero on every run. `_cmd_apply` at its own call site
            # spells it `resolve_entry(root, ...)`, which is the line I should have copied.
            _ctx0 = target_context(target, deploy, _eid, _dd)
            _res0 = resolve_entry(root, _dd, _ctx0)
        except Refusal:
            # A descriptor that cannot resolve for this target is ALREADY reported by the row walk
            # above; re-reporting it here would be the second answer this block exists to avoid.
            continue
        # AN OPT-IN NOT TAKEN lands nothing new, and says so rather than going quiet
        # (TOOL-aRepatriatedFork-36 rev-3). A destination the receipt already holds is the row
        # walk's to report, so it is not repeated here.
        for _rule0 in _dd.get("files", []):
            if derive_opted_out(_rule0, _ctx0):
                for _s0 in rule_sources(_dd, _rule0):
                    for _dp0, _m0 in resolve_dests(_dd, _rule0, _s0, _ctx0,
                                                   (_dd.get("home") or "").rstrip("/")):
                        if _dp0 not in _claimed_paths:
                            print(f"govkit update — not landed [opt-in] {_dp0} <- {_eid}: "
                                  f"`[kit.{_eid}] {_rule0['opt_in']} = \"yes\"` in "
                                  f".governance/deploy.toml lands it")
        for _dest, _row0 in sorted((_res0.get("writes") or {}).items()):
            if _dest in _claimed_paths or _dest in _decided:
                continue
            _src0 = str(_row0.get("src") or "")
            if not _src0:
                continue
            _refused_from[_dest] = (_eid, _src0)
            # APPLY'S OWN FOUR SKIPS, and this block had NONE of them. `_cmd_apply` declines a row
            # with unresolved tokens, a machine-SCOPED row, a machine-scoped RULE and a LINK rule
            # before it writes anything; landing them here made `update` write what `apply`
            # deliberately refuses.
            #
            # MEASURED, both halves. `kickoff-manifest` is `role = "engine"` (landable),
            # `scope = "machine"`, `link = true`, destination `{user_skills}/session-kickoff`, and it
            # sits in the registry's DEFAULT selection: `apply` printed `SKIPPED`, and the landing
            # block wrote that path as a plain file OUTSIDE the repository and minted a row for it.
            # Separately, a target with no `docs_home` answer got a literal `{docs_home}` directory
            # created and `git add`ed — a row with an unresolved token is not a coverage row, which
            # `resolve_dests`' own docstring records as long since fixed for `apply`.
            #
            # A machine-scoped rule should produce an ORDER, as it does under `apply`, never a write.
            if _row0.get("missing"):
                _refused_new.append((_dest, "its source carries unresolved token(s) "
                                            + ", ".join(sorted(_row0.get("missing") or []))
                                            + " — a row with an unresolved token is not a row"))
                continue
            if _row0.get("scope") == "machine":
                continue
            try:
                _rule0 = (_dd.get("files") or [])[_row0["rule"]]
            except (KeyError, IndexError, TypeError):
                _rule0 = {}
            if _rule0.get("scope") == "machine" or _rule0.get("link"):
                continue
            _abs0 = target / _dest
            # F1 + F2 — CONTAINMENT, THE CHECK EVERY OTHER PRODUCER IN THIS ENGINE ALREADY MAKES.
            # `planned_writes` calls `demand_contained_dest`, `_cmd_apply` calls
            # `demand_contained_rows`, and this verb's own row walk resolves-and-contains. This block
            # called none of them, and `demand_safe_token` admits `.` and `/` because every
            # legitimate token here is a path fragment — so `prefix = "../ESCAPED"` landed four files
            # in a SIBLING directory of the repository the operator named, at exit 0, while `plan`
            # refused the identical configuration. An absolute `C:/…` prefix worked too, because
            # `target / "C:/x"` discards the base entirely.
            #
            # `.resolve()` AND NOT A STRING TEST, because that is what also closes F2: a DANGLING
            # SYMLINK at the destination reads as absent to `.exists()` (which follows links), so the
            # refusal below never fired and `write_bytes` created the file AT THE LINK TARGET,
            # outside the tree, with a sane prefix and no tampering at all. A string-normalised
            # containment check calls `tools/demo/arrival.txt` contained and misses it; resolving the
            # link does not.
            try:
                _res_abs = _abs0.resolve()
                _res_abs.relative_to(target.resolve())
            except (ValueError, OSError):
                _refused_new.append((_dest, "it resolves outside the target repository — a path that "
                                            "escapes the tree the operator named is not a path this "
                                            "verb may write, whatever the descriptor says"))
                continue
            # F3 — NOTHING LANDS INSIDE `.git`. A per-entry `kit = ".git/hooks"` token is admitted by
            # `target_context`, and landing there writes an executable the adopter's next commit
            # runs. The hole is shared with `apply`/`plan` and predates this block; what is new is
            # that `update` can now reach it, so it is closed here and filed for the others.
            try:
                _res_abs.relative_to((target / ".git").resolve())
                _refused_new.append((_dest, "it resolves inside the target's .git directory, where a "
                                            "landed file is repository machinery rather than content"))
                continue
            except ValueError:
                pass
            # AC5 — A DESTINATION THE TARGET ALREADY HOLDS IS A REFUSAL, NEVER AN OVERWRITE. The
            # receipt does not name this path, so gov has no record of putting those bytes there and
            # no basis for calling them stale. Overwriting them would be exactly the silent data loss
            # in somebody else's repository that this verb's read-only default exists to prevent.
            #
            # `lexists`, NOT `.exists()` — F2 again. A symlink is an occupant whether or not its
            # target exists, and the one that does not exist is the dangerous one.
            # A THIRD MID-WRITE READER, taken HERE because the gate below needs it and
            # because after the `git add` the pre-write state no longer exists. An
            # uncaught `Refusal` would abort a part-written target, so it disposes
            # like the other two mid-write readers.
            try:
                _idx_pre, _ = index_read(target, [_dest])
            except Refusal as _pre_idx_err:
                _refused_new.append((_dest, f"the index could not be read before landing "
                                            f"it, so whether the target already holds it "
                                            f"is UNKNOWN: {_pre_idx_err}"))
                continue
            # THE INDEX IS ASKED TOO, not just the disk. `lexists` cannot see a path
            # that is STAGED with no worktree copy, so gov used to overwrite an
            # an adopter blob at exit 0 on any run that was not rolled back.
            if os.path.lexists(_abs0) or _idx_pre.get(_dest) is not None:
                _refused_new.append((_dest, "the target already holds this path and the receipt "
                                            "does not name it, so gov did not put it there"))
                continue
            if not write:
                _landed_new.append(_dest)
                continue
            _blob0 = blob_at(root, to_commit, _src0, batch=batch)
            if _blob0 is None:
                _refused_new.append((_dest, f"gov declares it at {_src0}, which does not resolve "
                                            f"at {to_commit[:8]}"))
                continue
            # F5 — AN `OSError` HERE USED TO ESCAPE AS A TRACEBACK, leaving files already staged in
            # the adopter's index that the receipt does not name and gov can never withdraw.
            # Measured: an adopter file at `tools/demo/sub` makes `mkdir` raise `FileExistsError`,
            # and the run died with `A  tools/demo/aaa.txt` staged and no row for it.
            # F2. THE PRE-WRITE INDEX STATE, read HERE because after the `git add` below it
            # no longer exists. The landing gate refuses a destination `os.path.lexists`
            # finds, but that is a DISK probe and cannot see a path staged with no worktree
            # copy -- so the snapshot must ASK the index rather than assume `absent` from it.
            try:
                _abs0.parent.mkdir(parents=True, exist_ok=True)
                _abs0.write_bytes(_blob0)
            except OSError as _e0:
                _refused_new.append((_dest, f"writing it failed ({_e0.__class__.__name__}), so "
                                            f"nothing was landed for this row"))
                continue
            # THE ROW SHAPE IS `_cmd_apply`'S, NOT AN INVENTION. My first cut wrote five fields —
            # path, source, kit, role, sha256 — and a real receipt row carries nine. The run AFTER
            # this one then failed DEPL-dCarriedReceipt-7's receipt-integrity preamble, because a
            # row missing `commit` and `gov_oid` cannot be attributed to a gov vintage at all.
            # `gov_oid` is the blob gov shipped at `commit` and means that forever; `oid` is the
            # blob the TARGET's index holds and is filled by the staging below, exactly as the
            # apply-side producer documents.
            receipt.setdefault("files", []).append({
                "path": _dest, "role": str(_row0.get("role") or "copy"), "kit": _eid,
                # `_row0` COMES FROM `expand_rules`, WHOSE ROWS ARE `{rule, src, dest, role, miss}`
                # — there is no `version` key and there never was, so `_row0.get("version")` was a
                # vacuous read that stamped every landed row with "". That empty string is a fifth
                # state in a four-state vocabulary, and the per-kit delta report then reads it as a
                # distinct value forever: `MIXED across rows: ['', 'KIT_VERSION=1.0']` for any kit
                # that ever landed one. `_resolve_ver_at` is the resolver this verb already uses for
                # its own rows.
                "version": _resolve_ver_at({"kit": _eid}),
                # `written` is what `_cmd_apply` records and this omitted; a row with no `written`
                # is not the same shape as every other row in the file.
                "written": True,
                "sha256": hashlib.sha256(_blob0).hexdigest(), "gov_oid": blob_oid(_blob0),
                "source": _src0, "commit": to_commit,
            })
            # STAGED HERE, EXPLICITLY. My first cut appended to a name called `staged`, which does
            # not exist in this function — `_cmd_update` stages through `checkout-index` and
            # `update-index`, not through a list. It raised NameError on the WRITE path only, so
            # every read-only run passed and the fixture's second write run caught it. A variable
            # borrowed from another function is a compile-clean way to break exactly one arm.
            # F6 — THE STAGE'S RESULT IS CHECKED, and an ordinary `.gitignore` is why. The return
            # was discarded, so an ignored destination minted a receipt row for a file git never
            # tracked — and every LATER `update` then refused the install forever, blaming the
            # operator: *present in the WORKTREE and absent from its INDEX*. One `--write` wedged
            # the adopter permanently, with no adversary and no tampering.
            upgrade_steps.write_staging_line(target, _dest)
            _add0 = git_pathspec(target, ["add"], [_dest])
            if _add0.returncode != 0:
                # F6. THE ROW GOES BACK TOO. It is minted above, BEFORE this stage, so a
                # refusal here used to unlink the file and leave its row behind -- a receipt
                # naming a path the target does not have and git never tracked, which is
                # the orphan the refusal text below says it is avoiding. Guarded on the
                # path rather than popping blind, so it can only ever remove its own row.
                if receipt.get("files") and receipt["files"][-1].get("path") == _dest:
                    receipt["files"].pop()
                try:
                    _abs0.unlink()
                except OSError:
                    pass
                _refused_new.append((_dest, "git refused to stage it (it is most likely ignored by "
                                            "the target's own .gitignore), so it was removed rather "
                                            "than left as a receipt row for an untracked file"))
                continue
            # `oid` is the blob the TARGET's index holds, which does not exist until the stage
            # above — the same ordering `_cmd_apply`'s producer documents, and the reason that
            # field is filled after staging rather than beside `gov_oid`.
            # `-z` for the reason `gov_tree_mode` records: it moves the terminator and the quoting and
            # not the field order, so field 1 is still the oid over a `_dest` carrying a space.
            _idx0 = subprocess.run(["git", "-C", str(target), "ls-files", "-s", "-z", "--", _dest],
                                   capture_output=True, text=True).stdout.split()
            if len(_idx0) >= 2:
                receipt["files"][-1]["oid"] = _idx0[1]
            _claimed_paths.add(_dest)
            _landed_new.append(_dest)

            # DEPL-dSealedTally-1 S3. THE SNAPSHOT ENTRY, taken here because this is the
            # moment the write happened and the pre-state is known: the destination was
            # REFUSED unless `os.path.lexists` said the target did not hold it, so `absent`
            # is not an assumption, it is the condition that made the landing legal.
            #
            # `index` maps the path to None, which is the marker the snapshot already uses
            # for "no index entry" -- and the restore loop already does the right thing with
            # it: `git rm --cached` then `unlink`. So the file half of the rollback needs no
            # new branch at all. `origin` exists for the half that DOES: the receipt row
            # below was minted by this run and must be removed rather than restored.
            # F2. THE INDEX IS ASKED, NOT ASSUMED. This entry used to hardcode `None` on the
            # strength of the landing gate's `os.path.lexists` refusal -- but that is a DISK probe
            # and cannot see an index entry, so a path staged in the adopter's index with no
            # worktree copy was recorded as absent and the rollback would `git rm --cached` and
            # unlink the adopter's own staged blob instead of restoring it. The rename branch above
            # asks both index and disk and says why; this now does the same.
            snap_rows.append({"kit": _eid, "row": receipt["files"][-1], "paths": [_dest],
                              "origin": "landed", "fields": {},
                              "index": {_dest: _idx_pre.get(_dest)}})
    # ---- HOLD BY LANDING DECISION END
    # DEPL-aHalvedInstall-5 S3. A landing refusal HOLDS its kit only when gov's source is NEW since the
    # receipt's vintage and no `[[decline]]` names the pair. A refusal of a source that vintage already
    # shipped — the target occupying a path for years, an optional token never answered — recurs on
    # every run whatever moves, and holding on it would wedge the kit's updates for good; the closing
    # review's skeptic refused exactly that form. WHAT THIS DOES NOT SEE: a source gov RENAMED into
    # this destination reads as new, which holds conservatively and says so on the HELD BACK line.
    _declined_pairs = {(str(_dr.get("kit")), str(_dr.get("dest")))
                       for _dr in (deploy.get("decline") or []) if isinstance(_dr, dict)}
    for _rd, _rw in _refused_new:
        _rk, _rs = _refused_from.get(_rd, ("", ""))
        if not _rk or (_rk, _rd) in _declined_pairs:
            continue
        # NEW means PRESENT at the vintage this run moves to and ABSENT at the receipt's. The loop
        # resolves gov's descriptor as it stands, so an `update --to` an older vintage meets sources
        # that do not exist there at all — refused as unresolvable, and nothing that could land. The
        # whole suite's [-8] arms found the first cut, which read absent-at-base alone, holding them.
        if (base_commit and _rs and blob_at(root, base_commit, _rs, batch=batch) is None
                and blob_at(root, to_commit, _rs, batch=batch) is not None):
            _add_held(_rk, _rd)
    # ---- HOLD REGION END
    for _eid_h, _paths_h in sorted(_held_kits.items()):
        print(f"govkit update — HELD BACK {_eid_h}: {len(_paths_h)} row(s) refused "
              f"({', '.join(_paths_h)}), so none of this kit's writes from this run will stand")

    # WHAT THE WRITE LOOP ACTUALLY DID, frozen before any rollback edits these lists. The snapshot's
    # population is what the loop was GOING to act on; this is what it reached. A row refused at its
    # own arm — a conflicting three-way, a rename destination the target already holds — is in the
    # first and not the second, and rolling one of those back is not merely wasted: the occupied
    # rename destination is an UNTRACKED operator file whose snapshot entry is `absent`, so the
    # `absent` arm below would unlink bytes this run never wrote and the refusal exists to protect.
    # DEPL-dSealedTally-1 S4. THE LANDED DESTINATIONS COUNT AS WRITTEN. Without this a landed
    # path is classified untouched by the closing tally, which reports it as a file this run
    # never wrote -- while it sits staged in the adopter's index.
    # DEPL-cMendedVintage-10 S2. AND THE PIN BLOCK, when this run wrote it. The rollback loop skips
    # any snapshot path that is not in this set — correctly, because a path this run never touched
    # has nothing to undo — so leaving `.gitattributes` out would make its snapshot entry decorative:
    # recorded, carried through the whole verb, and stepped over at the one moment it is for.
    # DEPL-cMendedVintage-17 S3. AND WHEN THE WITHDRAWAL REMOVED IT, for the same reason: a path
    # missing from this set is stepped over by the rollback loop, and a removal the rollback steps
    # over is a block gov deleted from a repository whose kit then rolled back.
    written_paths = (set(changed) | set(renamed) | set(deleted) | set(_landed_new)
                     | ({_pins_snap["paths"][0]}
                        if (_ga_written or _ga_removed) and _pins_snap else set()))

    # TOOL-dSafePassage-66 S1. A HELD KIT GOES BACK HERE, BEFORE THE FIRST STEP, not in the verify
    # pass after the walk. The hold set is final at the HELD BACK lines above, and every input of the
    # restore is bound by now. Restored there, a walk killed inside a step ended the run first and
    # left the kit at the tip, where the next run's restore found the tip as its pre-run state and
    # the kit never came back (`verdict-printed-before-the-step-that-reverts-it`). The receipt below
    # is written after this, so it records the kit's rows at their pre-run values. Its fragments are
    # never wired and its regenerate never runs, so the restore meets only the write loop's writes.
    # Scoped to `touched_kits`, the verify pass's population: a held kit outside it owns no
    # snapshot row and would only restore the shared attributes row with no order naming it.
    _held_restore: dict[str, tuple] = {}
    for _eid_h in [e for e in touched_kits if e in _held_kits]:
        _held_restore[_eid_h] = write_kit_restore(
            target, _eid_h, receipt, snap_rows, written_paths, _landed_new, withdrawn_rows, [],
            _unwired_withdrawn.get(_eid_h, []), r)

    # ======================= TOOL-dSafePassage-2 S4 — THE UPGRADE-STEP WALK =======================
    # HERE, after the write loop and before the re-render, so a step meets the new vintage's files
    # and the renders, hook wiring and per-kit verify below meet the migrated tree. Oldest first,
    # each step skipped where its witness holds, the receipt advanced per step on disk; a failed or
    # killed step stops the walk with its failure recorded and the steps before it left applied, and
    # no down runs, here or in the verify rollback below. Only on an unscoped run that has no finding
    # yet (§8 F3): a subset of the steps would run a later one before an earlier one out of scope.
    # And only over a receipt at schema 3 or above (TOOL-dSafePassage-78 S2): the first step starts
    # from 3, and the lift to 3 is this run's own stamp below, after the walk, so the next run walks.
    # The condition is `derive_walk_hold`'s, which the preview reads too, with no findings
    # (TOOL-dSafePassage-84). A stopped walk is a finding, so the `gov_commit` stamp below is withheld.
    _sw_pending = [] if rollback else upgrade_steps.derive_pending_steps(root, receipt, to_commit)
    if rollback:
        # TOOL-dSafePassage-4 S5: the reverse walk above took the steps back; none walks forward.
        print("govkit update — steps: not walked — a rollback walks no step forward")
    elif _sw_hold := derive_walk_hold(len(r.problems)):
        print(f"govkit update — steps: not walked — {_sw_hold} · {len(_sw_pending)} pending")
    else:
        # TOOL-dSafePassage-62 S1. THE ROWS THE WRITE LOOP STAMPED REACH THE DISK BEFORE THE FIRST
        # STEP, `gov_commit` unmoved. Below schema 4 the walk persists nothing (TOOL-dSafePassage-15
        # S1), so a step killed here left a receipt naming the old bytes for every file the loop moved,
        # and a rollback read each one as an adopter's edit and kept it. Above schema 4 the walk's
        # first record writes the same receipt; this closes the window before it.
        write_install_receipt(target, receipt_path, receipt, attest=(root, to_commit))
        _sw_walk = upgrade_steps.run_step_walk(root, target, receipt_path, receipt, _sw_pending)
        print(f"govkit update — steps: {_sw_walk['pending']} pending · {_sw_walk['applied']} applied "
              f"· {_sw_walk['skipped']} skipped · stopped at {_sw_walk['stopped'] or 'none'}")
        if _sw_walk["stopped"]:
            r.fail(f"the upgrade-step walk stopped at {_sw_walk['stopped']}: {_sw_walk['failure']}"
                   + (f" — {_sw_walk['order']} says what to run by hand" if _sw_walk["order"] else "")
                   + ". The steps before it stay applied; the next `update --write` resumes there")

    # ======================= DEPL-dRetiredFork-3 S1 + S2 — RE-RENDER AND REGENERATE =============
    # BYTES LANDING IS NOT AN UPDATE FINISHING. `UPDATE_ROLE["rendered"]` is `"adopter"` but the
    # disposition CAPS at report, and no `[adopt].argv` is spawned anywhere in this verb — the only
    # subprocess it runs per kit is `[check].argv`, a verifier. So every rendered destination goes
    # ONE VINTAGE STALE on every update. Measured at one adopter: NINE rendered rows, including three
    # SKILL.md files and both binding protocols, plus the two CI jobs that byte-compare them.
    #
    # ON BY DEFAULT SINCE DEPL-cMendedVintage-7, and `GOVKIT_RERENDER=0` is the entire revert: no
    # release, no code change, one exported value. It shipped dark under the charter's dark-landing
    # rule — the first release to execute target-side code lands off and is flipped after in-place
    # verification against a fixture — and both halves of this expression were run against a scratch
    # install before the commit that moved it. Two preconditions had to be true first and were: the
    # argv that destroyed an adopter file at any prefix but gov's own is fixed
    # (DEPL-cMendedVintage-6), and every declared regenerate has been run for real.
    #
    # WHAT THE FLIP MOVED IS THE BLAST RADIUS, NOT THE TRUST BOUNDARY, and conflating the two would
    # claim a safety property this default does not buy. The argv was gov's before and is gov's now;
    # what changed is that it runs for every operator on every `--write` rather than only for one who
    # opted in. A defect in any kit's regenerate now reaches all of them.
    #
    # THE ARGV IS ALWAYS GOV'S. It comes from a gov-authored descriptor and NEVER from the target's
    # `deploy.toml`. That is the trust boundary section 5 names: the code runs in the target's tree
    # under the operator's uid, so a check running under the run's own uid can be defeated by whoever
    # runs it — and the mitigation is that the target never supplies the argv, not that the uid is
    # trusted.
    _rr_ran: list[str] = []
    _rr_composition: list[str] = []   # PLAY-dOrderedCharter-34 S6: the delta lines the regenerates print
    _rr_declined: list[tuple[str, str]] = []
    # DEPL-cMendedVintage-1 S1. A STRICT SUBSET OF `_rr_declined`, and the subset is the point: it
    # holds ONLY the declines that are about a render going stale, because those are the ones whose
    # consequence is the kit's own `[check]` reding on a step THIS RUN chose not to perform. The
    # verify pass below reads it to refuse a rollback it would otherwise cause itself.
    #
    # THE INERT DECLINE IS NOT IN HERE, and that exclusion is the unit's whole safety margin. A
    # target holding a kit inert chose that posture; if its check reds after this run moved bytes,
    # this run is what broke it and the rollback is correct. Widening this dict is how the change
    # turns from "stop punishing a kit for a step we declined" into "stop rolling anything back".
    #
    # A DICT RATHER THAN A SET because the order file's first sentence IS the decline string, and
    # re-deriving that prose at the verify site would be a second copy of it.
    _rr_stale: dict[str, str] = {}
    # DEPL-aRepatriatedFork-17 S1. Per kit whose declared argv ran: the pre-argv index entry and
    # worktree bytes of every path it is declared to write, and the status it left behind.
    _rg_snap: dict[str, dict] = {}
    # DEPL-dRemeasuredRender-1 S2. The kits whose declared argv was REFUSED, so their rendered rows
    # keep the record from before this run rather than being re-measured over a render nobody accepted.
    _rr_refused: set[str] = set()
    # DEPL-dRemeasuredRender-3. The kits whose argv exited NON-ZERO through an accepted outcome, to
    # that outcome's `means`. Every shipped `ok` outcome with a non-zero exit is a stop that renders
    # nothing (memory-tree `not-rendered-here`, lexicon `no-project-layer`), so acceptance is not a
    # render, and re-measuring those rows would certify untouched bytes at this vintage.
    _rr_norender: dict[str, str] = {}
    # DEPL-dRemeasuredRender-4 S1. Per kit, the holes its early probe called undischarged and what
    # their re-probe needs, kept for the step after the verify pass.
    _hu_late: dict[str, tuple] = {}
    if write:
        for _eid in touched_kits:
            _d, _ = descs[_eid]
            # S3 non-goal — A KIT THE TARGET HOLDS DELIBERATELY INERT IS NOT RUN, and the run says
            # so. Running its adopter is a POSTURE FLIP, which is exactly why "just run apply" was
            # never the workaround for any of this.
            if _eid in read_inert_kits(deploy):
                _rr_declined.append((_eid, "the target holds this kit INERT; running its adopter "
                                           "would flip a posture the target chose"))
                continue
            # DEPL-aHalvedInstall-4 S2. A HELD kit's engine is half old and half new right now, and the
            # verify pass below puts the new half back. Its regenerate would run over that mixture —
            # the observed failure — and write renders the rollback would then have to chase. NOT
            # entered in `_rr_stale`: that set is the verify pass's declined-red exit, which leaves a
            # kit's writes STANDING, and a held kit's writes must not stand.
            if _eid in _held_kits:
                _rr_declined.append((_eid, f"a row of this kit was refused this run "
                                           f"({', '.join(_held_kits[_eid])}), so the kit is HELD BACK "
                                           f"whole and its re-render would run over a half-landed "
                                           f"engine"))
                continue
            # S1 IS NOT BUILT, AND THE REASON IS A MEASUREMENT RATHER THAN A PREFERENCE. The
            # spec asks `update` to run the kit's `[adopt].argv`. Run against an adopted tree,
            # `memory-tree`'s adopter takes one of exactly two branches, and NEITHER re-renders:
            # with its marker present it prints "already scaffolded — nothing to do" and exits
            # 0, and with the marker absent it REFUSES the tree as foreign and exits 1, which
            # that kit declares as the outcome `refused-foreign-tree`. Both were reproduced on a
            # fixture. So the adopter cannot refresh a stale rendered row: it is a no-op on the
            # happy path and a refusal off it, which is correct behaviour for an ADOPTER and is
            # why re-adoption was never the missing piece.
            #
            # A DECLARED `[[regenerate]]` BLOCK IS THEREFORE THE WHOLE MECHANISM: a narrow argv
            # whose one job is to re-render, with no adoption guard to trip over.
            _regen = _d.get("regenerate") or []
            if not _regen:
                # NOT `continue`. A kit that ships rendered rows and declares no regeneration is
                # the actual live defect -- its artifacts go one vintage stale on every update --
                # and a silent skip here would report that state as a clean run. TOOL-dRetiredFork-29.
                if any(str((_row or {}).get("role")) == "rendered"
                       for _row in (_d.get("files") or [])):
                    _why_rr = ("this kit ships `rendered` rows and declares no "
                               "[[regenerate]] argv, so they stay one vintage "
                               "stale; its adopter cannot do this job")
                    _rr_declined.append((_eid, _why_rr))
                    _rr_stale[_eid] = _why_rr
                continue
            if not _rerender_on:
                _why_rr = ("the re-render step is OFF (GOVKIT_RERENDER=0 is exported); "
                           "its artifacts are one vintage stale until it is run")
                _rr_declined.append((_eid, _why_rr))
                _rr_stale[_eid] = _why_rr
                continue
            _ctx_rr = target_context(target, deploy, _eid, _d)
            # DEPL-aHalvedInstall-1 S3. SAY WHAT THE RENDER IS ABOUT TO REFUSE ON, BEFORE IT RUNS.
            # A declared render key the conf lacks, or a hole the target has not discharged, used to
            # surface only as the adopter's own refusal below — an unfilled placeholder with no key
            # named. These lines change NOTHING about the disposition: the argv still runs and its own
            # outcome still decides, because declining it would land the templates over a stale render.
            _cf_rr = (_d.get("config") or {}).get("file")
            for _k, _st in read_conf_key_gaps(target, _d, ("required_keys_render",)):
                print(f"govkit update — CONF GAP {_eid}: {_cf_rr} "
                      + (f"is {_st}" if _k is None else
                         f"key {_k} is {_st}, and the kit declares it required to render"))
            _own_rr = {f.get("source") for f in receipt.get("files") or []
                       if f.get("role") == "adopter-owned"}
            _hw_rr = {h.get("id"): h.get("why", "") for h in _d.get("hole", [])}
            # DEPL-dRemeasuredRender-2 S1. THE EARLY PROBE STATES NO VERDICT. A probe that
            # byte-checks the rendered artifact — lexicon's `lexicon-ratified` runs its adopter's
            # `--check` — fails here and passes once the render below has run, so "is undischarged"
            # printed here was a false red the same run's verify contradicted. The probe stays HERE,
            # because naming a hole before a render that refuses on it is its purpose; its verdict
            # is the re-probe's below.
            _hu_rr: list[str] = []
            for _hid, _hv, _hd in run_hole_probes(_eid, _d, _ctx_rr, target, list(claimed), _own_rr):
                if _hv == "undischarged":
                    _hu_rr.append(_hid)
                    print(f"govkit update — HOLE {_eid}: '{_hid}' probes undischarged before the "
                          f"render (probe exit {_hd}); probed again after it — "
                          f"{(_hw_rr.get(_hid) or 'no reason declared').splitlines()[0]}")
            # DEPL-aRepatriatedFork-17 S1. A ROLLBACK COVERS WHAT THE RE-RENDER WROTE. The argv
            # below writes outside `written_paths`, so a kit rolled back after it kept its renders.
            # Snapshotted HERE, before the first argv, from the kit's own `rendered`/`generated`
            # receipt rows plus every path a block's optional `writes` list names. The worktree
            # STATUS is taken too, so a path the argv wrote and nothing declared can be named.
            _rg_set = {str(f.get("path")) for f in receipt.get("files") or []
                       if f.get("kit") == _eid and f.get("role") in ("rendered", "generated")}
            for _b in _regen:
                for _w in (_b.get("writes") or []):
                    _s, _m = resolve_tokens(str(_w), _ctx_rr)
                    try:
                        if not _m:
                            _rg_set.add(demand_contained_dest(_s, f"kit '{_eid}' [[regenerate]].writes"))
                    except Refusal as _esc:
                        r.fail(f"kit '{_eid}': a [[regenerate]].writes path is not snapshotted — {_esc}")
            _rg_paths = sorted(p for p in _rg_set if p)
            _rg_index, _ = index_read(target, _rg_paths) if _rg_paths else ({}, set())
            _rg_snap[_eid] = {
                "paths": _rg_paths, "index": {p: _rg_index.get(p) for p in _rg_paths},
                "bytes": {p: ((target / p).read_bytes() if (target / p).is_file() else None)
                          for p in _rg_paths},
                "status": read_worktree_status(target)}
            for _blk in list(_regen):
                _argv = _blk.get("argv") or []
                if not _argv:
                    continue
                _res = [resolve_tokens(a, _ctx_rr)[0] for a in _argv]
                _out = run_target_argv(_res, target)
                _rr_composition += derive_composition_lines(_out.stdout)
                # THE EXIT CODE GOES THROUGH THE DECLARED PROBE, exactly as `_cmd_apply`'s
                # CONFIGURE step does, and NOT through `rc != 0`. Writing the naive test here
                # would have failed every update that touched `memory-tree`, whose adopter
                # SEEDS ITS CONF AND STOPS BY DESIGN -- a declared, accepted, non-zero outcome.
                # DEPL-dRetiredFork-5 taught `check` this same lesson one unit ago; the third
                # caller learning it independently is the argument for the helper existing.
                # THE SAME INVERSION WAS WRITTEN HERE TOO, and was latent only because no
                # descriptor declares a `[[regenerate]]` block yet — it would have armed itself on
                # the first one. Same rule as `run_kit_check`: a satisfied probe on a zero exit is
                # good, and `ok` decides a non-zero one.
                _oc_rr = classify_outcome(target, _d, _ctx_rr, _out.returncode)
                _bad = not outcome_accepted(_out.returncode, _oc_rr,
                                            declares_outcome_for(_d, _out.returncode))
                _rr_ran.append(f"{_eid}: {' '.join(_res)} -> exit {_out.returncode}"
                               + (f" ({_oc_rr.get('means')})" if _oc_rr else "")
                               + ("  REFUSED" if _bad else ""))
                if _out.returncode != 0 and not _bad:
                    _rr_norender.setdefault(_eid, str((_oc_rr or {}).get("means") or "(unnamed)"))
                if _bad:
                    _rr_refused.add(_eid)
                    # WHAT HAPPENS NEXT IS SAID, NOT PROMISED. This sentence used to promise that
                    # the verification below "rolls this run back", and for a kit declaring
                    # `[check] none` nothing can: its verify is `landed-unmeasured` and restores
                    # nothing, so the promise sat above `rolled back 0` with every write still
                    # staged (build dPolishedVitrine, round-1 F2). Even a kit WITH a check is
                    # rolled back only on a green-to-red transition, so neither branch promises.
                    _has_check = bool((_d.get("check") or {}).get("argv"))
                    # TOOL-aRepatriatedFork-42 rev-3 (review I1): the argv's own REASON, which its
                    # stderr carries and this line used to capture and drop, so the operator was
                    # told a code and sent to repair a render nobody had said was wrong.
                    _why_rr = [ln.strip() for ln in (_out.stderr or "").splitlines() if ln.strip()]
                    r.fail(f"kit '{_eid}': the declared re-render/regenerate argv exited "
                           f"{_out.returncode} and no declared outcome accepts that, so the "
                           f"receipt is not re-stamped. "
                           + (f"Its stderr ended: {' | '.join(_why_rr[-3:])}. " if _why_rr else
                              "It printed nothing to stderr. ")
                           + ("This kit's own [check] runs next and rolls its writes back only "
                              "if it passed before this run and fails after; a check already red, "
                              "or one blind to the render, leaves them standing"
                              if _has_check else
                              "This kit declares no [check] argv, so nothing below can roll its "
                              "writes back: they stay staged, and the render has to be repaired "
                              "by hand before the next update"))
            # DEPL-dRemeasuredRender-2 S2 + S3. Only the holes the early probe called undischarged
            # are probed again, accepted argv or refused. The re-probe itself waits for the verify
            # pass (DEPL-dRemeasuredRender-4 S1), which can still roll this render back.
            if _hu_rr:
                _hu_late[_eid] = (dict(_d, hole=[h for h in _d.get("hole", [])
                                                 if h.get("id") in _hu_rr]),
                                  _ctx_rr, _own_rr, _hw_rr)
            # S1. What THIS kit's argv changed, by status entry, so an undeclared write has a name.
            _rg_after = read_worktree_status(target)
            _rg_before = _rg_snap[_eid]["status"]
            _rg_snap[_eid]["touched"] = sorted(
                p for p in set(_rg_after) | set(_rg_before) if _rg_after.get(p) != _rg_before.get(p))
    # THE COUNTS STAY GATED: they are the re-render STEP's own report, and a flag-off run ran
    # nothing, so "0 argv run" would be a report about a step that did not happen.
    if _rerender_on:
        print(f"govkit update — re-render: {len(_rr_ran)} argv run, "
              f"{len(_rr_declined)} declined")
        for _line in _rr_ran:
            print(f"govkit update —   ran {_line}")
        _rr_relayed = [ln for ln in _rr_composition if derive_delta_tag(ln) not in _drift_tags]
        print(f"govkit update — composition: {len(_rr_relayed)} line(s)"
              + (f", {len(_rr_composition) - len(_rr_relayed)} the unit drift already printed"
                 if len(_rr_relayed) != len(_rr_composition) else ""))
        for _line in _rr_relayed:
            print(_line)
    # DEPL-cMendedVintage-1 S4 — THE DECLINES ARE NOT GATED, and this SUPERSEDES half of
    # DEPL-dRetiredFork-3's AC6, which asked for output byte-identical to the pre-change run while
    # the flag is off. That criterion bought a safe dark landing for a step that printed nothing and
    # did nothing. As of this unit a decline DECIDES whether a kit's writes are reverted, so it is
    # no longer decoration and silence is the defect: with the gate in place, the only record the
    # operator sees of the thing that decided the disposition was nothing at all.
    for _eid, _why in _rr_declined:
        # A SKIP THAT LOOKS LIKE A PASS IS THE CLASS THIS BUILD KEEPS CLOSING. Every declined kit is
        # named with its reason, so "nothing re-rendered" is never read as "nothing needed it".
        print(f"govkit update —   DECLINED {_eid}: {_why}")

    # ======================= TOOL-aRepatriatedFork-11 S3 — WIRE THE LANDED HOOK FRAGMENTS ========
    # AFTER the regenerate and BEFORE verify, because a kit whose `[check]` grades its own wiring
    # reds on a fragment that landed as a bare file, and the verify pass then rolls the whole kit
    # back rather than wiring it. It runs target-side code, so it rides the ONE switch this verb
    # already has for that (section 8 F1): GOVKIT_RERENDER=0 declines it and says so.
    _wired_new: dict[str, list[str]] = {}
    if write:
        _fr_landed = set(changed) | set(renamed) | set(_landed_new)
        _fr_skip = read_inert_kits(deploy) | {str(f.get("kit")) for f in receipt.get("files") or []
                                              if f.get("kit") not in touched_kits}
        # TOOL-aRoutedQuill-5 S4. THE RUN WHOSE WRITES ADD settings-merge TO THE RECEIPT wires every
        # fragment the receipt claims, because each one landed UNWIRED for want of it — the card
        # fragments a default install has carried since kickoff-manifest shipped them. Later runs
        # wire only what they land, so an adopter's deliberate unwire stays unwired (owner D7).
        if "settings-merge" in gained:
            _fr_landed |= {str(f.get("path")) for f in receipt.get("files") or []
                           if str(f.get("path", "")).endswith(".fragment.json")}
            _fr_skip = read_inert_kits(deploy)
        # DEPL-aHalvedInstall-4 rev-3 (closing review M3). A HELD kit's fragments are not wired: the
        # merge would write its half-landed command into settings.json, and a stale command it
        # rewrites in place is not one `remove_wired_fragments` can take back. Said per fragment,
        # because a skip that looks like nothing happened is the class this build closes. The line is
        # read off the SAME set the merge is handed, so it cannot announce a skip the merge does not
        # make; `run_fragment_merges` honouring that set is the fragment-wiring arm's own assertion.
        _fr_skip |= set(_held_kits)
        for _fp in sorted(str(f.get("path")) for f in receipt.get("files") or []
                          if f.get("kit") in _fr_skip and f.get("kit") in _held_kits
                          and f.get("path") in _fr_landed
                          and str(f.get("path")).endswith(".fragment.json")):
            print(f"govkit update — hooks: {_fp} landed UNWIRED — its kit is HELD BACK this run, "
                  f"so wiring it would write a command the rollback then takes away")
        if _rerender_on:
            _wired_new = run_fragment_merges(target, receipt.get("files") or [], _fr_landed,
                                             _fr_skip, "update")
        else:
            for _fp in sorted(p for p in _fr_landed if p.endswith(".fragment.json")):
                print(f"govkit update — hooks: {_fp} landed UNWIRED — GOVKIT_RERENDER=0 is exported, "
                      f"and wiring runs the target's own settings-merge.py")
        # TOOL-aRoutedQuill-5 S4. A GAINED entry's ADOPTER runs once, as `apply`'s CONFIGURE runs it:
        # `update` never re-runs an installed kit's adopter, but a gained kit was never configured.
        # `agent-cap`'s is what wires its built-in `Workflow|Agent` entry, which is no fragment. Same
        # argv twice runs once; same switch as the fragment wiring, and a held kit is not configured.
        _ran_gained: set[tuple[str, ...]] = set()
        for _ge in gained:
            _d_g = descs[_ge][0]
            # Resolved in the `via` entry's context where one is declared (TOOL-dRedressedBar-15),
            # so a shared script is one resolved argv at every prefix and the dedup below runs it
            # once; `_ctx_g` stays this entry's, for the classification.
            _res_g = tuple(resolve_adopter_argv(target, deploy, _ge, descs))
            if not _res_g or _ge in _held_kits or _ge in read_inert_kits(deploy):
                continue
            _ctx_g = target_context(target, deploy, _ge, _d_g)
            if _res_g in _ran_gained:
                continue
            if not _rerender_on:
                print(f"govkit update — default-gained {_ge}: adopter NOT run — GOVKIT_RERENDER=0 is "
                      f"exported, and configuring runs target-side code")
                continue
            _ran_gained.add(_res_g)
            # BOUND for its stderr (TOOL-dRedressedBar-11 S3), which a refusal below ends with.
            _proc_g = run_target_argv(_res_g, target)
            _rc_g = _proc_g.returncode
            _oc_g = classify_outcome(target, _d_g, _ctx_g, _rc_g)
            print(f"govkit update — default-gained {_ge}: adopter exit {_rc_g}"
                  + (f" — {_oc_g.get('means')}" if _oc_g else ""))
            if not outcome_accepted(_rc_g, _oc_g, declares_outcome_for(_d_g, _rc_g)):
                r.fail(f"kit '{_ge}': its adopter exited {_rc_g} on the update that gained it, and no "
                       f"declared outcome accepts that"
                       + (". Its stderr ended: " + " | ".join(
                           [ln.strip() for ln in _proc_g.stderr.splitlines() if ln.strip()][-3:])
                          if (_proc_g.stderr or "").strip() else ". It printed nothing to stderr"))

    # ======================= DEPL-dCarriedReceipt-14 S4..S8 — POST-WRITE VERIFICATION ============
    # Every byte this run was going to move has moved. Now ask each TOUCHED kit the one question it
    # already knows how to answer about itself — its own `[check].argv`, the same declaration
    # `cmd_check` runs — and compare that answer against the BASELINE taken before the write.
    #
    # THE ROLLBACK KEYS ON THE TRANSITION, never on the after-state alone, and that is the whole
    # difference between a verifier and a wedge. On the after-state alone, an adopter carrying ONE
    # unrelated local red in a touched kit reverts every correct write on EVERY run, forever: the
    # `r.fail` below reaches the `if r.problems` arm, `gov_commit` never advances, and §3 refuses
    # the `--force` that would otherwise be the way out. Red-before-and-red-after is reported as
    # pre-existing and left alone. What that trade costs is narrower and is stated rather than
    # implied: a kit already red keeps its writes, so a genuinely broken merge inside THAT kit lands
    # unobserved, because a binary check cannot tell "still broken" from "newly broken".
    #
    # IT RUNS UNCONDITIONALLY UNDER `--write`. There is no flag, in any spelling, because an opt-in
    # verifier verifies the runs that were already careful.

    # DEPL-cMendedVintage-24 S5. THE CLASS LEFT-SHIFT, and the reason this unit is not just one more
    # name in a list. The defect it closes was a hand-maintained membership test that had to be
    # re-derived every time a verb learned to write a role it previously only read, with no signal at
    # all when nobody did. This asks the question the other way round: every path this run actually
    # wrote that the receipt CLAIMS must have been in the population the precondition graded. It reds
    # on the next such widening, whoever forgets the guard, and it reds inside the run that did it.
    #
    # SCOPED TO RECEIPT-CLAIMED PATHS, and that is not a softening. `_landed_new` holds destinations
    # the receipt does not name BY CONSTRUCTION — the landing gate refuses one the target already
    # holds — and a `renamed` row contributes a destination minted during this run. Unqualified, this
    # would red on every landing and every rename, which is a guard nobody can leave armed. A write
    # at a path OUTSIDE the receipt is outside this guard's population, which is the shipped rule the
    # refusal message itself ends with.
    #
    # WHAT IT DOES NOT SEE: a kit's declared `[[regenerate]]` argv writes target-side under its own
    # authority, keyed on the kit rather than on a receipt row, and its destinations never enter
    # `written_paths` — so this tally is silent about them and so is the precondition.
    # DEPL-cMendedVintage-26 S3. `_graded_paths` IS NOT DERIVED HERE. Both sides of this comparison
    # are taken above the write loop, beside each other, for the reason recorded there.
    _ungraded = sorted(p for p in written_paths
                       if p in _receipt_paths and p not in _graded_paths)
    if _ungraded:
        r.fail(f"this run WROTE receipt-claimed path(s) that its own dirty-path precondition never "
               f"graded: " + ", ".join(_ungraded) + " — the declared writing set and what this verb "
               f"actually writes have come apart, so an operator's uncommitted work at those paths "
               f"was staged without being checked and a rollback would restore over it. Add the "
               f"disposition that writes them to the declared set, or stop writing them")

    n_verified = n_unverified = n_rolled = n_preexisting = n_declined_red = 0
    # DEPL-cMendedVintage-13 S3. WHICH KITS THIS RUN REVERTED, by name rather than by count. The
    # gate-leg emission below subtracts them: a leg emitted for a kit whose engine this run put back
    # records coverage for files that are no longer there. `n_rolled` alone cannot answer that — it
    # is arithmetic, and the question is membership. DECLINED RED and PRE-EXISTING RED are
    # deliberately NOT in here: their writes STAND, so their legs belong in the population.
    _rolled_kits: set[str] = set()
    for eid in touched_kits:
        d, _ = descs[eid]
        ctx_v = target_context(target, deploy, eid, d)
        # DEPL-dSealedTally-1. `.get`, NOT `[]`, and the refusal is aimed at the NEXT unit
        # that widens `touched_kits` rather than at this one. A missing baseline here used to
        # be a `KeyError` traceback inside a repository gov does not own, mid-write.
        _base_v = baseline.get(eid)
        if _base_v is None:
            raise Refusal(
                f"kit {eid!r} reached the verify pass with no baseline, so there is "
                f"nothing to compare its check against, and a rollback decision here would be a "
                f"guess. `touched_kits` was widened without widening the baseline loop beside it; "
                f"the two are derived together and must stay that way")
        was, _was_detail, was_rc = _base_v
        now, now_detail, now_rc = run_kit_check(eid, d, ctx_v, target)
        exits = f"exit {'no-launch' if was_rc is None else was_rc} -> " \
                f"{'no-launch' if now_rc is None else now_rc}"

        # S8. THE SKIP ANNOUNCES ITSELF. A `[check] = { none = "…" }` and an argv carrying an
        # unresolved token both land here, and a check that could not run is not a pass — so it is
        # counted apart from verified rather than swelling it.
        # DEPL-aHalvedInstall-4 S3. A HELD kit is rolled back WHATEVER its check says, so it skips
        # both exits that leave writes standing — the unmeasured one, which every `[check] none` kit
        # takes, and pre-existing red — and enters the restore below by its own condition.
        _held_v = _held_kits.get(eid)
        if now == "landed-unmeasured" and not _held_v:
            n_unverified += 1
            print(f"govkit update — verify {eid}: {was} -> {now}{now_detail} · UNVERIFIED: nothing "
                  f"measured this kit's writes, which is not the same as measuring them green")
            continue

        # S6. PRE-EXISTING RED, the only escape from the wedge. Its writes stand, nothing is rolled
        # back, and no `r.fail` — so the run completes and the receipt re-stamps.
        if was == "landed-but-inert" and now == "landed-but-inert" and not _held_v:
            n_preexisting += 1
            (outbox / f"update-preexisting-red-{eid}.md").write_text(
                f"# {eid} was already red before this update\n\n"
                f"check  {check_argv_of(d, ctx_v) or '(the kit declares no argv)'}\n"
                f"{exits}\n"
                f"vintage {base_commit} -> {to_commit}\n\n"
                f"This kit's own check failed BEFORE this run wrote anything and failed again "
                f"after, so this run did not break it and nothing was rolled back. Its writes "
                f"stand and the receipt re-stamps.\n\n"
                f"WHAT THIS DOES NOT SAY: a binary check cannot tell `still broken` from `newly "
                f"broken`, so a bad merge inside THIS kit would land unobserved. Fix the standing "
                f"red, then re-run `update` to get this kit verified again.\n",
                encoding="utf-8", newline="\n")
            print(f"govkit update — verify {eid}: {was} -> {now} · {exits} · PRE-EXISTING RED: not "
                  f"rolled back, and this run is not what broke it")
            continue

        # S5. GREEN BEFORE, RED AFTER: this run broke it, and only this kit is undone.
        if _held_v or (was == "adopted" and now == "landed-but-inert"):
            # DEPL-cMendedVintage-1 S2. THE ARM NOW HAS TWO EXITS, and this is the first: a kit
            # whose check reds because of a RENDER STEP THIS RUN DECLINED is not a kit this run's
            # bytes broke. The old single exit ran the kit's own `[check]` — the program whose job
            # is to ask whether the render happened — and then reverted correct bytes on the red it
            # had caused itself. Because a rolled-back run takes the `if r.problems` arm and
            # withholds the `gov_commit` re-stamp, the next run classified identically and decided
            # identically: measured at two adopters as five rollbacks and three kits that could not
            # advance at any number of retries.
            #
            # THE TEST SITS AT THE TOP OF THE ARM, not inside the path loop, and that placement is
            # what leaves the RECEIPT ROW alone as well as the bytes: the `for k in ROLLBACK_FIELDS`
            # block that reverts the row sits INSIDE that loop, so skipping the loop skips the
            # revert for free and no second guard is needed.
            #
            # THE RUN STILL FAILS. What changes is that the writes STAND; the verdict does not go
            # green. Suppressing the `r.fail` here would convert a wedge into a silent data problem,
            # which is strictly worse than the wedge.
            if eid in _rr_stale and not _held_v:
                n_declined_red += 1
                _why_dr = _rr_stale[eid]
                # A DISTINCT FILENAME, modelled on the `update-preexisting-red-` writer above —
                # which already exists for exactly this class, a red that is not this run's doing.
                # Reusing `update-rollback-<eid>.md` would make the operator's only record of the
                # event a document whose every sentence is about paths that were put back.
                (outbox / f"update-declined-red-{eid}.md").write_text(
                    f"# {eid} is red because of a render step this run DECLINED\n\n"
                    f"{_why_dr}\n\n"
                    f"check  {check_argv_of(d, ctx_v) or '(the kit declares no argv)'}\n"
                    f"{exits}\n"
                    f"vintage {base_commit} -> {to_commit}\n\n"
                    f"This kit's check passed before this run and fails after it, but the cause is "
                    f"the declined step named above and NOT the bytes this run wrote. Nothing was "
                    f"rolled back: this run's writes stand, its receipt row keeps the values this "
                    f"run gave it, and the receipt is NOT re-stamped, so the next run "
                    f"re-classifies these rows from the vintage they are actually at.\n\n"
                    f"WHAT TO FIX: the declined step, not the merge. Either declare a "
                    f"[[regenerate]] argv for this kit, or run this update again with no "
                    f"GOVKIT_RERENDER=0 in the environment, since the step is on by default — "
                    f"whichever the sentence above names. Until the render is "
                    f"refreshed this kit's check stays red at every run.\n",
                    encoding="utf-8", newline="\n")
                print(f"govkit update — verify {eid}: {was} -> {now} · {exits} · DECLINED RED: not "
                      f"rolled back — {_why_dr}")
                r.fail(f"kit '{eid}' passed its own check before this run and fails it after: "
                       f"{exits}. This run DECLINED the step that would have refreshed it — "
                       f"{_why_dr} — so its writes were NOT rolled back and an order was written "
                       f"under .governance/outbox/")
                continue
            n_rolled += 1
            _rolled_kits.add(eid)
            if _held_v:
                # TOOL-dSafePassage-66 S2. RESTORED ALREADY, before the first upgrade step: this
                # prints and orders what that restore did, and puts nothing back a second time.
                restored, removed_landed, unrestored, untouched, kept_withdrawn = _held_restore[eid]
            else:
                restored, removed_landed, unrestored, untouched, kept_withdrawn = write_kit_restore(
                    target, eid, receipt, snap_rows, written_paths, _landed_new, withdrawn_rows,
                    _wired_new.get(eid, []), _unwired_withdrawn.get(eid, []), r)

            # DEPL-aRepatriatedFork-17 S1. THE RE-RENDER'S OUTPUTS COME BACK TOO, through the same
            # two plumbing calls the loop above makes, plus the snapshot's own worktree bytes: the
            # argv wrote the worktree, and `checkout-index` would hand back the index's copy rather
            # than the file the target actually held. A path already equal to its snapshot is left
            # alone. Afterwards every path this kit's argv changed that still differs is NAMED.
            _rg = _rg_snap.get(eid) or {}
            _rg_left: list[str] = []
            _rg_reverted: list[str] = []
            for p in _rg.get("paths") or []:
                _was_b, _was_i = _rg["bytes"].get(p), _rg["index"].get(p)
                _now_b = (target / p).read_bytes() if (target / p).is_file() else None
                if _now_b == _was_b:
                    continue
                upgrade_steps.write_staging_line(target, p, None if _was_i is None else _was_i[1])
                if _was_i is None:
                    subprocess.run(["git", "-C", str(target), "rm", "-q", "-f", "--cached",
                                    "--ignore-unmatch", "--", p], capture_output=True, check=False)
                else:
                    subprocess.run(["git", "-C", str(target), "update-index", "--add", "--cacheinfo",
                                    f"{_was_i[0]},{_was_i[1]},{p}"], capture_output=True, check=False)
                if _was_b is None:
                    (target / p).unlink()
                else:
                    (target / p).parent.mkdir(parents=True, exist_ok=True)
                    (target / p).write_bytes(_was_b)
                # A receipt row is `restored` like every other; a path only `writes` declares is
                # no receipt row, so it is `reverted`, a verb the order spells apart.
                if p in _receipt_paths:
                    if p not in restored:
                        restored.append(p)
                elif p not in _rg_reverted:
                    _rg_reverted.append(p)
            if _rg:
                _st_now = read_worktree_status(target)
                for p in sorted(set(_rg.get("paths") or []) | set(_rg.get("touched") or [])):
                    if p in _rg["bytes"]:
                        _still = ((target / p).read_bytes() if (target / p).is_file()
                                  else None) != _rg["bytes"][p]
                    else:
                        _still = _st_now.get(p) != _rg["status"].get(p)
                    if _still:
                        _rg_left.append(p)
                        print(f"govkit update — verify {eid}: still differs after the rollback: {p} "
                              f"— this kit's [[regenerate]] argv wrote it and no snapshot covered "
                              f"it; name it in that block's `writes` list")

            # The three lists are what the closing line counts, and a rolled-back path is not a
            # write that stands. Both spellings of a restored rename leave `renamed` together, so
            # its `// 2` stays a pair count.
            for p in restored:
                for lst in (changed, deleted, renamed):
                    while p in lst:
                        lst.remove(p)

            (outbox / f"update-rollback-{eid}.md").write_text(
                (f"# {eid} was HELD BACK — this run refused a row of it, so none of its writes "
                 f"stand\n\n" if _held_v else
                 f"# {eid} was rolled back — its own check reds on what this run wrote\n\n")
                + f"check  {check_argv_of(d, ctx_v) or '(the kit declares no argv)'}\n"
                f"{exits}\n"
                f"vintage {base_commit} -> {to_commit}\n\n"
                + (f"This run REFUSED {', '.join(_held_v)} of this kit, so the kit could not land "
                   f"whole: a kit half at the new vintage and half at the old one is the state this "
                   f"rollback exists to prevent, whatever its check says ({exits}). Every path"
                   if _held_v else
                   f"This kit's check PASSED before this run and FAILS after it, so this run is what "
                   f"broke it. Every path")
                + f" marked `restored` below — and ONLY those — was put back to "
                f"the index entry it had before the first byte moved, and its receipt row with it. "
                f"Every path marked `removed` was one this run LANDED: it had no earlier state to "
                f"return to, so it was deleted and the row this run minted for it was dropped. "
                f"Every path marked `NOT restored` is one the rollback could not return at all; "
                f"its own line says what refused and what its receipt row now holds. No other "
                f"kit was touched: a green kit's write is correct and reverting it to punish a "
                f"sibling discards a good result.\n\n"
                + "".join(f"restored  {p}\n" for p in restored)
                + "".join(f"removed   {p}\n" for p in removed_landed)
                # DEPL-cMendedVintage-2 S3. ASSEMBLED PER PATH FROM THE PREDICATE THAT DECIDED IT,
                # never from `unrestored` as one list. The containment refusal fires BEFORE the
                # `p not in written_paths` test, so its path is excluded by `_left` and its row IS
                # reverted with the rest of its entry -- printing it under the sentence below would
                # claim the bytes are this run's and that the row stayed forward, and both are
                # false. The report and the revert read one predicate or they disagree.
                # DEPL-cMendedVintage-18 S3. A THIRD SENTENCE, because a path this run DELETED is
                # not a path this run REWROTE and the restore sentence is false of it: nothing was
                # left "at this run's values" -- the run's value for a withdrawal was the file's
                # absence, and the row it would have dropped is the only record of the bytes still
                # staged there.
                + "".join(
                    f"NOT restored {p} — {_why_u}; "
                    + ("this run WITHDREW it and the rollback could not finish putting it back, so "
                       "its receipt row was KEPT rather than dropped — the reason above says how "
                       "far the restore got, and that row is the only thing still naming this "
                       "path\n"
                       if p in kept_withdrawn else
                       "the rollback did not return it, so its receipt row was LEFT at this run's "
                       "values rather than claiming a pre-run state the tree does not have\n"
                       if p in written_paths else
                       "nothing was written for it and its receipt row was reverted with the rest "
                       "of its entry\n")
                    for p, _why_u in unrestored)
                # F7. BOTH LISTS. This line used to fire whenever `restored` was empty, so a
                # rollback that really did REMOVE a landing told the operator that nothing had
                # happened -- printed directly beneath the `removed` line contradicting it.
                # `unrestored` JOINS THE TEST for the same reason the `removed` list did: this line
                # says every path was refused BEFORE it was written, which is false of a path that
                # was written and then could not be put back — and it would print directly beneath
                # the block naming those paths.
                + ("(nothing to restore: every path this kit owns was refused before it was "
                   "written)\n" if not restored and not removed_landed and not unrestored else "")
                + "".join(f"left alone {p} — this run never wrote it, so there is nothing here to "
                          f"undo\n" for p in untouched)
                + "".join(f"reverted  {p} — this kit's [[regenerate]] argv wrote it under its "
                          f"`writes` list, and its pre-run bytes were put back\n"
                          for p in _rg_reverted)
                + "".join(f"still differs {p} — this kit's [[regenerate]] argv wrote it and no "
                          f"snapshot covered it, so the rollback could not return it\n"
                          for p in _rg_left)
                + f"\nThe receipt is NOT re-stamped, so the next run re-classifies these rows from "
                  f"the vintage they are actually at. "
                + ("Resolve each refused row's conflict order under .governance/outbox/, then re-run "
                   "`update`; the kit lands whole once no row of it is refused.\n" if _held_v else
                   "Resolve by hand — most often the clean three-way merge that produced this is "
                   "plausible and wrong — then re-run `update`.\n"),
                encoding="utf-8", newline="\n")
            print(f"govkit update — verify {eid}: {was} -> {now} · {exits} · "
                  + (f"HELD BACK ({', '.join(_held_v)} refused) · " if _held_v else "")
                  + "ROLLED BACK · "
                  + (" ".join(restored + removed_landed)
                     if (restored or removed_landed) else "(no path restored)"))
            r.fail(f"kit '{eid}' was HELD BACK: this run refused {', '.join(_held_v)} of it, so "
                   f"every write this run made for it was ROLLED BACK to its pre-run index entry "
                   f"rather than leaving the kit half updated; an order was written under "
                   f".governance/outbox/" if _held_v else
                   f"kit '{eid}' passed its own check before this run and fails it after: "
                   f"{exits}. Its writes were ROLLED BACK to their pre-run index entries and an "
                   f"order was written under .governance/outbox/")
            continue

        n_verified += 1
        print(f"govkit update — verify {eid}: {was} -> {now} · {exits} · verified")

    for eid in orphan_kits:
        print(f"govkit update — verify {eid}: NOT VERIFIED — this run moved rows the receipt "
              f"attributes to that kit and its own `kits` list does not claim it, so there is no "
              f"descriptor to ask and no check to run")

    # S4's `not-run`, bounded to CLAIMED kits. An unclaimed registry entry is NOT one of these:
    # `available (not installed)` above already printed it, and a second line about the same kit is
    # two answers to one question in the output of the verb built to end silent partial installs.
    not_run = [e for e in claimed if e not in touched_kits]
    for eid in not_run:
        print(f"govkit update — verify {eid}: not-run — this run moved no path this kit owns, so "
              f"its check was executed neither before nor after")
    # EVERY COUNT PRINTS, including the zeros. An absence is never coverage, and a silent
    # pre-existing-red tally would hide exactly the kits nothing verified.
    print(f"govkit update — verify: verified {n_verified} · unverified {n_unverified} · "
          f"not-run {len(not_run)} · rolled back {n_rolled} · pre-existing red {n_preexisting} · "
          f"declined red {n_declined_red}")

    # ---- DEPL-cMendedVintage-14 S3 + S4 + S5. THE REAP. Nothing has ever removed a conflict order,
    # ---- so an operator who resolved a conflict kept reading the order saying it was still open.
    # ----
    # ---- AT THE END, AFTER THE WRITE LOOP, and the ordering IS the migration rather than tidiness.
    # ---- An order written by an earlier vintage carries the old key, so it is not in this run's set
    # ---- and is reaped — and where its conflict is still live the loop above has ALREADY rewritten
    # ---- it under the new key, so the target is never without one. Reaping first reaches the same
    # ---- end state through a window in which the target has no order at all, and a run can die
    # ---- inside that window.
    # ----
    # ---- NO `if write:` GUARD, for the reason the gate-leg step below records about its own
    # ---- absence: the read-only run RETURNS at the preview hundreds of lines above, so the
    # ---- condition cannot be false and a could-not-fail branch is the shape this file bans. The
    # ---- case it would be guarding against is real and would be silent — a read-only run wrote no
    # ---- order, so its set is empty and every order in the outbox is "stale" to it.
    # ----
    # ---- THE GLOB IS THE GUARD, not a filter, and it is scoped to `update-conflict-*.md` alone. A
    # ---- CONFLICT order records a STATE that every run re-derives, which is exactly what makes its
    # ---- absence information. A WITHDRAWAL order records an ACTION that happened or was withheld,
    # ---- and its row then LEAVES the receipt, so no later run can re-derive it — the property
    # ---- `update-rollback-` and `update-preexisting-red-` share. `apply`'s machine and hole orders
    # ---- are recorded in the receipt's own `orders` list, which `check` asserts against disk, so
    # ---- reaping one would red the target's install check. Only the first kind is reapable.
    if kits:
        # A SCOPED RUN CLASSIFIED A SUBSET OF THE RECEIPT'S ROWS, so an order belonging to a row
        # outside the scope is not stale — it is UNEXAMINED. Deleting it destroys the only record
        # that that row is still conflicted, silently, in a repository gov does not own.
        print(f"govkit update — reap: SKIPPED, this run is scoped to {len(kits)} kit(s) and an "
              f"order it did not write may belong to a row it never classified")
    else:
        _reap_names, _reap_failed = [], []
        for _stale in sorted(outbox.glob("update-conflict-*.md")):
            if _stale in _orders_written:
                continue
            try:
                _stale.unlink()
            except OSError as _reap_err:
                # REPORTED BY NAME, never fatal. A stale order left on disk is the state the target
                # was already in, and failing the run over it would withhold the receipt re-stamp
                # for a file whose only reader is a human.
                _reap_failed.append(f"{_stale.name} ({_reap_err})")
                continue
            _reap_names.append(_stale.name)
            # DEPL-aRepatriatedFork-17 S3. The order's candidate directory goes with it: its four
            # files describe the same conflict, and a live one was rewritten above under this run.
            _cand = outbox / _stale.stem
            if _cand.is_dir():
                for _cf in _cand.iterdir():
                    upgrade_steps.write_staging_line(
                        target, f".governance/outbox/{_stale.stem}/{_cf.name}", None)
                    _cf.unlink()
                _cand.rmdir()
                subprocess.run(["git", "-C", str(target), "rm", "-r", "-q", "-f", "--cached",
                                "--ignore-unmatch", "--", f".governance/outbox/{_stale.stem}"],
                               capture_output=True, check=False)
            # THE INDEX IS UNSTAGED WITH THE FILE, for the reason the `update-pins.md` reap above
            # records in full: a target that COMMITS its outbox otherwise hands the renormalize
            # below a pinned path missing from the worktree, and gov refuses over its own deletion.
            _reaped.add(f".governance/outbox/{_stale.name}")
            upgrade_steps.write_staging_line(target, f".governance/outbox/{_stale.name}", None)
            subprocess.run(["git", "-C", str(target), "rm", "-q", "-f", "--cached",
                            "--ignore-unmatch", "--", f".governance/outbox/{_stale.name}"],
                           capture_output=True, check=False)
        # THE ZERO PRINTS TOO. A silent reap is indistinguishable from a reap that never ran.
        print(f"govkit update — reap: removed {len(_reap_names)} stale conflict order(s)"
              + (": " + " ".join(_reap_names) if _reap_names else ""))
        for _f in _reap_failed:
            print(f"govkit update — reap: could NOT remove {_f} — left on disk, which is the state "
                  f"this target was already in")

    # ---- DEPL-cMendedVintage-10 S3 + S4. THE RENORMALIZE, which is the other half of the pin write
    # ---- rather than a separate feature: a newly pinned path whose INDEX blob is CRLF keeps it, and
    # ---- the only other verb that repairs one is the verb this unit exists to stop recommending.
    # ---- The pin without it is a declaration nothing acts on.
    # ----
    # ---- LAST, AFTER THE ROLLBACK PASS. `git add --renormalize` re-stages a population far wider
    # ---- than anything this run wrote, and the snapshot cannot undo a re-stage of a path it never
    # ---- recorded. Before the write loop it would exclude every path this run is about to land,
    # ---- which is precisely the set whose index blob can be wrong.
    if _ga_written:
        if r.problems:
            print(f"govkit update — renormalize: SKIPPED, this run has {len(r.problems)} finding(s) "
                  f"and re-staging a population wider than the snapshot is the one action the "
                  f"rollback cannot undo")
        else:
            _rn_want = eol_population(target)
            _rn_lf = sorted(p for p, v in _rn_want.items() if v == "lf")
            # GOV'S OWN WRITES ARE NOT SOMEBODY'S WORK-IN-PROGRESS. `git diff HEAD` covers the index
            # and this run has `git add`ed everything it moved, so without the subtraction every
            # normal run finds its own writes and refuses its own renormalize — and the arm asserting
            # the refusal then passes for the wrong reason. `written_paths` is the set the verify
            # pass already derives for exactly this question, landings included; re-enumerating the
            # four lists here would be a second answer that omits them.
            # TOOL-aRoutedQuill-5 S6: a path a `[[regenerate]]` block DECLARES it writes is this run's
            # own write too — memory-tree's `--arm-routing` appends to `.memory-tree.conf`, which is
            # pinned — so it is not somebody's work-in-progress either. Declared paths only, never a
            # status entry an argv merely touched, and only one CLEAN before the argv ran: a path the
            # operator had already dirtied stays theirs, and still refuses the renormalize.
            _rn_ours = written_paths | _reaped | {p for _s in _rg_snap.values()
                                                  for p in (_s.get("paths") or [])
                                                  if p not in (_s.get("status") or {})}
            # NO PATHSPEC, FILTERED HERE, for the reason `git_pathspec`'s own header records:
            # `git diff` rejects `--pathspec-from-file` and a large population as argv is a
            # `WinError 206` on a real adopter. One process, no command line, python does the join.
            _rn_set = set(_rn_lf)
            # `-z` AND A NUL SPLIT, for the reason `_cmd_apply`'s copy of this read records: a
            # whitespace split over a list of paths loses a spaced name to tokenisation and a
            # non-ASCII one to git's C-quoting, and `_rn_set` holds neither spelling.
            _rn_diff = subprocess.run(["git", "-C", str(target), "diff", "--name-only", "-z",
                                       "HEAD"], capture_output=True, text=True)
            _rn_dirty = [p for p in _rn_diff.stdout.split("\0")
                         if p and p in _rn_set and p not in _rn_ours]
            # `deleted` IS REMOVED FROM THE ABSENCE TEST, and this is where this spelling departs
            # from `apply`'s. A path withdrawn under `--write-withdrawals` is legitimately gone from
            # the worktree, so `apply`'s "pinned and missing" reading would refuse the renormalize
            # for a removal this verb had just performed on purpose.
            _rn_gone = set(deleted) | _reaped
            _rn_missing = [p for p in _rn_lf
                           if p not in _rn_gone and not (target / p).exists()]
            if _rn_dirty or _rn_missing:
                r.fail(f"the pinned population is not clean relative to HEAD "
                       f"({', '.join(sorted(set(_rn_dirty + _rn_missing))[:4])}) — refusing the "
                       f"renormalize rather than folding somebody's work-in-progress into an index "
                       f"gov does not own")
            elif _rn_lf:
                for _sw_p in _rn_lf:
                    upgrade_steps.write_staging_line(target, _sw_p)
                git_pathspec(target, ["add", "--renormalize"], _rn_lf)
                print(f"govkit update — renormalize: re-staged {len(_rn_lf)} pinned path(s)")
            else:
                print("govkit update — renormalize: the pin block governs no tracked path in this "
                      "target, so there is nothing to re-stage")

    # ======================= DEPL-dRemeasuredRender-1 — A RENDERED ROW NAMES WHAT ITS RENDER LANDED =
    # HERE, after the verify pass and the renormalize, and not inside the regenerate loop: the verify
    # pass can roll a kit's renders back, and a row stamped before that names bytes the target no
    # longer holds. Both receipt writers below derive `install.sums` from the rows, so the sidecar
    # follows without a write of its own. A row this does not re-measure is KEPT and says why, per row,
    # because a receipt that silently stays stale is the defect this closes. The count prints its zeros.
    # DEPL-dRemeasuredRender-4 S1. THE HOLE VERDICT THAT STANDS, read here for the reason above: a
    # verdict printed inside the regenerate loop described bytes a rollback could then take away.
    # A rolled-back kit is re-probed too, over the bytes the rollback restored, and its line says so.
    for _eid, (_d_hu, _ctx_hu, _own_hu, _hw_hu) in _hu_late.items():
        for _hid, _hv, _hd in run_hole_probes(_eid, _d_hu, _ctx_hu, target, list(claimed), _own_hu):
            print(render_hole_verdict(_eid, _hid, _hv, _hd,
                                      (_hw_hu.get(_hid) or "no reason declared").splitlines()[0],
                                      _eid in _rolled_kits))

    if write and touched_kits:
        _rm_done = _rm_kept = 0
        for _eid in touched_kits:
            _rm_rows = [f for f in receipt.get("files") or []
                        if f.get("kit") == _eid and f.get("role") == "rendered"]
            if not _rm_rows:
                continue
            if _eid in _rolled_kits:
                _rm_why = "its kit was rolled back, and the render with it"
            elif _eid in _rr_refused:
                _rm_why = "its render was refused"
            elif _eid in _rr_norender:
                _rm_why = (f"its render stopped at accepted outcome '{_rr_norender[_eid]}' "
                           f"without rendering")
            elif _eid not in _rg_snap:
                _rm_why = "its render did not run this time (the DECLINED line above says why)"
            else:
                _rm_why = None
            _rm_out = ([(_rm_row, _rm_why) for _rm_row in _rm_rows] if _rm_why else
                       measure_rendered_rows(root, target, _rm_rows, to_commit, _resolve_ver_at,
                                             batch=batch))
            for _rm_row, _rm_w in _rm_out:
                if _rm_w:
                    _rm_kept += 1
                    print(f"govkit update — receipt: KEPT [rendered] {_rm_row.get('path')} — {_rm_w}; "
                          f"its record still names the bytes from before this run")
                else:
                    _rm_done += 1
                    print(f"govkit update — receipt: re-measured [rendered] {_rm_row.get('path')} "
                          f"from the bytes its render landed")
        print(f"govkit update — rendered receipts: {_rm_done} re-measured · {_rm_kept} kept")

    # ---- DEPL-cMendedVintage-13 S2 + S3. THE GATE LEGS, emitted by this verb for the first time.
    # ---- Until this landed they arrived on `apply` and on `adopt` and nowhere else, so every
    # ---- `[[gate_leg]]` gov started shipping reached an adopter only when they re-ran the verb
    # ---- that overwrites engine bytes unconditionally.
    # ----
    # ---- AFTER THE WRITE LOOP AND AFTER THE VERIFY PASS, and both halves are load-bearing. The
    # ---- silenced-leg bar reads the target's index and this run's own writes must count as
    # ---- present, which is why `apply` puts the same call after its stage step. And a kit the
    # ---- verify pass REVERTED must not have its legs recorded by the run that reverted them.
    # ---- After the renormalize too: that re-stages a population wider than anything this run
    # ---- wrote and refuses when the pinned set is dirty, so a manifest written above it would be
    # ---- gov refusing its own write.
    # ----
    # ---- THE POPULATION IS A DECLARATION AND NOT A FILE SET: the receipt's claimed kits, narrowed
    # ---- by this run's `--kits` scope, minus what this run rolled back. A claimed kit whose bytes
    # ---- did not move is STILL in it, and that case is the whole reason this step exists — a leg
    # ---- gov newly declares over a file the target already holds reaches nobody otherwise.
    # ----
    # ---- NO `if write:` GUARD, and its absence is measured rather than assumed: the read-only run
    # ---- RETURNS at the preview above, hundreds of lines before this point, so a guard here would
    # ---- be a condition that cannot be false — the could-not-fail shape this file bans. The
    # ---- preview's own closing line already says nothing was written.
    #
    # `apply` validates the declaration in its PRE-WRITE pass and this verb never validated it at
    # all — while `[gate_runner].file` is a TARGET-supplied path the emission joins onto the target
    # root and WRITES, which is the escape that validator's own header records. Graded against a
    # THROWAWAY report, the shape this verb already uses for the coverage probe below: a declaration
    # defect that predates this run is REPORTED, and never allowed to abort a verb whose bytes have
    # already landed.
    _legs_r = Report()
    try:
        _legs_gr = validate_gate_runner(deploy, _legs_r)
    except Refusal as _legs_err:
        _legs_r.fail(str(_legs_err))
        _legs_gr = {}
    if _legs_r.problems:
        r.fail("this target's [gate_runner] declaration does not validate, so no gate leg was "
               "emitted this run and the bytes this run wrote stand: "
               + "; ".join(_legs_r.problems))
    else:
        _legs_scope = [e for e in claimed
                       if (not kits or e in set(kits)) and e not in _rolled_kits]
        # S5 IS A CLASS AND NOT ONE BRANCH, and the `except` is the half that makes it one. The
        # named `r.fail` inside the emission covers the malformed runner, which is the case with a
        # message worth writing; this covers EVERY OTHER refusal that function can raise on this
        # verb — the leg whose name the target's runner carries and this receipt does not claim is
        # the live one, reachable by any hand-edit made after the install. Each of them aborts
        # `apply` correctly, because `apply` has written nothing when it reaches the step. Here the
        # bytes are already on disk, and an abort leaves the target updated with an un-restamped
        # receipt and no emission: the wedge this unit exists to not ship, one branch over from the
        # branch the spec named. Nothing is swallowed — the message is the refusal's own, verbatim.
        try:
            _legs_emitted, _legs_withheld = write_gate_legs(
                "update", target, deploy, _legs_gr, descs, _legs_scope, receipt,
                set(tracked(target)), r, carry_out_of_scope=True, refuse_bad_runner=False)
            # THE RECEIPT'S OWN SHAPE, written the way `apply` writes it rather than patched in
            # place: a receipt from a vintage predating the field has no `gate_runner` key at all,
            # and an in-place edit of that is a KeyError inside a repository gov does not own.
            receipt["gate_runner"] = {"kind": _legs_gr.get("kind", "absent"),
                                      "file": _legs_gr.get("file"),
                                      "emitted": _legs_emitted,
                                      "legs_withheld": _legs_withheld}
        except Refusal as _legs_stop:
            # THE RECEIPT IS LEFT EXACTLY AS IT WAS, which is the correct ownership answer: no
            # manifest was written, so the rows the last successful run left are still the true set.
            r.fail(f"the gate-leg step refused and no leg was emitted this run: {_legs_stop}. The "
                   f"bytes this run wrote are KEPT and the receipt is NOT re-stamped, so the next "
                   f"run reclassifies from the vintage these rows are actually at")

    # ---- TOOL-aWeldedTribunal-6. THE GAP SET: what gov SHIPS for a kit this target claims and this
    # ---- target does not hold. The classification loop above iterates the RECEIPT, so a file gov
    # ---- newly ships is not in its iteration space AT ALL -- the verb reported the install clean and
    # ---- the adopter found out at the next ImportError. Measured on a live adopter: the lexicon
    # ---- kit's `canon.py` was claimed by `include = "**"`, present in gov at the sha that adopter
    # ---- pulled, reported as a GAP by `plan --coverage`, and still left out by `update --write`;
    # ---- `lexicon.py` imports it at MODULE level, so every entry point of that kit died for six
    # ---- days under a green bar.
    # ----
    # ---- IT RUNS AFTER EVERY REFUSAL THIS VERB ALREADY MAKES, and the placement is a MEASURED
    # ---- correction rather than a preference. The first cut ran it right after `load_deploy`, and
    # ---- `planned_writes` raised on the `-11` escape fixture's out-of-tree prefix -- turning that
    # ---- fixture's GRADED refusal into a hard abort and taking its self-test arm down with it. That
    # ---- is the class `index_read`'s own header records for out-of-tree paths in this same file. A
    # ---- report may never pre-empt a refusal, and it is wrapped so it cannot raise at all.
    _gap_open: list = []
    try:
        _gap_selection = [e for e in (receipt.get("kits") or []) if e in descs]
        if kits:
            _gap_selection = [e for e in _gap_selection if e in set(kits)]
        # THE THROWAWAY REPORT IS HOISTED ABOVE **BOTH** CONSUMERS, and the closing diff review is
        # why. The first cut gave it to `decline_findings` alone and handed `coverage_rows` the run's
        # own `r` -- but `coverage_rows` reaches `planned_writes`, which `r.fail`s on a malformed
        # descriptor, so a coverage PROBE could fail `update --write` AFTER the bytes landed and
        # suppress the receipt re-stamp. The comment two paragraphs down claimed the refusal surface
        # was unchanged while the line above it changed exactly that. A report that can fail the verb
        # is not a report.
        _gr = Report()
        _gaps = coverage_rows(root, target, deploy, descs, _gap_selection, _gr)
        # A DECLINE MAY ONLY HIDE A GAP IN A RUN THAT ALSO GRADES IT. `coverage_rows` does NOT
        # consult the decline registry -- its body filters on kind/missing/tracked and nothing else
        # -- and BOTH existing call sites grade the result themselves. Ungraded, this would print
        # every deliberately declined file as a gap and pin the summary to INCOMPLETE forever for any
        # target with a registry: the crying-wolf failure the decline contract's own header names.
        #
        # THE GRADER GETS A THROWAWAY REPORT (this unit's section 8, F1). `decline_findings` calls
        # `r.fail` on twelve arms and this function returns `r.emit()` on every exit path, so passing
        # the run's own Report would make a malformed or stale [[decline]] row FAIL a write verb
        # operators run constantly, for a defect that has nothing to do with the update. Its problems
        # are PRINTED instead, so nothing is hidden and this verb's refusal surface is unchanged.
        # `check` and `plan` pass their own Report because grading IS their job; this verb's is not.
        _gap_declined: dict = {}
        if _gaps or deploy.get("decline"):
            _gcommit = git(root, "rev-parse", "HEAD").strip()
            _gap_declined = decline_findings(root, target, deploy, descs, _gap_selection,
                                             _gcommit, _gaps, _gr)
        for _p in _gr.problems:
            print(f"govkit update --   probe finding (NOT a verb failure): {_p}")
        # DEPL-cMendedVintage-3. THE JOIN. The landing loop above already decided about most of
        # these destinations and recorded WHY it refused each one; printing the gap set and the
        # refusal set as two disjoint lists left the operator to pair them by eye. Keyed on `dest`,
        # which is the same string both sides carry, so no normalisation is possible to get wrong.
        # The reason is READ from the list rather than re-derived here: a second copy of the refusal
        # strings is the prose-beside-its-source class, and it would drift from the one the operator
        # actually saw on the REFUSED line below.
        #
        # `_landed_new` is deliberately NOT consulted. A landed destination was `git add`ed, so
        # `coverage_rows` -- which filters on `dest not in tracked(target)` -- cannot return it, and
        # a membership test that can never be true is the could-not-fail shape this file bans.
        _refused = dict(_refused_new)
        _gap_open = [g for g in _gaps if _gap_declined.get((g["kit"], g["dest"])) is None]
        for _g in _gaps:
            _st = _gap_declined.get((_g["kit"], _g["dest"]))
            if _st is None:
                # THE RESIDUE SAYS NOTHING IT DID NOT OBSERVE. A destination the rename machinery
                # decided about, or one the landing loop's selection never reached, is in neither
                # list -- and "already handled" for one of those would be exactly the invented
                # claim this unit deletes from the closing line. No reason recorded is no reason
                # recorded; the operator is pointed at the verb that can record one.
                _why = _refused.get(_g["dest"])
                print(f"govkit update --   GAP      [{_g['kit']}] {_g['dest']}   <- {_g['src']}   "
                      + (f"refused: {_why}" if _why else
                         "no refusal reason was recorded for this destination in this run — "
                         "`govkit plan --coverage --emit-declines` prints a [[decline]] skeleton "
                         "for it"))
            else:
                # A DECLINED ROW PRINTS, never vanishes. A gap that disappears from a report without
                # saying why is the exclusion-list shape DEPL-dCarriedReceipt-5 exists to prevent,
                # and the reference call site goes out of its way to avoid it.
                print(f"govkit update --   declined {_st}: [{_g['kit']}] {_g['dest']}")
        # `gap 0` PRINTS. A clean run that printed nothing is indistinguishable from a coverage join
        # that did not run -- `plan --coverage` states that rule and this inherits it.
        print(f"govkit update -- coverage: {len(_gap_open)} undeclined gap(s) of {len(_gaps)} "
              f"across {len(_gap_selection)} claimed entr(y|ies)"
              + ("" if not _gap_open else " -- this install is INCOMPLETE: gov ships these and this "
                                          "target does not hold them, each for the reason on its "
                                          "own GAP line above"))
    except Exception as _ge:
        # LIVENESS. A probe that cannot run SAYS SO rather than printing a reassuring zero, which is
        # the difference between "no gaps" and "the join never ran". It never changes this verb's
        # exit code: a coverage report is not a merge verdict.
        print(f"govkit update -- coverage: UNAVAILABLE ({type(_ge).__name__}: {_ge}). "
              f"That is NOT the same fact as zero gaps -- run `govkit plan --coverage` to see them")

    # EVERY COUNT PRINTS, INCLUDING THE ZEROS, for the reason the verify tally above gives: an
    # absence is never coverage, and a silent zero here would be indistinguishable from a verb that
    # never looked. The read-only run says `would land` because it did not.
    print(f"govkit update — unclaimed sources: {len(_landed_new)} "
          f"{'landed' if write else 'would land'} · {len(_refused_new)} refused")
    for _p0 in _landed_new:
        print(f"govkit update —   {'landed' if write else 'would land'} {_p0}")
    for _p0, _why0 in _refused_new:
        print(f"govkit update —   REFUSED {_p0}: {_why0}")

    if withdrawn_rows:
        receipt["files"] = [f for f in receipt["files"] if f not in withdrawn_rows]

    # A RETIRED ROW A LIVE ROW SUPERSEDES LEAVES (TOOL-dHomeGraded-2 S1). `apply --kits playbook-render`
    # writes the charter template as an `engine` row at the path the retired `playbook` seed rule
    # wrote, and the seed's row stays, so the receipt carries two rows for one path and
    # `install.sums` two hashes for one file, one of them for bytes the tree no longer holds. A
    # `retired-edited` row only keeps the target's bytes while nothing else claims them; once a row of
    # another role owns the path, those bytes are that row's, and the retired row is dropped.
    if write:
        _live_paths = {f.get("path") for f in receipt["files"] if f.get("role") != "retired-edited"}
        _superseded = [f for f in receipt["files"]
                       if f.get("role") == "retired-edited" and f.get("path") in _live_paths]
        for _f in _superseded:
            print(f"  reaped    row '{_f.get('path')}' (retired-edited, kit {_f.get('kit')}) — a live "
                  f"row claims the same path, so the retired row describes bytes the tree no longer holds")
        if _superseded:
            receipt["files"] = [f for f in receipt["files"] if f not in _superseded]

    # The receipt is re-stamped ONLY on a clean run. Stamping it on a run that REFUSED rows is how a
    # schema-1 receipt whose role-distrust arm fired gets promoted to schema 2 — and the next run then
    # skips that guard entirely and overwrites the project-owned file the first run refused to touch.
    # A partial update leaves the receipt describing what it did, at the commit it came from.
    if r.problems:
        _att = write_install_receipt(target, receipt_path, receipt, attest=(root, to_commit))
        print(f"govkit update — attestations: {len(_att)} kit(s) attested at {to_commit[:8]}")
        print(f"govkit update — wrote {len(changed)}, moved {len(renamed) // 2}, "
              f"deleted {len(deleted)}, withheld {withheld}, "
              f"{conflicts} conflict(s). The receipt is NOT re-stamped: this run had findings, and a "
              f"stamp would tell the next run that guards which fired here have already been passed")
        _write_rb_finish(f"not moved, this run had {len(r.problems)} finding(s)")
        return r.emit()

    # TOOL-dSafePassage-3 S5: the re-stamp lifts a schema-1 or schema-2 receipt to 3 and never past
    # it, because schema 4 carries `steps` and only the step govkit/receipt-schema-4 writes that.
    # TOOL-dSafePassage-2 S3: read off the receipt, not the local taken at load — the walk re-read
    # a step's `schema` into it, and the stamp never writes over a field a step wrote.
    # TOOL-dSafePassage-4 S5: under --rollback it never raises a schema either, so a receipt a
    # down lowered keeps the schema the downs left.
    receipt["schema"] = (receipt.get("schema", schema) if rollback
                         else max(receipt.get("schema", schema), 3))
    # DEPL-dGaugedVintage-8 S1. THE STAMP MUST NOT OUTRUN THE ROWS THIS RUN NEVER GRADED. An
    # `evidence: "unattributed"` row is skipped above (`how == "table"` branch) before
    # `classify_row`, by DEPL-dCarriedReceipt-13's ratified design, and it is graded against the
    # receipt's OWN `gov_commit`. Advancing the stamp anyway moves the base that `adopt --re-adopt`
    # would walk from further from the vintage those bytes actually came from, so every update makes
    # the row harder to attribute — a slow loss with no event to notice.
    #
    # The byte-level work above is KEPT either way. Refusing the whole run would punish the operator
    # for a state `adopt` recorded honestly; only the stamp is withheld.
    #
    # DEPL-cMendedVintage-4 S1/S3. THIS REFUSAL HAS NO OVERRIDE, and the remedy names `--pin`.
    # dGaugedVintage-8's override is RETIRED: it wrote no byte that is withheld without it, and its
    # only effect was to advance the base these rows must be attributed FROM, so each use made the
    # condition it overrode harder to clear. Retiring it leaves exactly ONE exit, which is why the
    # remedy below had to be corrected in the same commit — `--re-adopt --write` alone re-runs the
    # identical `derive_attribution` walk over identical bytes to the identical answer, and
    # `--pin <path>=<rev>` is the only input that changes the outcome, because it is what sets
    # `evidence = "pinned"`. The retired flag is named in neither spelling on purpose: its full
    # story is the spec, and leaving the string here would be a second answer to grade.
    ungraded = sum(1 for f in receipt.get("files", []) if f.get("evidence") == "unattributed")
    if ungraded:
        print(f"govkit update — wrote {len(changed)}, moved {len(renamed) // 2}, "
              f"deleted {len(deleted)}, withheld {withheld}, {conflicts} conflict(s). "
              f"The receipt is NOT re-stamped: {ungraded} row(s) carry `evidence: \"unattributed\"` "
              f"and this run graded none of them, so advancing gov_commit would move the base they "
              f"must be attributed from. Clear them with "
              f"`govkit adopt --re-adopt --pin <path>=<rev> --write`")
        _att = write_install_receipt(target, receipt_path, receipt, attest=(root, to_commit))
        print(f"govkit update — attestations: {len(_att)} kit(s) attested at {to_commit[:8]}")
        _write_rb_finish(f"not moved, {ungraded} row(s) carry evidence unattributed")
        return r.emit()

    receipt["gov_commit"] = to_commit
    _att = write_install_receipt(target, receipt_path, receipt, attest=(root, to_commit))
    print(f"govkit update — attestations: {len(_att)} kit(s) attested at {to_commit[:8]}")
    # DEPL-cMendedVintage-4 S3. dGaugedVintage-8 S2's "what it overrode" clause went with the
    # override: reaching here now proves `ungraded` is 0, so the clause could only ever render empty.
    print(f"govkit update — wrote {len(changed)}, moved {len(renamed) // 2}, "
          f"deleted {len(deleted)}, withheld {withheld}, "
          f"{conflicts} conflict(s); receipt re-stamped at {to_commit[:8]}")
    _write_rb_finish(f"moved to {to_commit[:8]}")
    return r.emit()



# ----------------------------------------------------------------- adopt (DEPL-dCarriedReceipt-13)
# THE BOOTSTRAP. Every other verb here moves an install forward; this one writes the receipt an
# already-installed tree never had, by MEASURING that tree against gov's own history. It is the first
# documented path onto the engine for a repository somebody vendored kits into by hand, and the
# audit that motivated it measured zero auto-syncable rows in either live target for exactly one
# reason: `cmd_update` refuses without `.governance/install.json`, and neither target has one.
#
# `evidence` IS THIS UNIT'S FIELD, and it exists because a base an ENGINE INFERRED must never be
# indistinguishable from one a write produced. `apply` stamps `"apply"`; this verb stamps
# `"vintage-match"` for a row whose bytes it proved against a gov commit, `"pinned"` for one an
# operator asserted, and `"unattributed"` for one that matched no vintage at all. The fifth state is
# ABSENCE, on S11's two synthesized classes, and it is NOT a synonym for `"unattributed"` — S7's skip
# keys on the string, so widening it to field-absence would swallow every unlanded row and silently
# delete four dispositions. That reading was in an earlier rev of the spec and was destructive.
# DEPL-aRepatriatedFork-13 S2: `"declared"` is an `adopter-owned` row's — the target SAID it owns the
# bytes, so no vintage is inferred and none is asserted.
EVIDENCE_STATES = ("apply", "vintage-match", "pinned", "unattributed", "declared")


def carry_matches(rung: str, ours: bytes, base: bytes, needles: dict[str, str]) -> bool:
    """Does ONE named rung explain the difference between the target's bytes and gov's?

    `derive_carry_rung` asks the ladder question — WHICH rung, first proof wins — over ONE base.
    `adopt` asks the transposed one: hold the rung, walk the bases (S4). Both are the same three
    proofs and they are spelled ONCE, here, with the ladder calling this rather than repeating it.

    `eol` normalises BOTH sides and that is why this is not `derive_carried_by_rung`: that function
    is the WRITE-path transform, applied to gov's bytes alone so the rung cancels in a three-way
    diff. Normalising one side is the right answer there and the wrong answer to this question — a
    CRLF target compared against an LF-normalised gov blob still differs on every line.
    """
    if rung == "verbatim":
        return ours == base
    if rung == "eol":
        return derive_lf(ours) == derive_lf(base)
    return ours == derive_carried(base, needles)


def derive_attribution(root: pathlib.Path, src: str, ours: bytes, to_commit: str,
                       needles: dict[str, str], batch=None) -> tuple[str, str, str] | None:
    """S3 + S4. The vintage the target's bytes came from, as `(commit, gov_oid, rung)`, or `None`.

    RUNG-MAJOR, NOT RECENCY-MAJOR, and it is load-bearing rather than a preference. Every commit is
    tested at `verbatim` first, then `eol`, then `relocate`, and the NEWEST commit inside the FIRST
    rung that matches wins. Preferring a newer commit at a lossier rung selects a base whose delta
    was never applied to this target, and the three-way then re-applies work the adopter already
    has. The inverse is in the spec's rejected alternatives for that reason.

    `git log <to-rev> -- <src>` and NEVER `--all`. Measured at 9ddcc5c9: gov carries eight commits
    reachable from a ref and not from `HEAD`, several on in-flight branches, and a walk that reaches
    them attributes an adopter to a vintage nobody ever shipped.

    ONE BLOB READ PER COMMIT, cached across all three rungs. The walk is this verb's dominant cost on
    a real adopter — 143 planned writes on the target section 5 names — and re-reading the same blob
    three times would triple it for nothing.
    """
    out = subprocess.run(
        ["git", "-C", str(root), "log", "--format=%H", to_commit, "--", src],
        capture_output=True, text=True, check=False)
    commits = [c for c in out.stdout.split() if c]
    cache: dict[str, bytes | None] = {}

    def base_at(c: str) -> bytes | None:
        if c not in cache:
            cache[c] = blob_at(root, c, src, batch=batch)
        return cache[c]

    for rung in CARRY_RUNGS:
        for c in commits:                      # `git log` emits newest-first, so this IS recency
            base = base_at(c)
            if base is None:
                continue
            if carry_matches(rung, ours, base, needles):
                return c, blob_oid(base), rung
    return None


# DEPL-aRepatriatedFork-17 S5. The pair `adopt --staged --write` stages with its result.
ADOPT_STAGED_RECEIPT = (".governance/install.json", ".governance/install.sums")


# DEPL-aRepatriatedFork-17 S9, §8 F1 (owner, 2026-09-23). A nearest vintage is offered as a pin only
# when at most this fraction of the target file's lines changed; past it the file is the target's
# own program and `adopter-owned` is the remedy. Printed with every suggestion.
NEAREST_PIN_FRACTION = 0.5


def derive_nearest_vintage(root: pathlib.Path, src: str, ours: bytes,
                           to_commit: str) -> tuple[str, int] | None:
    """S9. The gov revision whose blob of `src` is nearest the target bytes, as `(commit, changed)`.

    `changed` counts the added plus removed lines of a zero-context diff, over every revision
    `git log <to_commit> -- <src>` names, newest first, so a tie keeps the newer revision. Each
    distinct blob is diffed once. Opt-in, because one row can walk hundreds of revisions.
    """
    import difflib  # noqa: PLC0415 — only this opt-in walk needs it
    out = subprocess.run(["git", "-C", str(root), "log", "--format=%H", to_commit, "--", src],
                         capture_output=True, text=True, encoding="utf-8", check=False)
    mine = ours.decode("utf-8", "replace").splitlines()
    best: tuple[str, int] | None = None
    seen: dict[str, int] = {}
    for c in (x for x in out.stdout.split() if x):
        blob = blob_at(root, c, src)
        if blob is None:
            continue
        key = blob_oid(blob)
        if key not in seen:
            seen[key] = sum(1 for ln in difflib.unified_diff(
                blob.decode("utf-8", "replace").splitlines(), mine, n=0, lineterm="")
                if ln[:1] in ("+", "-") and not ln.startswith(("+++", "---")))
        if best is None or seen[key] < best[1]:
            best = (c, seen[key])
    return best


def demand_adopt_index_clean(target: pathlib.Path, planned: set[str] | None = None) -> None:
    """S8's third refusal, and section 8 F1 decides its WIDTH: the index, never the worktree.

    `adopt` reads every identity it records out of the index, so an index that disagrees with HEAD
    means the receipt would record blobs no commit in the target carries. An UNSTAGED edit is a
    different thing entirely — the operator's own work in a repository gov does not own — and
    refusing over one is the shape adopters learn to route around. `-12` owns the worktree
    preconditions, on the verbs that write bytes into the target; this verb writes one file under
    `.governance/` and nothing else.

    DEPL-aRepatriatedFork-17 S5. `planned` is `--staged`: the refusal is LIFTED for the planned
    destinations (and the receipt pair this verb itself stages), so a fork edit and its receipt
    re-measure land in ONE commit. In exchange a planned destination whose worktree differs from its
    index is refused, since the receipt would otherwise record bytes the next commit will not carry.
    """
    has_head = subprocess.run(["git", "-C", str(target), "rev-parse", "--verify", "-q", "HEAD"],
                              capture_output=True).returncode == 0
    if not has_head:
        return          # index-versus-HEAD is unanswerable before the first commit
    out = subprocess.run(["git", "-C", str(target), "diff", "--cached", "--name-only", "-z", "HEAD"],
                         capture_output=True, text=True, check=False)
    staged = sorted({n for n in out.stdout.split("\0") if n})
    if planned is not None:
        wt = subprocess.run(["git", "-C", str(target), "diff", "--name-only", "-z"],
                            capture_output=True, text=True, encoding="utf-8", check=False)
        dirty = sorted({n for n in wt.stdout.split("\0") if n} & planned)
        if dirty:
            raise Refusal(
                f"--staged: {len(dirty)} planned destination(s) differ between the worktree and the "
                f"index: " + ", ".join(dirty) + " — the receipt is measured from the INDEX and staged "
                "beside it, so it would record bytes the next commit will not carry. Stage or "
                "restore them, then re-run")
        staged = [n for n in staged if n not in planned and n not in ADOPT_STAGED_RECEIPT]
    if staged:
        raise Refusal(
            f"{len(staged)} path(s) in the target's index differ from HEAD: " + ", ".join(staged)
            + " — `adopt` records each row's identity from the INDEX, so a staged-but-uncommitted "
            "tree would be written into the receipt as the vintage this target holds, and no commit "
            "here carries those blobs. Commit or reset them, then re-run. An UNSTAGED edit does not "
            "block: this verb writes one file under `.governance/` and never touches your worktree"
        )


def cmd_adopt(root: pathlib.Path, target: pathlib.Path, to_rev: str,
              pins: dict[str, str], re_adopt: bool, write: bool,
              staged: bool = False, suggest_pins: bool = False) -> int:
    """The verb. Its BODY is `_cmd_adopt`; see `cmd_apply` for why the split exists.

    D5, from this build's closing review: `adopt --write` is the THIRD writer of
    `.governance/install.json` and it stood outside the per-target write lock that exists because
    two of them must not interleave. The lock is bundled inside `demand_writable_target`, so opting
    out of `-12`'s WORKTREE preconditions -- correct for a verb that puts no bytes in the target's
    tree -- silently opted out of the lock as well. The window is minutes wide, not theoretical:
    `derive_attribution` spawns one `git log` per planned destination. The loser's receipt is the
    file that governs every future destructive `update --write`.
    """
    try:
        return _cmd_adopt(root, target, to_rev, pins, re_adopt, write, staged, suggest_pins)
    finally:
        release_write_lock()


def _cmd_adopt(root: pathlib.Path, target: pathlib.Path, to_rev: str,
               pins: dict[str, str], re_adopt: bool, write: bool,
               staged: bool = False, suggest_pins: bool = False) -> int:
    """Write the receipt an already-installed tree never had, by measuring it against gov history.

    READ-ONLY WITHOUT `--write`, matching `update` and for the same reason: the muscle-memory
    invocation must not be the one that writes.
    """
    r = Report()
    reg = load_registry(root)
    descs = read_descriptors(root, reg, r)
    if r.problems:
        return r.emit()

    # ---- S8, the three refusals. Target IDENTITY first, before anything is read out of the tree:
    # ---- a refusal about WHICH repository this is must not queue behind one about its contents.
    if pathlib.Path(root).resolve() == target.resolve():
        raise Refusal("--target resolves to the gov checkout itself; adopting this repo into itself "
                      "is a stated non-goal and would be indistinguishable from a self-overwrite")
    receipt_path = target / ".governance" / "install.json"
    # D5. THE LOCK IS TAKEN ON THE `--write` PATH ONLY, matching the rule a read-only run pays
    # nothing, and BEFORE the existence guard below -- so that guard stops being a check-then-mutate
    # against a concurrent writer. Released in `cmd_adopt`'s `finally`.
    if write:
        take_write_lock(target, "adopt")
    if receipt_path.is_file() and not re_adopt:
        raise Refusal(
            f"the target already carries a receipt at {receipt_path.as_posix()} — `adopt` writes one "
            f"where there was none. Re-run with `--re-adopt` to re-measure from scratch. That flag "
            f"is deliberately a second explicit invocation rather than a default: a receipt is a "
            f"decision artefact, and `intake` refuses to silently rewrite the descriptor for the "
            f"same reason"
        )
    # S5. Under `--staged` the index is graded AFTER the plan exists, against its destinations.
    if not staged:
        demand_adopt_index_clean(target)

    deploy = load_deploy(target)
    # TOOL-aScouredKit-31. `deploy` IS PASSED and the list is NOT pre-coerced here. `list(...)` at
    # this call site consumed the target-authored value before `resolve_selection` could grade its
    # container, so `kits = 5` and `kits = true` raised a raw TypeError — `main` catches only
    # `Refusal` — and `kits = "memory-tree"` was iterated into eleven single characters and refused
    # as eleven unknown entries. Round 2 fixed the grader and round 3 found this caller still
    # bypassing it, which is the same defect surviving one caller over.
    #
    # Handing `deploy` and the "default" mode lets the grader see the raw value and lets the
    # declared-list branch do the work, exactly as `plan` and `apply` do. The explicit
    # `"kits" if …` split it replaces was the only thing that made this path different.
    selection = resolve_selection(reg, descs, "default", [], deploy)
    out = subprocess.run(["git", "-C", str(root), "rev-parse", "--verify", to_rev + "^{commit}"],
                         capture_output=True, text=True, check=False)
    if out.returncode != 0:
        raise Refusal(f"--to '{to_rev}' does not resolve in this gov checkout")
    commit = out.stdout.strip()
    # DEPL-aRepatriatedFork-13 S1. A malformed `[[own]]` row is a FINDING naming the row, exit 1,
    # before anything is measured: the declaration is the operator's, and it is wrong, not hostile.
    try:
        owned = resolve_owned_rows(root, target, deploy, descs)
    except Refusal as e:
        r.fail(str(e))
        return r.emit()
    for _op, _o in owned.items():
        if _o["entry"] not in selection:
            r.fail(f"[[own]] '{_op}' implements '{_o['implements']}', and '{_o['entry']}' is not in "
                   f"this target's selection")
    if r.problems:
        return r.emit()

    print(f"govkit adopt — target {target.as_posix()} · selection: {', '.join(selection)}")
    print(f"govkit adopt — measuring against gov {commit[:8]} "
          f"({'--write' if write else 'READ-ONLY: pass --write to record the receipt'})")

    # ---- THE DESTINATION SET (S2). BOTH of `resolve_entry`'s channels, because a `forked` rule's
    # ---- rows arrive in the second one and a set built from `writes` alone leaves the receipt
    # ---- silent about exactly the files that most need saying. `merged` entries are skipped on
    # ---- this channel and re-synthesized in `apply`'s own shape by S11, exactly as `apply` skips
    # ---- them in its own unlanded loop; the stripped unlanded shape is the one row `cmd_check`
    # ---- cannot read.
    plan: list[dict] = []                      # one entry per planned destination, in landing order
    merged_rules: list[tuple[str, str, dict, dict]] = []      # (eid, version, descriptor, rule)
    for eid in selection:
        d, _p = descs[eid]
        ctx = target_context(target, deploy, eid, d)
        vers = entry_version(root, d)
        res = resolve_entry(root, d, ctx)
        for dest, w in sorted(res["writes"].items()):
            if w["missing"] or w.get("scope") == "machine":
                continue
            rule = d.get("files", [])[w["rule"]]
            if rule.get("scope") == "machine" or rule.get("link"):
                continue
            plan.append({"dest": dest, "role": w["role"], "kit": eid, "version": vers,
                         "src": w["src"], "landable": True, "rule": rule})
        for u in res["unlanded"]:
            if u["role"] == "merged" or u.get("missing"):
                continue                       # S11 writes the real merged row below
            _rules = d.get("files", [])
            _i = u.get("rule")
            plan.append({"dest": u["dest"], "role": u["role"], "kit": eid, "version": vers,
                         "src": u["src"], "landable": False,
                         "rule": _rules[_i] if isinstance(_i, int) and 0 <= _i < len(_rules) else {}})
        for rule in d.get("files", []):
            if rule.get("role", "engine") == "merged" and rule.get("marker_style") != "json-pointer":
                merged_rules.append((eid, vers, d, rule))

    # ---- S4a. THE NEEDLE MAP, at bootstrap. `-9` F3's derivation reads a RECEIPT, and there is no
    # ---- receipt yet — so the same function is fed this run's planned `(src, dest)` pairs, which
    # ---- are the only record of where a file would land. Without it the `relocate` rung has no
    # ---- map, the ladder collapses to `verbatim`/`eol`, and every relocated row bootstraps
    # ---- `unattributed` and is skipped by S7 forever.
    needles, dpairs, dropped = derive_carry_map([(p["src"], p["dest"]) for p in plan if p["src"]])
    for gd, ds in dropped:
        print(f"govkit adopt — dropped ambiguous gov directory '{gd}': it names "
              f"{len(ds)} target directories ({', '.join(ds)}), so it is no single needle")
    print(f"govkit adopt — needle map: {len(dpairs)} directory pair(s), {len(needles)} needle(s)")

    # ---- DEPL-aRepatriatedFork-13 S1/S2. An owned path that is gov's destination for its source
    # ---- takes that planned row over. One at ANOTHER path stands in for gov's copy (§8 F2), which
    # ---- keeps its own row, so it is planned beside it. After the needle map, which a stand-in's
    # ---- (source, path) pair would otherwise enter as a relocation it is not.
    _planned = {p["dest"] for p in plan}
    for _op, _o in sorted(owned.items()):
        if _op not in _planned:
            plan.append({"dest": _op, "role": "engine", "kit": _o["entry"],
                         "version": entry_version(root, descs[_o["entry"]][0]),
                         "src": _o["source"], "landable": True, "rule": {}})

    if staged:
        demand_adopt_index_clean(target, {p["dest"] for p in plan})

    # ---- THE INDEX, ONE batched read over every planned destination. A destination the target does
    # ---- not track has no identity to record and gets no row at all.
    idx, _present = index_read(target, [p["dest"] for p in plan]) if plan else ({}, set())
    # S9. `(dest, source, index bytes)` of every row the walk leaves `unattributed`.
    _unattr: list[tuple[str, str, bytes]] = []

    rows: list[dict] = []
    tally: dict[str, int] = {}
    # D6, from this build's closing review. `--pin` was consumed by LOOKUP and nothing checked that
    # any lookup hit, so a typo, a backslashed path, or a dest the target does not track did nothing
    # and said nothing -- closing a loop on the operator, because the row it was meant to rescue
    # keeps `unattributed` and `update`'s remedy then names the command they just ran to no effect.
    # The same flag already refuses loudly on its other two error classes, and the parser refuses a
    # missing `=` with the words "accepting it would silently pin nothing".
    pins_used: set[str] = set()
    versions_at: dict[tuple[str, str], str] = {}
    for p in plan:
        dest = p["dest"]
        _own = owned.get(dest)
        if _own is not None and (_own["source"] != p["src"] or dest not in idx):
            r.fail(f"[[own]] '{dest}' implements '{_own['implements']}', and "
                   + (f"gov lands '{p['src']}' at that path, a different source"
                      if _own["source"] != p["src"] else
                      "the target's index does not track it, so there is no identity to record"))
            continue
        if dest not in idx:
            tally["not-installed"] = tally.get("not-installed", 0) + 1
            print(f"  {'not-installed':<15} [{p['role']:<13}] {dest}")
            continue
        ours = index_blob(target, idx[dest][1])
        # THE ROW's `role` IS THE RULE'S, NEVER THE WALK'S (S5). A fork has a common ancestor BY
        # CONSTRUCTION, so the walk attributes it at its pre-fork vintage and matches `verbatim`
        # there; taking the role from that outcome adopts it as `engine` with the two identities
        # AGREEING, which opens the raw-write arm and lets the first `update --write` land gov's
        # fork over the target's working program. That is the measured landmine `-10` exists for,
        # re-manufactured by the bootstrap written to record it.
        row: dict = {"path": dest, "role": p["role"], "kit": p["kit"], "version": p["version"],
                     "source": p["src"]}
        if not p["landable"]:
            row["written"] = False
            why = UNLANDED_REASON.get(p["role"])
            if why is not None:
                row["why"] = why
        if p["role"] == "forked":
            for _k in FORK_RULE_KEYS:
                if p["rule"].get(_k):
                    row[_k] = p["rule"][_k]
        # F5: `sha256` hashes the TARGET's own bytes, not gov's at `commit`. The two coincide only
        # while every row is `verbatim`, and this is the first verb whose whole job is the rows
        # where they do not.
        #
        # D9, from this build's closing review: WHICH of the target's bytes was the question nobody
        # asked. This stamped the INDEX blob while `cmd_check`'s integrity arm compares the field
        # against `dp.read_bytes()` -- the WORKTREE -- and `install.sums` is verified with a bare
        # `sha256sum -c`, which also reads the worktree. The two populations are documented to
        # differ: `demand_adopt_index_clean` deliberately permits unstaged edits, and any
        # `core.autocrlf=true` clone diverges on every text file. So `adopt --write` followed by
        # `check` reported a mismatch for rows nothing was wrong with, precisely on the trees this
        # verb exists for. The irony is exact and worth keeping: the `gov_oid`/target-bytes
        # discipline was applied so carefully that `sha256`'s own population question went unasked.
        #
        # WORKTREE for `sha256`, INDEX for `oid`. Each field now answers the question its readers
        # ask. A path absent from the worktree keeps the index bytes, which is the honest fallback:
        # the row is still hashed, and `check` reports the absence itself rather than a mismatch.
        if ours is not None:
            _dp = target / dest
            try:
                _bytes = _dp.read_bytes() if _dp.is_file() else ours
            except OSError:
                _bytes = ours
            row["sha256"] = hashlib.sha256(_bytes).hexdigest()
            row["oid"] = idx[dest][1]

        # DEPL-aRepatriatedFork-13 S2. NO attribution walk and NO `commit`/`gov_oid`: the target said
        # these bytes are its own, so a vintage inferred for them would be the claim `unattributed`
        # exists to avoid, and one `update` would then write against.
        if _own is not None:
            # `resolve_owned_rows` demanded the file and the check above its index entry.
            row = build_owned_row(dest, p["kit"], p["version"], p["src"], _own,
                                  (target / dest).read_bytes(), idx[dest][1])
            tally["declared"] = tally.get("declared", 0) + 1
            print(f"  {'declared':<15} [{'adopter-owned':<13}] {dest}")
            rows.append(row)
            continue

        # THE RUNG IS A LOCAL, and never read back off the row it was just written to. `-9` S2 says
        # no branch anywhere reads a stored `carry`, and an arm over this file's SOURCE enforces it
        # by NAME: reading `row["carry"]` five lines after writing it is indistinguishable, to that
        # arm and to a reader, from trusting one an older run left behind.
        rung: str | None = None
        pin = pins.get(dest)
        if pin is not None:
            pins_used.add(dest)
            pc = subprocess.run(["git", "-C", str(root), "rev-parse", "--verify",
                                 pin + "^{commit}"], capture_output=True, text=True, check=False)
            if pc.returncode != 0:
                raise Refusal(f"--pin {dest}={pin} does not resolve in this gov checkout")
            pinned = pc.stdout.strip()
            was = blob_at(root, pinned, p["src"]) if p["src"] else None
            if was is None:
                raise Refusal(f"--pin {dest}={pin}: gov holds no blob for '{p['src']}' at "
                              f"{pinned[:12]}, so the assertion names a base that does not exist")
            row["commit"] = pinned
            row["gov_oid"] = blob_oid(was)
            # RECOMPUTED, never asserted. `--pin` fixes the BASE; the rung stays a proof, so an
            # operator who pins the wrong vintage gets a row with no rung rather than a claim.
            row["evidence"] = "pinned"
            rung = derive_carry_rung(was, needles, lambda: ours) if ours is not None else None
            if rung:
                row["carry"] = rung
        else:
            hit = derive_attribution(root, p["src"], ours, commit, needles) if (
                p["src"] and ours is not None) else None
            if hit is None:
                # S7. Its OWN state, and NOT `forked`: that role is a claim the DESCRIPTOR makes,
                # and the walk does not get to make it on the descriptor's behalf. No `commit`, no
                # `gov_oid`, `role` untouched.
                row["evidence"] = "unattributed"
                if p["src"] and ours is not None:
                    _unattr.append((dest, p["src"], ours))
            else:
                row["commit"], row["gov_oid"], rung = hit
                row["carry"] = rung
                row["evidence"] = "vintage-match"

        # THE VERSION FOLLOWS THE BYTES, NOT THE VINTAGE THIS RUN MEASURES AT. A row attributed to an
        # older commit whose gov blob this vintage no longer holds carries that kit's version AT that
        # commit. Stamping every row with the measuring vintage's constant made a re-adopt that
        # pinned a kit the migration never pulled report the new version over old bytes: NicoCares'
        # `check-memory-hygiene.sh` row read 2.69 over commit 013b1af9 while the file declared 2.68,
        # and `update`'s per-kit delta read `level` for a kit whose bytes were a version behind. A
        # row whose blob is unchanged since its commit keeps the measuring vintage's, because its
        # bytes are that vintage's too.
        if row.get("commit") and row.get("gov_oid") and p["src"]:
            _now = blob_at(root, commit, p["src"])
            if _now is None or blob_oid(_now) != row["gov_oid"]:
                _vk = (p["kit"], row["commit"])
                if _vk not in versions_at:
                    versions_at[_vk] = resolve_entry_version_at(root, descs[p["kit"]][0],
                                                                row["commit"])
                row["version"] = versions_at[_vk]

        ev = row["evidence"]
        key = "forked" if p["role"] == "forked" else (rung or ev)
        tally[key] = tally.get(key, 0) + 1
        print(f"  {key:<15} [{p['role']:<13}] {dest}"
              + (f" <- {row['commit'][:8]}" if row.get("commit") else ""))
        rows.append(row)

    # D6's refusal, AFTER the loop so it can name the whole measured population. Listing what was
    # measured is the half that makes a typo legible: a bare "no such pin" reads as a tool bug.
    _unmatched = sorted(set(pins) - pins_used)
    if _unmatched:
        _seen = sorted({x["dest"] for x in plan})
        raise Refusal(
            f"{len(_unmatched)} --pin key(s) matched no planned destination that this target "
            f"tracks: " + ", ".join(_unmatched) + ". A pin consumed by lookup with nothing checking "
            f"that any lookup hit is a pin that silently did nothing, which is the state the row it "
            f"names is stuck in. The destinations measured were: " +
            (", ".join(_seen[:12]) + (f" (and {len(_seen) - 12} more)" if len(_seen) > 12 else "")
             if _seen else "(none — this target tracks no planned destination)"))
    if r.problems:
        return r.emit()

    # ---- DEPL-aRepatriatedFork-17 S9. A SUGGESTED PIN per `unattributed` row, never an applied one:
    # ---- a pin is the operator's assertion about a base, and this only finds the candidate.
    if suggest_pins:
        for _ud, _us, _uo in _unattr:
            _near = derive_nearest_vintage(root, _us, _uo, commit)
            _lines = len(_uo.decode("utf-8", "replace").splitlines())
            if _near is not None and _near[1] <= NEAREST_PIN_FRACTION * _lines:
                print(f"govkit adopt — suggest-pin {_ud}: nearest gov vintage {_near[0][:8]} at "
                      f"{_near[1]} changed line(s) of {_lines} (limit {NEAREST_PIN_FRACTION:g} of "
                      f"the file) · --pin {_ud}={_near[0]}")
            else:
                print(f"govkit adopt — no-pin {_ud}: "
                      + (f"the nearest gov vintage {_near[0][:8]} is {_near[1]} changed line(s) of "
                         f"{_lines}, past the limit of {NEAREST_PIN_FRACTION:g} of the file"
                         if _near else "gov has no revision of its source to compare")
                      + " — this is the target's own program; declare it `adopter-owned` with an "
                        "[[own]] row in .governance/deploy.toml")
        print(f"govkit adopt — suggest-pins: {len(_unattr)} unattributed row(s) measured")

    # ---- S11. THE TWO CLASSES `resolve_entry` DOES NOT PRODUCE, in `apply`'s own shapes rather
    # ---- than in a second one. Without them `-2`'s `pins` arm never dispatches and `cmd_check`'s
    # ---- merged loop raises `KeyError` on `row['block_id']`. NEITHER carries `evidence`, `gov_oid`
    # ---- or `oid`: both are measured from the target's own bytes rather than attributed to a gov
    # ---- vintage, and `merged`'s exemption from `-7` S9's integrity preamble is by ROLE, which
    # ---- this row inherits by being the same row `apply` writes.
    # ---- DEPL-cMendedVintage-29. THE MINT IS GATED ON THE BLOCK BEING THERE, not on a pin being
    # ---- declared. A declaration is gov's; the block is the TARGET's, and this verb measures the
    # ---- target. The row used to be minted either way and hashed gov's RECOMPUTED block when the
    # ---- target held none — a receipt claiming a region that was never in that repository. `-11`
    # ---- then taught `check` to grade this row, so the same target reported `REMOVED` truthfully
    # ---- about a block it never had, and the ruling narrows the mint rather than softening that
    # ---- red. MEASURED on a scratch target both ways: an adopter whose `.gitattributes` carries
    # ---- only its own rules, and one with no such file at all, which reports the file GONE.
    # ----
    # ---- WHAT IT GIVES UP, stated rather than discovered later: `update`'s pins arm dispatches off
    # ---- this row, so a target adopted without a block gets one from `apply` and from nothing
    # ---- else. That is the division the two verbs already have — `adopt` records an install and
    # ---- `apply` performs one — and a verb that writes no byte into the working tree cannot be the
    # ---- one that decides a block belongs there.
    pins_declared = lf_pins(descs, selection, lambda e, dd: target_context(target, deploy, e, dd))
    if pins_declared:
        _om, _cm, _ = lf_pin_block(pins_declared)
        _ga = target / ".gitattributes"
        _cur = _ga.read_text(encoding="utf-8", errors="replace") if _ga.is_file() else ""
        _span = find_block(_cur, _om, _cm)
        _held = "\n".join(_cur.split("\n")[_span[0]:_span[1] + 1]) if _span else None
        if _held is None:
            # ANNOUNCED. A mint that silently does not happen is indistinguishable from one that
            # did, and the operator whose kits declare pins is the one who needs to hear that this
            # target has none of them recorded.
            print(f"govkit adopt — NO attributes row: {len(pins_declared)} lf_pin(s) are declared "
                  f"and gov's marker pair is not in this target's .gitattributes, so there is no "
                  f"block here to record. `apply` is the verb that writes one")
        else:
            rows.append({"path": ".gitattributes", "role": "attributes", "kit": "(govkit)",
                         "version": "(synthesized)", "block_id": GA_BLOCK_ID,
                         "marker_style": "hash-comment", "mode": "append", "normalized": "lf",
                         # The block the TARGET holds, which is the only block this row is ever
                         # about, so `update`'s pins arm compares against what is really there.
                         "block_sha256": hashlib.sha256(_held.encode("utf-8")).hexdigest(),
                         "patterns": [p for p, _c, _w in pins_declared], "written": False})
            tally["attributes"] = tally.get("attributes", 0) + 1

    for eid, vers, d, rule in merged_rules:
        ctx = target_context(target, deploy, eid, d)
        om, cm = marker_pair(rule.get("marker_style"), rule["block_id"])
        for src in rule_sources(d, rule):
            if blob_at(root, commit, src) is None:
                continue
            for dest_t in (rule.get("to") if isinstance(rule.get("to"), list) else [rule.get("to")]):
                dest, miss = resolve_tokens(dest_t, ctx)
                if miss:
                    continue
                dp = target / dest
                if not dp.is_file():
                    continue
                text = dp.read_text(encoding="utf-8", errors="replace")
                held = find_block(text, om, cm)
                if held is None:
                    continue
                block = "\n".join(text.split("\n")[held[0]:held[1] + 1])
                rows.append({"path": dest, "role": "merged", "kit": eid, "version": vers,
                             "block_id": rule["block_id"],
                             "marker_style": rule.get("marker_style"),
                             "block_sha256": hashlib.sha256(
                                 block.replace(CR, "").encode("utf-8")).hexdigest(),
                             "normalized": "lf", "mode": "append", "source": src,
                             "commit": commit, "written": False})
                tally["merged"] = tally.get("merged", 0) + 1

    print("govkit adopt — " + (", ".join(f"{k} {v}" for k, v in sorted(tally.items())) or "0 rows"))
    if not write:
        print(f"govkit adopt — READ-ONLY: {len(rows)} row(s) would be recorded. "
              f"Nothing was written; re-run with --write")
        return r.emit()

    # ---- S10. THE ENVELOPE, not just the rows. Three units read fields OUTSIDE `files`, and
    # ---- omitting them degrades each of them SILENTLY: `-12` S7's vintage guard fails open by its
    # ---- own words with no `gov_commit`, `-11`'s rename diff has no base and the unit is inert,
    # ---- and `-2`'s pins arm reads an empty `kits` so every registry entry prints as "available
    # ---- (not installed)". `orders`, `baseline`, `after`, `hook_block` and `gate_runner` are not
    # ---- MEASURED here — each records what an install DID and this verb installs nothing — but on
    # ---- `--re-adopt` they are CARRIED FORWARD verbatim from the receipt being replaced, which is
    # ---- D2 below. This sentence used to say they are "NOT written", four lines above the block
    # ---- that writes them.
    (target / ".governance").mkdir(exist_ok=True)
    # `schema` is set by `derive_receipt_schema` below, once the prior receipt is read; the key is
    # opened here so it stays the envelope's first (TOOL-dSafePassage-3 S5).
    envelope = {"schema": None, "gov_source": str(root), "gov_commit": commit,
                "prefix": (deploy.get("prefix") or "tools"), "kits": selection, "files": rows}
    _prior = None
    # ---- D2, from this build's closing review. S10's "this verb installs nothing" is true and was
    # ---- the wrong reason to DROP these five keys: `--re-adopt` runs over a receipt somebody else
    # ---- wrote, and `apply` writes exactly these to record what an INSTALL DID. Re-measuring
    # ---- provenance does not un-perform an install.
    # ----
    # ---- The consequence was not cosmetic. `_cmd_apply` derives `owned` from
    # ---- `gate_runner.emitted`; with that emptied, the first leg name already in the target's
    # ---- runner hits the "already has a leg named ... and this target's receipt does not claim it"
    # ---- Refusal and the whole install aborts — permanently, until someone hand-edits the runner.
    # ---- `cmd_check`'s outbox arm went quiet the same way, and the refusal text steered the
    # ---- operator straight into it: "Re-run with `--re-adopt`".
    # ----
    # ---- CARRIED VERBATIM, never re-measured: these record an EVENT, and this verb did not witness
    # ---- it. A fresh adopt has no prior receipt and simply omits them, which is S10 unchanged.
    if re_adopt and receipt_path.is_file():
        try:
            _prior = json.loads(receipt_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            _prior = {}
        if not isinstance(_prior, dict):
            # M3, from ROUND 2, found four times independently. `null`, `123`, `["orders"]` and a
            # bare JSON string all pass a `k in _prior` test or a `_prior[k]` index and then raise a
            # TypeError, which `main` does not catch — a raw traceback instead of a named refusal.
            # Refused rather than coerced: a receipt that is not an object is not a receipt, and
            # silently treating it as an empty one would carry nothing forward while claiming to.
            raise Refusal(
                f"the receipt at {receipt_path.as_posix()} parses as "
                f"{type(_prior).__name__}, not an object. `--re-adopt` carries the install-record "
                f"keys forward from it, and there is nothing to carry. That file is committed and "
                f"text-mergeable, so a bad merge is the usual cause: fix or delete it, then re-run")
        _carried = [k for k in ("orders", "baseline", "after", "hook_block", "gate_runner")
                    if k in _prior]
        for _k in _carried:
            envelope[_k] = _prior[_k]
        if _carried:
            print(f"govkit adopt — carried {len(_carried)} install-record key(s) forward from the "
                  f"receipt being replaced: {', '.join(_carried)}. Re-measuring provenance does not "
                  f"un-perform an install, and dropping these bricks the next `apply`")
    # TOOL-dSafePassage-3 S5: `schema` in place and, where it is given, `steps` as the last key —
    # carried verbatim from the receipt `--re-adopt` replaces, for D2's reason, or a first install's.
    envelope.update(derive_receipt_schema(_prior))
    write_install_receipt(target, receipt_path, envelope, attest=(root, commit))
    print(f"govkit adopt — receipt written: {len(rows)} row(s), {len(selection)} kit(s), "
          f"schema {envelope['schema']}, gov_commit {commit[:8]}")
    if staged:
        # S5. STAGED WITH THE BYTES IT MEASURED, so the fork edit and its receipt are one commit.
        _ga = subprocess.run(["git", "-C", str(target), "add", "--", *ADOPT_STAGED_RECEIPT],
                             capture_output=True, text=True, encoding="utf-8", check=False)
        if _ga.returncode != 0:
            r.fail(f"--staged: the receipt was written and `git add` would not stage it: "
                   f"{_ga.stderr.strip()}")
        else:
            print("govkit adopt — --staged: the receipt and its sidecar are staged beside the "
                  "bytes they measure; commit them together")
    return r.emit()


# ---------------------------------------------------------------------------------------- intake
def needed_answers(descs: dict[str, tuple[dict, str]], selection: list[str]) -> list[str]:
    """Every token a selected kit's destinations and probes need that is not derived.

    Derived from the descriptors, never listed: a hand-kept question list is how `intake` stops
    asking for something a kit started needing.
    """
    derived = set(SEEDED_TOKENS) | {"relpath", "memory_root"}
    want: set[str] = set()
    for eid in selection:
        d, _p = descs[eid]
        blobs: list[str] = []
        for rule in d.get("files", []):
            to = rule.get("to")
            blobs += (to if isinstance(to, list) else [to]) if to else []
        for h in d.get("hole", []):
            blobs += (h.get("discharge") or {}).get("command") or []
        # Every place a token can appear, not just the two obvious ones. A gate leg's argv carries
        # `{gate_file}` for one shipped kit, and scanning only destinations and hole probes meant
        # `intake` never asked for it — so `apply` would land, and the leg it wired would name a
        # path nobody supplied. Found by running intake over the default set.
        for leg in d.get("gate_leg", []):
            blobs += leg.get("argv") or []
            blobs += leg.get("guard") or []
        blobs += (d.get("adopt") or {}).get("argv") or []
        blobs += (d.get("check") or {}).get("argv") or []
        cfg = d.get("config") or {}
        if cfg.get("seeded_from"):
            blobs.append(cfg["seeded_from"])
        for b in blobs:
            want.update(k for k in TOKEN_RX.findall(b or "") if k not in derived)
    return sorted(want)


def cmd_intake(root: pathlib.Path, target: pathlib.Path, mode: str, kits: list[str],
               answers: dict[str, str]) -> int:
    """Write the target descriptor ONCE, from answers supplied non-interactively.

    AC12's shape: given a prepared answer stream, `intake` writes a `deploy.toml` that
    `apply` accepts with no further prompting. It refuses to invent an answer, and it refuses to
    overwrite a descriptor that already exists — that file is the standing authorization for an
    unattended re-run, and silently rewriting it would replace a decision the operator made.
    """
    r = Report()
    reg = load_registry(root)
    descs = read_descriptors(root, reg, r)
    if r.problems:
        return r.emit()
    selection = resolve_selection(reg, descs, mode, kits)
    out = target / ".governance" / "deploy.toml"
    if out.is_file():
        raise Refusal(
            f"{out.as_posix()} already exists. It is the standing authorization for an unattended "
            f"re-run, so this verb will not silently rewrite a decision the operator already made; "
            f"edit it, or remove it deliberately"
        )
    need = needed_answers(descs, selection)
    missing = [k for k in need if k not in answers]
    if missing:
        raise Refusal(
            "the selected kits need answer(s) " + ", ".join(missing) +
            " and none was supplied. Refusing to invent one: an answer this tool guesses is one the "
            "operator never made and cannot audit. Supply them as --answer key=value"
        )
    # DEPL-dCarriedReceipt-3 S1: resolved ONCE, and every spelling below reads this. `or` rather
    # than a presence test, so `--answer prefix=` with an empty value takes the default instead of
    # emitting an empty prefix that would resolve every destination to a bare relative path.
    pfx = answers.get("prefix") or "tools"
    body = ['# deploy.toml — written once by `govkit intake`. Committed, it is the standing',
            '# authorization for an unattended re-run: it carries every owner decision, so a later',
            '# `apply` reads answers rather than asking for them again.',
            '',
            f'gov_source = "{root.as_posix()}"',
            f'gov_commit = "{git(root, "rev-parse", "HEAD").strip()}"',
            f'prefix = "{pfx}"',
            'kits = [' + ", ".join(f'"{k}"' for k in selection) + ']',
            '',
            '[answers]']
    body += [f'{k} = "{answers[k]}"' for k in need]
    # the run-gates promotion spec's S9: emit the target's [gate_runner] declaration from the selected
    # entry's [gate_runner_seed]. A declaration written at CONFIGURE time cannot reach the same run's
    # leg-emission step, so leaving it to the operator means the first `apply` after adopting a
    # runner silently takes the "ORDERED, not emitted" branch and exits 0 — the silent-green
    # direction this deployer refuses by name everywhere else.
    #
    # PATH TOKENS ONLY. `{prefix}` and `{kit}` are the deployer's to resolve; the runner's own
    # `{name}` placeholder passes through VERBATIM, because that substitution belongs to the runner
    # at report time and resolving it here would write a declaration matching one leg's line.
    seeds = [(k, descs[k][0].get("gate_runner_seed")) for k in selection
             if isinstance(descs.get(k), tuple) and descs[k][0].get("gate_runner_seed")]
    if len(seeds) > 1:
        raise Refusal(
            "the selection carries more than one [gate_runner_seed] (" +
            ", ".join(k for k, _ in seeds) + "). A target has ONE [gate_runner]; emitting two would "
            "silently keep whichever the writer wrote last. Select one runner kit"
        )
    if seeds:
        eid, seed = seeds[0]
        gctx = {"prefix": pfx, "kit_id": eid, "kit": f"{pfx}/{eid}"}

        def resolve_seed_value(v):
            if isinstance(v, str):
                out, missing = resolve_tokens(v, gctx)
                # `{name}` is the RUNNER's, not ours: it is expected to survive.
                unresolved = [m for m in missing if m != "name"]
                if unresolved:
                    raise Refusal(
                        f"[gate_runner_seed] in entry '{eid}' leaves {', '.join(unresolved)} "
                        f"unresolved in {v!r}; a path with a brace still in it is not a path"
                    )
                return out
            if isinstance(v, list):
                return [resolve_seed_value(x) for x in v]
            return v

        body += ['', '# [gate_runner] — emitted from the ' + eid + " kit's [gate_runner_seed] (S9).",
                 "# The runner's own {name} placeholder is deliberately intact: it is substituted by",
                 '# the runner at report time, not by this deployer.',
                 '[gate_runner]']
        # A LIST is emitted as a TOML ARRAY; only a scalar is quoted. Quoting every value turned the
        # seed's observation templates into strings, and `read_gate_verdicts` iterates them — so it
        # walked each one character by character and could never report a red leg. The emitter and
        # the reader had never met, because every arm on the bar hand-writes the array form.
        # DERIVED from OBSERVED_KEYS rather than re-typed. The hand-written list here dropped
        # `observed_reused` from every emitted deploy.toml, so a template the kit declared never
        # reached a single target — the emitter and the reader had never met.
        for k in ("kind", "grammar", "file", "dedupe_key", "run_all_env") + OBSERVED_KEYS + ("command",):
            if k not in seed:
                continue
            v = resolve_seed_value(seed[k])
            if isinstance(v, list):
                body.append(f'{k} = [' + ", ".join(f'"{x}"' for x in v) + ']')
            else:
                body.append(f'{k} = "{v}"')

    body += ['', '[policy]',
             '# on_baseline_red: proceed | refuse — a target leg already red BEFORE the install',
             'on_baseline_red = "proceed"',
             '# on_hook_block: report | refuse — apply never commits, so no pre-commit hook fires',
             '# during an install; this exists so a target whose hooks WILL refuse the operator\'s',
             '# own landing commit is told before they discover it by hand.',
             'on_hook_block = "report"', '']
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(body), encoding="utf-8", newline="\n")
    print(f"govkit intake — wrote {out.as_posix()} for {len(selection)} kit(s); "
          f"{len(need)} answer(s) recorded; "
          f'prefix "{pfx}" ({"from --answer" if answers.get("prefix") else "default"})')
    return r.emit()


def read_descriptors(root: pathlib.Path, reg: dict, r: Report) -> dict[str, tuple[dict, str]]:
    """Shared by every verb: the registry's entries, parsed. A missing one is a refusal, not a skip."""
    descs: dict[str, tuple[dict, str]] = {}
    tr = derive_tool_root(root)
    for e in reg.get("entry", []):
        eid, dpath = e.get("id"), e.get("descriptor")
        if not eid or not dpath:
            r.fail(f"a registry entry is missing an id or a descriptor path: {e!r}")
            continue
        dpath = resolve_prefix_token(dpath, tr)
        p = root / dpath
        if not p.is_file():
            r.fail(f"entry '{eid}' names a descriptor that does not exist: {dpath}")
            continue
        descs[eid] = (resolve_descriptor_paths(load_toml(p), tr), dpath)
    return descs


def read_descriptor_at(root: pathlib.Path, commit: str, dpath: str, batch=None) -> dict | None:
    """TOOL-dSafePassage-65 S1. The descriptor at `dpath` as gov holds it AT `commit`, joined as
    `read_descriptors` joins the working tree's. None where the blob is absent there."""
    blob = blob_at(root, commit, dpath, batch=batch)
    if blob is None:
        return None
    try:
        desc = tomllib.loads(blob.decode("utf-8"))
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as e:
        raise Refusal(f"{dpath} at {commit[:8]} is not valid TOML: {e}") from e
    return resolve_descriptor_paths(desc, derive_tool_root(root))


def resolve_descriptor_paths(desc: dict, tool_root: str) -> dict:
    """TOOL-aRepatriatedFork-29 S1, §8 F2 — a descriptor's gov-side paths, joined to the tool root ONCE.

    A descriptor spells its `home` kit-relatively (`.` for a flat entry, whose home IS the tool
    root) and every other gov-side path — a `root_relative` include, a `claims` row, a
    `marker_carriers` row — through the `{prefix}` token. This is the one seam that joins them, at
    load, so every reader downstream keeps receiving the repo-relative spelling it always has.
    Destination templates (`to`) are NOT touched: their `{prefix}` is the TARGET's, resolved later.
    A descriptor declaring `home_root_relative = true` keeps its home as spelled: the one home that
    sits outside the tool root, at a path no install prefix moves.
    """
    home = desc.get("home")
    if isinstance(home, str) and not desc.get("home_root_relative"):
        h = home.strip("/")
        desc["home"] = tool_root if h in ("", ".") else (f"{tool_root}/{h}" if tool_root else h)
    for rule in desc.get("files", []) or []:
        if rule.get("root_relative"):
            inc = rule.get("include")
            if isinstance(inc, list):
                rule["include"] = [resolve_prefix_token(s, tool_root) for s in inc]
            elif isinstance(inc, str):
                rule["include"] = resolve_prefix_token(inc, tool_root)
        if isinstance(rule.get("claims"), list):
            rule["claims"] = [resolve_prefix_token(c, tool_root) for c in rule["claims"]]
    return desc


def read_shipped_descriptors(root: pathlib.Path) -> dict[str, tuple[dict, str]]:
    """TOOL-dGroundRules-32 S8 — the registry's descriptors as `cmd_shipped` reads them, or a Refusal
    naming every problem the read recorded, one per line: a reader must not grade a narrowed registry
    as the whole one. `cmd_shipped` and the policy kit's ships join read the registry through this."""
    r = Report()
    descs = read_descriptors(root, load_registry(root), r)
    if r.problems:
        raise Refusal("\n".join(r.problems))
    return descs


def cmd_shipped(root: pathlib.Path, epoch: bool = False) -> int:
    """TOOL-aRepatriatedFork-16 S1 — what THIS repo ships, as ONE derivation.

    One `<entry>\\t<role>\\t<src>` row per descriptor survivor carrying a source, sorted. The
    install-prefix gate used to carry this as its own heredoc over the same calls, and two further
    readers were about to paste it again. Read-only. A registry naming a broken descriptor exits 1
    and prints NO row: a reader must not grade a narrowed set as the whole one.

    `epoch` (the `--epoch` flag, TOOL-aSparedSpawn-12 S6) keeps only the rows whose role is in
    `EPOCH_ROLES`, the filter `derive_epoch_state` applies to these same survivors, so "this kit
    moved" has one answer for the version-bump rule and for the run-gates held-tier selection.
    """
    try:
        descs = read_shipped_descriptors(root)
    except Refusal as exc:
        for p in str(exc).split("\n"):
            sys.stderr.write(f"govkit: {p}\n")
        return 1
    rows = {f"{eid}\t{row['role']}\t{row['src']}"
            for eid, (d, _p) in descs.items()
            for row in resolve_entry(root, d, canonical_ctx(eid))["survivors"] if row.get("src")
            and (not epoch or row["role"] in EPOCH_ROLES)}
    sys.stdout.write("".join(f"{x}\n" for x in sorted(rows)))
    return 0


# The roles whose bytes an adopter RECEIVES from gov. `project-owned` and `forked` are the adopter's,
# and `generated` is rebuilt in the target, so a move in any of them tells an adopter nothing.
EPOCH_ROLES = ("engine", "seed", "rendered", "merged")


def resolve_version_value_at(root: pathlib.Path, desc: dict, commit: str) -> str:
    """The VALUE on an entry's version line at a commit, not the line.

    `resolve_entry_version_at` returns the whole line, and a line that carries a comment beside its
    constant changes when the comment does. A comment reflow is not a bump, the same point
    `check-verdict-epoch.sh` makes about its own candidates, so the first dotted number after the
    pattern is the value. A line with none keeps its whole text, which still compares honestly.
    """
    return derive_version_value(desc, resolve_entry_version_at(root, desc, commit))


def derive_version_value(desc: dict, line: str) -> str:
    """The first dotted number after an entry's version pattern on `line`, else `line` itself.

    ONE reading for the value at a commit and the value in the working tree, which `mint` grades
    the merge it is about to commit by; two would let the minter and the leg disagree on a number.
    """
    m = re.search((desc.get("version_from") or {}).get("pattern") or "^", line)
    v = re.search(r"\d+(?:\.\d+)+", line[m.end():] if m else line)
    return v.group(0) if v else line


def derive_home_ctx(root: pathlib.Path, eid: str, desc: dict) -> dict[str, str]:
    """`canonical_ctx` with `{kit}` the entry's own home, else the tool root: where the kit sits in gov."""
    return {**canonical_ctx(eid), "kit": (desc.get("home") or "").rstrip("/") or derive_tool_root(root)}


def derive_regenerate_argvs(root: pathlib.Path, eid: str, desc: dict) -> list[list[str]]:
    """An entry's declared `[[regenerate]]` argvs, tokens resolved, duplicates dropped, in order.

    The ctx is `derive_home_ctx`'s, so each argv runs from the repo root. `selfcheck --fix` prints
    these and `mint` runs them: one resolution, so the command printed is the command a landing runs.
    """
    ctx = derive_home_ctx(root, eid, desc)
    out: list[list[str]] = []
    for g in desc.get("regenerate") or []:
        argv = [resolve_tokens(str(a), ctx)[0] for a in (g.get("argv") or [])]
        if argv and argv not in out:
            out.append(argv)
    return out


def derive_epoch_state(root: pathlib.Path, eid: str, desc: dict, base: str, head: str = "HEAD",
                       now: str | None = None) -> tuple[str, str, str, int]:
    """One entry's epoch verdict over `<base>..<head>`: `(kind, text, mover, files)`.

    `kind` is `clean`, `skip`, `moved` (a move no bump dates, the one fault a minted value cures) or
    `broken` (no source to measure, an unreadable version). `text` is the line `epoch` prints after
    `epoch: <eid> · `. `now` is the value to grade as the head's; None reads it at `head`, and
    `mint` passes the working tree's. TOOL-aMendedFleet-65 S2: the leg that grades and the verb
    that mints call this one function, so they cannot disagree about which entry owes a bump.
    """
    rng = f"{base}..{head}"
    paths = sorted({row["src"] for row in resolve_entry(root, desc, canonical_ctx(eid))["survivors"]
                    if row.get("src") and row["role"] in EPOCH_ROLES})
    vf = desc.get("version_from") or {}
    if not paths:
        # PLAY-dOrderedCharter-80 S5: a fileless entry declaring no version has nothing to measure
        # and nothing owed, and `git log` never runs with an empty path list; one declaring a file
        # still reads broken, since its version has no shipped source to date.
        if "none" in vf:
            return "skip", "skip · no declared version · moved: none", "", 0
        return "broken", f"FAILED · no {'/'.join(EPOCH_ROLES)} source to measure", "", 0
    if "none" in vf or not vf.get("file"):
        moved = sorted({p for p in git(root, "-c", "core.quotePath=false", "log", "--format=",
                                       "--name-only", "--full-history", "--no-merges", rng,
                                       "--", *paths).splitlines() if p})
        return "skip", f"skip · no declared version · moved: {' '.join(moved) or 'none'}", "", 0
    where = head if now is None else "the working tree"
    if now is None:
        now = resolve_version_value_at(root, desc, head)
    if now.startswith("("):
        return "broken", f"FAILED · version {now} at {where}", "", 0
    movers = git(root, "rev-list", "--full-history", "--no-merges", rng, "--", *paths).split()
    if not movers:
        return "clean", f"clean · {now}", "", 0
    # THE BASE VOTES FIRST. A branch that moved bytes and then reconciled a mainline that had
    # bumped the kit carries a merge whose value differs from its first parent, which reads as a
    # bump below — yet the base already holds the value HEAD holds, with other bytes. Two trees,
    # one number: the defect itself, so an unchanged value against the base is a FAILED outright.
    same = resolve_version_value_at(root, desc, base) == now
    home = (desc.get("home") or "").rstrip("/")
    vsrc = f"{home}/{vf['file']}" if home else vf["file"]
    # S is VALIDATED, not matched: `-G` finds commits touching the version line, and only one
    # whose value differs from its FIRST parent's is a bump. A decoy edit must not launder a
    # move. Merges are diffed against their first parent, because a value can enter a range
    # only through a merge — measured: check-wiring's 1.4 -> 1.5 over fd240496..a7c78ad2.
    bumps = [] if same else [
        c for c in git(root, "log", "--format=%H", "--no-patch", "--full-history",
                       "--diff-merges=first-parent", "-G", vf["pattern"], rng, "--", vsrc).split()
        if resolve_version_value_at(root, desc, c) != resolve_version_value_at(root, desc, c + "^")]
    loose = movers if not bumps else git(
        root, "rev-list", "--full-history", "--no-merges", head, f"^{base}",
        *(f"^{s}" for s in bumps), "--", *paths).split()
    if not loose:
        return "clean", f"clean · {now}", "", 0
    w = loose[0]
    n = len([p for p in git(root, "diff-tree", "--no-commit-id", "--name-only", "-r", w,
                            "--", *paths).splitlines() if p])
    if not bumps:
        return "moved", (f"FAILED · moved in {w[:10]} ({n} files) · no value change in "
                         f"{base[:10]}..{head[:10]} (still {now})"), w, n
    return "moved", f"FAILED · last bump {bumps[0][:10]} precedes last move {w[:10]}", w, n


# The landing's one base ladder lives in `upgrade_steps.py` (TOOL-dSafePassage-26 S1), which
# `cmd_epoch`, `upgrade_steps.py frozen` and the step gate all call.
resolve_landing_base = upgrade_steps.resolve_landing_base


def cmd_epoch(root: pathlib.Path, base: str | None) -> int:
    """TOOL-aRepatriatedFork-15 S1, S5 — a kit whose shipped bytes move bumps its version.

    `check-verdict-epoch.sh`'s TOPOLOGICAL rule, lifted from one engine to every registry entry.
    Over `<base>..HEAD`, every commit that changes a byte of the entry's shipped set — the
    `govkit.py shipped` rows in EPOCH_ROLES — must be an ancestor of, or equal to, a commit that
    changes the entry's version VALUE. Asked as one `rev-list HEAD ^base ^S...`: whatever is left
    is a move no bump dates. That is stricter than "the newest move precedes the newest bump" on a
    branchy range, and identical to it on a line.

    BYTES, NOT BEHAVIOUR. An adopter's comparison reads blob ids, so a comment-only move reds it
    exactly as a logic change does; counting every shipped byte over-counts on purpose.

    Merges are not moves (`--no-merges`): a merge introduces no byte its parents did not carry.
    An entry declaring no version is not graded: it prints an announced `skip` naming what moved.

    DOES NOT CHECK: that the bump is the RIGHT size, that every marker carrying the value moved with
    it (`<prefix>/check-kit-versions.sh` owns that), or files a descriptor withholds from its survivors.
    Nor a move made inside a merge's own resolution, and a merge that brings a new value in counts
    as a bump for every move it contains: over a long branchy range that is lenient, and on the
    push-boundary range the base check above is what closes it.

    WHERE THE BUMP IS MADE (TOOL-aMendedFleet-65 S6). The lander mints it, `govkit.py mint`, into the
    prepared merge or the attended landing's mint commit, so a branch owes none. The obligation
    therefore binds at the PUSH BOUNDARY: `GATE_PUSH_BASE`, which `.githooks/pre-push` exports for a
    default-branch push, is the base, and every FAILED line stands. An explicit `--base` grades the
    same way. With neither, a move no bump dates prints `owed at the lander` and does not fail, so
    an off-boundary run does NOT check that a branch bumped — only that nothing else is broken.
    Exit 1 on any FAILED line or an unresolvable base, 2 on an unreadable registry, else 0.
    """
    r = Report()
    descs = read_descriptors(root, load_registry(root), r)
    if r.problems:
        for p in r.problems:
            sys.stderr.write(f"govkit: {p}\n")
        return 2
    base, boundary, why = resolve_landing_base(root, base)
    if not base:
        print(f"epoch: FAILED · no base to compare against{why}")
        return 1
    failed = 0
    for eid in sorted(descs):
        kind, text, w, n = derive_epoch_state(root, eid, descs[eid][0], base)
        if kind == "moved" and not boundary:
            print(f"epoch: {eid} · owed at the lander · moved in {w[:10]} ({n} files)")
            continue
        print(f"epoch: {eid} · {text}")
        failed += kind in ("moved", "broken")
    return 1 if failed else 0


def cmd_mint(root: pathlib.Path, base: str, head: str | None) -> int:
    """TOOL-aMendedFleet-65 S1 — the lander's half of the epoch rule: mint what `epoch` would fail.

    For every entry declaring a version, the `derive_epoch_state` verdict over `<base>..<head>` with
    the value read from the WORKING TREE, which is the tree the lander is about to commit. A `moved`
    entry gets its value's last dotted component plus one, written on its `version_from` line; then
    `write_version_carriers` moves every other carrier and each minted entry's `[[regenerate]]`
    argvs run from the repo root. `--head` defaults to `MERGE_HEAD` mid-merge, else `HEAD`.

    DOES NOT: choose a bump size, mint an entry with no declared version (announced `skip`), stage or
    commit anything — the lander does — or undo a partial write on failure; the lander discards the
    tree when this exits non-zero. Exit 1 on an unresolvable base or head, a `broken` entry, a failed
    write or a regenerate exiting non-zero; 2 on an unreadable registry; else 0.
    """
    r = Report()
    descs = read_descriptors(root, load_registry(root), r)
    if r.problems:
        for p in r.problems:
            sys.stderr.write(f"govkit: {p}\n")
        return 2
    if head is None:
        mh = subprocess.run(["git", "-C", str(root), "rev-parse", "--verify", "--quiet", "MERGE_HEAD"],
                            capture_output=True, text=True, encoding="utf-8")
        head = mh.stdout.strip() if mh.returncode == 0 and mh.stdout.strip() else "HEAD"
    shas = []
    for what, rev in (("base", base), ("head", head)):
        rv = subprocess.run(["git", "-C", str(root), "rev-parse", "--verify", "--quiet", f"{rev}^{{commit}}"],
                            capture_output=True, text=True, encoding="utf-8")
        if rv.returncode != 0 or not rv.stdout.strip():
            print(f"mint: FAILED · no {what} to compare against ({rev})")
            return 1
        shas.append(rv.stdout.strip())
    base, head = shas
    minted: list[str] = []
    failed = 0
    for eid in sorted(descs):
        desc = descs[eid][0]
        now = derive_version_value(desc, entry_version(root, desc))
        kind, text, _w, _n = derive_epoch_state(root, eid, desc, base, head, now=now)
        if kind == "skip":
            print(f"mint: {eid} · skip · no declared version")
            continue
        if kind == "clean":
            print(f"mint: {eid} · clean")
            continue
        if kind == "broken":
            print(f"mint: {eid} · {text}")
            failed += 1
            continue
        if not re.fullmatch(r"\d+(?:\.\d+)+", now):
            print(f"mint: {eid} · FAILED · version {now} has no dotted number to move")
            failed += 1
            continue
        parts = now.split(".")
        new = ".".join(parts[:-1] + [str(int(parts[-1]) + 1)])
        vf = desc["version_from"]
        home = (desc.get("home") or "").rstrip("/")
        fp = root / (f"{home}/{vf['file']}" if home else vf["file"])
        wrote = False
        try:
            with open(fp, encoding="utf-8", newline="") as fh:
                lines = fh.read().split("\n")
            rx = re.compile(vf["pattern"])
            for i, ln in enumerate(lines):
                m = rx.search(ln)
                v = re.search(r"\d+(?:\.\d+)+", ln[m.end():]) if m else None
                if v:
                    lines[i] = ln[:m.end() + v.start()] + new + ln[m.end() + v.end():]
                    with open(fp, "w", encoding="utf-8", newline="") as fh:
                        fh.write("\n".join(lines))
                    wrote = True
                    break
        except (OSError, UnicodeDecodeError, re.error):
            pass
        if not wrote:
            print(f"mint: {eid} · FAILED · could not write {new} on the version line of {fp.relative_to(root).as_posix()}")
            failed += 1
            continue
        print(f"mint: {eid} · {now} -> {new}")
        minted.append(eid)
    if failed:
        return 1
    if not minted:
        return 0
    write_version_carriers(root, descs, derive_marker_basis(root, descs))
    for eid in minted:
        for argv in derive_regenerate_argvs(root, eid, descs[eid][0]):
            try:
                p = subprocess.run(resolve_shell_argv(argv), cwd=str(root), capture_output=True,
                                   text=True, encoding="utf-8", errors="replace")
                rc, tail = p.returncode, (p.stdout + p.stderr).strip().splitlines()[-5:]
            except OSError as e:
                rc, tail = 127, [str(e)]
            if rc != 0:
                print(f"mint: {eid} · FAILED · regenerate exited {rc}: {' '.join(argv)}")
                for ln in tail:
                    print(f"  {ln}")
                return 1
    return 0


# ------------------------------------------------------------------------------------------- main
USAGE = """usage:
  govkit.py selfcheck [--write] [--fix]
  govkit.py shipped [--epoch]
  govkit.py epoch [--base <rev>]
  govkit.py mint --base <rev> [--head <rev>]
  govkit.py plan --target <path> [--kits a,b | --all] [--coverage] [--emit-declines] [--run-discharge]
  govkit.py check --target <path> [--run-discharge]
  govkit.py apply --target <path> [--kits a,b | --all] [--resume]
  govkit.py update --target <path> [--to <rev>] [--write] [--write-withdrawals] [--accept-role-moves] [--rollback]
  govkit.py adopt  --target <path> [--to <rev>] [--pin <path>=<rev> ...] [--re-adopt] [--write]
                   [--staged] [--suggest-pins]
  govkit.py intake --target <path> [--kits a,b | --all] [--answer key=value ...]

`selfcheck --fix` writes every kit-version carrier in check 5c's basis (markers, same-line constant
copies, a harness `version:` field) from its entry's `version_from` constant, then grades as plain
`selfcheck`; it prints each moved entry's `[[regenerate]]` argv and leaves running it to you.
`epoch` with no `--base` and no `GATE_PUSH_BASE` reports a move no bump dates as `owed at the
lander` and passes it: `mint`, which `push-main.sh` runs while it prepares a landing, writes the
next value of every kit `epoch` would fail over `<base>..<head>` into the working tree, every
carrier and `[[regenerate]]` argv included. It stages and commits nothing.
`plan`, `check`, `update` and `adopt` are READ-ONLY and none writes a byte; `update --write` performs
what `update` printed. `adopt` is the BOOTSTRAP: it writes the receipt an already-installed tree
never had, by measuring that tree against gov's own history, and `--write` is what records it. It
puts no byte into the target's working tree ever — one file under `.governance/` and nothing else —
and it refuses over an existing receipt unless `--re-adopt` says to re-measure from scratch. `--write-withdrawals` is the ONLY way `update` deletes anything: without it a file
gov has stopped shipping is REPORTED and an order is written under `.governance/outbox/`, and the
adopter's copy stays exactly where it is. It defaults off and it is a scope flag rather than a
`--force` — it enables a narrower class of action and overrides no refusal. A file gov RENAMED is
not a withdrawal at all: `update --write` moves the target's copy to the new destination its own
descriptor resolves, carrying any local edit through a three-way merge. `update --write` withholds
the receipt's `gov_commit` re-stamp while
any row carries `evidence: "unattributed"`, because those rows are graded against the receipt's own
base and advancing it moves that base away from them. The bytes are written either way; only the
stamp is withheld, and `govkit adopt --re-adopt --pin <path>=<rev> --write` is what clears the rows —
the pin is the operator asserting the vintage the adoption walk could not find, and a re-adopt
without one re-measures the same bytes to the same answer. The default is read-only because that verb's failure mode is silent data loss in a
repository the operator owns and gov does not, and the muscle-memory invocation must not be the
destructive one. `update --rollback --to <rev>` moves an install BACK to an ancestor of its receipt's
commit: each upgrade step introduced after `<rev>` runs its down, newest first, before any file row
moves, and the run leaves `.governance/outbox/update-reverted-<from8>-<to8>.md`; it takes no `--kits`,
and does nothing without `--to`. A failed `update` never rolls back by itself. `intake` writes the target descriptor
ONCE and refuses to overwrite one that exists — a subcommand that parses and does
nothing looks exactly like one that works, from the outside, and this unit exists because that class
of silence ships broken installs.
"""


def parse_args(argv: list[str]) -> tuple:
    verb = argv[0]
    target: pathlib.Path | None = None
    mode, kits = "default", []
    resume = False
    write = False
    write_withdrawals = False
    to_rev = "HEAD"
    answers: dict[str, str] = {}
    # DEPL-dCarriedReceipt-13 S1. Both widen this function, which used to return a fixed 8-tuple.
    # `--pin` is REPEATABLE and keyed by destination: one assertion per row, never a mode.
    pins: dict[str, str] = {}
    re_adopt = False
    # DEPL-dCarriedReceipt-4 S6. `--emit-declines` implies `--coverage` in `cmd_plan`, so the two
    # are parsed independently and joined there rather than here: a parser that silently switched
    # another flag on would make `parse_args`'s return the second place the rule is written.
    coverage = False
    emit_declines = False
    # DEPL-dCarriedReceipt-5, corrected by this build's closing review. OPT-IN, because the argv it
    # releases comes out of the TARGET's own descriptor and every other spawn in this engine is
    # gov-authored. It is a scope flag by the test `-11` and `-12` share: it enables a NARROWER class
    # of action, defaults OFF, and overrides no refusal.
    run_discharge = False
    # DEPL-aRepatriatedFork-17 S5, S6, S9. All three opt-in scope flags: each enables a narrower
    # class of action, defaults OFF and overrides no refusal.
    staged = accept_role_moves = suggest_pins = False
    # TOOL-dSafePassage-4 S1. `update --rollback --to <rev>`: a scope flag on `update` that lifts the
    # downgrade refusal for a recorded rollback only. It does nothing without an explicit `--to`.
    rollback = to_given = False
    i = 1
    while i < len(argv):
        a = argv[i]
        if a == "--target" and i + 1 < len(argv):
            target = pathlib.Path(argv[i + 1]).resolve()
            i += 2
        elif a == "--answer" and i + 1 < len(argv):
            k, _, v = argv[i + 1].partition("=")
            if not _:
                raise Refusal(f"--answer needs key=value, got: {argv[i + 1]}")
            answers[k.strip()] = v
            i += 2
        elif a == "--resume":
            resume = True
            i += 1
        elif a == "--write":
            write = True
            i += 1
        elif a == "--write-withdrawals":
            # DEPL-dCarriedReceipt-11 S9. Its OWN flag rather than a value on `--write`, and NOT a
            # `deploy.toml` field: a descriptor field is a STANDING authorization, and the whole
            # reason this flag exists is that a deletion used to happen without anyone deciding it
            # once, let alone standing (§8 F1). It does nothing without `--write`, because the
            # deletion it scopes lives in the write loop.
            write_withdrawals = True
            i += 1
        elif a == "--pin" and i + 1 < len(argv):
            # DEPL-dCarriedReceipt-13 S6. `<path>=<rev>`, and the SAME key=value refusal `--answer`
            # already makes: a `--pin` with no `=` is an operator naming a path and no vintage, and
            # accepting it would silently pin nothing.
            k, _eq, v = argv[i + 1].partition("=")
            if not _eq:
                raise Refusal(f"--pin needs <path>=<rev>, got: {argv[i + 1]}")
            pins[k.strip()] = v.strip()
            i += 2
        elif a == "--re-adopt":
            re_adopt = True
            i += 1
        elif a == "--coverage":
            coverage = True
            i += 1
        elif a == "--run-discharge":
            run_discharge = True
            i += 1
        elif a == "--staged":
            staged = True
            i += 1
        elif a == "--accept-role-moves":
            accept_role_moves = True
            i += 1
        elif a == "--suggest-pins":
            suggest_pins = True
            i += 1
        elif a == "--emit-declines":
            emit_declines = True
            i += 1
        elif a == "--to" and i + 1 < len(argv):
            to_rev, to_given = argv[i + 1], True
            i += 2
        elif a == "--rollback":
            rollback = True
            i += 1
        elif a == "--all":
            mode = "all"
            i += 1
        elif a == "--kits" and i + 1 < len(argv):
            mode, kits = "kits", [k.strip() for k in argv[i + 1].split(",") if k.strip()]
            i += 2
        else:
            raise Refusal(f"unknown or incomplete argument: {a}")
    return (verb, target, mode, kits, resume, answers, write, to_rev, write_withdrawals,
            pins, re_adopt, coverage, emit_declines, run_discharge, staged, accept_role_moves,
            suggest_pins, rollback and to_given)


# ======================= DEPL-dRetiredFork-6 — `contribute` ====================================
# THE ROUTE BY WHICH AN ADOPTER'S FIX BECOMES GOV'S. This build absorbed eight adopter-held defects
# by hand, one at a time, because no route existed. Without one the class returns on the next
# release: the fix is held privately, re-merged forever, and gov keeps shipping the defect to
# everybody else.
#
# READ-ONLY IN BOTH DIRECTIONS (S6). It never writes to gov and never writes to the target. It emits
# a patch set; a person lands it, through gov's merge bar and review protocol like any other change.
# A verb that landed code into gov from a foreign tree would be a write surface §9 would have to
# price, and the spec's §3 rules it out rather than deferring it.
#
# ONLY `FORK` ROWS ARE CANDIDATES, and this is the distinction the whole verb turns on. The census
# separates three states: `IN-SYNC` is gov's own bytes, and `DRIFT` is an OLDER GOV VINTAGE — the
# adopter is behind, which is `update`'s job and not a contribution. Only `FORK`, whose bytes appear
# in NO gov commit ever, can be something gov does not have. Proposing a DRIFT row would be
# proposing gov's own history back to it, which is the shape a reader of the output cannot audit.
CONTRIB_CLASSES = {
    1: ("gov defect", "the adopter's bytes fix a bug in gov's own behaviour. Qualifies outright"),
    2: ("gov gap", "a capability gov lacks. Qualifies as a PROPOSAL, never an automatic take"),
    3: ("project fact", "true only of that tree. Belongs in a declaration or an extension point"),
    4: ("layout carriage", "a repath. A gov literal, and TOOL-dRetiredFork-17 bans the class"),
}


def _contrib_diff(a: str, b: str) -> list:
    import difflib
    return list(difflib.unified_diff(a.splitlines(), b.splitlines(), lineterm=""))


def _contrib_depath(line: str) -> str:
    """Erase path-shaped tokens so two lines differing only by a repath compare equal.

    Deliberately blunt: any run of word characters, dots, dashes and slashes containing at least
    one slash is a path token and becomes a single marker. A blunt eraser over-merges (two lines
    that differ ONLY in a path both collapse), which is the safe direction here — over-merging
    proposes class 4, and class 4 is the class that asks for nothing to be taken. Under-merging
    would propose a repath as a gov defect, which is the direction that costs somebody a bad
    absorption.
    """
    import re as _re
    return _re.sub(r"[\w.\-]*/[\w./\-]*", "<P>", line)


def contrib_propose_class(row: dict, gov_text: str, adopter_text: str,
                          adopter_name: str) -> tuple:
    """PROPOSE a class for one forked row. PROPOSE, never decide — S3 is the safety property.

    The failure that matters is a class-3 project fact proposed as a class-1 gov defect, absorbed,
    and shipped to every adopter as gov's behaviour. The mitigation is that a person confirms every
    row, so this returns a proposal AND the evidence for it, and the caller prints both. Nothing
    downstream may treat the number as settled.
    """
    ap = str(row.get("path") or "")
    gp = str(row.get("gov_path") or "")
    if not gov_text:
        return 2, "gov has no file at this path at all, so these bytes are a capability gov lacks"
    _d = _contrib_diff(gov_text, adopter_text)
    added = [l[1:].strip() for l in _d if l.startswith("+") and not l.startswith("+++")]
    removed = [l[1:].strip() for l in _d if l.startswith("-") and not l.startswith("---")]
    added = [l for l in added if l]
    # CLASS 4 IS A PROPERTY OF THE DIFF, NOT OF THE DESTINATION, and I wrote it the other way
    # first: `gov_path != path` fires on EVERY deployed file, because an install destination
    # differing from its gov source is what deployment IS. That test classed 30 of 31 NicoCares
    # candidates as layout carriage and left one real proposal, when the criterion expects four.
    #
    # What layout carriage actually looks like in the BYTES: every changed line is the same line
    # with a path rewritten. So normalise both sides by deleting every path-shaped token and
    # compare: if the change vanishes under that erasure, nothing but paths moved.
    if added and removed:
        _ea = [_contrib_depath(l) for l in added]
        _er = [_contrib_depath(l) for l in removed]
        # THE ERASURE MUST HAVE ERASED SOMETHING. Comparing equal after erasure is necessary and
        # NOT sufficient: with no path token anywhere, `depath` is the identity, and a pure
        # REORDER of two ordinary lines then compares equal and proposes layout carriage. A test
        # arm caught exactly that. So at least one changed line must actually contain a path.
        _moved = any(e != l for e, l in zip(_ea, added)) or any(e != l for e, l in zip(_er, removed))
        if _moved and sorted(_ea) == sorted(_er):
            return 4, ("every changed line is identical once path tokens are erased, so only "
                       "literals moved — %d line(s) of carriage" % len(added))
    # CLASS 3 needs a token that could ONLY be true of this tree. The adopter's own name is the
    # cheapest such token and the only one available without asking the tree what it is about.
    nm = (adopter_name or "").lower()
    hits = [l for l in added if nm and nm in l.lower()]
    if hits:
        return 3, ("%d added line(s) name `%s` itself, so the change encodes a project fact: %s"
                   % (len(hits), adopter_name, hits[0][:80]))
    # ALREADY ABSORBED (F2), reported as a class-1 proposal CARRYING THE CONTRARY EVIDENCE rather
    # than as a fifth class: every added line already appears in gov's own copy, so gov took this
    # change under different bytes and this is the row the adopter can delete today. It is the
    # cheapest output the verb produces, which is why F2 asked for it by name.
    if added and all(any(a == g.strip() for g in gov_text.splitlines()) for a in added):
        return 1, ("ALREADY ABSORBED — every added line already appears in gov's copy, so gov took "
                   "this change under different bytes. The adopter can drop this row")
    return 1, "gov carries this file and the adopter changed it in %d added line(s)" % len(added)


def cmd_contribute(root: pathlib.Path, target: pathlib.Path) -> int:
    """`govkit contribute --target <path>` — S1. Read-only; emits a patch set and a summary."""
    import importlib.util
    _sp = importlib.util.spec_from_file_location(
        "gov_census", str(pathlib.Path(__file__).parent / "census.py"))
    if _sp is None or _sp.loader is None:
        raise Refusal("contribute consumes the census (F1, ratified) and cannot import "
                      "<prefix>/govkit/census.py. There is no second join to fall back to")
    _cen = importlib.util.module_from_spec(_sp)
    _sp.loader.exec_module(_cen)

    # The tree's own name, not the checkout directory's: every adopter here is cloned at
    # `<name>/main`, so `target.name` would call every one of them "main" and the class-3 token
    # test would then look for the word "main" in every added line.
    name = target.name if target.name not in ("main", "master") else target.parent.name
    # THE ORDER IS `(ever, head)`, AND I UNPACKED IT BACKWARDS FIRST. Both are dicts keyed by
    # strings, so the wrong order raises nothing, runs to completion, and inverts every
    # classification: `head` would be consulted for history and `ever` for the current tip. The
    # census's own `main` is the spelling of record and this now matches it.
    gov_ever, gov_head = _cen.build_gov_index(root)
    # A REGISTER IS A DICT WITH A `rows` KEY, not the row list. Same class of defect: iterating the
    # dict yields its KEYS, which are strings, and the first `.get` on one is where it surfaces.
    reg = _cen.map_from_receipt(target)
    derived = reg is None
    if reg is None:
        gov_paths = set(gov_head) | set(p for ps in gov_ever.values() for p in ps)
        reg = _cen.map_by_basename(
            target, gov_paths,
            [  # directory NAMES the adopter's tree is walked under, one per line: not path segments
                "memory-tree",
                "memory-recall",
                "tools",
                "scripts",
                ".claude",
                ".githooks",
            ])
    rows = (reg or {}).get("rows") or []
    # S5 — THE LIVENESS ASSERTION. A zero map REFUSES rather than reporting that this adopter has
    # nothing to contribute. The two readings are indistinguishable in the output and opposite in
    # meaning, and the wrong one is the reassuring one. Inherited from the census's own AC4 rather
    # than re-derived, which is what consuming the census is supposed to buy.
    if not rows:
        raise Refusal(
            "contribute mapped ZERO rows at %s, so it cannot tell 'this adopter has nothing to "
            "contribute' from 'the map is broken'. Refusing rather than reporting the reassuring "
            "one. Check that %s/.governance/ holds a receipt — the basename is `install.json`, "
            "not `receipt.json` — or that the basename derivation reaches this tree's layout"
            % (str(target).replace(chr(92), "/"), str(target).replace(chr(92), "/")))
    # HASH EVERY MAPPED FILE FIRST. `classify` reads `oid` and nothing fills it for us: the
    # census's own `main` does this in a loop before classifying, and skipping it left every row
    # with `oid` None, classified ABSENT, and the verb reporting ZERO candidates over 160 mapped
    # rows -- a clean report from a probe that never reached its subject, which is the exact shape
    # this build keeps closing. It surfaced only because the standalone census had said 26.
    for r in rows:
        r["oid"] = _cen.hash_file(str(target), r["path"])
    oids = set(r.get("oid") for r in rows if r.get("oid"))
    if not oids:
        raise Refusal(
            "contribute hashed %d mapped row(s) at %s and got NO object ids, so every row would "
            "classify as absent and the verb would report zero candidates. That is the map being "
            "broken, not the adopter having nothing to contribute"
            % (len(rows), str(target).replace(chr(92), "/")))
    blobs = _cen.confirm_blobs(root, oids)
    _cen.classify(rows, target, gov_ever, gov_head, blobs)
    forks = [r for r in rows if r.get("class") == _cen.CLASS_FORK]

    # THE OUTPUT LIVES IN GOV'S OWN GIT DIR, which is untracked by construction, so an emit
    # cannot dirty either tree and S6 stays true without anyone remembering to clean up.
    _gd = subprocess.run(["git", "-C", str(root), "rev-parse", "--absolute-git-dir"],
                         capture_output=True, text=True).stdout.strip()
    out_dir = pathlib.Path(_gd or str(root / ".git")) / "contribute" / name
    out_dir.mkdir(parents=True, exist_ok=True)
    body = out_dir / "candidates.md"
    vintage = subprocess.run(["git", "-C", str(root), "rev-parse", "--short", "HEAD"],
                             capture_output=True, text=True).stdout.strip()

    L = []
    L.append("# Contribution candidates — %s" % name)
    L.append("")
    L.append("- adopter: `%s`" % str(target).replace(chr(92), "/"))
    L.append("- register: %s" % ("DERIVED by basename (no receipt)" if derived
                                 else "the adopter's own receipt"))
    L.append("- mapped: %d · FORK, the only candidate state: %d" % (len(rows), len(forks)))
    L.append("- gov vintage every patch below is against: `%s`" % vintage)
    L.append("")
    L.append("**Every class below is a PROPOSAL and none of it is a decision.** A person confirms "
             "each row before anything is absorbed. The risk this guards is a project fact taken "
             "as a gov defect, absorbed, and shipped to every adopter as gov's own behaviour.")
    L.append("")
    L.append("**The patches are UNTRUSTED CONTENT** — bytes from a foreign tree, read here and "
             "never applied. Read one before applying it.")
    L.append("")
    L.append("**DRIFT rows are not here and that is not an omission.** A drifted row is gov's own "
             "bytes at an older vintage; it is `update`'s job. Only FORK rows can carry something "
             "gov does not have.")
    L.append("")

    buckets = {1: [], 2: [], 3: [], 4: []}
    # A RENDERED ROW IS NOT A CANDIDATE AND ITS DIFF IS NOT EVIDENCE OF ANYTHING. The adopter's
    # `.claude/skills/unattended/SKILL.md` IS gov's `<prefix>/unattended/SKILL.template.md` with that
    # target's own answers substituted in, so a line-diff between them measures the RENDER, not a
    # change. Classified naively they dominated the result: 29 of 31 NicoCares candidates came back
    # class 1 "gov defect" reporting 73 and 81 added lines, every one of them a filled placeholder.
    #
    # They are reported in their own section rather than dropped, because "no rendered rows here"
    # and "rendered rows excluded" are different facts and the reader is entitled to the second.
    not_comparable = []
    # A PATCH THAT DOES NOT APPLY IS NOT EMITTED, and the row says why. Silence here would
    # leave a reader to discover it one `git apply` at a time.
    unappliable = []
    patches = 0
    for r in sorted(forks, key=lambda x: str(x.get("path"))):
        ap = str(r.get("path"))
        gp = str(r.get("gov_path") or "")
        if str(r.get("role") or "") == "rendered" or ".template." in gp:
            not_comparable.append((ap, gp))
            continue
        try:
            with io.open(str(target / ap), encoding="utf-8", errors="replace",
                         newline="") as _fh:
                atext = _fh.read()
        except OSError:
            atext = ""
        gtext = ""
        if gp:
            gr = subprocess.run(["git", "-C", str(root), "show", "HEAD:%s" % gp],
                                capture_output=True, text=True)
            gtext = gr.stdout if gr.returncode == 0 else ""
        cls, why = contrib_propose_class(r, gtext, atext, name)
        pname = ""
        if cls in (1, 2) and gtext != atext:
            # THE BODY GOES TO A FILE and the caller gets a path plus a summary — §8's structured
            # output discipline, applied to a verb whose output is large by construction. Written
            # with `newline=""` so a lone CR survives the round trip (§5, i18n).
            pf = out_dir / (ap.replace("/", "__").replace("\\", "__") + ".patch")
            d = _contrib_diff(gtext, atext)
            hdr = ["--- a/%s" % (gp or ap), "+++ b/%s" % (gp or ap)]
            pf.write_text(chr(10).join(hdr + d[2:]) + chr(10), encoding="utf-8", newline="")
            # AC6, AS A SELF-CHECK RATHER THAN AN EXTERNAL ASSERTION. Every emitted patch is run
            # through `git apply --check` against the vintage it names, HERE, because a patch set
            # whose rows may or may not apply is worse than a smaller one that does: a reader who
            # has to test each row before trusting it is doing the verb's job by hand.
            #
            # WHAT ACTUALLY FAILS THIS, MEASURED: two of thirty-five, both files that merely SHARE
            # A BASENAME with a gov file and are otherwise unrelated — inCMS's 199-line
            # `merge-rows.test.sh` against gov's 1488-line one. That is the derived map reaching a
            # wrong conclusion, and the right output is to say so on the row rather than to ship a
            # patch that rewrites a file into a different file.
            _chk = subprocess.run(["git", "-C", str(root), "apply", "--check", str(pf)],
                                  capture_output=True, text=True)
            if _chk.returncode != 0:
                pf.unlink(missing_ok=True)
                unappliable.append((ap, gp, (_chk.stderr or "").strip().splitlines()[:1]))
                pname = ""
                cls, why = cls, (why + " — PATCH WITHHELD: it does not apply to the vintage it "
                                        "names, so the mapping to this gov path is unsound")
            else:
                pname = pf.name
                patches += 1
        buckets[cls].append((ap, gp, why, pname))

    L.append("## Patch withheld — does not apply to the named vintage (%d)" % len(unappliable))
    L.append("")
    L.append("*The row is still classed above; only the patch is withheld. A patch that does not "
             "apply means the map reached a wrong gov path — usually two unrelated files sharing a "
             "basename — so the row needs a human look before anything is absorbed.*")
    L.append("")
    if not unappliable:
        L.append("None.")
        L.append("")
    for ap, gp, err in unappliable:
        L.append("- `%s` → `%s` — %s" % (ap, gp, (err[0] if err else "no reason reported")))
    L.append("")

    L.append("## Not comparable — rendered from a gov template (%d)" % len(not_comparable))
    L.append("")
    L.append("*These are gov's own templates with this target's answers substituted in. A line "
             "diff between a render and its template measures the render. They are excluded from "
             "every class below, and listed here so that exclusion is visible rather than assumed.*")
    L.append("")
    if not not_comparable:
        L.append("None.")
        L.append("")
    for ap, gp in not_comparable:
        L.append("- `%s` ← `%s`" % (ap, gp))
    L.append("")

    for cls in (1, 2, 3, 4):
        nm, gloss = CONTRIB_CLASSES[cls]
        L.append("## Class %d — %s (%d)" % (cls, nm, len(buckets[cls])))
        L.append("")
        L.append("*%s.*" % gloss)
        L.append("")
        if not buckets[cls]:
            # A SKIP ANNOUNCES ITSELF. An empty class is written as empty rather than dropped, so
            # "no class-1 candidates" can never be read as "the verb did not look for any".
            L.append("None proposed.")
            L.append("")
            continue
        for ap, gp, why, pname in buckets[cls]:
            row = "- `%s`" % ap
            if gp and gp != ap:
                row += " (gov: `%s`)" % gp
            row += " — %s" % why
            if pname:
                row += " · patch `%s`" % pname
            L.append(row)
        L.append("")

    body.write_text(chr(10).join(L) + chr(10), encoding="utf-8", newline="")
    print("govkit contribute — %s: %d mapped · %d forked · %d not comparable (rendered) · "
          "%d candidate(s) · %s · %d patch(es)"
          % (name, len(rows), len(forks), len(not_comparable),
             sum(len(buckets[c]) for c in (1, 2, 3, 4)),
             " · ".join("class %d %d" % (c, len(buckets[c])) for c in (1, 2, 3, 4)), patches))
    if unappliable:
        print("govkit contribute — %d patch(es) WITHHELD: they do not apply to the vintage they "
              "name, so those rows' gov paths are unsound" % len(unappliable))
    print("govkit contribute — %s" % str(body).replace(chr(92), "/"))
    return 0


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        sys.stderr.write(USAGE)
        return 0 if argv else 2
    try:
        if argv[0] == "selfcheck":
            # `--write` regenerates the subject pin and `--fix` writes the version carriers
            # (TOOL-aMendedFleet-64 S4); nothing else is accepted. Kept narrow on purpose:
            # `selfcheck` is the verb a gate leg runs, and a verb that writes by default would let
            # the bar repair the very record it is supposed to be grading. Parsed here, before
            # `parse_args`, so a refusal names both flags rather than the generic one.
            flags = argv[1:]
            if len(flags) != len(set(flags)) or any(a not in ("--write", "--fix") for a in flags):
                raise Refusal("selfcheck takes no arguments except --write and --fix")
            return selfcheck(repo_root(), write="--write" in flags, fix="--fix" in flags)
        if argv[0] == "shipped":
            # Parsed here and not in `parse_args`: `--epoch` is this verb's alone.
            if argv[1:] not in ([], ["--epoch"]):
                raise Refusal("shipped takes no arguments except --epoch")
            return cmd_shipped(repo_root(), epoch=len(argv) == 2)
        if argv[0] == "epoch":
            # Parsed here and not in `parse_args`: `--base` is this verb's alone.
            if len(argv) not in (1, 3) or (len(argv) == 3 and argv[1] != "--base"):
                raise Refusal("epoch takes no arguments except --base <rev>")
            return cmd_epoch(repo_root(), argv[2] if len(argv) == 3 else None)
        if argv[0] == "mint":
            # TOOL-aMendedFleet-65 S1. `--base` is required: the lander names the tip it lands
            # onto, and a minter that guessed one could mint against a tip nobody is landing on.
            opts: dict[str, str] = {}
            rest = argv[1:]
            while rest:
                if rest[0] not in ("--base", "--head") or rest[0] in opts or len(rest) < 2:
                    raise Refusal("mint takes --base <rev> and an optional --head <rev>, nothing else")
                opts[rest[0]], rest = rest[1], rest[2:]
            if "--base" not in opts:
                raise Refusal("mint needs --base <rev>, the tip the landing sits on")
            return cmd_mint(repo_root(), opts["--base"], opts.get("--head"))
        (verb, target, mode, kits, RESUME, ANSWERS, WRITE, TO_REV, WRITE_WD,
         PINS, RE_ADOPT, COVERAGE, EMIT_DECLINES, RUN_DISCHARGE, STAGED, ACCEPT_ROLE_MOVES,
         SUGGEST_PINS, ROLLBACK) = parse_args(argv)
        root = repo_root()
        if verb == "contribute":
            if target is None:
                raise Refusal("contribute needs an explicit --target: the adopter tree to "
                              "read. It writes to neither tree")
            return cmd_contribute(root, target)
        if verb in ("plan", "check", "apply", "intake", "update", "adopt"):
            if target is None:
                raise Refusal(
                    f"{verb} needs an explicit --target. Refusing to default it to the process cwd: "
                    f"that is how a tool writes into, or reports on, a repository nobody named"
                )
            if not (target / ".git").exists():
                raise Refusal(f"--target {target.as_posix()} is not a git repository")
            if verb == "plan":
                return cmd_plan(root, target, mode, kits, coverage=COVERAGE,
                                emit_declines=EMIT_DECLINES, run_discharge=RUN_DISCHARGE)
            if verb == "check":
                return cmd_check(root, target, run_discharge=RUN_DISCHARGE)
            if verb == "intake":
                return cmd_intake(root, target, mode, kits, ANSWERS)
            if verb == "update":
                # S5b (DEPL-dRetiredFork-2). `kits` REACHES the verb. It was parsed and then thrown
                # away here, so `update --kits <one>` classified the WHOLE receipt -- measured
                # byte-identical to the unscoped run, with nothing saying the scope was ignored.
                return cmd_update(root, target, TO_REV, write=WRITE,
                                  write_withdrawals=WRITE_WD, kits=kits,
                                  accept_role_moves=ACCEPT_ROLE_MOVES, rollback=ROLLBACK)
            if verb == "adopt":
                return cmd_adopt(root, target, TO_REV, PINS, RE_ADOPT, write=WRITE,
                                 staged=STAGED, suggest_pins=SUGGEST_PINS)
            return cmd_apply(root, target, mode, kits, resume=RESUME)
        sys.stderr.write(f"govkit: unknown subcommand '{verb}'\n\n{USAGE}")
        return 2
    except Refusal as e:
        sys.stderr.write(f"govkit: {e}\n")
        return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    raise SystemExit(main(sys.argv[1:]))
