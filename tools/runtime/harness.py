#!/usr/bin/env python3
"""harness.py — the harness adapters: each one's capability table and install targets (TOOL-dWellOiledMachine-14).

An adapter is an `[[adapter]]` row of `points.toml` at `point.harness-adapters`, whose `table` names its file
under `harnesses/`. A table holds `[install]`, the path each install kind lands at (`skill`, `agent`, `settings`,
`roles`), and one `[[capability]]` row per measurement: `name`, `value`, `measured-on` (a UTC date) and
`binary-version` (two to four dotted integers). A row whose value is `unmeasured` reads as absent; it carries
neither date nor version, or those of the run that found it unmeasurable. Nothing is written from documentation.
`GOV_HARNESS_TABLES`, a directory, is where each table is read instead, by its file name, and written:
`resolve_table_path` is the one path a read and `write_capability_rows`, the table's one writer, share
(TOOL-dWellOiledMachine-36 S4). A table may also hold `[binary]`, the binary's name and the globs of its
application-bundled copies, and `[detect]`, the environment variable and prefix that name a session it runs.

    python harness.py capability <adapter> <name> [--version <v>]
                                        `<value> · <binary-version> · <measured-on>`, exit 0; `unmeasured`, exit 1
    python harness.py --read <adapter> <name> [<version>]
                                        the row's value alone, `unmeasured` where none is measured; exit 0
    python harness.py --check [<table>...]
                                        the row check over each named table, else every registered one; exit 1 a refusal
    python harness.py install-target <kind> [<harness>...]
                                        the one target the harnesses declare for <kind>, the catalogue's
                                        `runtime.harnesses` default where none is named; exit 1 refused
    python harness.py --check-targets [<tool root>]
                                        no kit descriptor spells a Skill destination as a literal, and every other
                                        `.claude/` literal sits at a target claude-code declares; exit 1 a refusal

Exit 2 is a refusal by name: an unknown capability, an unregistered harness, an unreadable table.

WHAT IT DOES NOT CHECK: that a row's value is true of the binary, which only a measurement says; an
`[install]` key outside the four kinds; and, in `--check-targets`, `side_effects` or a `write` or `check`
argv, which name no install target, or a literal that does not begin with `.claude/`.
"""
from __future__ import annotations

import datetime
import os
import pathlib
import re
import sys
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts  # noqa: E402
import launch  # noqa: E402
import points  # noqa: E402

POINT = "point.harness-adapters"
# The closed list (S1). A unit that measures a new capability adds its name here in its own unit.
CAPABILITY_NAMES = ("prompt-submit", "subagent-stop", "permission-request", "preset-session-id", "headless-fork",
                    "schema-return", "live-inbox", "hook-hold-seconds", "browser", "credential-read",
                    "subagent-start", "subagent-stop-owner-stopped", "subagent-stop-stalled", "subagent-stop-killed",
                    "return-byte-match", "hook-hold-timeout", "single-agent-backend", "on-failure",
                    "program-launch", "resume", "hook-events", "hook-trust", "transcript-home",
                    "transcript-retention", "hook-bash", "start-event", "reattach-cap-bytes",
                    "session-start-output-cap", "hook-trust-store", "bare-default")
UNMEASURED = "unmeasured"
VERSION_RE = re.compile(r"[0-9]+(?:\.[0-9]+){1,3}")
DATE_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
TARGET_KEYS = ("to", "path", "probe", "pattern")   # S8's population in a descriptor
LITERAL_KEYS = ("to", "probe", "pattern")          # where a Skill destination is spelled `{skill_home}`
KEY_LINE_RE = re.compile(r"^\s*(%s)\s*=(.*)$" % "|".join(TARGET_KEYS))
STRING_RE = re.compile(r'"((?:[^"\\]|\\.)*)"')
DEFAULT_RE = re.compile(r"\$\{GOV_SKILL_HOME:-([^}]*)\}")


def read_adapter_rows() -> dict:
    """{name: row} of every `[[adapter]]` registered at `point.harness-adapters`."""
    return {a.get("name"): a for a in points.read_points()[1] if a.get("point") == POINT}


def resolve_table_path(adapter) -> pathlib.Path:
    """The table file of a registered adapter, under `GOV_HARNESS_TABLES` by its file name where that is set;
    ValueError naming an unregistered one."""
    row = read_adapter_rows().get(adapter)
    if row is None or not isinstance(row.get("table"), str):
        raise ValueError(f"harness {adapter!r} is unregistered: no [[adapter]] row at {POINT} names it with a table")
    home = os.environ.get("GOV_HARNESS_TABLES")
    return pathlib.Path(home, pathlib.PurePosixPath(row["table"]).name) if home else HERE / row["table"]


def read_adapter_table(adapter) -> dict:
    """The parsed table of a registered adapter; ValueError naming an unregistered one or an unreadable file."""
    path = resolve_table_path(adapter)
    try:
        return tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise ValueError(f"harness {adapter!r}: {path.as_posix()} is unreadable: {exc}") from None


def parse_version(text) -> tuple:
    return tuple(int(p) for p in text.split("."))


def read_capability(adapter, name, version=None):
    """-> the measured row of `name` for binary `version`, else the row of the newest measured version, else
    None, an `unmeasured` row reading as absent. ValueError on an unknown name or an unregistered adapter."""
    if name not in CAPABILITY_NAMES:
        raise ValueError(f"capability {name!r} is not one of CAPABILITY_NAMES")
    rows = [r for r in read_adapter_table(adapter).get("capability") or []
            if r.get("name") == name and r.get("value") != UNMEASURED
            and VERSION_RE.fullmatch(str(r.get("binary-version")))]
    exact = [r for r in rows if version is not None and r["binary-version"] == version]
    return (exact or sorted(rows, key=lambda r: parse_version(r["binary-version"])) or [None])[-1]


def write_capability_rows(adapter, rows, version, day) -> pathlib.Path:
    """Write each `(name, value)` or `(name, value, extras)` of `rows` as a `[[capability]]` row of `adapter`'s
    table, measured on `day` at binary `version`. A handed row replaces, in place, that name's row at `version`
    and its `unmeasured` row, and is appended where it replaces none; the file's leading comment block, every
    other table and every other row keep their order (TOOL-dWellOiledMachine-36 S4, F3). -> the path written."""
    path = resolve_table_path(adapter)
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        text = ""
    old = tomllib.loads(text)
    header = []
    for line in text.splitlines():
        if line.strip() and not line.startswith("#"):
            break
        header.append(line)
    while header and not header[-1].strip():
        header.pop()
    header = header or [f"# harnesses/{path.name} — the {adapter} harness adapter's install targets and capability rows."]
    handed = {}
    for r in rows:
        name, value, extras = (*r, {})[:3]
        handed[name] = {"name": name, "value": value, **extras, "measured-on": day, "binary-version": version}
    out, placed = [], set()
    for r in old.get("capability") or []:
        name = r.get("name")
        if name in handed and (r.get("binary-version") == version or r.get("value") == UNMEASURED):
            if name not in placed:
                out.append(handed[name])
                placed.add(name)
            continue
        out.append(r)
    out += [row for name, row in handed.items() if name not in placed]

    def render_table(head, table):
        if any(isinstance(v, dict) for v in table.values()):
            raise ValueError(f"{path.as_posix()}: [{head}] holds a nested table, which this writer does not render")
        return [f"[{head}]"] + [f"{k} = {facts.render_fact_value(v)}" for k, v in table.items()] + [""]

    lines = header + [""] + [f"{k} = {facts.render_fact_value(v)}" for k, v in old.items() if not isinstance(v, (dict, list))]
    for key, table in old.items():
        if isinstance(table, dict):
            lines += render_table(key, table)
    for r in out:
        lines += render_table("[capability]", r)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    return path


def check_capability_rows(path) -> list[str]:
    """One refusal per broken row of the table at `path`: an unknown name, a measured row missing `measured-on`
    or `binary-version`, a malformed date or version, and a second row for one name and version."""
    try:
        rows = tomllib.loads(pathlib.Path(path).read_text(encoding="utf-8")).get("capability") or []
    except (OSError, tomllib.TOMLDecodeError) as exc:
        return [f"{pathlib.Path(path).as_posix()} is unreadable: {exc}"]
    found, seen = [], set()
    for i, r in enumerate(rows, 1):
        at = f"[[capability]] {i} ({r.get('name')})"
        if r.get("name") not in CAPABILITY_NAMES:
            found.append(f"{at} · name is not one of CAPABILITY_NAMES")
        if "value" not in r:
            found.append(f"{at} · carries no value")
        day, ver = r.get("measured-on"), r.get("binary-version")
        if r.get("value") != UNMEASURED:
            found += [f"{at} · a measured row carries no {k}" for k, v in (("measured-on", day),
                                                                         ("binary-version", ver)) if v is None]
        if day is not None and not (isinstance(day, str) and DATE_RE.fullmatch(day) and check_date(day)):
            found.append(f"{at} · measured-on {day!r} is not a YYYY-MM-DD date")
        if ver is not None and not (isinstance(ver, str) and VERSION_RE.fullmatch(ver)):
            found.append(f"{at} · binary-version {ver!r} is not two to four dotted integers")
        if (r.get("name"), ver) in seen:
            found.append(f"{at} · a second row for {r.get('name')} at version {ver}")
        seen.add((r.get("name"), ver))
    return found


def check_date(text) -> bool:
    try:
        datetime.date.fromisoformat(text)
    except ValueError:
        return False
    return True


def read_catalogue_default(name):
    """The catalogue's default for key `name`, read from the policy kit beside this one, as `spike.py --check`
    reads its key: the value an unset key, or a repository with no commit, reads."""
    cat = launch.resolve_kit_dir("policy", "catalogue.toml", HERE) / "catalogue.toml"
    rows = tomllib.loads(cat.read_text(encoding="utf-8")).get("key") or []
    return next(r["default"] for r in rows if r.get("name") == name)


def read_default_harnesses() -> list:
    """The catalogue's `runtime.harnesses` default."""
    return list(read_catalogue_default("runtime.harnesses"))


def resolve_install_target(kind, harnesses) -> str:
    """-> the one target the named harnesses declare for `kind`. ValueError naming an unregistered harness,
    or the kind and the harnesses where none or more than one declares it."""
    registered = read_adapter_rows()
    unknown = [h for h in harnesses if h not in registered]
    if unknown:
        raise ValueError(f"runtime.harnesses names {', '.join(unknown)}, unregistered at {POINT}")
    declared = {h: (read_adapter_table(h).get("install") or {}).get(kind) for h in harnesses}
    hits = sorted({t for t in declared.values() if t})
    if len(hits) != 1:
        raise ValueError(f"install kind {kind} is declared by {'none' if not hits else 'more than one'} of the "
                         f"harnesses {', '.join(harnesses)}" + (f": {', '.join(hits)}" if hits else ""))
    return hits[0]


def check_install_targets(root=None) -> tuple[int, list[str]]:
    """-> (values read, refusals) over S8's population under the tool root `root`: the `to`, `path`, `probe`
    and `pattern` values of each `*/kit.toml` and `govkit/entries/*.kit.toml`, and each `adopt-*.sh` default
    of `GOV_SKILL_HOME`. A `to`, `probe` or `pattern` under claude-code's `skill` target is refused, as is any
    other `.claude/` value outside every target claude-code's `[install]` declares; each names file and line."""
    root = pathlib.Path(root) if root else HERE.parent
    targets = read_adapter_table("claude-code").get("install") or {}
    skill = targets.get("skill")
    read, found = 0, []

    def check_target_value(where, key, value):
        if not (value == ".claude" or value.startswith(".claude/")):
            return
        if key in LITERAL_KEYS and skill and (value == skill or value.startswith(skill + "/")):
            found.append(f"{where} · {key} {value} spells a Skill destination as a literal; spell it {{skill_home}}")
        elif not any(value == t or value.startswith(t + "/") for t in targets.values()):
            found.append(f"{where} · {key} {value} sits outside every install target claude-code declares")

    descs = sorted(root.glob("*/kit.toml")) + sorted(root.glob("govkit/entries/*.kit.toml"))
    for path in descs:
        rel = path.relative_to(root.parent).as_posix()
        text = path.read_text(encoding="utf-8")
        scanned = 0
        for n, line in enumerate(text.splitlines(), 1):
            m = KEY_LINE_RE.match(line)
            for value in STRING_RE.findall(m.group(2)) if m else []:
                read += 1
                scanned += value.startswith(".claude")
                check_target_value(f"{rel}:{n}", m.group(1), value)
        # Both ways: the parsed values against the line scan, so a value spelled on a line the scan cannot
        # read (a multi-line array) is a refusal and never a pass.
        parsed = sum(v.startswith(".claude") for v in extract_target_values(tomllib.loads(text)))
        if parsed != scanned:
            found.append(f"{rel} · {parsed} `.claude` value(s) parsed, {scanned} read by line: spell each on its key's line")
    for path in sorted(root.glob("*/adopt-*.sh")):
        rel = path.relative_to(root.parent).as_posix()
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for value in DEFAULT_RE.findall(line):
                read += 1
                check_target_value(f"{rel}:{n}", "GOV_SKILL_HOME default", value)
    return read, found


def extract_target_values(node, key=None) -> list:
    """Every string under a TARGET_KEYS key of a parsed descriptor, at any depth."""
    if isinstance(node, dict):
        return [v for k, sub in node.items() for v in extract_target_values(sub, k if k in TARGET_KEYS else key)]
    if isinstance(node, list):
        return [v for sub in node for v in extract_target_values(sub, key)]
    return [node] if isinstance(node, str) and key else []


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    try:
        if argv[:1] == ["capability"] and len(argv) in (3, 5) and (len(argv) == 3 or argv[3] == "--version"):
            row = read_capability(argv[1], argv[2], argv[4] if len(argv) == 5 else None)
            if row is None:
                print(UNMEASURED)
                return 1
            print(f"{row['value']} · {row['binary-version']} · {row['measured-on']}")
            return 0
        if argv[:1] == ["--read"] and len(argv) in (3, 4):   # TOOL-dWellOiledMachine-79 S3
            row = read_capability(argv[1], argv[2], argv[3] if len(argv) == 4 else None)
            print(UNMEASURED if row is None else row["value"])
            return 0
        if argv[:1] == ["--check"]:
            paths = [pathlib.Path(p) for p in argv[1:]] or [
                HERE / r["table"] for r in read_adapter_rows().values() if isinstance(r.get("table"), str)]
            if not paths:  # an empty population is no pass
                raise ValueError(f"no table to check: no [[adapter]] at {POINT} names one")
            found = [f"harness: {p.as_posix()} · {f}" for p in paths for f in check_capability_rows(p)]
            print("\n".join(found + [f"harness: {len(paths)} table(s), {len(found)} refusal(s)"]))
            return 1 if found else 0
        if argv[:1] == ["install-target"] and len(argv) >= 2:
            print(resolve_install_target(argv[1], argv[2:] or read_default_harnesses()))
            return 0
        if argv[:1] == ["--check-targets"] and len(argv) <= 2:
            read, found = check_install_targets(argv[1] if len(argv) == 2 else None)
            if not read and not found:  # an empty population is no pass
                raise ValueError("no descriptor value was read: the tool root holds no kit descriptor")
            print("\n".join([f"check-targets: {f}" for f in found]
                            + [f"check-targets: {read} value(s) read, {len(found)} refused"]))
            return 1 if found else 0
    except ValueError as exc:
        print(f"harness — refused · {exc}")
        return 1 if argv[:1] == ["install-target"] else 2
    except (LookupError, OSError, tomllib.TOMLDecodeError) as exc:
        print(f"harness — refused · {exc}")
        return 2
    print(__doc__.split("\n\n")[2], file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
