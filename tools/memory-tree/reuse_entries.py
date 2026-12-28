#!/usr/bin/env python3
"""reuse_entries.py — reuse entries: level-3 instruction units beside their dossiers (TOOL-dLinkedLibrary-1).

    python <prefix>/memory-tree/reuse_entries.py check
    python <prefix>/memory-tree/reuse_entries.py propose --name <n> (--feature [<feature>] | --convention)
                     --text "<MUST ...>" --need <phrase>... --anchor <site>... --build <slug> --unit <id>
                     [--decision <id>]
    python <prefix>/memory-tree/reuse_entries.py accept <proposal> [--anchor-absent-ok]
    python <prefix>/memory-tree/reuse_entries.py reject <proposal> --why "<reason>"
    python <prefix>/memory-tree/reuse_entries.py owed <slug>
    python <prefix>/memory-tree/reuse_entries.py --fixture [--plant <case>]

THE ENTRY. A part `<map>/features/<feature>.reuse.toml` or `<map>/features/<feature>.<n>.reuse.toml` beside
the dossier `<feature>.md`, a feature holding several parts keyed to it by the stem before the first dot and
`<n>` a positive integer with no leading zero (TOOL-dLinkedLibrary-38), or
`<map>/conventions/<name>.reuse.toml` for a convention crossing features, `<map>` the memory root's `map`:
one `[[unit]]` row, tag `unit.reuse.<stem>`, level 3, type `directive`, text opening `MUST`, and its
`[unit.reuse]` table of six facts, `tag` (`feature.<name>` on a feature part), `needs`, `anchors`, `date`,
`build` and `decision` (a log row's id, or `none — <why>`).

THE READER, `read_reuse_entries`: every entry with its state, `accepted` for a part on disk, `proposed` for
a proposal record with no disposition, `rejected` for a rejected one. Only an accepted part is an
instruction unit. THE CHECK, `check_reuse_entries`, grades the parts alone; `gen_build_index.py --check`
prints its findings under `build-index VERDICT — reuse entry`.

THE WRITES. `propose` composes the part, runs the playbook kit's `instructions_edit.py propose add` over it
and writes the proposal record under the build, the part in a `toml` fence and the apply command; it writes
nothing under the map, and refuses, exit 2 and nothing written, naming the record where one of the build's
proposal records with no disposition already proposes the part, on any date and under any unit
(TOOL-dLinkedLibrary-74 S14). `accept` runs that apply command through the same tool, whose write
`instructions.edit` admits only with the owner's proof, and marks the record accepted only on its success,
refusing first, exit 2 and the record unmarked, a proposal whose `gov:feature` anchor no scanned line carries
unless `--anchor-absent-ok` is given (TOOL-dLinkedLibrary-64 S2); `reject` marks it rejected and writes no
part. A valued `--feature <feature>` (TOOL-dLinkedLibrary-60) reads the `--name` `<feature>`, `<feature>.<n>` or `<feature>-<n>` as the part `<feature>.<n>`, its record tail
`-reuse-proposal-<feature>-<n>`, and refuses any other name. While the instruction layer lists no reuse
part (§8 F1's ask to dOrderedCharter open), `instructions_edit.py` refuses the part's path as naming no
kit, so `propose` and `accept` print one line naming that ask, write nothing and exit 2 (§8 F8). `owed`
prints the units of a build owing a reuse line under `reuse.propose`.

WHAT IT DOES NOT CHECK: a proposal record's part, which `accept`'s apply command grades; an anchor's site,
which TOOL-dLinkedLibrary-4 joins; `needs`, `scope`, `trigger` and `budget`.
Exit: 0 green, 1 a finding or a refused write (or a fixture case that failed), 2 a usage or read refusal.
"""
from __future__ import annotations

import argparse
import datetime
import json
import pathlib
import re
import shlex
import subprocess
import sys
import tempfile
import tomllib

KIT = pathlib.Path(__file__).resolve().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
import design_lib  # noqa: E402  the kit's one spec section reader
import research_returns  # noqa: E402  the conf read and the fixture's files, commits and git runs
import tree_lib  # noqa: E402  the fence reader and the kit's one policy read

SAY = "reuse-entry"
VERDICT = "build-index VERDICT — reuse entry"
SUFFIX = ".reuse.toml"
FOLDERS = ("features", "conventions")
FACTS = ("tag", "needs", "anchors", "date", "build", "decision")
NONE_RE = re.compile(r"none — \S")
DISPOSITION = "- **Disposition:** "
APPLY = "- **Apply:** "
APPLY_SAID = "apply with: "
POLICY_KEY = "reuse.propose"
POLICY_VALUES = ("new-seam", "every-unit", "owner-asks")
SEAM_FINDING = design_lib.SEAM_FINDING
ASK_F1 = ("the instruction layer lists no reuse part yet: TOOL-dLinkedLibrary-1's ask F1 to dOrderedCharter, "
          "`instructions_edit.py add --manifest <part>`, has not landed")
PROPOSAL_RE = re.compile(r"\d{4}-\d{2}-\d{2}-build-.+-reuse-proposal-.+\.md$")
FENCE_RE = re.compile(r"^```toml\n(.*?)^```", re.M | re.S)
FEATURE_RE = re.compile(r"[a-z0-9][a-z0-9-]*")
ORDINAL_RE = re.compile(r"[1-9][0-9]*")


def read_map_root(root, conf) -> pathlib.Path:
    """The memory root's `map`. ponytail: `.codebase-map.conf`'s MAP_ROOT is not read; read it if a tree
    homes its map elsewhere."""
    return pathlib.Path(root, conf["MEMORY_ROOT"], "map")


def parse_proposal_text(text) -> dict | None:
    """The part a proposal record holds in its `toml` fence, parsed, or None."""
    mo = FENCE_RE.search(text.replace("\r\n", "\n"))
    try:
        return tomllib.loads(mo.group(1)) if mo else None
    except tomllib.TOMLDecodeError:
        return None


def read_disposition(text) -> str:
    """`proposed`, or the word the record's Disposition line opens with."""
    for line in text.replace("\r\n", "\n").split("\n"):
        if line.startswith(DISPOSITION):
            return line[len(DISPOSITION):].split(" ", 1)[0]
    return "proposed"


def read_proposal_records(root, conf) -> list:
    """Every proposal record under the builds folders, sorted."""
    builds = pathlib.Path(root, conf["MEMORY_ROOT"], "builds")
    return sorted(p for p in builds.glob("*/build/*.md") if PROPOSAL_RE.search(p.name))


def read_parts(root, conf) -> list:
    """`(folder, path)` of every part under the map's two folders, sorted."""
    top = read_map_root(root, conf)
    return [(f, p) for f in FOLDERS for p in sorted(top.joinpath(f).glob(f"*{SUFFIX}"))]


def read_reuse_entries(root, conf=None) -> list:
    """S1: every entry as `{path, kind, name, state, unit, reuse}`: each part `accepted`, then each proposal
    record not accepted, `proposed` or `rejected`. A part or record that does not parse is left out."""
    conf = conf or research_returns.read_conf(root)
    out = []
    for folder, path in read_parts(root, conf):
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError):
            continue
        out.append(render_entry(root, path, folder, "accepted", data))
    for path in read_proposal_records(root, conf):
        text = path.read_text(encoding="utf-8")
        state, data = read_disposition(text), parse_proposal_text(text)
        if state != "accepted" and data is not None:
            out.append(render_entry(root, path, None, state, data))
    return out


def render_entry(root, path, folder, state, data) -> dict:
    """One entry of the reader: its unit row, its `reuse` table lifted out of it."""
    unit = dict((data.get("unit") or [{}])[0])
    reuse = unit.pop("reuse", {})
    kind = {"features": "feature", "conventions": "convention"}.get(folder, "proposal")
    name = unit.get("tag", "").removeprefix("unit.reuse.")
    return {"path": path.relative_to(root).as_posix(), "kind": kind, "name": name, "state": state,
            "unit": unit, "reuse": reuse}


def read_decision_ids(root, conf) -> set:
    """Every row id of the decision log and its rotated archives, by the one row regex."""
    from row_grammar import derive_row_re   # noqa: E402  the one row regex, at the call
    rowre, m = derive_row_re(conf), pathlib.Path(root, conf["MEMORY_ROOT"])
    ids = set()
    for path in [m / "DECISIONS.md", *sorted(m.joinpath("archive").glob("DECISIONS.*.md"))]:
        if path.is_file():
            for _n, line in tree_lib.unfenced_lines(path.read_text(encoding="utf-8")):
                mo = rowre.match(line) if line is not None else None
                if mo:
                    ids.add(mo.group(1))
    return ids


def check_reuse_entries(root, conf=None) -> list:
    """S2: one finding per fault, `<part> · <why>`, over every part on disk. A feature part's feature is its
    stem before the first dot (TOOL-dLinkedLibrary-38), the rest an ordinal `ORDINAL_RE` admits."""
    conf = conf or research_returns.read_conf(root)
    findings, ids = [], None
    for folder, path in read_parts(root, conf):
        rel, stem = path.relative_to(root).as_posix(), path.name[:-len(SUFFIX)]
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
            findings.append(f"{rel} · does not parse: {exc}")
            continue
        units = data.get("unit")
        if set(data) != {"unit"} or not isinstance(units, list) or len(units) != 1:
            findings.append(f"{rel} · holds other than one [[unit]]")
            continue
        unit, why = units[0], []
        if unit.get("tag") != f"unit.reuse.{stem}":
            why.append(f"tag {unit.get('tag')!r} is not unit.reuse.{stem}")
        if unit.get("level") != 3:
            why.append(f"level {unit.get('level')!r} is not 3")
        if unit.get("type") != "directive":
            why.append(f"type {unit.get('type')!r} is not directive")
        if not str(unit.get("text", "")).startswith("MUST"):
            why.append("text does not open MUST")
        reuse = unit.get("reuse") if isinstance(unit.get("reuse"), dict) else {}
        missing = [k for k in FACTS if k not in reuse]
        if missing:
            why.append(f"reuse table lacks {', '.join(missing)}")
        if folder == "features":
            feature, dot, n = stem.partition(".")
            if dot and not ORDINAL_RE.fullmatch(n):
                why.append(f"ordinal {n!r} after {feature} is no positive integer with no leading zero")
            if "tag" in reuse and reuse["tag"] != f"feature.{feature}":
                why.append(f"reuse.tag {reuse['tag']!r} is not feature.{feature}")
            if not path.with_name(f"{feature}.md").is_file():
                why.append(f"no dossier {feature}.md beside it")
        if "build" in reuse and not pathlib.Path(root, conf["MEMORY_ROOT"], "builds", str(reuse["build"])).is_dir():
            why.append(f"build {reuse['build']!r} names no build folder")
        decision = str(reuse.get("decision", ""))
        if "decision" in reuse and not NONE_RE.match(decision):
            ids = read_decision_ids(root, conf) if ids is None else ids
            if decision not in ids:
                why.append(f"decision {decision!r} names no row of the log or its archive and is no `none — <why>`")
        findings += [f"{rel} · {w}" for w in why]
    return findings


def read_owed_policy(root) -> str:
    """S4: `reuse.propose` at `root`'s landed revision; its default, said on stderr, where no policy kit
    resolves. A refusal or a value outside the key's set is ValueError."""
    try:
        value = tree_lib.read_policy_value("reuse.propose", root)
    except LookupError as exc:
        print(f"{SAY}: {POLICY_KEY}: no policy kit resolves, so its catalogue default {POLICY_VALUES[0]} holds: "
              f"{exc}", file=sys.stderr)
        return POLICY_VALUES[0]
    if value not in POLICY_VALUES:
        raise ValueError(f"{POLICY_KEY} reads {value!r}, outside {' | '.join(POLICY_VALUES)}")
    return value


def read_spec_units(root, conf, slug) -> dict:
    """`{unit id: its spec's text}` of each spec under the build's `spec/` folder, the id its H1's first word."""
    out = {}
    for path in sorted(pathlib.Path(root, conf["MEMORY_ROOT"], "builds", slug, "spec").glob("*.md")):
        text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
        mo = re.search(r"^# (\S+)", text, re.M)
        if mo:
            out[mo.group(1)] = text
    return out


def read_seam_finding(text) -> bool:
    """True where the spec's Reuse audit, in either heading form, records that no existing seam fits: its `**Outcome:**`
    line, or with none the phrase before the recall terms, as check 12's join reads it (TOOL-dIndexedDesign-4 S6)."""
    return design_lib.read_spec_reuse(text)["outcome"] == SEAM_FINDING


def derive_owed_units(root, slug, value=None, conf=None) -> list:
    """S4: the units of build `slug` owing a reuse line when they close, under `reuse.propose` = `value`
    (read at `root` when None): `new-seam` each unit whose §10 records no existing seam fits, `every-unit`
    every unit of the roster, `owner-asks` none."""
    conf = conf or research_returns.read_conf(root)
    value = value or read_owed_policy(root)
    if value == "owner-asks":
        return []
    units = read_spec_units(root, conf, slug)
    return [u for u, text in units.items() if value == "every-unit" or read_seam_finding(text)]


def run_owed(root, slug) -> tuple:
    """`owed <slug>`: `(lines, exit)`."""
    try:
        value = read_owed_policy(root)
        units = derive_owed_units(root, slug, value)
    except ValueError as exc:
        return [f"{SAY}: refused · {exc}"], 2
    if value == "owner-asks":
        return [f"{POLICY_KEY}: owner-asks — the owner names the features to enter"], 0
    return units + [f"{SAY}: {len(units)} unit(s) of {slug} owe a reuse line under {POLICY_KEY} = {value}"], 0


def run_check(root) -> tuple:
    """`check`: `(lines, exit)`."""
    try:
        findings = check_reuse_entries(root)
    except (ValueError, OSError) as exc:
        return [f"{SAY}: refused · {exc}"], 2
    return findings + [f"{SAY}: {len(findings)} finding(s)"], 1 if findings else 0


def resolve_edit_tool() -> pathlib.Path:
    """The playbook kit's `instructions_edit.py`, found beside this kit; LookupError where none resolves."""
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    return resolve_kit_dir("playbook", "instructions_edit.py", KIT) / "instructions_edit.py"


def run_edit_tool(root, tool, argv) -> tuple:
    """`(exit, output lines)` of `instructions_edit.py <argv>` run at `root`."""
    p = subprocess.run([sys.executable, str(tool), *argv], cwd=str(root), capture_output=True, text=True,
                       encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
    return p.returncode, (p.stdout + p.stderr).strip().splitlines()


def read_ask_refusal(said) -> bool:
    """S3, §8 F8: True where `instructions_edit.py` refused the part's path as a `--manifest` naming no kit,
    the refusal that holds while F1's ask to dOrderedCharter is open."""
    return any("refused · --manifest" in ln and "names no kit" in ln for ln in said)


def derive_part_name(args) -> tuple:
    """S1: `(part, record tail)` of a `propose` call. Bare `--feature` or `--convention`: the `--name`, both.
    Valued `--feature <feature>`: the name `<feature>`, `<feature>.<n>` or `<feature>-<n>`, `<n>` a positive
    integer with no leading zero, read as the part `<feature>.<n>`, its tail `<feature>-<n>` since `REC_TAIL`
    (`check-memory-hygiene.sh#REC_TAIL`, this kit's) admits no dot. ValueError naming the name and the
    feature for any other name, or a feature outside `REC_TAIL`'s characters."""
    feature = args.feature
    if not isinstance(feature, str):
        return args.name, args.name
    mo = re.fullmatch(re.escape(feature) + rf"(?:[.-]({ORDINAL_RE.pattern}))?", args.name)
    if not FEATURE_RE.fullmatch(feature) or not mo:
        raise ValueError(f"--name {args.name} names no part of --feature {feature}: it is {feature}, "
                         f"{feature}.<n> or {feature}-<n>, <n> a positive integer, the feature [a-z0-9][a-z0-9-]*")
    n = mo.group(1)
    return (f"{feature}.{n}", f"{feature}-{n}") if n else (feature, feature)


def render_reuse_part(args, today, part) -> str:
    """The part `propose` composes for the part name `part`: one `[[unit]]` row and its `[unit.reuse]` table,
    its `reuse.tag` the valued `--feature`'s feature where one is given."""
    s = json.dumps
    feature = args.feature if isinstance(args.feature, str) else args.name
    facts = {"tag": f"feature.{feature}" if args.feature else f"convention.{args.name}", "needs": args.need,
             "anchors": args.anchor, "date": today, "build": args.build,
             "decision": args.decision or "none — no decision row made it"}
    unit = {"tag": f"unit.reuse.{part}", "level": 3, "type": "directive", "scope": ["reader.every"],
            "trigger": "always", "budget": "line", "text": args.text, "owner": args.build}
    return ("[[unit]]\n" + "".join(f"{k} = {s(v, ensure_ascii=False)}\n" for k, v in unit.items())
            + "\n[unit.reuse]\n" + "".join(f"{k} = {s(v, ensure_ascii=False)}\n" for k, v in facts.items()))


def render_proposal_record(unit, name, rel, part, command) -> str:
    """The proposal record: its head, as `handoff.py` writes a log head, the part in a fence, the command."""
    return ("**Serves:** log " + unit + "\n"
            + "**Caused-by:** " + unit + "\n\n"
            f"# {unit} — reuse proposal {name}\n\n"
            f"The reuse entry proposed for `{rel}`. Nothing under the map is written until `accept` runs the "
            "apply command below and the owner's proof admits it.\n\n"
            f"```toml\n{part}```\n\n{APPLY}{command}\n")


def run_propose(root, args, tool=None) -> tuple:
    """S3 `propose`: `(lines, exit)`, the proposal record written and nothing under the map; refused while a
    live proposal record of the build proposes the same part (TOOL-dLinkedLibrary-74 S14)."""
    try:
        name, tail = derive_part_name(args)
    except ValueError as exc:
        return [f"{SAY}: refused · {exc} · nothing written"], 2
    conf = research_returns.read_conf(root)
    top = read_map_root(root, conf)
    if not top.is_dir():
        return [f"{SAY}: refused · no map at {top.relative_to(root).as_posix()}, so no entry has a home"], 2
    if not args.text.startswith("MUST"):
        return [f"{SAY}: refused · --text must open MUST"], 2
    build = pathlib.Path(root, conf["MEMORY_ROOT"], "builds", args.build)
    if not build.is_dir():
        return [f"{SAY}: refused · --build {args.build} names no build folder"], 2
    today = datetime.date.today().isoformat()
    part = render_reuse_part(args, today, name)
    rel = (top / ("features" if args.feature else "conventions") / f"{name}{SUFFIX}").relative_to(root).as_posix()
    record = build / "build" / f"{today}-build-{args.unit}-reuse-proposal-{tail}.md"
    if record.exists():
        return [f"{SAY}: refused · {record.relative_to(root).as_posix()} exists"], 2
    title = re.compile(rf"^# .+ — reuse proposal {re.escape(name)}$", re.M)   # as render_proposal_record titles it
    for prior in sorted((build / "build").glob("*.md")):   # TOOL-dLinkedLibrary-74 S14: a live proposal of the part
        text = prior.read_text(encoding="utf-8").replace("\r\n", "\n") if PROPOSAL_RE.search(prior.name) else ""
        if title.search(text) and read_disposition(text) == "proposed":
            return [f"{SAY}: refused · {prior.relative_to(root).as_posix()} proposes part {name} with no "
                    "disposition · nothing written"], 2
    unit = tomllib.loads(part)["unit"][0]
    flags = ["--manifest", rel, "--tag", unit["tag"], "--level", "3", "--type", "directive", "--scope",
             "reader.every", "--trigger", "always", "--budget", "line", "--text", args.text, "--owner", args.build,
             "--build", args.build, "--unit", args.unit, "--mark", "semantic"]
    try:
        rc, said = run_edit_tool(root, tool or resolve_edit_tool(), ["propose", "add", *flags])
    except LookupError as exc:
        return [f"{SAY}: refused · {exc}"], 2
    command = next((ln.split(APPLY_SAID, 1)[1] for ln in said if APPLY_SAID in ln), None)
    if read_ask_refusal(said):
        return [f"{SAY}: refused · {ASK_F1} · nothing written"], 2
    if rc or not command:
        return said + [f"{SAY}: refused · instructions_edit.py propose exited {rc} · nothing written"], rc or 1
    record.parent.mkdir(parents=True, exist_ok=True)
    record.write_bytes(render_proposal_record(args.unit, name, rel, part, command).encode("utf-8"))
    return said + [f"{SAY}: wrote {record.relative_to(root).as_posix()} · part {name}"], 0


def read_proposal(root, rel) -> tuple:
    """`(path, text)` of a proposal record with no disposition; ValueError naming why not."""
    path = pathlib.Path(root, rel)
    if not PROPOSAL_RE.search(path.name) or not path.is_file():
        raise ValueError(f"{rel} is no proposal record")
    text = path.read_bytes().decode("utf-8")
    if read_disposition(text) != "proposed":
        raise ValueError(f"{rel} is already {read_disposition(text)}")
    return path, text


def add_disposition(path, text, line) -> None:
    """The Disposition line added after the record's last line, in its own line ending."""
    eol = "\r\n" if "\r\n" in text else "\n"
    path.write_bytes((text.rstrip("\r\n") + eol + line + eol).encode("utf-8"))


def run_accept(root, rel, tool=None, anchor_absent_ok=False) -> tuple:
    """S3 `accept`: the apply command run through the resolved tool, never the record's own path, and the
    record marked accepted only on its success. Before the command runs, a proposal whose `gov:feature`
    anchor no scanned line carries is refused naming the anchor, unless `anchor_absent_ok`, since accepting
    it reds the annotations leg (TOOL-dLinkedLibrary-64 S2): `annotations.py#derive_unanchored` answers it,
    imported at call time as `annotations.py#check_feature_anchors` imports this module."""
    try:
        path, text = read_proposal(root, rel)
        said = next((ln[len(APPLY):] for ln in text.replace("\r\n", "\n").split("\n") if ln.startswith(APPLY)), "")
        argv = shlex.split(said)
        if len(argv) < 3 or not argv[1].endswith("instructions_edit.py") or argv[2] != "add":
            raise ValueError(f"{rel} holds no `instructions_edit.py add` apply command")
        if not anchor_absent_ok:
            import annotations   # noqa: E402  the kit's anchor scan, this kit's
            gone = sorted(tag for e, tag in annotations.derive_unanchored(root, research_returns.read_conf(root))
                          if e["state"] == "proposed" and pathlib.Path(root, e["path"]).resolve() == path.resolve())
            if gone:
                return [f"{SAY}: refused · anchor not in the tree — accepting it reds the annotations leg until the "
                        f"line is written: {', '.join('gov:feature ' + t for t in gone)} · {rel} unmarked; "
                        "--anchor-absent-ok accepts it anyway"], 2
        rc, out = run_edit_tool(root, tool or resolve_edit_tool(), argv[2:])
    except (ValueError, LookupError, OSError) as exc:
        return [f"{SAY}: refused · {exc}"], 2
    if read_ask_refusal(out):
        return [f"{SAY}: refused · {ASK_F1} · {rel} unmarked, no part written"], 2
    if rc:
        return out + [f"{SAY}: not accepted · the apply command exited {rc} · {rel} unmarked"], rc
    add_disposition(path, text, f"{DISPOSITION}accepted {datetime.date.today().isoformat()}")
    return out + [f"{SAY}: accepted {rel}"], 0


def run_reject(root, rel, why) -> tuple:
    """S3 `reject`: the record marked rejected with the reason; no part is written."""
    if not why.strip():
        return [f"{SAY}: refused · --why is empty"], 2
    try:
        path, text = read_proposal(root, rel)
    except ValueError as exc:
        return [f"{SAY}: refused · {exc}"], 2
    add_disposition(path, text, f"{DISPOSITION}rejected {datetime.date.today().isoformat()} — {why.strip()}")
    return [f"{SAY}: rejected {rel}"], 0


# ------------------------------------------------------------------------------------------ the fixture
FX_BUILD = "tFix"
FX_UNIT = f"TOOL-{FX_BUILD}-1"
FX_FEATURE = "memory/map/features/media-picker"
FX_CONVENTION = "memory/map/conventions/one-reader.reuse.toml"
PLANTS = ("entry", "bad-tag", "no-dossier", "bad-decision", "propose", "accept-unproven", "reject",
          "owed-new-seam", "owed-every-unit", "owed-owner-asks", "seam-call", "feature-parts", "part-ordinal",
          "part-tag", "convention-part", "accept-unanchored", "refile-later-date")
OWED = {"owed-new-seam": "new-seam", "owed-every-unit": "every-unit", "owed-owner-asks": "owner-asks"}
STUB = '''import shlex, sys
argv = sys.argv[1:]
if argv[:2] == ["propose", "add"]:
    m = argv[argv.index("--manifest") + 1]
    print("instructions-edit: proposal · add " + argv[argv.index("--tag") + 1] + " · " + m)
    print("instructions-edit: apply with: python instructions_edit.py " + shlex.join(argv[1:]))
    sys.exit(0)
print("instructions-edit: not proven · instructions.proof = tty-cli shows no owner here, so this stays a proposal "
      "and nothing is written")
sys.exit(1)
'''


def render_fixture_part(name, folder="features", tag=None, decision="TOOL-tFix-1", feature=None) -> str:
    """A fixture part, its tag, decision and `reuse.tag` feature overridable for the plants."""
    facts = f'tag = "{"feature" if folder == "features" else "convention"}.{feature or name}"'
    return (f'[[unit]]\ntag = "{tag or "unit.reuse." + name}"\nlevel = 3\ntype = "directive"\n'
            f'scope = ["reader.every"]\ntrigger = "always"\nbudget = "line"\n'
            f'text = "MUST reuse the {name}."\nowner = "{FX_BUILD}"\n\n[unit.reuse]\n{facts}\n'
            f'needs = ["media selection"]\nanchors = ["gov:feature feature.{name}"]\ndate = "2026-10-26"\n'
            f'build = "{FX_BUILD}"\ndecision = "{decision}"\n')


def render_fixture_spec(unit, n) -> str:
    """The fixture spec of unit `n`: §10 names a seam on its outcome line, spells the finding as prose, or puts it on its
    outcome line (TOOL-dIndexedDesign-4 AC8)."""
    record = f"memory/builds/{FX_BUILD}/build/2026-10-26-build-{unit}-reuse-scout.md"
    finding = {1: f"**Outcome:** seam {record}\n\nNot that {SEAM_FINDING}", 2: SEAM_FINDING,
               3: f"**Outcome:** {SEAM_FINDING} {record}\n\nThe rest"}[n]
    return (f"# {unit} — a fixture unit\n\n**Status:** DEFERRED · rev-1 · 2026-10-26\n\n## 2. Scope\n\n"
            f"- **S1** — {SEAM_FINDING} is said here, outside §10.\n\n## 10. Reuse audit\n\n{finding}.\n")


def write_reuse_fixture(top, plant) -> pathlib.Path:
    """The plant's tree under `top`: the conf, a one-row log, the build `tFix` of three specs, the
    media-picker dossier and part, a convention part, and the plant's own files."""
    root = pathlib.Path(top, "repo")
    yesterday = (datetime.date.today() - datetime.timedelta(days=1)).isoformat()
    refiled = f"memory/builds/{FX_BUILD}/build/{yesterday}-build-TOOL-{FX_BUILD}-2-reuse-proposal-alpha-1.md"
    files = {
        ".memory-tree.conf": 'MEMORY_ROOT=memory\nDISCIPLINES="tooling"\nFAMILIES="tooling:TOOL"\n',
        "memory/DECISIONS.md": "# decisions\n\n## TOOL\n\n- TOOL-tFix-1 — the fixture's one row\n",
        f"{FX_FEATURE}.md": "# media-picker\n",
        f"{FX_FEATURE}{SUFFIX}": render_fixture_part("media-picker"),
        FX_CONVENTION: render_fixture_part("one-reader", "conventions"),
        **{f"memory/builds/{FX_BUILD}/spec/2026-10-26-spec-TOOL-{FX_BUILD}-{n}.md":
           render_fixture_spec(f"TOOL-{FX_BUILD}-{n}", n) for n in (1, 2, 3)},
        "stub/instructions_edit.py": STUB,
    }
    plants = {
        "entry": {f"memory/builds/{FX_BUILD}/build/2026-10-26-build-{FX_UNIT}-reuse-proposal-uploader.md":
                  render_proposal_record(FX_UNIT, "uploader", "memory/map/features/uploader.reuse.toml",
                                         render_fixture_part("uploader"), "python x/instructions_edit.py add")},
        "bad-tag": {"memory/map/conventions/two-readers.reuse.toml":
                    render_fixture_part("two-readers", "conventions", tag="unit.reuse.one-reader")},
        "no-dossier": {f"memory/map/features/uploader{SUFFIX}": render_fixture_part("uploader")},
        "bad-decision": {FX_CONVENTION: render_fixture_part("one-reader", "conventions", decision="TOOL-tFix-9")},
        "seam-call": {"memory/map/features/alpha.md": "# alpha\n"},
        "feature-parts": {"memory/map/features/alpha.md": "# alpha\n",
                          **{f"memory/map/features/{s}{SUFFIX}": render_fixture_part(s, feature="alpha")
                             for s in ("alpha", "alpha.1", "alpha.2")}},
        "part-ordinal": {"memory/map/features/alpha.md": "# alpha\n",
                         **{f"memory/map/features/{s}{SUFFIX}": render_fixture_part(s, feature="alpha")
                            for s in ("alpha.01", "alpha.x")}},
        "part-tag": {"memory/map/features/alpha.md": "# alpha\n",
                     f"memory/map/features/alpha.1{SUFFIX}": render_fixture_part("alpha.1")},
        "accept-unanchored": {"src/carried.py": "# gov" + ":feature feature.carried\nx = 1\n",
                              "stub/admit_edit.py": 'print("instructions-edit: admitted")\n'},
        "refile-later-date": {"memory/map/features/alpha.md": "# alpha\n", refiled: render_proposal_record(
            f"TOOL-{FX_BUILD}-2", "alpha.1", f"memory/map/features/alpha.1{SUFFIX}",
            render_fixture_part("alpha.1", feature="alpha"), "python x/instructions_edit.py add")},
    }
    if plant in OWED:
        files[".governance/policy.toml"] = f'[reuse]\npropose = "{OWED[plant]}"\n'
    research_returns.write_files(root, {**files, **plants.get(plant, {})})
    return root


def read_map_files(root) -> dict:
    """`{rel: bytes}` of every file under the fixture's map."""
    top = pathlib.Path(root, "memory/map")
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(top.rglob("*")) if p.is_file()}


def check_write_plant(root, plant) -> tuple:
    """AC3: `propose` writes the record and nothing under the map; `accept` refused by the stub marks nothing
    and writes no part; `reject` marks the record rejected and writes no part."""
    stub = pathlib.Path(root, "stub/instructions_edit.py")
    before = read_map_files(root)
    args = argparse.Namespace(name="uploader", feature=True, convention=False, text="MUST reuse the uploader.",
                              need=["file upload"], anchor=["gov:feature feature.uploader"], build=FX_BUILD,
                              unit=FX_UNIT, decision=None)
    lines, rc = run_propose(root, args, stub)
    records = read_proposal_records(root, research_returns.read_conf(root))
    ok = rc == 0 and len(records) == 1 and read_map_files(root) == before
    if not records:
        return lines, False
    rel, text = records[0].relative_to(root).as_posix(), records[0].read_text(encoding="utf-8")
    ok &= parse_proposal_text(text) is not None and APPLY in text and "**Caused-by:** " + FX_UNIT in text
    if plant == "accept-unproven":   # the anchor guard passed over, as `accept-unanchored` grades it
        more, rc = run_accept(root, rel, stub, anchor_absent_ok=True)
        ok &= rc == 1 and DISPOSITION not in records[0].read_text(encoding="utf-8")
    elif plant == "reject":
        more, rc = run_reject(root, rel, "the fixture declines it")
        ok &= rc == 0 and f"{DISPOSITION}rejected " in records[0].read_text(encoding="utf-8")
        ok &= [e["state"] for e in read_reuse_entries(root) if e["kind"] == "proposal"] == ["rejected"]
    else:
        more = []
    ok &= read_map_files(root) == before
    return lines + more, ok


def check_anchor_plant(root) -> tuple:
    """TOOL-dLinkedLibrary-64 AC2: in a committed tree whose `src/carried.py` carries the anchor of the proposal
    `carried` and no line that of `uploader`, `accept` over `uploader` exits 2 printing `anchor not in the
    tree`, the record unmarked; over `carried` it accepts; and with `--anchor-absent-ok` `uploader` accepts.
    The apply command runs through a stub that admits it."""
    stub, admit = pathlib.Path(root, "stub/instructions_edit.py"), pathlib.Path(root, "stub/admit_edit.py")
    recs, lines = {}, []
    for name in ("uploader", "carried"):
        args = argparse.Namespace(name=name, feature=True, convention=False, text=f"MUST reuse the {name}.",
                                  need=["file upload"], anchor=[f"gov:feature feature.{name}"], build=FX_BUILD,
                                  unit=FX_UNIT, decision=None)
        said, rc = run_propose(root, args, stub)
        lines += said
        recs[name] = next((p for p in read_proposal_records(root, research_returns.read_conf(root))
                           if p.name.endswith(f"-reuse-proposal-{name}.md")), None)
        if rc or recs[name] is None:
            return lines, False
    rel = {n: p.relative_to(root).as_posix() for n, p in recs.items()}
    said, rc = run_accept(root, rel["uploader"], admit)
    lines += said
    ok = (rc == 2 and "anchor not in the tree" in said[-1]
          and DISPOSITION not in recs["uploader"].read_text(encoding="utf-8"))
    said, rc = run_accept(root, rel["carried"], admit)
    lines += said
    ok &= rc == 0 and f"{DISPOSITION}accepted " in recs["carried"].read_text(encoding="utf-8")
    said, rc = run_accept(root, rel["uploader"], admit, anchor_absent_ok=True)
    lines += said
    ok &= rc == 0 and f"{DISPOSITION}accepted " in recs["uploader"].read_text(encoding="utf-8")
    return lines, ok


def check_seam_plant(root) -> tuple:
    """TOOL-dLinkedLibrary-60 AC1 to AC3: unit 19's call as spelled, parsed by `build_parser`, files the part
    `alpha.1` under the record tail `alpha-1`; `--name beta-1` is refused naming both; the call again, then
    `--name alpha.1`, each refused naming the one record; nothing is written under the map. Then
    (TOOL-dLinkedLibrary-38 S2) the fenced part, written to `alpha.1.reuse.toml` as `accept`'s apply command
    would, checks with no finding."""
    stub, before = pathlib.Path(root, "stub/instructions_edit.py"), read_map_files(root)
    call = ["propose", "--feature", "alpha", "--name", "alpha-1", "--text", "MUST reuse x", "--need", "y",
            "--anchor", "gov:feature alpha", "--build", FX_BUILD, "--unit", FX_UNIT]

    def run_call(name) -> tuple:
        argv = call[:4] + [name] + call[5:]
        try:
            args = build_parser().parse_args(argv)
        except SystemExit:
            return [f"{SAY}: fixture seam-call · {shlex.join(argv)} does not parse"], 2
        return run_propose(root, args, stub)

    lines, rc = run_call("alpha-1")
    records = read_proposal_records(root, research_returns.read_conf(root))
    if rc or len(records) != 1:
        return lines, False
    rel, text = records[0].relative_to(root).as_posix(), records[0].read_text(encoding="utf-8")
    unit = (parse_proposal_text(text) or {"unit": [{}]})["unit"][0]
    ok = (rel.endswith(f"-build-{FX_UNIT}-reuse-proposal-alpha-1.md")
          and "memory/map/features/alpha.1.reuse.toml" in text and unit.get("tag") == "unit.reuse.alpha.1"
          and unit.get("reuse", {}).get("tag") == "feature.alpha")
    held = records[0].read_bytes()
    for name, want in (("beta-1", ("beta-1", "alpha")), ("alpha-1", (rel,)), ("alpha.1", (rel,))):
        said, rc = run_call(name)
        lines += said
        ok &= rc == 2 and all(w in said[-1] for w in want)
    ok &= read_proposal_records(root, research_returns.read_conf(root)) == records
    ok &= records[0].read_bytes() == held and read_map_files(root) == before
    pathlib.Path(root, f"memory/map/features/alpha.1{SUFFIX}").write_bytes(
        FENCE_RE.search(text.replace("\r\n", "\n")).group(1).encode("utf-8"))
    said, rc = run_check(root)
    return lines + said, ok and rc == 0


def check_refile_plant(root) -> tuple:
    """TOOL-dLinkedLibrary-74 AC10: a live proposal of the part `alpha.1`, dated the day before and filed under
    `TOOL-tFix-2`, makes `propose` of `alpha.1` exit 2 naming it and writing nothing; with a Disposition line
    appended to it, the same call writes its record."""
    stub, before = pathlib.Path(root, "stub/instructions_edit.py"), read_map_files(root)
    args = argparse.Namespace(name="alpha.1", feature="alpha", convention=False, text="MUST reuse alpha.",
                              need=["y"], anchor=["gov:feature alpha"], build=FX_BUILD, unit=FX_UNIT, decision=None)
    held = read_proposal_records(root, research_returns.read_conf(root))
    if len(held) != 1:
        return [f"{SAY}: fixture refile-later-date · {len(held)} earlier records, not 1"], False
    rel, text = held[0].relative_to(root).as_posix(), held[0].read_text(encoding="utf-8")
    lines, rc = run_propose(root, args, stub)
    ok = (rc == 2 and rel in lines[-1] and read_proposal_records(root, research_returns.read_conf(root)) == held
          and held[0].read_text(encoding="utf-8") == text)
    add_disposition(held[0], text, f"{DISPOSITION}rejected {datetime.date.today().isoformat()} — refiled")
    said, rc = run_propose(root, args, stub)
    ok &= rc == 0 and len(read_proposal_records(root, research_returns.read_conf(root))) == 2
    return lines + said, ok and read_map_files(root) == before


def check_owed_plant(root, plant) -> tuple:
    """AC4: `owed tFix` under the plant's committed value prints two units, all three, or the owner-asks line;
    under `owed-new-seam` the key unset first, which reads `new-seam`."""
    want = {"owed-new-seam": [f"TOOL-{FX_BUILD}-{n}" for n in (2, 3)], "owed-every-unit": [f"TOOL-{FX_BUILD}-{n}" for n in (1, 2, 3)],
            "owed-owner-asks": [f"{POLICY_KEY}: owner-asks — the owner names the features to enter"]}[plant]
    lines, ok = [], True
    if plant == "owed-new-seam":
        policy = pathlib.Path(root, ".governance/policy.toml")
        held = policy.read_bytes()
        policy.write_bytes(b"# no key set\n")
        research_returns.write_commit(root, "the key unset")
        got, rc = run_owed(root, FX_BUILD)
        lines += ["unset:", *got]
        ok &= rc == 0 and got[:-1] == want
        policy.write_bytes(held)
        research_returns.write_commit(root, "the key set")
    got, rc = run_owed(root, FX_BUILD)
    ok &= rc == 0 and (got if plant == "owed-owner-asks" else got[:-1]) == want
    return lines + got, ok


def run_hygiene_three(script, root) -> str:
    """The output of `<script> --only 3`, hygiene check 3, run over `root`."""
    bash, _tried, refusal = tree_lib.scan_bash()
    if not bash:
        raise ValueError(refusal)
    p = subprocess.run([bash, pathlib.Path(script).as_posix(), "--only", "3"], cwd=str(root), capture_output=True,
                       text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=600)
    return p.stdout + p.stderr


def check_convention_part(top) -> tuple:
    """AC9 (TOOL-dLinkedLibrary-52 S18): a scratch clone tracks a `conventions/x.reuse.toml` part under a map
    at `memory/map`; hygiene check 3 is silent over it, and a copy of this kit whose check 3 lacks
    `D:conventions` names the part, so the staged probe can fail."""
    import shutil
    root = pathlib.Path(top, "repo")
    research_returns.write_files(root, {
        ".memory-tree.conf": 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\n', ".codebase-map.conf": "MAP_ROOT=memory/map\n",
        "memory/DECISIONS.md": "# decisions\n", "memory/map/conventions/x.reuse.toml": render_fixture_part("x", "conventions")})
    for args in (("init", "-q", "--template="), ("symbolic-ref", "HEAD", "refs/heads/main")):
        research_returns.run_git(root, *args)
    research_returns.write_commit(root, "a convention part")
    kit = pathlib.Path(top, "kit", KIT.name)
    shutil.copytree(KIT, kit, ignore=shutil.ignore_patterns("__pycache__"))
    staged = kit / "check-memory-hygiene.sh"
    text = staged.read_bytes().decode("utf-8")
    cut = text.replace("|D:conventions) ;;", ") ;;")
    staged.write_bytes(cut.encode("utf-8"))
    part = "memory/map/conventions"
    said_with = run_hygiene_three(KIT / "check-memory-hygiene.sh", root)
    said_without = run_hygiene_three(staged, root)
    lines = [f"{SAY}: fixture convention-part · with D:conventions · {'silent' if part not in said_with else 'named'}",
             f"{SAY}: fixture convention-part · without · {'named' if part in said_without else 'silent'}"]
    ok = cut != text and part not in said_with and "unexpected entries" in said_without and part in said_without
    return lines + ([] if ok else [said_with[-600:], said_without[-600:]]), ok


def run_fixture(plant) -> tuple:
    """`--fixture [--plant <case>]`: the case's tree under the system temp directory, its case run, then one
    `PASS` or `FAIL` line. -> `(lines, exit)`."""
    if plant is not None and plant not in PLANTS:
        return [f"{SAY}: refused · no plant {plant!r}: the plants are {', '.join(PLANTS)}"], 2
    label = plant or "none"
    from deviation_join import remove_tree, set_fixture_env   # noqa: E402  the kit's fixture helpers
    top = pathlib.Path(tempfile.mkdtemp(prefix="re-"))
    try:
        with set_fixture_env():
            root = write_reuse_fixture(top, plant) if plant != "convention-part" else None
            if plant in OWED or plant == "accept-unanchored":   # a tree git tracks, for the policy or the anchor scan
                for args in (("init", "-q", "--template="), ("symbolic-ref", "HEAD", "refs/heads/main")):
                    research_returns.run_git(root, *args)
                research_returns.write_commit(root, "reuse-entries fixture")
            if plant == "convention-part":
                lines, ok = check_convention_part(top)
            elif plant in OWED:
                lines, ok = check_owed_plant(root, plant)
            elif plant == "accept-unanchored":
                lines, ok = check_anchor_plant(root)
            elif plant in ("propose", "accept-unproven", "reject"):
                lines, ok = check_write_plant(root, plant)
            elif plant == "seam-call":
                lines, ok = check_seam_plant(root)
            elif plant == "refile-later-date":
                lines, ok = check_refile_plant(root)
            elif plant == "entry":
                entries = read_reuse_entries(root)
                lines = [f"{SAY}: fixture entry · {e['path']} · {e['state']} · {sorted(e['reuse'])}" for e in entries]
                ok = ([e["state"] for e in entries] == ["accepted", "accepted", "proposed"]
                      and all(sorted(e["reuse"]) == sorted(FACTS) for e in entries))
            else:
                lines, rc = run_check(root)
                want = {"bad-tag": ["is not unit.reuse.two-readers"], "no-dossier": ["no dossier uploader.md"],
                        "bad-decision": ["decision 'TOOL-tFix-9' names no row"],
                        "part-ordinal": [f"alpha.01{SUFFIX} · ordinal '01'", f"alpha.x{SUFFIX} · ordinal 'x'"],
                        "part-tag": [f"alpha.1{SUFFIX} · reuse.tag 'feature.alpha.1' is not feature.alpha"]}.get(plant)
                ok = rc == 0 if want is None else (rc == 1 and len(lines) == len(want) + 1
                                                   and all(w in ln for w, ln in zip(want, lines)))
    except (ValueError, OSError) as exc:
        return [f"{SAY}: fixture {label} could not be built: {exc}"], 2
    finally:
        remove_tree(top)
    return lines + [f"{SAY}: fixture {label} · {'PASS' if ok else 'FAIL'}"], 0 if ok else 1


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="reuse_entries.py", allow_abbrev=False)
    sub = ap.add_subparsers(dest="verb", required=True)
    sub.add_parser("check")
    p = sub.add_parser("propose", allow_abbrev=False)
    p.add_argument("--name", required=True)
    where = p.add_mutually_exclusive_group(required=True)
    where.add_argument("--feature", nargs="?", const=True, default=False)
    where.add_argument("--convention", action="store_true")
    p.add_argument("--text", required=True)
    p.add_argument("--need", action="append", required=True)
    p.add_argument("--anchor", action="append", required=True)
    p.add_argument("--build", required=True)
    p.add_argument("--unit", required=True)
    p.add_argument("--decision")
    p = sub.add_parser("accept", allow_abbrev=False)
    p.add_argument("proposal")
    p.add_argument("--anchor-absent-ok", action="store_true")
    p = sub.add_parser("reject", allow_abbrev=False)
    p.add_argument("proposal")
    p.add_argument("--why", required=True)
    sub.add_parser("owed").add_argument("slug")
    return ap


def main(argv) -> int:
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    if argv[:1] == ["--fixture"]:
        if argv == ["--fixture"] or (len(argv) == 3 and argv[1] == "--plant"):
            lines, rc = run_fixture(argv[2] if len(argv) == 3 else None)
        else:
            print(__doc__.split("\n\n")[1], file=sys.stderr)
            return 2
    else:
        args = build_parser().parse_args(argv)
        root = pathlib.Path(research_returns.run_git(".", "rev-parse", "--show-toplevel").stdout.strip() or ".")
        if args.verb == "check":
            lines, rc = run_check(root)
        elif args.verb == "propose":
            lines, rc = run_propose(root, args)
        elif args.verb == "accept":
            lines, rc = run_accept(root, args.proposal, anchor_absent_ok=args.anchor_absent_ok)
        elif args.verb == "reject":
            lines, rc = run_reject(root, args.proposal, args.why)
        else:
            lines, rc = run_owed(root, args.slug)
    for line in lines:
        print(line)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
