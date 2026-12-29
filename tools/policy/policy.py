"""policy.py - the policy kit's module: its catalogue, the value check, the shape audit, the
shrink-only list of keys that carry no summary or no usage (TOOL-dGroundRules-1), the direction
check over the loop bound and deadline rows (TOOL-dGroundRules-11), and the reader
(TOOL-dGroundRules-2) with its one resolution order (TOOL-dGroundRules-3), its invalid-file
branch (TOOL-dGroundRules-4), the JSON mirror the hooks read (TOOL-dGroundRules-5), and the
shrink-only list of the legacy policy homes, derived from the files they guard (TOOL-dGroundRules-7),
gov's own and never installed, a ledger population keyed by conf and key that gov's govkit registry
registers and the baseline ledger factory grades and writes (TOOL-dWitnessedBar-20), so `lists
--write` never creates it. The size caps' half, the census, the switch and the `[budgets]` table's
schema rule `validate` calls, is `budgets.py` beside this file (TOOL-dGroundRules-9). The named
presets' store, its check and the repository-preset rule `validate` calls for a file holding a
`presets` table, `check_repo_presets`, are `presets.py` (KICK-dKeptSession-1). Two more shrink-only
lists are ledger populations of plain names on that factory, gov's own and never installed as the
legacy list is (KICK-dKeptSession-69): `unnamed-keys`, the catalogue keys no clause on their owner
build's row of the design view names (KICK-dKeptSession-19), and `unpurposed-namespaces`, the policy
namespaces no `[[namespace]]` row of the catalogue gives a purpose (KICK-dKeptSession-16).

    python <this kit>/policy.py lists --check   # the four lists against their derivations and baselines
    python <this kit>/policy.py lists --write   # drain the four lists; none ever gains a row
    python <this kit>/policy.py lists --derive <population>   # a ledger list's seed: its key fields TAB 1
    python <this kit>/policy.py lists --marks legacy-homes    # each derived key's mark: <conf> TAB <key> TAB <mark>
    python <this kit>/policy.py lists --check|--write <population> --derived <file>   # any plain-name shrink list
    python <this kit>/policy.py scaffold --preset <name>   # print the starter .governance/policy.toml
    python <this kit>/policy.py scaffold --preset <name> --kept <file>   # one line where <file>'s preset differs
    python <this kit>/policy.py get <key> [--rev <rev>] [--build <slug>] [--explain] [--json]   # one key's value
    python <this kit>/policy.py get <key> --row   # the key's catalogue row, one line of sorted JSON
    python <this kit>/policy.py check [--rev <rev>]   # the file at a revision, HEAD by default
    python <this kit>/policy.py mirror --write | --check | --print   # .governance/policy.json, rendered at HEAD
    python <this kit>/policy.py settings [--write|--check] [<file>]  # the harness's agent limit and commit line
    python <this kit>/policy.py preset --diff [--section | --line] [--rev <rev>]   # the preset and the keys off it

The catalogue, `catalogue.toml` beside this file, is the schema: one row per policy key. A file key
is matched to a row as a tuple of SEGMENTS, never as a joined string, because a quoted TOML segment
such as `budgets."AGENTS.md"` carries a dot. An exact name outranks a placeholder (`<word>`) or a
final `*`, each matching exactly one segment, and fewer placeholders outrank more. A repository's own
keys, `adopter.<name>`, are rows too: `read_overlay_policies` reads the `[[policy]]` tables of the
instruction overlay `.governance/instructions.toml` at the revision read, and `read_revision` joins
them to the catalogue's, so the matcher, `validate` and the mirror see them (PLAY-dOrderedCharter-32).

THE READER reads `.governance/policy.toml` as committed at the landed revision, never from the
working tree, and parses it with tomllib, never by sourcing it: `read_policy_key`'s contract in the
unattended kit, carried to TOML. The landed revision is the remote tip the remote ladder names, or
with no remote at all the local default branch, and every reason names its sha through the read's
one `rev_phrase`, which the mirror's render spells `{rev}` (TOOL-dGroundRules-65). A key resolves in
RESOLUTION_ORDER, spelled once: the file's value, then for a read naming a build the slot of the
scenarios that build is placed under, read through the loop kit's `scenario.py slots`
(KICK-dKeptSession-20), then the value of the preset the file names, from `presets.py`'s one
assignment (KICK-dKeptSession-2), then the catalogue default with its reason. A
file `validate` refuses never reads a default: the whole file falls back to its last valid revision
on the first-parent history, or refuses at a line, as that revision's `policy-file.on-invalid` says.

THE MIRROR, `.governance/policy.json`, is the copy JavaScript reads, since a hook cannot parse TOML.
`render_mirror` renders it for one revision, carrying the blob ids of the policy file and of the
catalogue there; `mirror --write` writes it at HEAD, which every landing runs through this kit's
`[[generated]]` row; `policy-mirror.js` beside this file is its one reader, and takes a key from
the landed revision's mirror only while both ids match the blobs there.

THE PRESET DIFF, `preset --diff` (KICK-dKeptSession-3), prints the preset the file names, `standard (the
default)` where it names none, then each key its assignment holds whose value `resolve_read` answers
otherwise, over one `read_revision` read: the charter's preset section (`--section`, bounded by
PRESET_DIFF_LINES and PRESET_DIFF_LINE_CHARS) and the instruction map's one line (`--line`).

THE AGENT LIMIT, `runtime.agents-in-flight` (TOOL-dGroundRules-10), is lowered by `resolve_read` to a
`FANOUT_CAP` line `.agent-cap.conf` holds at the revision read, its legacy home, and never raised by
it, so `get`, the mirror and the settings render read one value (TOOL-dGroundRules-15).
`settings --write` renders the resolved limit at HEAD into the harness's two concurrency settings
in the settings file in force, `GOV_SETTINGS_JSON` else `.claude/settings.json`, which this kit's
`[[generated]]` row regenerates at every landing (TOOL-dGroundRules-21 S34). It renders the charter's
commit trailer into that file's `attribution.commit` beside them (TOOL-aLighterUnit-4).

Exit 0 green, 1 red, 2 usage or a refused read.
"""
import contextlib
import functools
import json
import os
import posixpath
import re
import subprocess
import sys
import tempfile
import tomllib
from collections import namedtuple
from pathlib import Path

KIT_POLICY_VERSION = "1.33"
KIT = Path(__file__).resolve().parent
CATALOGUE = "catalogue.toml"
POLICY_REL = ".governance/policy.toml"
PRESETS_TABLE = "presets"                       # a policy file's table of repository presets (KICK-dKeptSession-1)
OVERLAY_REL = ".governance/instructions.toml"   # the instruction overlay, whose `[[policy]]` rows join the catalogue's
ADOPTER = "adopter"                             # the one top segment a repository's own key sits under
REPOSITORY_OWNER = "repository"
# The git variables every git call here drops, INLINED byte-identically from the canonical copy named
# on its marker line and gated by the resolve-python self-test (TOOL-dGroundRules-21 S9): a reader
# started inside a hook or a fixture reads the repository it was pointed at, never the one the
# hook's environment names, and a pathspec it passes is never read as a literal.
# >>> git_env_leaks_py -- canonical copy: git_env_leaks.py in the gov lib dir (byte-identical; gated)
# The eight location variables git EXPORTS to a hook, which reach any subprocess the hook starts and
# name another tree than the one a reader was pointed at; and the four pathspec-mode variables a
# caller can carry, which turn a `:(glob)` pathspec into a literal name that matches nothing.
GIT_ENV_LEAKS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_ALTERNATE_OBJECT_DIRECTORIES",
    "GIT_COMMON_DIR",
    "GIT_NAMESPACE",
    "GIT_PREFIX",
    "GIT_LITERAL_PATHSPECS",
    "GIT_GLOB_PATHSPECS",
    "GIT_NOGLOB_PATHSPECS",
    "GIT_ICASE_PATHSPECS",
)
# <<< git_env_leaks_py
# One TOML key, dotted bare or quoted segments, and nothing after it: the shape `parse_key` admits
# before tomllib decodes it, so `a = {b` or `a = 0 #` is refused rather than read as a key.
KEY_SEGMENT = r"""(?:[A-Za-z0-9_-]+|"(?:[^"\\\x00-\x1f\x7f]|\\.)*"|'[^'\x00-\x08\x0a-\x1f\x7f]*')"""
KEY_SHAPE = re.compile(rf"[ \t]*{KEY_SEGMENT}(?:[ \t]*\.[ \t]*{KEY_SEGMENT})*[ \t]*")
LIST = "unsummarised-keys.txt"
LIST_HEADER = (
    "# unsummarised-keys.txt - GENERATED by `python <this kit>/policy.py lists --write`, never edited.\n"
    "# The catalogue rows with no `summary` or no `usage`, sorted. SHRINK-ONLY: `lists --check` reds a\n"
    "# row the catalogue no longer owes, a row the catalogue owes and this list lacks, and a row the\n"
    "# list at the compare base did not carry. Give a row both fields, then `lists --write`.\n"
)
SCAFFOLD_OWNER = "dGroundRules"
SCAFFOLD_HEADER = (
    "# .governance/policy.toml - this repository's policy: one value per key, each checked against the\n"
    "# policy kit's catalogue.toml. Every key, its allowed values and its default: help/policy.md.\n"
)
REQUIRED = ("name", "allowed", "default", "owner")
OPTIONAL = ("empty", "summary", "usage", "registry", "direction")
SET_TYPES = ("set", "list")
COUNT_TYPES = ("count", "retry-count", "round-count", "route-back-count", "agent-count")
DURATION_TYPES = ("hours", "days", "seconds")
# The loop bound and deadline population, DERIVED from each row's typed-range noun and never typed as
# names (TOOL-dGroundRules-11): each member declares `direction = "raise-loosens"`. Every duration is
# a deadline, one that bounds no loop included, because over-inclusion fails safe.
LOOP_BOUND_TYPES = ("retry-count", "round-count", "route-back-count")
DEADLINE_TYPES = DURATION_TYPES
BARE = re.compile(r"[A-Za-z0-9_-]+")


def load_catalogue(kit):
    """The catalogue's rows in file order. A file that does not parse raises tomllib's error, whose
    message names the line."""
    doc = tomllib.loads((Path(kit) / CATALOGUE).read_text(encoding="utf-8"))
    return doc.get("key", [])


def load_namespaces(kit):
    """The catalogue's `[[namespace]]` rows in file order, each a policy namespace's `name` and its
    one-sentence `purpose` (KICK-dKeptSession-16 S1). `load_catalogue` reads `[[key]]` alone, so no
    key reader sees these rows. A file that does not parse raises tomllib's error."""
    doc = tomllib.loads((Path(kit) / CATALOGUE).read_text(encoding="utf-8"))
    return doc.get("namespace", [])


def render_json(v):
    return json.dumps(v, ensure_ascii=False)


def check_member(value, options):
    # Type AND value: `True == 1` and `2 == 2.0` in Python, and neither is the member a list names.
    return any(type(value) is type(o) and value == o for o in options)


def check_derived(default):
    return isinstance(default, dict) and set(default) == {"derived"}


DERIVED_WHY = "a derived default no reader computes yet"  # the refusal `read_default_value` makes of one


def render_dotted(segs):
    return ".".join(s if BARE.fullmatch(s) else render_json(s) for s in segs)


POINT_TAG = re.compile(r"point(?:\.[a-z0-9][a-z0-9-]*)+")
POINTS_FILE = "points.toml"  # the runtime kit's point registry (I4, TOOL-dWellOiledMachine-20)


@functools.lru_cache(maxsize=None)
def read_point_names(point):
    """The `name` of every `[[adapter]]` row at `point` in the installed runtime kit's point registry,
    found by the inline `resolve_kit_dir` and read as TOML data, never imported -> a frozenset, empty
    where no runtime kit resolves or its registry does not read (TOOL-dWellOiledMachine-55 S7)."""
    try:
        doc = tomllib.loads((resolve_kit_dir("runtime", POINTS_FILE, Path(__file__).parent) / POINTS_FILE)
                            .read_text(encoding="utf-8"))
    except (LookupError, OSError, ValueError):
        return frozenset()
    return frozenset(a["name"] for a in doc.get("adapter") or []
                     if isinstance(a, dict) and a.get("point") == point and isinstance(a.get("name"), str))


def check_value(row, value):
    """A reason `row` refuses `value`, or None when it admits it. Deny by default: a member outside
    a closed list is refused even where the row's `registry` names members a registry will add.
    THE REGISTRY ARM (TOOL-dWellOiledMachine-55 S7): an `enum` row whose `registry` is a point tag,
    `point.doorbells` say, admits a name outside `of` that an `[[adapter]]` row at that point of the
    installed runtime kit's `points.toml` registers; with no runtime kit, or no such row, it is refused."""
    allowed = row.get("allowed")
    if isinstance(allowed, list):
        return None if check_member(value, allowed) else f"{render_json(value)} is not one of {render_json(allowed)}"
    if not isinstance(allowed, dict):
        return "the row's `allowed` is neither a list nor a table"
    if check_member(value, allowed.get("or", [])):
        return None
    t = allowed.get("type")
    if t == "enum":
        of = allowed.get("of", [])
        if check_member(value, of):
            return None
        reg = allowed.get("registry")
        if isinstance(reg, str) and POINT_TAG.fullmatch(reg):
            if isinstance(value, str) and value in read_point_names(reg):
                return None
            return f"{render_json(value)} is not one of {render_json(of)}, and no [[adapter]] row at {reg} registers it"
        reg = f"; {allowed['registry']} is admitted once a registry adds it" if "registry" in allowed else ""
        return f"{render_json(value)} is not one of {render_json(of)}{reg}"
    if t in SET_TYPES:
        if not isinstance(value, list):
            return f"{render_json(value)} is not an array"
        if not value:
            return "[] is refused: this set is never empty" if row.get("empty") == "never" else None
        for m in value:
            if "of" in allowed and check_member(m, allowed["of"]):
                continue
            if "item" in allowed and isinstance(m, str) and re.fullmatch(allowed["item"], m):
                continue
            return f"member {render_json(m)} is not admitted"
        if len({render_json(m) for m in value}) != len(value):
            return f"{render_json(value)} repeats a member"
        # `last` (TOOL-dWellOiledMachine-37 S6): a member it names is followed by no other member
        late = next((m for m in value[:-1] if check_member(m, allowed.get("last", []))), None)
        return None if late is None else f"{render_json(late)} must be last"
    if t == "map":
        if not isinstance(value, dict):
            return f"{render_json(value)} is not a table"
        for k, v in value.items():
            if not check_member(v, allowed.get("of", [])):
                return f"{k} = {render_json(v)} is not one of {render_json(allowed.get('of', []))}"
        return None
    if t in COUNT_TYPES or t in DURATION_TYPES:
        if isinstance(value, str) and "pattern" in allowed:
            return None if re.fullmatch(allowed["pattern"], value) else f"{render_json(value)} is not of the form {allowed['pattern']}"
        if isinstance(value, bool) or not isinstance(value, int if t in COUNT_TYPES else (int, float)):
            return f"{render_json(value)} is not {'an integer' if t in COUNT_TYPES else 'a number'}"
        if "min" in allowed and value < allowed["min"]:
            return f"{render_json(value)} is below the minimum {allowed['min']}"
        if "max" in allowed and value > allowed["max"]:
            return f"{render_json(value)} is above the maximum {allowed['max']}"
        return None
    if t in ("pattern", "name"):
        rx = allowed.get("regex" if t == "pattern" else "item", "")
        if isinstance(value, str) and re.fullmatch(rx, value):
            return None
        return f"{render_json(value)} does not match {rx}"
    return f"the row's `allowed` type {render_json(t)} is not one this kit knows"


Resolution = namedtuple("Resolution", "value source reason")   # source: file | preset | default | last-valid


class Refusal(Exception):
    """A read the reader refuses, naming a path, a line (0 where it names none) and why."""

    def __init__(self, path, line, why):
        super().__init__(path, line, why)
        self.path, self.line, self.why = path, line, why

    def __str__(self):
        return f"policy: refused · {self.path}:{self.line} · {self.why}"


class DerivedDefault(Refusal):
    """A row whose default is { derived = ... }, which no reader computes yet (TOOL-dGroundRules-21
    S12): `get` and the mirror refuse it as any Refusal, and the caps module alone reads it as no file
    value (TOOL-dGroundRules-62)."""


def read_catalogue_row(path, catalogue):
    """The row of `catalogue`, `load_catalogue`'s rows, that a key path (a tuple of segments) names.
    A catalogue `name` is split on `.`, since no name carries a quoted segment; an exact segment
    outranks a `<word>` or `*` one, each standing for exactly one segment, and fewer of those outrank
    more. The module's one key-to-row matcher. No row is a Refusal naming the catalogue."""
    best = None
    for row in catalogue:
        pat = str(row.get("name", "")).split(".")
        if len(pat) != len(path):
            continue
        wild = 0
        for p, s in zip(pat, path):
            if p == s:
                continue
            if p == "*" or (p.startswith("<") and p.endswith(">")):
                wild += 1
                continue
            break
        else:
            if best is None or wild < best[0]:
                best = (wild, row)
    if best is None:
        raise Refusal((KIT / CATALOGUE).as_posix(), 0, f"{render_dotted(path)} is not a catalogue key")
    return best[1]


def scan_keys(doc, rows, prefix=()):
    """Yield (segments, row or None, value) for each key of a parsed policy document. A table is
    descended into unless a map-valued row names it, so a table's leaves are the keys graded. The
    top-level `presets` table, a repository's declared presets, is `presets.check_repo_presets`'s."""
    for k, v in doc.items():
        if not prefix and k == PRESETS_TABLE:
            continue
        segs = prefix + (k,)
        try:
            row = read_catalogue_row(segs, rows)
        except Refusal:
            row = None
        is_map = row is not None and isinstance(row.get("allowed"), dict) and row["allowed"].get("type") == "map"
        if isinstance(v, dict) and not is_map:
            yield from scan_keys(v, rows, segs)
        else:
            yield segs, row, v


def check_shape(rows):
    """(key, why) for each row the catalogue's own shape refuses."""
    out = []
    for i, row in enumerate(rows):
        key = str(row.get("name") or f"row {i + 1}")
        for f in REQUIRED:
            if f not in row:
                out.append((key, f"lacks the required field `{f}`"))
        for f in row:
            if f not in REQUIRED + OPTIONAL:
                out.append((key, f"carries the unknown field `{f}`"))
        allowed = row.get("allowed")
        is_set = isinstance(allowed, dict) and allowed.get("type") in SET_TYPES
        if is_set and "empty" not in row:
            out.append((key, "is set-valued and declares no `empty` rule, never or allowed"))
        if "empty" in row and not is_set:
            out.append((key, "declares `empty` and is not set-valued"))
        if "empty" in row and row["empty"] not in ("never", "allowed"):
            out.append((key, f"declares `empty` {render_json(row['empty'])}, which is neither never nor allowed"))
        if "allowed" in row and "default" in row and not check_derived(row["default"]):
            why = check_value(row, row["default"])
            if why:
                out.append((key, f"its own row refuses its default: {why}"))
        if "usage" in row and "allowed" in row:
            try:
                doc = tomllib.loads(str(row["usage"]))
            except tomllib.TOMLDecodeError as exc:
                out.append((key, f"its usage does not parse: {exc}"))
                continue
            hits = [v for _segs, r, v in scan_keys(doc, [row]) if r is row]
            if len(hits) != 1:
                out.append((key, f"its usage sets {len(hits)} value(s) of {key}, not one"))
            else:
                why = check_value(row, hits[0])
                if why:
                    out.append((key, f"its usage is refused by its own row: {why}"))
    return out


def derive_bounds(rows):
    """The loop bound and deadline rows in file order: each row whose `allowed` is a typed range of a
    LOOP_BOUND_TYPES or DEADLINE_TYPES noun. No row is named; the noun is the rule."""
    return [r for r in rows if isinstance(r.get("allowed"), dict)
            and r["allowed"].get("type") in LOOP_BOUND_TYPES + DEADLINE_TYPES]


def check_direction(rows):
    """(key, why) for each loop bound or deadline row that declares no `direction`, and each row
    whose `direction` is anything but raise-loosens, the one value a row may declare."""
    bounds = derive_bounds(rows)
    out = []
    for i, row in enumerate(rows):
        key = str(row.get("name") or f"row {i + 1}")
        if "direction" in row:
            if row["direction"] != "raise-loosens":
                out.append((key, "direction must be raise-loosens"))
        elif row in bounds:
            out.append((key, "a loop bound or deadline declares no direction"))
    return out


def derive_unsummarised(rows):
    """The sorted names of the rows with an empty or absent `summary` or `usage`."""
    return sorted(str(r["name"]) for r in rows if r.get("name") and (not r.get("summary") or not r.get("usage")))


def run_git(root, *args):
    env = {k: v for k, v in os.environ.items() if k not in GIT_ENV_LEAKS}
    try:
        r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", env=env)
    except OSError:
        return None
    return r.stdout if r.returncode == 0 else None


def read_blob_at(repo, rev, path):
    """The text of `path` in the commit `rev` names, decoded as strict UTF-8, or None where that
    commit holds no such path. The module's one blob reader: the policy file's and the size caps'
    limits file's reads both come through it (TOOL-dGroundRules-21 S11). Bytes that are not UTF-8
    raise UnicodeDecodeError, which each caller turns into its own refusal (S10)."""
    env = {k: v for k, v in os.environ.items() if k not in GIT_ENV_LEAKS}
    try:
        r = subprocess.run(["git", "-C", str(repo), "show", f"{rev}:{path}"], capture_output=True, env=env)
    except OSError:
        return None
    # The text layer's newline reading, which every reader here was written against.
    return r.stdout.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n") if r.returncode == 0 else None


@contextlib.contextmanager
def run_without_git_env():
    """The process environment without GIT_ENV_LEAKS for the `with` body, restored after: the
    inlined canonical blocks run git with the inherited environment, so a caller strips it here.
    ponytail: not thread-safe, which no caller needs today."""
    saved = {v: os.environ.pop(v) for v in GIT_ENV_LEAKS if v in os.environ}
    try:
        yield
    finally:
        os.environ.update(saved)


# The remote ladder (TOOL-dLadderedRemote-1), INLINED byte-identically from the canonical copy
# named on its marker line and gated by the resolve-python self-test: a kit may not import a sibling.
# >>> remote_ladder_py -- canonical copy: resolve_remote.py in the gov lib dir (byte-identical; gated)
def read_landing(root, rev):
    """-> (branch, refusal): the branch .governance/landing-branch names at <rev>, a commit or a ref. Both
    are empty where <rev> holds no file. A failed read is a refusal, never "no file", and no refusal prints
    the content. Bytes are read: text mode would accept a leading space or a lone CR.
    """
    import subprocess

    def read(*args):
        try:
            p = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
        except OSError:
            return None
        return p.stdout if p.returncode == 0 else None

    at = ".governance/landing-branch at " + rev
    unread = at + " cannot be read in this clone. Fetch that commit first."
    # --full-tree: without it the path is taken from <root>, and a subdirectory reads "no file".
    row = read("ls-tree", "--full-tree", rev, "--", ".governance/landing-branch")
    if row is None:
        return "", unread
    if not row:
        return "", ""
    data = b""
    if row.startswith(b"100"):
        data = read("cat-file", "blob", row.split()[2].decode("ascii"))
        if data is None:
            return "", unread
    try:
        name = data.rstrip(b"\r\n").decode("utf-8")
        # The comparison matters: check-ref-format expands @{-1} to another branch and exits 0.
        said = read("check-ref-format", "--branch", name) if name else None
    except ValueError:  # no UTF-8, or a NUL no argument can carry
        said = None
    if said is None or said.rstrip(b"\r\n") != name.encode("utf-8"):
        return "", (at + " does not hold one line naming one branch. A person corrects it on the remote, "
                    "then this clone fetches.")
    return name, ""


def resolve_remote(root):
    """-> (remote, branch, observed, refusal) for the repository at <root>. Fetches nothing.

    remote    GOV_REMOTE, else branch.<current>.remote unless it is ".", else the ONLY remote.
              Several remotes and none chosen, or a chosen name that is not a remote here, is a
              REFUSAL naming GOV_REMOTE. No remote at all is remote "" and NO refusal: the caller
              keeps its own no-remote fallback.
    observed  the branch refs/remotes/<remote>/HEAD names, or "", then the branch .governance/landing-branch
              names there: one hop, read at the tracking ref. A caller whose GOV_DEFAULT_BRANCH only
              CROSS-CHECKS the observation reads this one.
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
            landing, why = read_landing(root, head)
            # A default branch this clone never fetched declares nothing here, and its readers say the ref is missing.
            if why and read("rev-parse", "--verify", "--quiet", head + "^{commit}"):
                return "", "", "", why
            if landing and not read("rev-parse", "--verify", "--quiet", pre + landing + "^{commit}"):
                return "", "", "", (".governance/landing-branch at %s names %s, and this clone holds no %s. Fetch it: "
                                    "git fetch %s +refs/heads/%s:%s."
                                    % (head, landing, pre + landing, remote, landing, pre + landing))
            observed = landing or observed
    return remote, os.environ.get("GOV_DEFAULT_BRANCH") or observed, observed, ""
# <<< remote_ladder_py


# The compare base both shrink-only lists read (TOOL-dGroundRules-21 S7, S23), INLINED byte-identically
# from the canonical copy named on its marker line and gated by the resolve-python self-test; the
# codebase map's baseline carries the same block, so the two kits grade a branch by one rule.
# >>> compare_base_py -- canonical copy: compare_base.py in the gov lib dir (byte-identical; gated)
def resolve_compare_base(root):
    """-> (sha or None, why): the revision a shrink-only list at <root> is compared against.

    The merge bar rule: the remote the inlined ladder resolves and the branch its HEAD names (`main`
    when none is named), its merge-base with HEAD where that is a PROPER ancestor of HEAD, else the
    remote tip. So a branch is graded on what IT changed, and a key the default branch deleted after
    the branch opened is not misread as one the branch added. Fetches nothing: no remote-tracking
    ref, no answer; a ladder refusal is no answer either, and says why. The OBSERVED branch, never
    GOV_DEFAULT_BRANCH: an environment value must not move the base a shrink-only assert grades.
    """
    import subprocess

    def read(*args):
        try:
            p = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
        except OSError:
            return ""
        return p.stdout.strip() if p.returncode == 0 else ""

    remote, _branch, observed, refusal = resolve_remote(root)
    if refusal:
        return None, refusal
    if not remote:
        return None, "no remote to compare against"
    branch = observed or "main"
    tip = read("rev-parse", "--verify", "-q", "refs/remotes/" + remote + "/" + branch + "^{commit}")
    if not tip:
        return None, "no %s/%s ref to compare against (never fetched)" % (remote, branch)
    head = read("rev-parse", "--verify", "-q", "HEAD")
    mb = read("merge-base", "HEAD", tip)
    if mb and mb != head:
        return mb, "merge-base of HEAD and %s/%s" % (remote, branch)
    return tip, "%s/%s tip" % (remote, branch)
# <<< compare_base_py


# ---- the reader (TOOL-dGroundRules-2) ---------------------------------------------------------

def resolve_commit(repo, rev):
    """The full sha of the commit `rev` names in `repo`, or a Refusal naming `rev`. A rev that opens
    with `-` names no commit: git would read it as an option."""
    sha = "" if rev.startswith("-") else (run_git(repo, "rev-parse", "--verify", "-q", f"{rev}^{{commit}}") or "").strip()
    if not sha:
        raise Refusal(POLICY_REL, 0, f"{rev} names no commit in this repository")
    return sha


def derive_landed_revision(repo):
    """-> (full sha, how it was found). The remote is the ladder's alone, `resolve_remote` being this
    module's one `git remote` read: the landed ref is refs/remotes/<remote>/<branch>, the branch the
    ladder's else main, and with no remote at all the local refs/heads/<branch>. A ladder refusal, or
    a ref that names no commit, is a Refusal. Where the ladder named no branch and the `main` fallback
    names no commit, the Refusal names that fallback and how to name the default branch
    (TOOL-dGroundRules-73)."""
    with run_without_git_env():  # the ladder's block is canonical and inherits this process's environment
        remote, branch, _observed, refusal = resolve_remote(repo)
    if refusal:
        raise Refusal(POLICY_REL, 0, refusal)
    fallback = not branch
    branch = branch or "main"
    ref = f"refs/remotes/{remote}/{branch}" if remote else f"refs/heads/{branch}"
    try:
        sha = resolve_commit(repo, ref)
    except Refusal as exc:
        if not fallback:
            raise
        if remote:
            raise Refusal(POLICY_REL, 0, f"{exc.why}, and main is only the fallback: refs/remotes/{remote}/HEAD "
                          f"names no branch and GOV_DEFAULT_BRANCH is unset. Name the default branch: "
                          f"git remote set-head {remote} -a, or export GOV_DEFAULT_BRANCH=<branch>.") from None
        raise Refusal(POLICY_REL, 0, f"{exc.why}, and main is only the fallback: this clone has no remote and "
                      f"GOV_DEFAULT_BRANCH is unset. Name the local default branch: "
                      f"export GOV_DEFAULT_BRANCH=<branch>.") from None
    if remote:
        return sha, f"{remote}/{branch}, the landed revision"
    return sha, f"local {branch}: this clone has no remote"


def read_policy_text(repo, rev):
    """The policy file's text in the commit `rev` names, decoded as UTF-8 by `read_blob_at`, or None
    where that commit holds no such path. A rev naming no commit is a Refusal; bytes that are not
    UTF-8 raise UnicodeDecodeError. One leading U+FEFF, the BOM an editor or a PowerShell write adds,
    is stripped by every parse, by the one helper below, as the `.agent-cap.conf` reader tolerates
    one (TOOL-dGroundRules-25 S30). The working-tree file is never opened."""
    return read_blob_at(repo, resolve_commit(repo, rev), POLICY_REL)


def derive_bomless_text(text):
    """`text` less one leading U+FEFF, the BOM an editor or a PowerShell write adds and tomllib
    rejects: the one strip every reader of the policy file calls before it parses
    (TOOL-dGroundRules-32 S12). `guard.py` imports no reader, so it mirrors this inline."""
    return text[1:] if text.startswith("\ufeff") else text


def parse_policy(text):
    """{key path: value} for each leaf of a policy file's text, through tomllib alone: a table is
    descended into and is never a value. Text that is not TOML raises tomllib.TOMLDecodeError."""
    out, todo = {}, [((), tomllib.loads(derive_bomless_text(text)))]
    while todo:
        prefix, node = todo.pop()
        for k, v in node.items():
            if isinstance(v, dict):
                todo.append((prefix + (k,), v))
            else:
                out[prefix + (k,)] = v
    return out


def parse_key(key):
    """A CLI key's path, a tuple of segments, by TOML's own key grammar: `<key> = 0` loaded with
    tomllib and its one key walked, so `budgets."CLAUDE.md"` is two segments. A string that is not
    one TOML key is a Refusal."""
    try:
        if not KEY_SHAPE.fullmatch(key):
            raise ValueError(key)
        node, path = tomllib.loads(f"{key} = 0"), ()
    except ValueError:  # tomllib.TOMLDecodeError is one
        raise Refusal(POLICY_REL, 0, f"{render_json(key)} is not one TOML key") from None
    while isinstance(node, dict):
        (seg, node), = node.items()
        path += (seg,)
    return path


# ---- the invalid-file branch (TOOL-dGroundRules-4) --------------------------------------------

Problem = namedtuple("Problem", "line key why")   # key "" for text that is not TOML
TABLE_HEADER = re.compile(r"[ \t]*\[\[?(.*?)\]\]?[ \t]*(?:#.*)?")
ASSIGNED_KEY = re.compile(rf"[ \t]*{KEY_SEGMENT}(?:[ \t]*\.[ \t]*{KEY_SEGMENT})*[ \t]*(?==)")


def derive_key_line(text, path):
    """The 1-based line of a policy file's text that assigns the key path `path`, reading each table
    header and each assignment's key with `parse_key`; 0 where the key sits in an inline table or no
    line assigns it."""
    # ponytail: a line inside a multi-line string or array that looks like `k = v` is read as one;
    # the cost is a wrong line number on such a file, never a wrong verdict.
    table = ()
    for n, ln in enumerate(text.splitlines(), 1):
        hdr, key = TABLE_HEADER.fullmatch(ln), ASSIGNED_KEY.match(ln)
        try:
            if hdr:
                table = parse_key(hdr[1])
                if table == path:
                    return n
            elif key:
                full = table + parse_key(key[0])
                if full == path:
                    return n
                if path[:len(full)] == full:
                    return 0  # the key sits in this line's inline table
        except Refusal:
            continue
    return 0


def validate(text, rows=None, census=None):
    """[Problem] for a policy file's text, [] for a valid one. Text that is not TOML is one problem at
    the decoder's line, key "". Text that parses yields one per leaf its catalogue row refuses, by
    `check_value`, and one per leaf no row matches, each at the line `derive_key_line` finds, then the
    `[budgets]` table's own rule, `budgets.check_budgets` over the cap census `census`, the working
    directory's by default (TOOL-dGroundRules-9), then, for every file, the role models' rule,
    `presets.check_role_models` (TOOL-dWellOiledMachine-54 S6). Only for a file holding a top-level `presets` table,
    a repository's declared presets, the presets' rule follows, `presets.check_repo_presets`, which
    then judges the `preset` leaf too, admitting a declared name; a file without the table is judged as
    before it. Where `presets.py` does not import, that is one problem naming the module, for every file
    (KICK-dKeptSession-1 S3, §8 F9). No pair rule runs here (§8 F10). `rows` is `load_catalogue`'s,
    this kit's by default. The module's one judge of a policy file."""
    text = derive_bomless_text(text)
    try:
        doc = tomllib.loads(text)
    except tomllib.TOMLDecodeError as exc:
        at = re.search(r"at line (\d+)", str(exc))  # Python 3.14 carries `lineno`; 3.11 to 3.13 the message
        return [Problem(getattr(exc, "lineno", None) or (int(at[1]) if at else 0), "", str(exc))]
    out, rows, declares = [], load_catalogue(KIT) if rows is None else rows, PRESETS_TABLE in doc
    for segs, row, value in scan_keys(doc, rows):
        if declares and segs == ("preset",):
            continue  # a file declaring presets may name one, so its `preset` is the presets' rule's to admit
        why = "no catalogue row matches this key" if row is None else check_value(row, value)
        if why:
            out.append(Problem(derive_key_line(text, segs), render_dotted(segs), why))
    import budgets  # the caps module beside this file; it imports this one, so never at the top
    out += budgets.check_budgets(doc, text, census)
    try:
        import presets  # the presets' module beside this file, imported alike, for every file (TOOL-dWellOiledMachine-54 S6)
    except ImportError as exc:
        first = next(iter(doc[PRESETS_TABLE]), None) if declares and isinstance(doc[PRESETS_TABLE], dict) else None
        at = derive_key_line(text, (PRESETS_TABLE,) + ((first,) if first is not None else ())) if declares else 0
        return out + [Problem(at, PRESETS_TABLE, f"presets.py, the presets' and the role models' rule, does not "
                                                 f"import beside {(KIT / 'policy.py').as_posix()}: {exc}")]
    out += presets.check_role_models(doc, text)
    if not declares:
        return out
    return out + presets.check_repo_presets(doc, text, rows)


def parse_overlay_policies(text):
    """The `[[policy]]` tables of the instruction overlay's text, None for an absent file, as catalogue
    rows whose `owner` is the repository (PLAY-dOrderedCharter-32 S7): `key` the row's `name`, `values`
    its closed `allowed` list, `default`, `summary` and `usage`. A key outside `adopter.<name>`, so a
    catalogue key redeclared, and a row whose `values` is no list holding its `default`, are a Refusal
    naming the row; text that is not TOML is one too. The playbook kit reads the `[[unit]]` rows."""
    if text is None:
        return []
    try:
        tables = tomllib.loads(derive_bomless_text(text)).get("policy") or []
    except tomllib.TOMLDecodeError as exc:
        raise Refusal(OVERLAY_REL, 0, f"does not parse: {exc}") from None
    rows = []
    for i, row in enumerate(tables if isinstance(tables, list) else [tables], 1):
        key = row.get("key") if isinstance(row, dict) else None
        segs = str(key).split(".")
        where = f"[[policy]] row {i} ({key})"
        if not isinstance(key, str) or len(segs) != 2 or segs[0] != ADOPTER or not BARE.fullmatch(segs[1]):
            raise Refusal(OVERLAY_REL, 0, f"{where} is outside adopter.<name>: the overlay never declares a catalogue key")
        values = row.get("values")
        if not isinstance(values, list) or not values or not check_member(row.get("default"), values):
            raise Refusal(OVERLAY_REL, 0, f"{where} carries no `values` list holding its `default`")
        rows.append({"name": key, "allowed": values, "default": row["default"], "owner": REPOSITORY_OWNER,
                     **{f: row[f] for f in ("summary", "usage") if f in row}})
    return rows


def read_overlay_policies(repo, sha):
    """`parse_overlay_policies` over the overlay's blob in the commit `sha` names, through `read_blob_at`."""
    try:
        return parse_overlay_policies(read_blob_at(repo, sha, OVERLAY_REL))
    except UnicodeDecodeError as exc:
        raise Refusal(OVERLAY_REL, 0, f"not UTF-8: {exc}") from None


def read_checked_text(repo, sha, rows=None):
    """(the policy file's text in the commit `sha` names, `validate`'s problems over it): None and []
    for an absent file. Text that is not UTF-8, as a PowerShell redirect writes it, is decoded inside
    the handler and handed on as one problem keyed "" with why opening `not UTF-8:`, which the
    invalid branch reads as it reads text that is not TOML (TOOL-dGroundRules-21 S10). `rows` defaults
    to the catalogue's joined with the overlay's `[[policy]]` rows at `sha`, one revision answering
    both a value and its row (PLAY-dOrderedCharter-32 S7)."""
    rows = load_catalogue(KIT) + read_overlay_policies(repo, sha) if rows is None else rows
    try:
        text = read_policy_text(repo, sha)
    except UnicodeDecodeError as exc:
        return "", [Problem(0, "", f"not UTF-8: {exc}")]
    return text, [] if text is None else validate(text, rows)


def read_last_valid(repo, sha):
    """(sha, parsed table) of the newest revision on `sha`'s first-parent history whose policy file is
    present and `validate` admits, or None. Each commit of `git rev-list --first-parent <sha> --
    <file>` is read through `read_checked_text`; a revision where the file is absent is not valid."""
    for c in (run_git(repo, "rev-list", "--first-parent", sha, "--", POLICY_REL) or "").split():
        text, problems = read_checked_text(repo, c)
        if text is not None and not problems:
            return c, parse_policy(text)
    return None


def check_shallow(repo):
    """True where `repo` is a shallow clone, so a first-parent walk can end at its boundary."""
    return (run_git(repo, "rev-parse", "--is-shallow-repository") or "").strip() == "true"


def read_last_valid_value(path, row, read):
    """Resolution(value, "last-valid", reason) for `path` while the policy file of `read`, a
    `read_revision` read, is invalid: the whole file falls back, never one key. The last valid
    revision is walked to once per read and kept on it. `policy-file.on-invalid` is read from that
    revision by RESOLUTION_ORDER, never from the invalid file; with no valid revision, or with any
    value but `last-valid`, a Refusal at the first problem's line. Else RESOLUTION_ORDER over that
    revision's table, its reason naming the line, the problem, the valid sha, and the revision read
    through `read["rev_phrase"]` alone (TOOL-dGroundRules-65)."""
    sha, first = read["sha"], read["problems"][0]
    what = (f"{first.key}: " if first.key else "") + first.why
    if "last_valid" not in read:
        read["last_valid"] = read_last_valid(read["repo"], sha)
    found = read["last_valid"]
    if found is None and check_shallow(read["repo"]):  # the walk ended at the boundary, not the root
        raise Refusal(POLICY_REL, first.line, f"{what}; history is shallow at {sha[:8]}; fetch more history")
    if found is None:
        raise Refusal(POLICY_REL, first.line, f"{what}; no valid revision of the file precedes {sha[:8]}")
    valid, table = found
    # The valid revision is history the lander's rewrite keeps, so it is named by its own sha8.
    at = f"{valid[:8]}, walked back from {read['rev_phrase']}"
    if "on_invalid" not in read:
        on_path = parse_key("policy-file.on-invalid")
        read["on_invalid"] = read_ordered_value(on_path, read_catalogue_row(on_path, load_catalogue(KIT)), table, at,
                                              build=read["build"]).value
    on = read["on_invalid"]
    if on != "last-valid":  # deny by default: only the one fallback value falls back
        raise Refusal(POLICY_REL, first.line, f"{what}; policy-file.on-invalid is {on} at {valid[:8]}")
    hit = read_ordered_value(path, row, table, at, build=read["build"])
    # ponytail: the opening names the revision read without its how-phrase, so it takes the phrase's
    # head before ", ": a sha8 holds no comma and the render's `{rev}` none, so the head is one or the other.
    named = read["rev_phrase"].split(", ", 1)[0]
    return Resolution(hit.value, "last-valid", f"{POLICY_REL} at {named} is invalid, line {first.line}: {what}; "
                      f"read from the last valid revision {valid[:8]}: {hit.reason}")


def check_revision(repo, rev):
    """The `check` verb's verdict on the policy file in the commit `rev` names: one line where it is
    valid, absent, or invalid with a last valid revision under `last-valid`; a Refusal otherwise."""
    read = read_revision(repo, rev)
    sha = read["sha"]
    if read["text"] is None:
        return f"policy: check · {POLICY_REL} is absent at {sha[:8]}, so every key reads its catalogue default"
    if not read["problems"]:
        return f"policy: check · {POLICY_REL} at {sha[:8]} is valid"
    on_path = parse_key("policy-file.on-invalid")
    hit = resolve_read(on_path, read_catalogue_row(on_path, load_catalogue(KIT)), read)
    return f"policy: check · every key falls back to the last valid revision · policy-file.on-invalid is {hit.value}: {hit.reason}"


def read_file_value(path, row, table, rev_phrase, *, build=None):
    """Resolution(value, "file", reason) when the parsed `table` sets `path`, else None. `row` and
    `build` are unread: every step of the resolution order shares this signature, `rev_phrase` the read's."""
    if table is None or path not in table:
        return None
    return Resolution(table[path], "file", f"set in {POLICY_REL} at {rev_phrase}")


# The preset step's two one-slot caches (KICK-dKeptSession-2 S5, §8 F2): the store, parsed once per
# process, and the last assignment derived, keyed by the preset's name and the declared table's JSON.
PRESET_STORE_SLOT = []
PRESET_ASSIGNMENT_SLOT = []


def read_kit_presets():
    """The preset store beside this kit, `presets.load_presets(KIT)`, parsed once per process. A
    `presets.py` that does not import is a Refusal naming it, as `validate` names it; an absent or
    unparsable store is the store's own Refusal, re-raised as this module's, since `presets.py`
    imports this file as `policy`, a second module object when it runs as `__main__`."""
    if not PRESET_STORE_SLOT:
        try:
            import presets  # the presets' module beside this file; it imports this one, so never at the top
        except ImportError as exc:
            raise Refusal((KIT / "presets.py").as_posix(), 0, f"presets.py, the named presets' module, does "
                          f"not import beside {(KIT / 'policy.py').as_posix()}: {exc}") from None
        try:
            PRESET_STORE_SLOT.append(presets.load_presets(KIT))
        except presets.policy.Refusal as exc:
            raise Refusal(exc.path, exc.line, exc.why) from None
    return PRESET_STORE_SLOT[0]


def read_preset_assignment(name, declared):
    """{key path: value} for the preset `name`, `presets.derive_preset_assignment` over the store
    `read_kit_presets` reads and `declared`, the policy file's `[presets]` table nested, kept for the
    last (name, declared) pair. A name neither the store nor `declared` holds is that function's
    Refusal, re-raised as this module's."""
    store = read_kit_presets()
    import presets  # read_kit_presets imported it, or refused
    key = (name, render_json(declared))
    if not PRESET_ASSIGNMENT_SLOT or PRESET_ASSIGNMENT_SLOT[0][0] != key:
        try:
            assignment = presets.derive_preset_assignment(name, store, declared)
        except presets.policy.Refusal as exc:
            raise Refusal(exc.path, exc.line, exc.why) from None
        PRESET_ASSIGNMENT_SLOT[:] = [(key, assignment)]
    return PRESET_ASSIGNMENT_SLOT[0][1]


def read_scenario_value(path, row, table, rev_phrase, *, build=None):
    """Resolution(value, "preset", reason) from the slot of the scenarios the read's build is placed
    under (KICK-dKeptSession-20 S5), `build` the read's `{"slug", "slot"}`: the override whose key
    `parse_key` reads as `path`, else the slot's preset's value at the exact path, a shipped preset's
    through `read_preset_assignment` (§8 F2); else None. No build and a `null` slot answer None before
    any import, so a kit copy without `presets.py` reads as before, and so does a row `never` names.
    `table` is unread: the file's own values answer before this step (§8 F1)."""
    slot = None if build is None else build.get("slot")
    if slot is None:
        return None
    store = read_kit_presets()  # imports presets.py beside this file, or refuses naming it
    import presets
    if row.get("name") in presets.derive_never(store):
        return None
    for key, held in (slot.get("overrides") or {}).items():
        if parse_key(key) == path:
            return Resolution(held["value"], "preset", f"scenario {held['from']} override at {rev_phrase}")
    named = slot.get("preset")
    if named:
        assignment = read_preset_assignment(named["name"], {})
        if path in assignment:
            return Resolution(assignment[path], "preset",
                              f"scenario {named['from']} preset {named['name']} at {rev_phrase}")
    return None


def read_preset_value(path, row, table, rev_phrase, *, build=None):
    """Resolution(value, "preset", reason) where the parsed `table` names a `preset` whose assignment
    holds `path`, looked up by exact path alone, else None (KICK-dKeptSession-2 S1). An absent file
    (`table` None) and a file naming no preset answer None before any import, so a kit copy without
    `presets.py` reads such a file as before. The assignment is `read_preset_assignment` over the
    file's declared presets, `presets.derive_declared_presets`; a `never` key is in none, so it
    misses. `row` is unread; the reason names the revision only through `rev_phrase`."""
    if table is None or ("preset",) not in table:
        return None
    name = table[("preset",)]
    read_kit_presets()  # imports presets.py beside this file, or refuses naming it
    import presets
    assignment = read_preset_assignment(name, presets.derive_declared_presets(table))
    if path not in assignment:
        return None
    return Resolution(assignment[path], "preset", f"preset {name} at {rev_phrase}")


def read_default_value(path, row, table, rev_phrase, *, build=None):
    """Resolution(the row's default, "default", reason), the reason naming the revision by
    `rev_phrase` and the case: the file absent (`table` None) or present and not setting `path`. A
    row with no `default` is a Refusal naming it, never an invented value, and so is a row whose
    default is `{ derived = "..." }`: its prose is no value, and a table read as one would be
    (TOOL-dGroundRules-21 S12)."""
    if "default" not in row:
        raise Refusal((KIT / CATALOGUE).as_posix(), 0,
                      f"the row {row.get('name')} carries no default, so {render_dotted(path)} has no value to read")
    if check_derived(row["default"]):
        raise DerivedDefault((KIT / CATALOGUE).as_posix(), 0, f"the row {row.get('name')} carries {DERIVED_WHY}, "
                      f"so {render_dotted(path)} has no value to read until the file sets it")
    at = f"at {rev_phrase}; the catalogue default"
    reason = f"{POLICY_REL} is absent {at}" if table is None else f"not set in {POLICY_REL} {at}"
    return Resolution(row["default"], "default", reason)


# The one order a key resolves in (TOOL-dGroundRules-3): `resolve` calls each step with (path, row,
# table, rev_phrase) and the keyword `build`, and the first Resolution answers: the file, the slot of
# the scenarios the read's build is placed under (KICK-dKeptSession-20), the preset the file names
# (KICK-dKeptSession-2), the catalogue default.
RESOLUTION_ORDER = (read_file_value, read_scenario_value, read_preset_value, read_default_value)


def read_ordered_value(path, row, table, rev_phrase, *, build=None):
    """The first Resolution RESOLUTION_ORDER answers for `path` over a parsed `table`, None for an
    absent file, each reason naming the revision by `rev_phrase`; `build` the read's `{"slug", "slot"}`,
    None for a read naming no build, handed to every step."""
    for step in RESOLUTION_ORDER:
        hit = step(path, row, table, rev_phrase, build=build)
        if hit is not None:
            return hit
    # Unreachable while the default step stands, which answers or refuses: deny, never a None value.
    raise Refusal(POLICY_REL, 0, f"no step of the resolution order answers {render_dotted(path)} at {rev_phrase}")


def read_build_slot(repo, slug, sha):
    """The slot the build `slug` reads at `sha`: what the loop kit's `scenario.py slots --build <slug>
    --rev <sha>` prints, parsed, run once with cwd `repo` and `GIT_ENV_LEAKS` unset, as
    `presets.run_expansion_verb` runs its verb. The loop kit not found is a Refusal carrying the
    lookup's reason, and the verb exiting non-zero one carrying its first line (KICK-dKeptSession-20 §8
    F4): a build's posture that cannot be read is refused, never read unscoped."""
    try:
        script = resolve_kit_dir("loop", "scenario.py", KIT) / "scenario.py"
    except LookupError as exc:
        raise Refusal((KIT / "policy.py").as_posix(), 0, f"--build {slug} reads the loop kit's scenario.py "
                      f"slots, and {exc}") from None
    env = {k: v for k, v in os.environ.items() if k not in GIT_ENV_LEAKS}
    try:
        p = subprocess.run([sys.executable, str(script), "slots", "--build", slug, "--rev", sha], cwd=str(repo),
                           env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    except OSError as exc:
        raise Refusal(script.as_posix(), 0, f"slots did not run: {exc}") from None
    lines = [ln for ln in (p.stdout + p.stderr).replace("\r", "").splitlines() if ln.strip()]
    if p.returncode != 0:
        raise Refusal(script.as_posix(), 0, lines[0] if lines else f"slots exited {p.returncode}")
    try:
        return json.loads(p.stdout)
    except ValueError:
        raise Refusal(script.as_posix(), 0, f"slots printed no JSON: {lines[0] if lines else '(no output)'}") from None


def read_revision(repo, rev=None, rows=None, build=None):
    """The per-revision read `resolve_read` answers from (TOOL-dGroundRules-5): the revision, `rev`
    resolved to a full sha, else the landed one, and how it was found; the policy text there;
    `validate`'s problems; and the parsed table, None for an absent or invalid file. The last valid
    revision, its `policy-file.on-invalid` and the agent limit's `FANOUT_CAP` line join it on first
    need. A dict, so a render reads git once for every key. `rev_phrase`, `<sha8>, <how>`, is the one
    spelling of the revision read that every reason names (TOOL-dGroundRules-65); `render_mirror` sets
    it to `{rev}`. `build` is None on a read naming no build, else `{"slug": build, "slot":
    read_build_slot(...)}`, the verb run once per read at the read's sha (KICK-dKeptSession-20 S3)."""
    sha, how = derive_landed_revision(repo) if rev is None else (resolve_commit(repo, rev), f"--rev {rev}")
    rows = (load_catalogue(KIT) if rows is None else list(rows)) + read_overlay_policies(repo, sha)
    text, problems = read_checked_text(repo, sha, rows)
    table = None if text is None or problems else parse_policy(text)
    scoped = None if build is None else {"slug": build, "slot": read_build_slot(repo, build, sha)}
    return {"repo": repo, "sha": sha, "how": how, "rev_phrase": f"{sha[:8]}, {how}", "text": text,
            "problems": problems, "table": table, "rows": rows, "build": scoped}


def resolve_read(path, row, read):
    """-> Resolution for the key path `path`, `row` its catalogue row, over one `read_revision` read:
    text `validate` refuses takes `read_last_valid_value`; valid text, and an absent file (table
    None), are answered by RESOLUTION_ORDER. The one composition of the two, and the one home of the
    agent limit's legacy lowering, `derive_lowered_limit`, applied to either branch's answer, so
    `get`, the mirror and the settings render all read the lowered limit (TOOL-dGroundRules-15)."""
    if read["problems"]:
        hit = read_last_valid_value(path, row, read)
    else:
        hit = read_ordered_value(path, row, read["table"], read["rev_phrase"], build=read["build"])
    return derive_lowered_limit(hit, read) if path == AGENTS_PATH else hit


def resolve(key, repo=".", rev=None, build=None):
    """-> Resolution for `key`: its path and catalogue row, then `resolve_read` over the revision's
    read, `rev` resolved to a full sha, else the landed revision; `build` a build's slug, whose
    scenarios' slot the read takes, None for the repository's values alone."""
    path = parse_key(key)
    read = read_revision(repo, rev, build=build)
    return resolve_read(path, read_catalogue_row(path, read["rows"]), read)


# ---- the agent limit's legacy home (TOOL-dGroundRules-10) ----------------------------------------

AGENTS_PATH = ("runtime", "agents-in-flight")
LEGACY_FANOUT = ".agent-cap.conf"
FANOUT_LINE = re.compile(r"^\s*FANOUT_CAP\s*=(.*)$")


def read_legacy_fanout(repo, rev):
    """-> (n, line) for the last `FANOUT_CAP=<n>` or `FANOUT_CAP="<n>"` line of `.agent-cap.conf` at
    the checkout root in the commit `rev` names, or None where the file or the key is absent. The
    grammar agent-cap's retired clamp read: a BOM and a trailing CR tolerated, the last line winning.
    A value that is not an integer of at least 1 is a Refusal at its line; there is no upper bound."""
    text = run_git(repo, "show", f"{resolve_commit(repo, rev)}:{LEGACY_FANOUT}")
    if text is None:
        return None
    found = None
    for n, ln in enumerate(text.removeprefix("﻿").split("\n"), 1):
        m = FANOUT_LINE.match(ln)
        if m:
            found = (m[1].strip(), n)
    if found is None:
        return None
    raw, line = found
    value = raw[1:-1] if len(raw) >= 2 and raw[0] == raw[-1] == '"' else raw
    if not re.fullmatch(r"[0-9]+", value) or int(value) < 1:
        raise Refusal(LEGACY_FANOUT, line, "FANOUT_CAP must be an integer of at least 1")
    return int(value), line


def derive_lowered_limit(hit, read):
    """`hit`, the Resolution `resolve_read` found for runtime.agents-in-flight over `read`, lowered to
    the `FANOUT_CAP` line `read_legacy_fanout` finds at the read's own revision where that is smaller,
    the source kept and the line named in the reason; a line that does not lower it is named too. The
    conf is read once per read and kept on it; a malformed line is that reader's Refusal, so every
    reader of the limit refuses alike (TOOL-dGroundRules-15)."""
    if "legacy_fanout" not in read:
        read["legacy_fanout"] = read_legacy_fanout(read["repo"], read["sha"])
    found = read["legacy_fanout"]
    if found is None:
        return hit
    n, line = found
    at = f"{LEGACY_FANOUT}:{line}"
    if n < hit.value:
        return Resolution(n, hit.source, f"{hit.reason}; lowered to {n} by FANOUT_CAP at {at}")
    return hit._replace(reason=f"{hit.reason}; FANOUT_CAP={n} at {at} does not lower it")


# ---- the JSON mirror (TOOL-dGroundRules-5) -----------------------------------------------------

MIRROR_REL = ".governance/policy.json"
# Each repository-relative input the resolution reads, by its path at the revision read: the mirror
# records its blob id under `legacy_blobs`, and the helper reads a mirror whose ids differ at L as
# STALE (TOOL-dGroundRules-21 S17). The instruction overlay is one: its `[[policy]]` rows are the
# `adopter.` keys' rows (PLAY-dOrderedCharter-32 S7).
# The rule for adding one is THE RULE in this kit's `README.md`, "The mirror" (KICK-dKeptSession-60),
# and the tuple's JS copy is `MIRROR_LEGACY_INPUTS` in policy-mirror.js (KICK-dKeptSession-63 S5).
LEGACY_INPUTS = (LEGACY_FANOUT, OVERLAY_REL)


def check_json_value(key, value):
    """`value` where JSON spells it, else a Refusal naming `key`: a TOML date or time, or a float
    that is not finite, has no JSON spelling."""
    try:
        json.dumps(value, allow_nan=False)
    except (TypeError, ValueError):
        raise Refusal(POLICY_REL, 0, f"{key} holds {value!r}, which JSON cannot spell") from None
    return value


def derive_kit_rel(name):
    """The kit's file `name` as a path from the top of the kit's repository, git's own spelling, or
    a Refusal naming the file where the kit is in no repository. A repository the kit is copied into
    at its own path, as the fixture does, holds the file at the same path (KICK-dKeptSession-40 S1)."""
    prefix = run_git(KIT, "rev-parse", "--show-prefix")
    if prefix is None:
        raise Refusal((KIT / name).as_posix(), 0, f"the policy kit is in no git repository, so its {name} has no blob")
    return prefix.strip() + name


def derive_catalogue_rel():
    """This kit's catalogue as a path from the top of the kit's repository: `derive_kit_rel`'s."""
    return derive_kit_rel(CATALOGUE)


def derive_mirror_inputs():
    """The files the mirror records under `legacy_blobs`, each by its path at the revision read:
    every LEGACY_INPUTS path, then this kit's preset store, the preset step's input
    (KICK-dKeptSession-40 S2). The store's path is the kit's prefix, known only once the kit's
    repository is, so it is no LEGACY_INPUTS literal."""
    return (*LEGACY_INPUTS, derive_kit_rel("presets.toml"))


def check_pattern_name(name):
    return any(s == "*" or (s.startswith("<") and s.endswith(">")) for s in str(name).split("."))


def render_mirror(repo, rev="HEAD"):
    """The mirror's bytes for the commit `rev` names: the blob ids of the policy file, of this kit's
    catalogue and of each LEGACY_INPUTS file there, null where absent, and the Resolution of every
    catalogue name with no `*` or `<...>` segment and of every key the file there sets that a pattern
    row matches, each through `resolve_read` over ONE `read_revision` read. A key whose resolution
    reaches a derived default is omitted, so the helper reads it through the reader, which refuses
    it (TOOL-dGroundRules-21 S12, §8 F4). Sorted keys, two-space indent, ASCII, LF: one revision
    renders one byte string. Every other Refusal of the resolution passes through.

    THE INVARIANT (TOOL-dGroundRules-65): two commits with the same policy blob, the same catalogue
    blob, the same legacy blobs (TOOL-dGroundRules-21 S17) and the same first-parent history render
    byte-identical mirrors. The read's `rev_phrase` is the placeholder `{rev}`, so no reason names the
    rendered commit, which the lander's commit-tree rewrite replaces; `policy-mirror.js` fills it with
    the landed revision it read."""
    read = read_revision(repo, rev)
    rows = read["rows"]   # the catalogue's and the overlay's `adopter.` rows at the revision rendered
    read["rev_phrase"] = "{rev}"
    paths = {tuple(str(r["name"]).split(".")) for r in rows if r.get("name") and not check_pattern_name(r["name"])}
    keys = {}

    def add(p, row):
        try:
            hit = resolve_read(p, row, read)
        except DerivedDefault:  # its F4 omission; every other Refusal passes through
            return
        key = render_dotted(p)
        keys[key] = {"reason": hit.reason, "source": hit.source, "value": check_json_value(key, hit.value)}
    for p in sorted(paths):
        add(p, read_catalogue_row(p, rows))
    # The keys an invalid file reads come from its last valid revision, which the loop above walked to.
    table = (read.get("last_valid") or (None, None))[1] if read["problems"] else read["table"]
    for p in sorted(table or {}):
        try:
            row = read_catalogue_row(p, rows)
        except Refusal:
            continue
        if check_pattern_name(row["name"]):
            add(p, row)

    def read_blob(rel):
        return (run_git(repo, "rev-parse", "--verify", "-q", f"{read['sha']}:{rel}") or "").strip() or None
    doc = {"catalogue_blob": read_blob(derive_catalogue_rel()), "keys": keys,
           "legacy_blobs": {rel: read_blob(rel) for rel in derive_mirror_inputs()}, "policy_blob": read_blob(POLICY_REL)}
    return (json.dumps(doc, indent=2, sort_keys=True, ensure_ascii=True) + "\n").encode("ascii")


def check_mirror_text(want, have):
    """None where the mirror's bytes `have` (None: absent) are the render `want`, else what differs
    first: `absent`, `unparsable`, a blob field, the first key in sorted order whose entry differs or
    that one side lacks, else `bytes`, a spelling no field shows."""
    if have == want:
        return None
    if have is None:
        return "absent"
    try:
        doc = json.loads(have.decode("utf-8"))
    except ValueError:  # UnicodeDecodeError and JSONDecodeError are both
        return "unparsable"
    if not isinstance(doc, dict) or not isinstance(doc.get("keys"), dict):
        return "unparsable"
    w = json.loads(want)
    for field in ("catalogue_blob", "legacy_blobs", "policy_blob"):
        if doc.get(field) != w[field]:
            return field
    return next((k for k in sorted(set(doc["keys"]) | set(w["keys"])) if doc["keys"].get(k) != w["keys"].get(k)), "bytes")


# ---- the harness's settings (TOOL-dGroundRules-10) -----------------------------------------------

SETTINGS_REL = ".claude/settings.json"
# The harness's own two concurrency settings: a direct spawn over the first is refused, a Workflow
# agent over the second queues. Both carry the one limit, unless the runtime kit's in-flight ledger
# reads `split` and the limit divides between them (TOOL-dWellOiledMachine-43 S9).
SETTINGS_VARS = ("CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS", "CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS")
INFLIGHT_MODE_FILE = "inflight.mode"   # the runtime kit's one-line `ledger` or `split`, which inflight.py derives


def derive_settings_values(n):
    """(direct, workflow), the values SETTINGS_VARS render for the limit `n`: `ceil(n / 2)` and the
    rest where the runtime kit's `inflight.mode`, found by the inline `resolve_kit_dir` as this kit
    already reaches that kit's point registry, reads `split`; `n` twice where it reads anything else
    or no runtime kit resolves (TOOL-dWellOiledMachine-43 S9). WHAT IT DOES NOT CHECK: a limit of 1
    under `split`, whose Workflow share is 0, a value the spawn guard's rule 7 refuses."""
    try:
        kit = resolve_kit_dir("runtime", INFLIGHT_MODE_FILE, Path(__file__).parent)
        mode = (kit / INFLIGHT_MODE_FILE).read_text(encoding="utf-8").strip()
    except (LookupError, OSError):
        mode = ""
    if mode != "split":
        return n, n
    direct = -(-n // 2)
    return direct, n - direct


def render_settings(obj, values, trailer):
    """A copy of the parsed settings object `obj` whose `env` sets SETTINGS_VARS to `values`,
    `derive_settings_values`' pair, as decimal strings, and whose `attribution.commit` is `trailer`,
    or stays as it is where `trailer` is empty (TOOL-aLighterUnit-4 S2); every other key and its
    order kept, `env` and `attribution` created when absent."""
    out = dict(obj)
    out["env"] = {**(out.get("env") or {}), **{v: str(x) for v, x in zip(SETTINGS_VARS, values)}}
    if trailer:
        out["attribution"] = {**(out.get("attribution") or {}), "commit": trailer}
    return out


def cmd_settings(argv):
    """`settings [--write|--check] [<settings-file>]`, run in the repository: both SETTINGS_VARS of
    the settings file in force, resolved as `check-wiring.sh` resolves it: the file named, else
    `GOV_SETTINGS_JSON`, else `.claude/settings.json` under the repository root (TOOL-dGroundRules-21
    S34), against the limit `resolve` gives for runtime.agents-in-flight at HEAD, split between them
    by `derive_settings_values` where the runtime kit's in-flight mode reads `split`, a stale line then
    ending `· split expects <value>` (TOOL-dWellOiledMachine-43 S9). The variable steers
    only a call naming no file, so the landing's `[[generated]]` row, which names the tracked file,
    never renders elsewhere; a declared `GOV_SETTINGS_JSON` that is not a file refuses, exit 2, as
    `check-wiring.sh` refuses it, never a fallthrough (TOOL-dGroundRules-25 S32). `--check`, the
    default, exits 1 printing one line per variable that is absent or differs, 0 when both match;
    `--write` writes the render only when they differ, the two `env` keys alone and every other key
    kept, through a temporary file beside it and `os.replace`, so no reader meets half a file (S40).
    `attribution.commit`, the line the harness ends an agent's commit message with, is written and
    compared beside them against the commit trailer the root AGENTS.md of the working tree names, read
    by the memory-tree kit's `read_charter_trailer`, which the commit check reads too; where that kit
    or the trailer is absent the key is left alone and one line says why (TOOL-aLighterUnit-4 S2).
    A Refusal, or a file that is not a JSON object whose `env` and `attribution` are objects, exits 2
    printing its line. WHAT IT DOES NOT CHECK: whether the harness honours the key, or another settings
    layer overrides it."""
    mode = next((a for a in argv if a in ("--write", "--check")), "--check")
    rest = [a for a in argv if a not in ("--write", "--check")]
    if len(rest) > 1 or any(a.startswith("-") for a in rest):
        print(USAGE, file=sys.stderr)
        return 2
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")
    named = rest[0] if rest else os.environ.get("GOV_SETTINGS_JSON") or ""
    rel = named or SETTINGS_REL
    top = (run_git(".", "rev-parse", "--show-toplevel") or "").strip()
    try:
        if not top:
            raise Refusal(rel, 0, "the working directory is in no git repository")
        if named and not rest and not Path(named).is_file():
            raise Refusal(rel, 0, "GOV_SETTINGS_JSON names it, and it is not a file")
        path = Path(named) if named else Path(top, rel)
        n = resolve(".".join(AGENTS_PATH), top, "HEAD").value
        try:
            obj = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
        except (OSError, ValueError) as exc:
            raise Refusal(rel, 0, f"does not read as JSON: {exc}") from None
        if not isinstance(obj, dict) or not isinstance(obj.get("env", {}), dict):
            raise Refusal(rel, 0, "is not a JSON object whose env is an object")
        if not isinstance(obj.get("attribution", {}), dict):
            raise Refusal(rel, 0, "is not a JSON object whose attribution is an object")
    except Refusal as exc:
        print(exc, file=sys.stderr)
        return 2
    try:
        lib = str(resolve_kit_dir("memory-tree", "commit_trailers.py", KIT))
        if lib not in sys.path:
            sys.path.insert(0, lib)
        import commit_trailers
        trailer, why = commit_trailers.read_charter_trailer(Path(top, "AGENTS.md"))
    except (LookupError, ImportError) as exc:
        trailer, why = "", str(exc)
    if not trailer:
        print(f"policy: settings · {rel} · attribution.commit not {'compared' if mode == '--check' else 'written'}: {why}")
    env, values = obj.get("env", {}), derive_settings_values(n)
    want = dict(zip(SETTINGS_VARS, values))
    stale = [v for v in SETTINGS_VARS if env.get(v) != str(want[v])]
    said = obj.get("attribution", {}).get("commit")
    if trailer and said != trailer:
        stale.append("attribution.commit")
    if mode == "--check":
        for v in stale:
            if v not in want:
                have = "absent" if said is None else f'"{said}"'
                print(f"policy: settings · {rel} · {v} is {have}, the charter says {trailer}")
                continue
            have = f'"{env[v]}"' if v in env else "absent"
            split = f" · split expects {want[v]}" if want[v] != n else ""
            print(f"policy: settings · {rel} · env.{v} is {have}, {'.'.join(AGENTS_PATH)} resolves {n}{split}")
        if not stale:
            print(f"policy: settings fresh · {rel}")
        return 1 if stale else 0
    if stale:
        path.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(prefix=".settings-", suffix=".tmp", dir=path.parent)
        try:
            with os.fdopen(fd, "wb") as f:
                f.write((json.dumps(render_settings(obj, values, trailer), indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
            os.replace(tmp, path)
        except BaseException:
            Path(tmp).unlink(missing_ok=True)
            raise
        print(f"policy: settings written · {rel} · " + (f"both variables at {n}" if values == (n, n) else
              f"the variables at {values[0]} and {values[1]}, the split of {n}")
              + (f" · attribution.commit {trailer}" if trailer else ""))
    else:
        print(f"policy: settings fresh · {rel}")
    return 0


def parse_list(text):
    """The names of a list file's text: every line after its `#` header, CR stripped, blanks skipped."""
    return [ln.strip() for ln in text.replace("\r", "").split("\n") if ln.strip() and not ln.startswith("#")]


def check_list(kit, compare):
    """-> ((name, why) findings, note) for the shrink-only list against the catalogue and its base,
    `compare` the (sha or None, why) `resolve_compare_base` answered for `kit`."""
    kit = Path(kit)
    d = set(derive_unsummarised(load_catalogue(kit)))
    path = kit / LIST
    listed = parse_list(path.read_text(encoding="utf-8")) if path.is_file() else []
    out = [(n, "lacks a summary or a usage and is not listed") for n in sorted(d - set(listed))]
    out += [(n, "stale: drain it with `lists --write`") for n in sorted(set(listed) - d)]
    prefix = run_git(kit, "rev-parse", "--show-prefix")
    if prefix is None:
        return out, "no base: the kit is in no git repository, so only the catalogue is compared"
    base, why = compare
    if base is None:
        return out, f"no base: {why}; only the catalogue is compared"
    rel = prefix.strip() + LIST  # git's own spelling of the kit dir, so no two path forms are compared
    text = run_git(kit, "show", f"{base}:{rel}")
    if text is None:
        return out, f"no comparison: {rel} is absent at {base[:12]} ({why}), and absent is never an empty list"
    at_base = set(parse_list(text))
    out += [(n, f"added to a shrink-only list above the base {base[:12]}") for n in listed if n not in at_base]
    return out, f"base {base[:12]} ({why}) carried {len(at_base)}, the list carries {len(listed)}"


def write_list(kit):
    """Write L intersect D, sorted, under the header; an absent list is seeded with D. -> the names removed."""
    kit = Path(kit)
    d = derive_unsummarised(load_catalogue(kit))
    path = kit / LIST
    if path.is_file():
        listed = parse_list(path.read_text(encoding="utf-8"))
        keep = sorted(set(listed) & set(d))
        removed = sorted(set(listed) - set(keep))
    else:
        keep, removed = d, []
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LIST_HEADER + "".join(n + "\n" for n in keep))
    return removed


# ---- the catalogue's reader join (KICK-dKeptSession-19 S3, S4) ----------------------------------

UNNAMED_LIST = "unnamed-keys.txt"  # the list's file name, for the lines that name it; its home is its registration's
UNNAMED_POPULATION = "unnamed-keys"  # its population in gov's govkit registry (KICK-dKeptSession-69 S5)
UNNAMED_WHY = "unnamed and not listed"


def load_design_lib(kit):
    """The memory-tree kit's `design_lib`, its directory found by `resolve_kit_dir` from `kit`, as
    `check_policy.load_tree_lib` finds `tree_lib` -> the module; LookupError where no memory-tree kit
    is found or its module does not import."""
    lib = str(resolve_kit_dir("memory-tree", "design_lib.py", kit))
    if lib not in sys.path:
        sys.path.insert(0, lib)
    try:
        import design_lib
    except ImportError as exc:
        raise LookupError(f"the memory-tree kit at {Path(lib).as_posix()} does not import: {exc}") from None
    return design_lib


def load_design(kit, root):
    """The design view of the repository at `root`, read once by memory-tree's `read_design` over that
    repository's conf as `read_design_conf` reads it. LookupError where no memory-tree kit is found
    from `kit`; `read_design`'s DesignRefusal goes through, its `blank` holding every DESIGN_* key
    where none is set."""
    lib = load_design_lib(kit)
    return lib.read_design(root, lib.read_design_conf(root))


def check_design_blank(exc):
    """True where `exc` is the DesignRefusal of a conf leaving every DESIGN_* key blank, the off
    state; False for any other DesignRefusal. Anything else is raised again."""
    blank = getattr(exc, "blank", None)
    if blank is None:
        raise exc
    return set(blank) == set(load_design_lib(KIT).DESIGN_KEYS)


def derive_unnamed_keys(rows, design):
    """The sorted names of the catalogue `rows` whose `name` is among no clause's backticked names,
    memory-tree's `extract_clause_tokens`, on the row's `owner` build in `design`, the shape
    `read_design` returns. A placeholder name is matched as spelled, and a row whose owner is no
    build of the view is unnamed."""
    tokens = load_design_lib(KIT).extract_clause_tokens
    named = {b: {t for text, *_rest in clauses.values() for t in tokens(text)}
             for b, clauses in design["builds"].items()}
    return sorted(str(r["name"]) for r in rows
                  if r.get("name") and str(r["name"]) not in named.get(r.get("owner"), ()))


def check_unnamed_list(repo, kit, design):
    """-> ((name, why) findings, note) for the `unnamed-keys` population at `repo` against `kit`'s
    catalogue joined to `design`, through `check_shrink_list`: the one grade `lists --check` and the
    gate arm both call (KICK-dKeptSession-69 S6)."""
    return check_shrink_list(repo, kit, UNNAMED_POPULATION, derive_unnamed_keys(load_catalogue(Path(kit)), design),
                             UNNAMED_WHY)


# ---- the policy namespaces' purposes (KICK-dKeptSession-16) -------------------------------------
# A policy namespace is the first segment of a dotted key name, and its purpose is a `[[namespace]]`
# row of the catalogue. The namespaces no row purposes are held on a shrink-only ledger population
# awaiting review, as `memory.map-purpose`'s default, `review`, says, so a new namespace that declares
# none reds (KICK-dKeptSession-69 S5).

UNPURPOSED_LIST = "unpurposed-namespaces.txt"  # the list's file name, for the lines that name it
UNPURPOSED_POPULATION = "unpurposed-namespaces"  # its population in gov's govkit registry (KICK-dKeptSession-69 S5)
UNPURPOSED_WHY = "a new policy namespace declares no purpose: add a [[namespace]] row"


def derive_policy_namespaces(rows):
    """The sorted distinct first segments of the `[[key]]` `rows` whose `name` carries a dot, a
    placeholder name's literal first segment included (`review.<stage>` is `review`). A dotless name
    forms no namespace: its own row's `summary` is its purpose."""
    return sorted({n.split(".", 1)[0] for n in (r.get("name") for r in rows) if isinstance(n, str) and "." in n})


def check_namespaces(rows, namespaces):
    """(name, why) for each `[[namespace]]` row of `rows` the shape refuses, against the derived
    `namespaces`: a name that is no derived namespace, a name written twice, an empty or absent
    `purpose`, and a field other than `name` and `purpose`. A row with no name is named by its place."""
    out, seen, known = [], set(), set(namespaces)
    for i, row in enumerate(rows):
        name = row.get("name")
        key = name if isinstance(name, str) and name else f"namespace row {i + 1}"
        if key != name:
            out.append((key, "lacks the required field `name`"))
        elif name not in known:
            out.append((key, "names no policy namespace: no dotted [[key]] name opens with it"))
        elif name in seen:
            out.append((key, "is written twice"))
        seen.add(name)
        purpose = row.get("purpose")
        if not isinstance(purpose, str) or not purpose.strip():
            out.append((key, "declares an empty or absent `purpose`"))
        out += [(key, f"carries the unknown field `{f}`") for f in row if f not in ("name", "purpose")]
    return out


def derive_unpurposed(rows, namespaces):
    """The sorted derived `namespaces` no `[[namespace]]` row of `rows` covers: a row covers its
    `name` where its `purpose` is a non-blank string."""
    covered = {r.get("name") for r in rows if isinstance(r.get("purpose"), str) and r["purpose"].strip()}
    return sorted(n for n in namespaces if n not in covered)


def check_unpurposed_list(repo, kit):
    """-> ((name, why) findings, note) for the `unpurposed-namespaces` population at `repo` against
    `kit`'s catalogue's derived namespaces less its `[[namespace]]` rows, through `check_shrink_list`:
    the one grade `lists --check` and the gate arm both call (KICK-dKeptSession-69 S6)."""
    names = derive_unpurposed(load_namespaces(kit), derive_policy_namespaces(load_catalogue(Path(kit))))
    return check_shrink_list(repo, kit, UNPURPOSED_POPULATION, names, UNPURPOSED_WHY)


# ---- the legacy policy homes (TOOL-dGroundRules-7) ----------------------------------------------

LEGACY_LIST = "legacy-homes.txt"  # the list's file name, for the lines that name it; its home is its registration's
LEGACY_POPULATION = "legacy-homes"  # its population in gov's govkit registry (TOOL-dWitnessedBar-20 S1)
# Why an absent list, or any tree but gov's source tree, grades nothing: the list is a ledger gov's
# govkit registry alone registers, at a home outside every kit, so no install holds it (TOOL-dWitnessedBar-20 §8 F7).
LEGACY_WITHHELD = ("the list is gov's own and is withheld from installs; it is graded only in gov's source tree, "
                   "whose govkit registry registers its ledger, and an adopter does not author the file")
RECEIPT_REL = f"{posixpath.dirname(POLICY_REL)}/install.json"
DEPLOYER_HOME = "govkit"
REGISTRY_REL = f"{DEPLOYER_HOME}/registry.toml"  # the deployer's registry, under the tool root of gov's tree alone


def derive_registry_tree(repo):
    """-> ("source", <d>) where exactly one `REGISTRY_REL` sits under a `<d>` 0 to 2 deep, the search
    govkit's `derive_tool_root` makes, since only gov's tree holds the registry; ("unadopted", None)
    where none does; and two or more is a Refusal naming each candidate (TOOL-dGroundRules-29)."""
    found = sorted({p.relative_to(repo).as_posix() for pat in ("", "*/", "*/*/")
                    for p in Path(repo).glob(pat + REGISTRY_REL)})
    if len(found) > 1:
        raise Refusal(", ".join(found), 0, f"{len(found)} {REGISTRY_REL} candidates, so the "
                      "tool root is not guessed and no row is graded") from None
    if not found:
        return "unadopted", None
    return "source", posixpath.dirname(posixpath.dirname(found[0]))


def derive_census_tree(repo):
    """-> ("adopter", the parsed receipt) where the tree under test holds an install receipt
    (TOOL-dGroundRules-22), except a source-mode one, a Refusal naming it where no registry backs it.
    That is gov's own receipt, its top-level `mode` being `source` (TOOL-dSafePassage-103). With
    none, or with that one, `derive_registry_tree` answers (TOOL-dGroundRules-29), its `unadopted`
    being the Refusal above where the receipt is gov's. A receipt that is not a JSON object is
    a Refusal naming it, never a `source` answer. One whose `kits` is not a list of strings, or whose
    `prefix` is not a relative string free of `..` segments, is ("invalid", that field)
    (TOOL-dGroundRules-32 S11)."""
    try:
        text = Path(repo, RECEIPT_REL).read_text(encoding="utf-8")
    except FileNotFoundError:
        return derive_registry_tree(repo)
    except OSError as exc:
        raise Refusal(RECEIPT_REL, 0, f"the install receipt does not read: {exc}") from None
    try:
        receipt = json.loads(text)
    except ValueError as exc:
        raise Refusal(RECEIPT_REL, 0, f"the install receipt does not parse: {exc}") from None
    if not isinstance(receipt, dict):
        raise Refusal(RECEIPT_REL, 0, "the install receipt does not parse as a JSON object")
    if receipt.get("mode") == "source":  # TOOL-dSafePassage-103 S1: gov's own receipt
        tree = derive_registry_tree(repo)
        if tree[0] == "unadopted":  # S2
            raise Refusal(RECEIPT_REL, 0, f"a source-mode receipt in a tree holding no {REGISTRY_REL} "
                          "0 to 2 deep, so it is neither gov's tree nor an adopter's")
        return tree
    kits, prefix = receipt.get("kits"), receipt.get("prefix")
    if not isinstance(kits, list) or not all(isinstance(k, str) for k in kits):
        return "invalid", "kits"
    if not check_receipt_prefix(prefix):
        return "invalid", "prefix"
    return "adopter", receipt


def check_receipt_prefix(value):
    """True where a receipt's `prefix` is a relative string: it opens with neither `/` nor a backslash,
    carries no drive letter and holds no `..` segment split on either separator (TOOL-dGroundRules-43
    S14). Stricter than the deployer's `demand_contained_dest` on purpose (TOOL-dGroundRules-34 S21):
    that one normalises first and admits `a/..`, this one refuses every `..` segment."""
    return (isinstance(value, str) and not value.startswith(("/", "\\")) and not re.match(r"[A-Za-z]:", value)
            and ".." not in re.split(r"[/\\]", value))


def load_ledger(kit=KIT):
    """The memory-tree kit's copy of the baseline ledger factory, `legacy_ledger.py`, its directory
    found by `resolve_kit_dir` from `kit` under this kit's declared `requires` and put on `sys.path`,
    so the copy's own imports of `backlog` and `coverage_join` resolve, the way the checker's
    `load_tree_lib` reaches `tree_lib` (TOOL-dWitnessedBar-20 §8 F5) -> the module; LookupError where
    no memory-tree kit is installed, ImportError where it does not import."""
    lib = str(resolve_kit_dir("memory-tree", "legacy_ledger.py", kit))
    if lib not in sys.path:
        sys.path.insert(0, lib)
    import legacy_ledger
    return legacy_ledger


def read_legacy_registration(repo, kit=KIT, population=LEGACY_POPULATION):
    """-> (the factory, the `[[ledger]]` registration whose `population` is `population` at `repo`,
    LEGACY_POPULATION unless a caller names one of the plain-name populations), read by the factory's
    `read_registrations` over the tracked descriptors and govkit registry, or None where none names
    it. This module never spells a list's path: its home is the registration's. A refused
    registration, or a factory that does not load, is a Refusal."""
    try:
        ll = load_ledger(kit)
    except (LookupError, ImportError) as exc:
        raise Refusal(LEGACY_LIST if population == LEGACY_POPULATION else population, 0,
                      f"the baseline ledger factory does not load, so the list cannot be read: {exc}") from None
    try:
        regs = ll.read_registrations(repo)
    except ValueError as exc:
        raise Refusal(population, 0, f"a [[ledger]] registration is refused: {exc}") from None
    reg = next((r for r in regs if r.population == population), None)
    return None if reg is None else (ll, reg)


def check_legacy_graded(repo, kit, population=LEGACY_POPULATION):
    """True where the list of `population`, the legacy list unless a caller names another, is graded
    over the tree at `repo`: `derive_census_tree` answers `source`, a registration of that population
    is read there through `read_legacy_registration`, from `kit`'s memory-tree kit, and its home is a
    file (TOOL-dWitnessedBar-20 §4 "Reaching the factory"). The census is asked first, so an install,
    whose census answers `adopter`, never loads the factory. The one rule `cmd_lists`, the gate's
    `arm_legacy_homes`, `arm_reader_join` and `arm_purposes`, and the `census-source-receipt` case ask.
    A Refusal from the derivation or the registration is the caller's to report."""
    tree, _held = derive_census_tree(repo)
    if tree != "source":
        return False
    found = read_legacy_registration(repo, kit, population)
    return found is not None and Path(repo, found[1].home).is_file()


def read_shrink_base(repo, ll, reg):
    """The base compare of the ledger population the registration `reg` names, through the factory
    `ll`'s `compare_to_base` -> its `(findings, why)` unchanged, `findings` None where nothing is
    compared. Its ValueError is a Refusal at the registration's home."""
    try:
        return ll.compare_to_base(repo, reg)
    except ValueError as exc:  # its rename read, a git that did not answer
        raise Refusal(reg.home, 0, f"the base compare did not run: {exc}") from None


def read_shrink_registration(repo, kit, population):
    """-> (the factory, the registration) of the plain-name ledger `population` at `repo`, through
    `read_legacy_registration`: the one registration read `check_shrink_list`, `write_shrink_list`
    and `cmd_shrink_list` share (TOOL-dWellOiledMachine-974 S3). A Refusal naming the population where
    no `[[ledger]]` registration names it, where its `fields` hold more than one field, since the
    plain-name drain keys a row by its first field alone and would drop the rest, or where its
    `direction` is not `shrink-only`."""
    found = read_legacy_registration(repo, kit, population)
    if found is None:
        raise Refusal(population, 0, f"no [[ledger]] registration names {population}, so the list has no home")
    ll, reg = found
    if len(reg.fields) != 1:
        raise Refusal(population, 0, f"its registration keys {len(reg.fields)} fields ({', '.join(reg.fields)}), "
                                     f"and a plain-name list keys one, so nothing is graded or written")
    if reg.direction != "shrink-only":
        raise Refusal(population, 0, f"its registration's direction is {reg.direction}, not shrink-only, "
                                     f"so nothing is graded or written")
    return ll, reg


def check_shrink_list(repo, kit, population, derived, unlisted):
    """-> ((name, why) findings, note) for the plain-name ledger `population` at `repo` against the
    `derived` names, through the baseline ledger factory's calls for its registration
    (KICK-dKeptSession-69 S6). The home's first line
    where it is not the header `render_header` renders, and each row `read_ledger` refuses, as `(the
    row, its render)`; both ways through `compare_counts`, each derived name at count 1, a derived name
    the list lacks as `(name, unlisted)` and a listed name no longer derived as stale; under the
    registration's direction through `compare_to_base`, a listed name the list at the base lacks with
    no `widened` disposition as added above the base. `note` carries the `compare_to_base` reason,
    and where it answers no findings it says only the derivation is compared."""
    ll, reg = read_shrink_registration(repo, kit, population)
    try:
        first = Path(repo, reg.home).read_bytes().decode("utf-8").split("\n", 1)[0].rstrip("\r")
        declared, malformed = ll.read_ledger(repo, reg)
    except (OSError, UnicodeDecodeError) as exc:
        raise Refusal(reg.home, 0, f"does not read: {exc}") from None
    header = ll.render_header(reg)
    out = [] if first == header else [(reg.home, f"opens {first!r}, not its registration's header {header!r}")]
    out += [(m[2], ll.render_malformed(m)) for m in malformed]
    measured = {(n,): 1 for n in derived}
    for finding, key, have, want in ll.compare_counts(measured, {k: v[0] for k, v in declared.items()}, reg.direction):
        if finding == "undeclared site":
            out.append((key[0], unlisted))
        elif finding == "unmeasured row":
            out.append((key[0], "stale: drain it with `lists --write`"))
        else:
            out.append((key[0], f"{finding}: measured {have}, the list holds {want}"))
    findings, why = read_shrink_base(repo, ll, reg)
    if findings is None:
        return out, f"no base compare: {why}; only the derivation is compared"
    for name, key in findings:
        out.append((key[0], "added to a shrink-only list above the base" if name == "gained"
                    else f"{name} against the list at the base"))
    return out, f"{len(declared)} row(s) at {reg.home}, graded against the base ({why})"


def write_shrink_file(repo, ll, reg, declared, keep):
    """Rewrite the home of the plain-name ledger population the registration `reg` names, through the
    factory `ll`'s `write_rows`: the rows of `declared` whose name is in `keep`, sorted by key, each
    row's value as read."""
    ll.write_rows(repo, reg, {k: declared[k] for k in sorted(declared) if k[0] in keep})


def write_shrink_list(repo, kit, population, derived):
    """Drain the plain-name ledger `population` at `repo` onto the `derived` names through the
    factory's `write_rows`: each listed name still derived keeps its count, sha and disposition, and
    the rest leave, so the list shrinks by this verb and grows by none (KICK-dKeptSession-69 S6). It
    creates no home, only the factory's seed does, and a home holding a malformed row is a Refusal,
    since a rewrite would drop that row. -> the names drained, sorted."""
    ll, reg = read_shrink_registration(repo, kit, population)
    try:
        declared, malformed = ll.read_ledger(repo, reg)
    except (OSError, UnicodeDecodeError) as exc:
        raise Refusal(reg.home, 0, f"does not read: {exc}") from None
    if malformed:
        raise Refusal(reg.home, 0, f"{ll.render_malformed(malformed[0])}; a rewrite would drop it, so nothing is written")
    keep = set(derived)
    write_shrink_file(repo, ll, reg, declared, keep)
    return sorted(k[0] for k in declared if k[0] not in keep)


Row = namedtuple("Row", "home key mark")
GATE_FILE = ".githooks/gate-env.sh"
TOOL_ROOT = "<tool-root>/"
HOUSE_ANCHOR = "house/policy.toml"  # the roles kit's house file, the anchor `resolve_kit_dir` finds it by
HOUSE_HOME = TOOL_ROOT + "roles/" + HOUSE_ANCHOR   # the drained token is the row's home, verbatim
# The gate file's keys as the clause classifies them: an owner policy dConvergedCharter folds, or a
# mechanic that stays. A gate key this table does not name is `unmarked`, never given a default mark.
GATE_ENV_MARKS = {
    "INHERITED_RED_MAX_AGE": "owner-policy",
    "GATE_DOC_PATHS": "owner-policy",
    "GATE_WSL_PARITY_RUNS": "owner-policy",
    "GATE_POST_MERGE": "owner-policy",
    "GOV_KITROOT": "mechanic",
    "GATE_WSL_MIRROR_DEFAULT": "mechanic",
    "GOV_GATE_CMD": "mechanic",
    "GOV_BRANCH_GATE_CMD": "mechanic",
    "GOV_PYTHON": "mechanic",
    "GATE_SELFTESTS": "mechanic",
}
SHELL_KEY = re.compile(r"^\s*(?:export\s+)?([A-Z][A-Z0-9_]*)=")
DOCUMENTED_KEY = re.compile(r"^#\s+([A-Z][A-Z0-9_]*)=")
POLICY_KEY_READ = re.compile(r'read_policy_key\s+".*?"\s+([A-Z][A-Z0-9_]*)\b')
RETROFIT_KEY = re.compile(r"_(?:CUTOFF|PIN)$")   # a date cutoff or a scalar pin the retrofit converts


# The kit-dir resolver, INLINED byte-identically from the canonical copy named on its marker line and
# gated by the resolve-python self-test: a kit may not import a sibling, so this kit reaches the roles
# kit's house file and the memory-tree kit's `tree_lib` through it, each named in `kit.toml`'s
# `requires` or announced absent (TOOL-dGroundRules-21 S25, S26).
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


def read_text_or_none(path):
    try:
        return Path(path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None


def scan_shell_keys(lines):
    """The keys `KEY=` lines assign, `export` allowed, each once, in order."""
    return list(dict.fromkeys(m[1] for m in map(SHELL_KEY.match, lines) if m))


def scan_gate_readers(repo):
    """The KEY of each `read_policy_key "<expr>" KEY` call in a tracked shell file that spells the gate
    file's path, outside `memory/` and `help/` and not a `*.test.sh`, comment lines skipped."""
    found = (run_git(repo, "grep", "-l", "-z", "-F", "-e", GATE_FILE, "--", "*.sh", ".githooks/*",
                     ":!memory/", ":!help/", ":!*.test.sh") or "").split("\0")
    keys = []
    for rel in filter(None, found):
        for ln in (read_text_or_none(Path(repo, rel)) or "").splitlines():
            if not ln.lstrip().startswith("#"):
                keys += POLICY_KEY_READ.findall(ln)
    return keys


def derive_legacy_homes(repo, notes):
    """-> [Row] for each key the legacy policy homes of the tree at `repo` hold, sorted by home then key.
    Each home is parsed as text, never sourced, and an absent one yields no rows and adds one line
    naming it to `notes`. The kit confs, each tracked root file named `.*.conf`: every key assigned
    but a retrofit conversion, owner-policy. The gate file: the keys it assigns, the keys its header
    documents, and the keys a tracked shell file naming it reads, less those a kit conf row holds,
    each marked from GATE_ENV_MARKS. The house file, found through `resolve_kit_dir` with home `roles`
    and anchor `house/policy.toml` from this kit's own location, never by joining a name to the tool
    root, a miss being an absent home (TOOL-dGroundRules-21 S25): one row per top-level table,
    `[<table>]`, owner-policy."""
    rows = []
    confs = [c for c in (run_git(repo, "ls-files", "-z", "--", ":(glob).*.conf") or "").split("\0") if c]
    if not confs:
        notes.append("no tracked .*.conf at the repository root, so no kit conf yields a row")
    for conf in confs:
        lines = (read_text_or_none(Path(repo, conf)) or "").splitlines()
        rows += [Row(conf, k, "owner-policy") for k in scan_shell_keys(lines) if not RETROFIT_KEY.search(k)]
    text = read_text_or_none(Path(repo, GATE_FILE))
    if text is None:
        notes.append(f"no {GATE_FILE} in this tree, so that home yields no rows")
    else:
        lines = text.splitlines()
        header = lines[:next((i for i, ln in enumerate(lines) if not ln.startswith("#")), len(lines))]
        held = {r.key for r in rows}
        keys = scan_shell_keys(lines) + [m[1] for m in map(DOCUMENTED_KEY.match, header) if m]
        keys += [k for k in scan_gate_readers(repo) if k not in held]
        rows += [Row(GATE_FILE, k, GATE_ENV_MARKS.get(k, "unmarked")) for k in dict.fromkeys(keys)]
    try:
        text = read_text_or_none(resolve_kit_dir("roles", HOUSE_ANCHOR, KIT) / HOUSE_ANCHOR)
    except LookupError:
        text = None
    if text is None:
        notes.append(f"no {HOUSE_HOME} in this install, so that home yields no rows")
    else:
        try:
            doc = tomllib.loads(text)
        except tomllib.TOMLDecodeError as exc:
            raise Refusal(HOUSE_HOME, 0, f"does not parse, so its tables cannot be listed: {exc}") from None
        rows += [Row(HOUSE_HOME, f"[{t}]", "owner-policy") for t, v in doc.items() if isinstance(v, dict)]
    return sorted(set(rows))


def check_legacy_homes(repo, kit):
    """-> (reports, notes, rows, refused): the derived rows of the tree at `repo` graded against the
    `legacy-homes` population by the baseline ledger factory's calls for its registration
    (TOOL-dWitnessedBar-20 S5). A row's key is its pair (conf, key), measured at count 1.
    Reported: the home's first line where it is not the header `render_header` renders; each row
    `read_ledger` refuses; both ways through `compare_counts`, a row no home yields (`unmeasured row`)
    and a derived key the list lacks (`undeclared site`); under the registration's direction through
    `compare_to_base`, a row the list at the base lacks with no `widened` disposition (`gained`), its
    remedy naming the catalogue derived at runtime where a home yields the key; and a gate key
    `unmarked`, read from the derivation. Where `compare_to_base` answers no findings, its reason is
    one note and the both-ways half still grades (§8 F6). `refused` holds the reports that stop
    `write_legacy_homes`: a malformed row, a derived key the list lacks and a gained row, since the
    list gains a key by no write, only by the factory's seed at an absent home or its widen route."""
    found = read_legacy_registration(repo, kit)
    if found is None:
        raise Refusal(LEGACY_LIST, 0, f"no [[ledger]] registration names {LEGACY_POPULATION}, so the list has no home")
    ll, reg = found
    notes = []
    rows = derive_legacy_homes(repo, notes)
    measured = {(r.home, r.key): 1 for r in rows}
    try:
        first = Path(repo, reg.home).read_bytes().decode("utf-8").split("\n", 1)[0].rstrip("\r")
        declared, malformed = ll.read_ledger(repo, reg)
    except (OSError, UnicodeDecodeError) as exc:
        raise Refusal(reg.home, 0, f"does not read: {exc}") from None
    header = ll.render_header(reg)
    reports = [] if first == header else [f"{reg.home} opens {first!r}, not its registration's header {header!r}"]
    refused = [f"{reg.home} {ll.render_malformed(m)}" for m in malformed]
    for finding, key, have, want in ll.compare_counts(measured, {k: v[0] for k, v in declared.items()}, reg.direction):
        if finding == "unmeasured row":
            reports.append(f"unmeasured row {' '.join(key)}: no scan of the legacy homes finds it, re-run lists --write")
        elif finding == "undeclared site":
            refused.append(f"undeclared site {' '.join(key)}: a home holds it and the list lacks it, which no write adds")
        else:
            reports.append(f"{finding} {' '.join(key)}: measured {have}, the list holds {want}")
    findings, why = read_shrink_base(repo, ll, reg)
    if findings is None:
        notes.append(f"no base compare: {why}; only the derivation is compared")
    else:
        cat = derive_catalogue_rel() if findings else ""
        for name, key in findings:
            if name != "gained":
                reports.append(f"{name} {' '.join(key)} against the list at the base")
            elif key in measured:
                refused.append(f"{' '.join(key)} is a new legacy home and the list is shrink-only; carry it as a key in {cat} instead")
            else:
                refused.append(f"gained {' '.join(key)}: a row the list at the base lacks")
    reports += refused + [f"{r.key} in {GATE_FILE} has no mark in GATE_ENV_MARKS" for r in rows if r.mark == "unmarked"]
    return reports, notes, rows, refused


def write_legacy_homes(repo, kit):
    """Write the population through the factory's `write_rows` to its registration's home: each row a
    home still yields keeps its count, sha and disposition, a row no home yields leaves, sorted by conf
    then key. Where `check_legacy_homes` refuses anything, write nothing: the list shrinks by this verb
    and grows by none (TOOL-dWitnessedBar-20 S4). -> (refused, notes, rows)."""
    _reports, notes, rows, refused = check_legacy_homes(repo, kit)
    if not refused:
        ll, reg = read_legacy_registration(repo, kit)
        declared, _malformed = ll.read_ledger(repo, reg)
        held = {(r.home, r.key) for r in rows}
        ll.write_rows(repo, reg, {k: declared[k] for k in sorted(declared) if k in held})
    return refused, notes, rows


def cmd_derive_list(flag, name):
    """`lists --derive legacy-homes` prints `<conf> TAB <key> TAB 1` per row `derive_legacy_homes`
    yields over the tree this kit sits in, sorted, the seed the ledger factory reads; `lists --marks
    legacy-homes` prints `<conf> TAB <key> TAB <mark>` instead, the mark read from GATE_ENV_MARKS and
    the home's kind, never from the list (S3, S6). Notes go to stderr, so stdout holds rows alone.
    `lists --derive unnamed-keys` prints `<name> TAB 1` per name `derive_unnamed_keys` yields over the
    design `load_design` reads from that tree, and `lists --derive unpurposed-namespaces` per name
    `derive_unpurposed` yields over this kit's catalogue (KICK-dKeptSession-69 S6); a design that does
    not read, blank included, exits 2 with its reason, so a seed over it is left unarmed. `--marks`
    names `legacy-homes` alone. Any other list name exits 2."""
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")  # a seed reading the rows gets no CR
    named = (LEGACY_POPULATION,) if flag == "--marks" else (LEGACY_POPULATION, UNNAMED_POPULATION, UNPURPOSED_POPULATION)
    if name not in named:
        print(f"policy: lists {flag} names {name!r}; the lists it derives are {', '.join(named)}", file=sys.stderr)
        return 2
    top = (run_git(KIT, "rev-parse", "--show-toplevel") or "").strip()
    if name != LEGACY_POPULATION:
        try:
            if not top:
                raise Refusal(name, 0, "the policy kit is in no git repository, so no design can be read")
            names = (derive_unnamed_keys(load_catalogue(KIT), load_design(KIT, top)) if name == UNNAMED_POPULATION
                     else derive_unpurposed(load_namespaces(KIT), derive_policy_namespaces(load_catalogue(KIT))))
        except (Refusal, LookupError, ValueError) as exc:  # a DesignRefusal is a ValueError
            print(f"policy: lists {flag} {name} · {exc}", file=sys.stderr)
            return 2
        for n in names:
            print(f"{n}\t1")
        return 0
    notes = []
    try:
        if not top:
            raise Refusal(LEGACY_LIST, 0, "the policy kit is in no git repository, so no legacy home can be read")
        rows = derive_legacy_homes(top, notes)
    except Refusal as exc:
        print(exc, file=sys.stderr)
        return 2
    for ln in notes:
        print(f"legacy homes: {ln}", file=sys.stderr)
    for r in rows:
        print(f"{r.home}\t{r.key}\t{1 if flag == '--derive' else r.mark}")
    return 0


def render_toml_value(v):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return repr(v)
    if isinstance(v, str):
        return json.dumps(v)
    if isinstance(v, list):
        return "[" + ", ".join(render_toml_value(x) for x in v) + "]"
    raise ValueError(f"no TOML spelling for {v!r}")


def render_scaffold(rows, preset):
    """The starter policy file: each literal-defaulted row this kit's build owns, one table per first
    segment, tables sorted, keys in catalogue order. A `preset` name is written as the file's first
    key, `preset = "<name>"`, the line after SCAFFOLD_HEADER and above the tables, and a row whose
    exact path the preset's assignment, `read_preset_assignment(preset, {})`, holds is written as the
    comment `# <key> = <value> (preset <name>)` instead of its literal, so the file's own values never
    beat the preset it names (KICK-dKeptSession-32 S1). None writes no such key and every literal
    row, the bytes the callers that name no preset read (KICK-dKeptSession-4 S2). `preset` takes no
    default, so a call naming none is a TypeError; the assignment's read refuses as that seam does."""
    assignment = {} if preset is None else read_preset_assignment(preset, {})
    tables = {}
    for r in rows:
        if r.get("owner") == SCAFFOLD_OWNER and "default" in r and not check_derived(r["default"]):
            segs = str(r["name"]).split(".")
            key, path = ".".join(segs[1:]), parse_key(r["name"])
            line = (f"# {key} = {render_toml_value(assignment[path])} (preset {preset})\n" if path in assignment
                    else f"{key} = {render_toml_value(r['default'])}\n")
            tables.setdefault(segs[0], []).append(line)
    out = SCAFFOLD_HEADER + ("" if preset is None else f"preset = {render_toml_value(preset)}\n")
    for t in sorted(tables):
        out += f"\n[{t}]\n" + "".join(tables[t])
    return out


# ---- the preset diff (KICK-dKeptSession-3) ------------------------------------------------------

# The `--section` form's bounds: at most PRESET_DIFF_LINES key lines, then one line counting the keys
# cut, and each line at most PRESET_DIFF_LINE_CHARS characters, under the charter's one-line rule cap
# (the playbook kit's ONE_LINE_MAX, which this kit cannot import). PINNED 2026-11-21, chosen, not measured.
PRESET_DIFF_LINES = 12
PRESET_DIFF_LINE_CHARS = 160
PRESET_DIFF_VERB = "policy.py preset --diff"


def render_preset_diff(read, form=None):
    """The `preset --diff` lines over one `read_revision` read: `- preset — <name>`, the `preset` key
    as `resolve_read` answers it, `standard (the default)` where the file names none; then, sorted by
    key, one `` - `<key>` — <value> (<name>: <preset value>) `` line per key the preset's assignment
    holds whose resolved value is not the assignment's by `presets.check_same_value`, each value
    spelled as `get` prints it, a list joined by `, `; `- no key differs` where none does. The
    assignment is `read_preset_assignment` over `presets.derive_declared_presets` of the read's table,
    the last valid revision's for an invalid file, as unit 2's step takes it; a key is looked up by
    exact path alone, so a `never` key or an unassigned derived row is never listed, and a key the
    file leaves alone whose default is derived, read where the file names no preset, is left alone
    too: it reads the default `standard` equals. `form` `--section` bounds the lines by
    PRESET_DIFF_LINES, a last `- … (+<k>)` line naming the verb, and cuts each at
    PRESET_DIFF_LINE_CHARS with a trailing `…`; `--line` is the map's one line, cut alike. The seam's
    refusals, `presets.py` not importing, the store not reading and a name no preset holds, and the
    read's own, are Refusals."""
    rows = read["rows"]
    named = resolve_read(("preset",), read_catalogue_row(("preset",), rows), read)
    name = named.value
    label = f"{name} (the default)" if named.source == "default" else str(name)
    table = (read.get("last_valid") or (None, None))[1] if read["problems"] else read["table"]
    read_kit_presets()  # imports presets.py beside this file, or refuses naming it
    import presets
    assignment = read_preset_assignment(name, presets.derive_declared_presets(table))

    def render_value(v):
        if isinstance(v, list):
            return ", ".join(render_value(m) for m in v)
        if isinstance(v, dict):
            return render_json(v)
        return v if isinstance(v, str) else render_toml_value(v)

    differ = []
    for path in sorted(assignment, key=render_dotted):
        try:
            hit = resolve_read(path, read_catalogue_row(path, rows), read)
        except DerivedDefault:
            continue  # the file leaves it alone and names no preset: it reads the default the preset equals
        if not presets.check_same_value(hit.value, assignment[path]):
            differ.append(f"- `{render_dotted(path)}` — {render_value(hit.value)} ({name}: {render_value(assignment[path])})")
    if form == "--line":
        lines = [f"preset — {label} · {len(differ)} key(s) differ: {PRESET_DIFF_VERB}"]
    else:
        lines = [f"- preset — {label}"] + (differ or ["- no key differs"])
        if form == "--section" and len(differ) > PRESET_DIFF_LINES:
            lines = lines[:1 + PRESET_DIFF_LINES] + [f"- … (+{len(differ) - PRESET_DIFF_LINES}) — `{PRESET_DIFF_VERB}`"]
    if form in ("--section", "--line"):
        lines = [ln if len(ln) <= PRESET_DIFF_LINE_CHARS else ln[:PRESET_DIFF_LINE_CHARS - 1] + "…" for ln in lines]
    return lines


def cmd_preset(argv):
    """`preset --diff [--section | --line] [--rev <rev>]`, run in the repository to read: the
    `render_preset_diff` lines over one `read_revision` read of `rev`, else the landed revision. Exit
    0; a Refusal prints its `policy: refused` line on stderr and nothing on stdout, exit 2."""
    import argparse
    ap = argparse.ArgumentParser(prog="policy.py preset")
    ap.add_argument("--diff", action="store_true", required=True)
    form = ap.add_mutually_exclusive_group()
    form.add_argument("--section", action="store_true")
    form.add_argument("--line", action="store_true")
    ap.add_argument("--rev")
    args = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")
    try:
        lines = render_preset_diff(read_revision(".", args.rev),
                                   "--section" if args.section else "--line" if args.line else None)
    except Refusal as exc:
        print(exc, file=sys.stderr)
        return 2
    for ln in lines:
        print(ln)
    return 0


def cmd_scaffold(argv):
    """`scaffold --preset <name> [--kept <file>]` (KICK-dKeptSession-4 S2, S3). The name is checked
    by `check_value` on the catalogue's `preset` row, the reason on stderr and nothing on stdout, exit
    2, as is a call naming no preset. With no `--kept`, `render_scaffold` with that preset on stdout,
    LF bytes; a Refusal of the preset's assignment, `presets.py` not importing or the store not
    reading, prints its line on stderr and nothing on stdout, exit 2 (KICK-dKeptSession-32 S2). With `--kept <file>`, nothing is written: the file's top-level `preset`, through
    `parse_policy`, the row's default where it names none, and where that is not the name one stdout
    line naming the file, its preset and the name; a file that does not read, decode or parse prints
    nothing, its invalidity the mirror step's to report. Exit 0."""
    flags = {}
    while argv[:1] in (["--preset"], ["--kept"]) and len(argv) >= 2 and argv[0] not in flags:
        flags[argv[0]] = argv[1]
        argv = argv[2:]
    if argv or "--preset" not in flags:
        print(USAGE, file=sys.stderr)
        return 2
    name, kept = flags["--preset"], flags.get("--kept")
    rows = load_catalogue(KIT)
    try:
        row = read_catalogue_row(("preset",), rows)
    except Refusal as exc:
        print(exc, file=sys.stderr)
        return 2
    why = check_value(row, name)
    if why is not None:
        print(f"policy: scaffold refused · preset · {why}", file=sys.stderr)
        return 2
    if kept is None:
        try:  # the preset's assignment: presets.py not importing or the store not reading refuses
            text = render_scaffold(rows, name)
        except Refusal as exc:  # whole or nothing, so the adopter never writes a partial file
            print(exc, file=sys.stderr)
            return 2
        # The bytes, LF, never the text layer's newline translation: one output on every platform,
        # equal to the blob git stores for a scaffolded file (TOOL-dGroundRules-21 S1).
        sys.stdout.buffer.write(text.encode("utf-8"))
        return 0
    try:
        named = parse_policy(Path(kept).read_bytes().decode("utf-8")).get(("preset",))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError):
        return 0
    have = row.get("default") if named is None else named
    if have != name:
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
        print(f"policy: {kept} keeps its preset {render_json(have)}{' (the default)' if named is None else ''}, "
              f"not the answer {render_json(name)}: the file is the repository's own, so its preset "
              f"changes by a policy change")
    return 0


USAGE = ("usage: python policy.py lists --check | lists --write | lists --derive <population> | lists --marks legacy-homes"
         " | lists --check|--write <population> --derived <file>"
         " | scaffold --preset <name> [--kept <file>] | get <key> [--rev <rev>] [--build <slug>] [--explain] [--json]"
         " | get <key> --row | check [--rev <rev>] | mirror --write | mirror --check | mirror --print"
         " | settings [--write|--check] [<settings-file>] | preset --diff [--section | --line] [--rev <rev>]")


def cmd_get(argv):
    """`get <key> [--rev <rev>] [--build <slug>] [--explain] [--json]`, run in the repository to read:
    the value on stdout, a string as itself, a number or a boolean in TOML's spelling, a list one member
    per line; under `--json` one JSON object of the Resolution's three fields instead, the form the
    mirror helper reads through its shim. `--build` reads the key as that build reads it, under the
    slot of the scenarios it is placed under (KICK-dKeptSession-20). `--explain` adds `policy: <key> ·
    <source> · <reason>` on stderr. A Refusal prints its line there, nothing on stdout, exit 2. `--row` prints
    instead the catalogue row `read_catalogue_row` matches for the key, one line of sorted JSON, the one seam
    through which a sibling kit reads a row's `direction` (TOOL-dWellOiledMachine-48 §8 F4); a key no row
    matches is the matcher's Refusal, exit 2."""
    import argparse
    ap = argparse.ArgumentParser(prog="policy.py get")
    ap.add_argument("key")
    ap.add_argument("--rev")
    ap.add_argument("--build")
    ap.add_argument("--explain", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--row", action="store_true")
    args = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")  # a shell reading the value gets no CR
    try:
        if args.row:
            print(json.dumps(read_catalogue_row(parse_key(args.key), load_catalogue(KIT)), sort_keys=True,
                             ensure_ascii=False))
            return 0
        hit = resolve(args.key, ".", args.rev, build=args.build)
        if args.json:
            check_json_value(args.key, hit.value)
    except Refusal as exc:
        print(exc, file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(hit._asdict(), sort_keys=True))
    for v in [] if args.json else hit.value if isinstance(hit.value, list) else [hit.value]:
        print(v if isinstance(v, str) else render_toml_value(v))
    if args.explain:
        print(f"policy: {args.key} · {hit.source} · {hit.reason}", file=sys.stderr)
    return 0


def cmd_check(argv):
    """`check [--rev <rev>]`, run in the repository to check: the policy file in the commit `rev`
    names, `HEAD` by default, the candidate a push lands. Exit 0 printing one line when it is valid,
    absent, or invalid with a last valid revision under `last-valid`; exit 2 printing the Refusal on
    stderr otherwise."""
    import argparse
    ap = argparse.ArgumentParser(prog="policy.py check")
    ap.add_argument("--rev", default="HEAD")
    args = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")
    try:
        print(check_revision(".", args.rev))
    except Refusal as exc:
        print(exc, file=sys.stderr)
        return 2
    return 0


def cmd_mirror(argv):
    """`mirror --write | --check | --print`, run in the repository: each refuses, exit 2, while an
    input the mirror records, the policy file, this kit's catalogue or a LEGACY_INPUTS file, differs in
    the working tree from its blob at HEAD, each absent on both sides being equal (TOOL-dGroundRules-25
    S20), and then renders at HEAD. `--write` writes `.governance/policy.json`
    only when its bytes differ; `--check` compares them, exit 1 naming the first difference; `--print`
    writes the render's bytes to stdout and no file, the form the policy guard compares a staged
    mirror with (TOOL-dGroundRules-19)."""
    if argv not in (["--write"], ["--check"], ["--print"]):
        print(USAGE, file=sys.stderr)
        return 2
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")
    top = (run_git(".", "rev-parse", "--show-toplevel") or "").strip()
    try:
        if not top:
            raise Refusal(MIRROR_REL, 0, "the working directory is in no git repository")
        cat = derive_catalogue_rel()
        for rel in (POLICY_REL, cat, *derive_mirror_inputs()):
            here = (run_git(top, "hash-object", "--", rel) or "").strip()
            if here != (run_git(top, "rev-parse", "--verify", "-q", f"HEAD:{rel}") or "").strip():
                raise Refusal(rel, 0, "uncommitted changes; the mirror renders a revision, commit first")
        want = render_mirror(top, "HEAD")
    except Refusal as exc:
        print(exc, file=sys.stderr)
        return 2
    if argv == ["--print"]:
        sys.stdout.buffer.write(want)  # the bytes, never the text layer's newline translation
        return 0
    path = Path(top, MIRROR_REL)
    have = path.read_bytes() if path.is_file() else None
    if argv == ["--check"]:
        drift = check_mirror_text(want, have)
        if drift:
            print(f"policy: mirror stale · {MIRROR_REL} · {drift} · run: python {cat[:-len(CATALOGUE)]}policy.py mirror --write")
            return 1
    elif have != want:
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(want)
        doc = json.loads(want)
        print(f"policy: mirror written · {len(doc['keys'])} keys · policy {(doc['policy_blob'] or 'absent')[:8]}"
              f" · catalogue {(doc['catalogue_blob'] or 'absent')[:8]}")
        return 0
    print("policy: mirror fresh")
    return 0


def cmd_lists(argv):
    """`lists --check | --write`: the four shrink-only lists, the summary list, the unnamed-keys list,
    the legacy-home list and the unpurposed-namespaces list. The summary list is read against ONE
    compare base, `resolve_compare_base` read once here (TOOL-dGroundRules-21 S23), so a branch opened
    before the default branch dropped a key is never read as adding it; the other three are ledger
    populations, whose base is the factory's `compare_to_base`, the same merge-bar rule
    (TOOL-dWitnessedBar-20 S5). Each population is graded and drained only where `check_legacy_graded`
    holds for it, and says `not graded` elsewhere (KICK-dKeptSession-69 S6). The unnamed-keys list is
    graded over the design `load_design` reads once (KICK-dKeptSession-19 S4): where no memory-tree kit
    is found or every DESIGN_* key is blank, both verbs say it is not graded and touch nothing; any
    other DesignRefusal is printed, exit 2. `--write` writes no list where the legacy list refuses."""
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")
    top = (run_git(KIT, "rev-parse", "--show-toplevel") or "").strip()
    with run_without_git_env():  # the block is canonical and inherits this process's environment
        compare = resolve_compare_base(KIT)
    # The three ledger lists are gov's own and never installed (TOOL-dWitnessedBar-20 §8 F7,
    # KICK-dKeptSession-69 §8 F2): both verbs ask the gate arms' rule, so an absent list or any tree
    # but gov's source tree grades and writes nothing.
    reports, notes, rows, refused = [], [], [], []
    try:
        if not top:
            raise Refusal(LEGACY_LIST, 0, "the policy kit is in no git repository, so no legacy home can be read")
        held = check_legacy_graded(top, KIT)  # the arm's rule (TOOL-dGroundRules-76)
        graded = {p: check_legacy_graded(top, KIT, p) for p in (UNNAMED_POPULATION, UNPURPOSED_POPULATION)}
        if held and argv == ["--check"]:
            reports, notes, rows, refused = check_legacy_homes(top, KIT)
        elif held:
            refused, notes, rows = write_legacy_homes(top, KIT)
    except Refusal as exc:
        print(exc, file=sys.stderr)
        return 2
    except ValueError as exc:  # the factory's row writer refusing its home
        print(f"policy: refused · {LEGACY_LIST} · {exc}", file=sys.stderr)
        return 2
    design, unnamed_why = None, LEGACY_WITHHELD
    if graded[UNNAMED_POPULATION]:
        try:
            design = load_design(KIT, top)
        except LookupError as exc:  # a kit copy with no memory-tree kit beside it keeps its other lists
            unnamed_why = str(exc)
        except ValueError as exc:
            if not check_design_blank(exc):
                print(exc, file=sys.stderr)
                return 2
            unnamed_why = str(exc)
    if argv == ["--check"]:
        findings, note = check_list(KIT, compare)
        print(f"policy lists: {LIST} · {note}")
        for n, why in findings:
            print(f"  {n}: {why}")
        try:
            if design is None:
                print(f"policy lists: {UNNAMED_LIST} · not graded · {unnamed_why}")
            else:
                more, note = check_unnamed_list(top, KIT, design)
                print(f"policy lists: {UNNAMED_LIST} · {note}")
                for n, why in more:
                    print(f"  {n}: {why}")
                findings = findings + more
            print(f"policy lists: {LEGACY_LIST} · " + (f"{len(rows)} row(s) derived from the legacy homes"
                                                       if held else f"not graded · {LEGACY_WITHHELD}"))
            for ln in notes:
                print(f"legacy homes: {ln}")
            for r in reports:
                print(f"  legacy homes: {r}")
            if graded[UNPURPOSED_POPULATION]:
                more, note = check_unpurposed_list(top, KIT)
                print(f"policy lists: {UNPURPOSED_LIST} · {note}")
                for n, why in more:
                    print(f"  {n}: {why}")
                findings = findings + more
            else:
                print(f"policy lists: {UNPURPOSED_LIST} · not graded · {LEGACY_WITHHELD}")
        except Refusal as exc:
            print(exc, file=sys.stderr)
            return 2
        n = len(findings) + len(reports)
        print(f"policy lists: {'RED' if n else 'green'} · {n} finding(s)")
        return 1 if n else 0
    for ln in notes:
        print(f"legacy homes: {ln}")
    if refused:
        for r in refused:
            print(f"  legacy homes: {r}")
        print(f"policy lists: wrote nothing · {len(refused)} refused legacy row(s), and {LEGACY_LIST} is shrink-only")
        return 1
    removed = write_list(KIT)
    print(f"policy lists: wrote {LIST} · drained {len(removed)}: {', '.join(removed) or 'none'}")
    try:
        if design is None:
            print(f"policy lists: {UNNAMED_LIST} · not graded · {unnamed_why}")
        else:
            removed = write_shrink_list(top, KIT, UNNAMED_POPULATION, derive_unnamed_keys(load_catalogue(KIT), design))
            print(f"policy lists: wrote {UNNAMED_LIST} · drained {len(removed)}: {', '.join(removed) or 'none'}")
        if held:
            print(f"policy lists: wrote {LEGACY_LIST} · {len(rows)} row(s)")
        else:
            print(f"policy lists: {LEGACY_LIST} · not written · {LEGACY_WITHHELD}")
        if graded[UNPURPOSED_POPULATION]:
            removed = write_shrink_list(top, KIT, UNPURPOSED_POPULATION,
                                        derive_unpurposed(load_namespaces(KIT), derive_policy_namespaces(load_catalogue(KIT))))
            print(f"policy lists: wrote {UNPURPOSED_LIST} · drained {len(removed)}: {', '.join(removed) or 'none'}")
        else:
            print(f"policy lists: {UNPURPOSED_LIST} · not graded · {LEGACY_WITHHELD}")
    except Refusal as exc:
        print(exc, file=sys.stderr)
        return 2
    except ValueError as exc:  # the factory's row writer refusing its home
        print(f"policy: refused · {exc}", file=sys.stderr)
        return 2
    return 0


SHRINK_WHY = "derived, and the list lacks it: a shrink-only list gains no name"


def cmd_shrink_list(flag, population, derived_path):
    """`lists --check|--write <population> --derived <file>`, run in the repository to grade
    (TOOL-dWellOiledMachine-974): the plain-name population `read_shrink_registration` admits, graded
    by `check_shrink_list` or drained by `write_shrink_list` onto the names `<file>` holds, one `<name>
    TAB 1` row each, read by the factory's `read_rows`. `--check` exits 1 on any finding, 0 on none;
    `--write` exits 0. No repository, a refused population, a file that does not read or holds a
    malformed row, and the row writer's refusal each exit 2 on stderr, nothing graded or written."""
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")
    top = (run_git(".", "rev-parse", "--show-toplevel") or "").strip()
    try:
        if not top:
            raise Refusal(population, 0, "the working directory is in no git repository")
        ll, reg = read_shrink_registration(top, KIT, population)
        try:
            rows, bad = ll.read_rows(derived_path, 1, tail=(), verbatim=(0,) if reg.fields[0] in reg.verbatim else ())
        except (OSError, UnicodeDecodeError) as exc:
            raise Refusal(derived_path, 0, f"the derived file does not read: {exc}") from None
        if bad:
            raise Refusal(derived_path, bad[0][0], f"the derived file holds {ll.render_malformed(bad[0])}")
        names = [k[0] for k in rows]
        if flag == "--check":
            findings, note = check_shrink_list(top, KIT, population, names, SHRINK_WHY)
        else:
            removed = write_shrink_list(top, KIT, population, names)
    except Refusal as exc:
        print(exc, file=sys.stderr)
        return 2
    except ValueError as exc:  # the factory's row writer refusing its home
        print(f"policy: refused · {population} · {exc}", file=sys.stderr)
        return 2
    if flag == "--write":
        print(f"policy lists: wrote {reg.home} · drained {len(removed)}: {', '.join(removed) or 'none'}")
        return 0
    print(f"policy lists: {population} · {note}")
    for n, why in findings:
        print(f"  {n}: {why}")
    print(f"policy lists: {'RED' if findings else 'green'} · {len(findings)} finding(s)")
    return 1 if findings else 0


def main(argv):
    if argv[:1] == ["get"]:
        return cmd_get(argv[1:])
    if argv[:1] == ["check"]:
        return cmd_check(argv[1:])
    if argv[:1] == ["mirror"]:
        return cmd_mirror(argv[1:])
    if argv[:1] == ["settings"]:
        return cmd_settings(argv[1:])
    if argv[:1] == ["preset"]:
        return cmd_preset(argv[1:])
    if argv[:1] == ["scaffold"]:
        return cmd_scaffold(argv[1:])
    if argv[:1] == ["lists"] and argv[1:] in (["--check"], ["--write"]):
        return cmd_lists(argv[1:])
    if argv[:1] == ["lists"] and len(argv) == 3 and argv[1] in ("--derive", "--marks"):
        return cmd_derive_list(argv[1], argv[2])
    if argv[:1] == ["lists"] and len(argv) == 5 and argv[1] in ("--check", "--write") and argv[3] == "--derived":
        return cmd_shrink_list(argv[1], argv[2], argv[4])
    print(USAGE, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
