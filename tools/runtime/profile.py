#!/usr/bin/env python3
"""profile.py — the node profile at the node's home: read whole, schema-checked both ways, written only
by the owner's guarded command (TOOL-dWellOiledMachine-61).

The node home is one directory outside every repository, `resolve_node_home()` of the inline
`node_home_py` block: `GOV_NODE_HOME`, else the per-user state dir + `gov`. It holds `profile.toml`,
the owner's statement of this node: its fleet tag, its agent capacity, its hardware, its harnesses
with their plan tier and pool, and the projects it serves with the owner's share of each.

`check_profile(doc)` is the one judge, at write and at read: a CLOSED schema, so a field that could
carry a credential cannot be added, and every key and string value scanned by the runtime kit's
`scan_secrets`, a hit named by its class, never its value. `read_node_profile(home, repo)` returns
`(state, profile, reason)`: `absent`, `read` with a project's missing share read as 1, or `invalid`,
which never degrades to a default; given a repository, the profile's fleet tag is compared with the
one `render_playbook.py --fleet-tag` answers there.

    python profile.py show [--repo <root>]     exit 0 read · 1 absent · 2 invalid
    python profile.py set <field> <value>      exit 0 set · 1 no owner proof · 2 refused

`set` stands in for I6's `gov profile set` until a front command routes to it. It writes only where
standard error is the owner's terminal (`check_terminal_proof`, the inline `guarded_write_py` block),
so an agent's call prints the refusal and the proposed document and writes nothing.

WHAT IT DOES NOT DO: stop a direct write to the file by an agent's own tools, which bypasses the
command (the policy guard's "it stops forgetting, not evasion"); a read then refuses what such a write
leaves malformed or credentialed. It measures no hardware, and checks no harness name against the
harness adapters.
"""
from __future__ import annotations

import argparse
import copy
import json
import os
import pathlib
import re
import socket
import subprocess
import sys
import tempfile
import tomllib

import redaction

PROFILE_SCHEMA_MAJOR = 1
PROFILE_NAME = "profile.toml"
FLEET_BOUND = 60  # seconds `render_playbook.py --fleet-tag` may take before nothing is compared
HERE = pathlib.Path(__file__).resolve().parent
TOP_KEYS = ("schema", "fleet-tag", "capacity", "hardware", "harness", "project")
HARDWARE_KEYS = ("cpus", "memory-gb")
ROW_KEYS = {"harness": ("name", "plan-tier", "pool"), "project": ("name", "share")}
SET_FIELDS = ("fleet-tag", "capacity", "hardware.cpus", "hardware.memory-gb", "harness.<name>.plan-tier",
              "harness.<name>.pool", "harness.<name> absent", "project.<name>.share", "project.<name> equal",
              "project.<name> absent")
_SCHEMA_RE = re.compile(r"([0-9]+)\.([0-9]+)")
_TAG_RE = re.compile(r"[a-z]")
_TOKEN_RE = re.compile(r"[a-z0-9][a-z0-9-]*")
_NAME_RE = {"harness": _TOKEN_RE, "project": re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")}
_COUNT_RE = re.compile(r"[0-9]+")


# >>> node_home_py — canonical copy: node_home.py in gov's lib dir (byte-identical; gated)
def resolve_user_state_dir(override_var, name, env=None, platform=None):
    """The per-user state directory `name`: `env[override_var]` where set, else the platform's
    per-user state dir + `name` — `LOCALAPPDATA` on Windows, `~/Library/Application Support` on macOS,
    `XDG_STATE_HOME` or `~/.local/state` elsewhere. Refuses by name rather than guessing, and refuses a
    RELATIVE override, which would put the state inside whatever tree the command ran in, where git can
    commit it. Raises ValueError naming the variable to set; spawns nothing."""
    import os
    import pathlib
    import sys
    env = os.environ if env is None else env
    plat = sys.platform if platform is None else platform
    override = env.get(override_var)
    if override:
        path = pathlib.Path(override)
        if not path.is_absolute():
            raise ValueError(f"{name}: {override_var} is relative ({override!r}); the directory is "
                             "absolute or its state lands in whatever tree the command ran in")
        return path
    if plat.startswith("win"):
        base = env.get("LOCALAPPDATA")
        if not base:
            raise ValueError(f"{name}: no directory resolves: LOCALAPPDATA is unset; set {override_var}")
        return pathlib.Path(base) / name
    home = env.get("HOME")
    if not home:
        raise ValueError(f"{name}: no directory resolves: HOME is unset; set {override_var}")
    if plat == "darwin":
        return pathlib.Path(home) / "Library" / "Application Support" / name
    xdg = env.get("XDG_STATE_HOME") or os.path.join(home, ".local", "state")
    return pathlib.Path(xdg) / name


def resolve_node_home(env=None, platform=None):
    """The node's one home outside every repository (I5): `GOV_NODE_HOME`, else the per-user state
    dir + `gov`. It holds `profile.toml`, `facts.toml` and `ledgers/`."""
    return resolve_user_state_dir("GOV_NODE_HOME", "gov", env, platform)
# <<< node_home_py


# >>> guarded_write_py -- canonical copy: guarded_write.py in the gov lib dir (byte-identical; gated)
#: The route a not-proven refusal ends with (TOOL-dDeclaredLoop-67 S18).
TERMINAL_ROUTE = ("a mintty or other pipe-backed terminal is no console, so run the command under `winpty` "
                  "or in a console window")


def check_terminal_proof():
    """The owner's proof `tty-cli` where standard error is an interactive terminal, else None: the one
    stream dOrderedCharter-15 S5 tests, and the one an agent's shell lacks. A pty wrapper giving an agent
    a terminal passes it, the threat the owner accepted (SA-1). On win32 `isatty` is true for `NUL`, a
    character device, so there the stream's handle must also answer `GetConsoleMode`, which only a
    console does (TOOL-dDeclaredLoop-56 S20); elsewhere `isatty` alone."""
    if not sys.stderr.isatty():
        return None
    if sys.platform == "win32":
        import ctypes
        import msvcrt
        try:
            fd = sys.stderr.fileno()
        except (OSError, ValueError):   # an in-process stream with no descriptor: its isatty answers alone
            return "tty-cli"
        mode = ctypes.c_uint32()
        handle = ctypes.c_void_p(msvcrt.get_osfhandle(fd))
        if not ctypes.windll.kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            return None
    return "tty-cli"


def write_guarded(path, new_text, record):
    """`new_text` written to `path` as UTF-8, or called with the path where it is a callable writing the
    path itself, then `record()`, the caller's record writer, called and its record's path returned.
    Where either step raises, the path's prior bytes are put back, the path removed where it did not
    exist, and the error raised again: no write lands without its record.
    Each write, the restore included, goes to a sibling temp `<name>.<random>.tmp` made by `mkstemp`
    and is `os.replace`d over the path, so the path holds its prior bytes or the new ones, never a
    part of either; a callable is handed that temp, already holding the prior bytes. No fsync."""
    path = pathlib.Path(path)
    held = path.read_bytes() if path.is_file() else None

    def write_target(fill):
        fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=path.name + ".", suffix=".tmp")
        try:
            with os.fdopen(fd, "wb") as fh:
                fh.write(fill if isinstance(fill, bytes) else held or b"")
            if callable(fill):
                fill(pathlib.Path(tmp))
            os.replace(tmp, path)
        except BaseException:
            pathlib.Path(tmp).unlink(missing_ok=True)
            raise

    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        write_target(new_text if callable(new_text) else new_text.encode("utf-8"))
        return record()
    except BaseException:
        if held is None:
            path.unlink(missing_ok=True)
        elif path.is_file() and path.read_bytes() != held:
            write_target(held)
        raise
# <<< guarded_write_py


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


def check_count(value):
    """An integer of at least 1, a bool not counting as one."""
    return isinstance(value, int) and not isinstance(value, bool) and value >= 1


def scan_profile_secrets(node, where=""):
    """-> the first key or string value under `node` that `scan_secrets` flags, named by its place and
    class and never by its value; '' where none is."""
    if isinstance(node, dict):
        for key, val in node.items():
            spans = redaction.scan_secrets(str(key))
            if spans:
                return f"a key under `{where or 'the profile'}` carries text scan_secrets classes as {spans[0][2]}"
            hit = scan_profile_secrets(val, f"{where}.{key}" if where else str(key))
            if hit:
                return hit
    elif isinstance(node, list):
        for n, val in enumerate(node, 1):
            hit = scan_profile_secrets(val, f"{where}[{n}]")
            if hit:
                return hit
    elif isinstance(node, str):
        spans = redaction.scan_secrets(node)
        if spans:
            return f"`{where}` carries a value scan_secrets classes as {spans[0][2]}"
    return ""


def check_profile(doc):
    """-> '' where `doc` holds schema PROFILE_SCHEMA_MAJOR, else the first rule it breaks. The schema is
    closed: any other key, at any level, is refused. Only `schema` is required, so the owner's first
    `set` makes a profile; every other field is checked where present."""
    if not isinstance(doc, dict):
        return "the profile is not a table"
    hit = scan_profile_secrets(doc)
    if hit:
        return hit
    closed = f"schema {PROFILE_SCHEMA_MAJOR} is closed"
    extra = [k for k in doc if k not in TOP_KEYS]
    if extra:
        return f"key `{extra[0]}` is not in the profile's schema; {closed}"
    schema = doc.get("schema")
    m = _SCHEMA_RE.fullmatch(schema) if isinstance(schema, str) else None
    if not m:
        return "`schema` must be a string `<major>.<minor>`"
    if int(m.group(1)) != PROFILE_SCHEMA_MAJOR:
        rel = "newer than" if int(m.group(1)) > PROFILE_SCHEMA_MAJOR else "not"
        return f"`schema` {schema} names major {m.group(1)}, {rel} this reader's {PROFILE_SCHEMA_MAJOR}"
    if "fleet-tag" in doc and not (isinstance(doc["fleet-tag"], str) and _TAG_RE.fullmatch(doc["fleet-tag"])):
        return "`fleet-tag` must be one lowercase letter, the fleet registry's tag shape"
    if "capacity" in doc and not check_count(doc["capacity"]):
        return "`capacity` must be an integer of at least 1"
    hardware = doc.get("hardware", {})
    if not isinstance(hardware, dict):
        return "`hardware` must be a table"
    for key, val in hardware.items():
        if key not in HARDWARE_KEYS:
            return f"key `hardware.{key}` is not in the profile's schema; {closed}"
        if not check_count(val):
            return f"`hardware.{key}` must be an integer of at least 1"
    for table, keys in ROW_KEYS.items():
        rows = doc.get(table, [])
        if not (isinstance(rows, list) and all(isinstance(row, dict) for row in rows)):
            return f"`{table}` must be an array of tables, `[[{table}]]`"
        seen = set()
        for n, row in enumerate(rows, 1):
            extra = [k for k in row if k not in keys]
            if extra:
                return f"key `{table}[{n}].{extra[0]}` is not in the profile's schema; {closed}"
            name = row.get("name")
            if not (isinstance(name, str) and _NAME_RE[table].fullmatch(name)):
                return f"`{table}[{n}].name` must match {_NAME_RE[table].pattern}"
            if name in seen:
                return f"`{table}` names `{name}` twice; names are unique"
            seen.add(name)
            for key in keys[1:]:
                if key not in row:
                    continue
                if key == "share" and not check_count(row[key]):
                    return f"`{table}.{name}.share` must be an integer of at least 1"
                if key != "share" and not (isinstance(row[key], str) and _TOKEN_RE.fullmatch(row[key])):
                    return f"`{table}.{name}.{key}` must match {_TOKEN_RE.pattern}"
    return ""


def read_profile_doc(path):
    """-> (state, doc, reason) for the file as written, read whole and once: `absent`, `read` with the
    checked document and no default filled in, or `invalid` with the reason."""
    try:
        text = pathlib.Path(path).read_bytes().decode("utf-8")
    except FileNotFoundError:
        return "absent", None, ""
    except (OSError, UnicodeDecodeError) as e:
        return "invalid", None, f"not readable as UTF-8 text ({e.__class__.__name__})"
    try:
        doc = tomllib.loads(text)
    except tomllib.TOMLDecodeError as e:
        return "invalid", None, f"not valid TOML: {e}"
    reason = check_profile(doc)
    return ("invalid", None, reason) if reason else ("read", doc, "")


def resolve_repo_fleet_tag(repo):
    """The tag `render_playbook.py --fleet-tag --user <u> --host <h>` answers in the repository `repo`,
    its playbook kit found under the tool root this kit sits in, as a sibling is found; '' where no
    playbook kit resolves there or its fleet answers no tag, so nothing is compared. The user is
    USERNAME, else USER, as the driver's `resolve_fleet_tag` reads it."""
    repo = pathlib.Path(repo)
    try:
        kit = resolve_kit_dir("playbook", "render_playbook.py", repo / HERE.parent.name)
    except LookupError:
        return ""
    user = os.environ.get("USERNAME") or os.environ.get("USER") or ""
    try:
        p = subprocess.run([sys.executable, str(kit / "render_playbook.py"), "--fleet-tag", "--user", user,
                            "--host", socket.gethostname()], cwd=repo, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=FLEET_BOUND)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    tag = p.stdout.strip()
    return tag if p.returncode == 0 and _TAG_RE.fullmatch(tag) else ""


def read_node_profile(home=None, repo=None):
    """-> (state, profile, reason): `absent` where the node home holds no profile, `read` with the
    checked profile, a project with no `share` read as 1, or `invalid` with the reason, never a default
    in its place. Given `repo`, a fleet tag other than the one that repository's fleet answers is
    `invalid` naming both."""
    path = pathlib.Path(resolve_node_home() if home is None else home) / PROFILE_NAME
    state, doc, reason = read_profile_doc(path)
    if state != "read":
        return state, None, reason
    profile = copy.deepcopy(doc)
    for row in profile.get("project", []):
        row.setdefault("share", 1)
    if repo is not None and "fleet-tag" in profile:
        tag = resolve_repo_fleet_tag(repo)
        if tag and tag != profile["fleet-tag"]:
            return "invalid", None, (f"`fleet-tag` is `{profile['fleet-tag']}`, and the fleet of "
                                     f"{pathlib.Path(repo).as_posix()} answers `{tag}` for this node")
    return "read", profile, ""


def render_value(value):
    """A TOML value: an int as written, a string as a basic string (JSON's escapes are TOML's)."""
    return str(value) if isinstance(value, int) and not isinstance(value, bool) else json.dumps(
        str(value), ensure_ascii=False)


def render_profile(doc):
    """The profile's TOML text, the closed schema's keys in its order. The stdlib reads TOML and writes
    none, and a closed schema needs no general writer; a key outside the schema is not rendered."""
    lines = [f"{k} = {render_value(doc[k])}" for k in TOP_KEYS[:3] if k in doc]
    hardware = doc.get("hardware") or {}
    if hardware:
        lines += ["", "[hardware]"] + [f"{k} = {render_value(hardware[k])}" for k in HARDWARE_KEYS if k in hardware]
    for table, keys in ROW_KEYS.items():
        for row in doc.get(table) or []:
            lines += ["", f"[[{table}]]"] + [f"{k} = {render_value(row[k])}" for k in keys if k in row]
    return "\n".join(lines) + "\n"


def set_profile_field(doc, field, value):
    """A new document: `doc` with `field` set to `value` as `profile.py set` reads them, a missing
    `schema` filled with this reader's major. A count-shaped value is an integer, so `check_profile`
    judges what the owner typed. Raises ValueError naming a field outside SET_FIELDS, or a row to take
    out that is not there."""
    doc = copy.deepcopy(doc)
    count = int(value) if _COUNT_RE.fullmatch(value) else value
    head, _, rest = field.partition(".")
    if field in ("fleet-tag", "capacity"):
        doc[field] = value if field == "fleet-tag" else count
    elif head == "hardware" and rest in HARDWARE_KEYS:
        doc.setdefault("hardware", {})[rest] = count
    elif head in ROW_KEYS and rest:
        rows = doc.setdefault(head, [])
        whole = value == "absent" or (head == "project" and value == "equal")
        name, key = (rest, "") if whole else rest.rpartition(".")[::2]
        if not whole and not (name and key in ROW_KEYS[head][1:]):
            raise ValueError(f"`{field}` is no field `set` writes: {', '.join(SET_FIELDS)}")
        row = next((r for r in rows if r.get("name") == name), None)
        if value == "absent":
            if row is None:
                raise ValueError(f"no {head} row `{name}` to take out")
            rows.remove(row)
        elif whole:
            if row is None:
                rows.append({"name": name})
            else:
                row.pop("share", None)
        else:
            if row is None:
                row = {"name": name}
                rows.append(row)
            row[key] = count if key == "share" else value
        if not rows:
            del doc[head]
    else:
        raise ValueError(f"`{field}` is no field `set` writes: {', '.join(SET_FIELDS)}")
    doc.setdefault("schema", f"{PROFILE_SCHEMA_MAJOR}.0")
    return doc


def cmd_show(home, repo):
    path = (home / PROFILE_NAME).as_posix()
    state, profile, reason = read_node_profile(home, repo)
    if state == "absent":
        print(f"profile — absent · {path}")
        return 1
    if state == "invalid":
        print(f"profile — invalid · {path} · {reason}")
        return 2
    print(f"profile — read · {path}")
    print(render_profile(profile), end="")
    return 0


def cmd_set(home, field, value):
    path = home / PROFILE_NAME
    state, doc, reason = read_profile_doc(path)
    proposed, why = None, ""
    if state != "invalid":
        try:
            proposed = set_profile_field(doc or {}, field, value)
        except ValueError as e:
            why = str(e)
    if check_terminal_proof() is None:
        print("profile — refused · the owner's terminal proof is absent")
        if proposed is not None:
            hit = scan_profile_secrets(proposed)
            print(f"profile — proposed document withheld · {hit}" if hit else render_profile(proposed), end="\n" if hit else "")
        return 1
    if state == "invalid":
        print(f"profile — refused · {path.as_posix()} · {reason}; fix the file at a terminal")
        return 2
    rule = why or check_profile(proposed)
    if rule:
        print(f"profile — refused · {rule}")
        return 2
    write_guarded(path, render_profile(proposed), lambda: None)
    print(f"profile — set · {field}")
    return 0


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    ap = argparse.ArgumentParser(description="the node profile: show it, or set one field at the owner's terminal")
    verbs = ap.add_subparsers(dest="verb", required=True)
    verbs.add_parser("show").add_argument("--repo")
    put = verbs.add_parser("set")
    put.add_argument("field")
    put.add_argument("value")
    a = ap.parse_args(argv)
    try:
        home = resolve_node_home()
    except ValueError as e:
        print(f"profile — refused · {e}")
        return 2
    return cmd_show(home, a.repo) if a.verb == "show" else cmd_set(home, a.field, a.value)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
