#!/usr/bin/env python3
"""house_index.py — the house index a reuse scout reads before it searches (TOOL-dLinkedLibrary-2).

    python <kit>/house_index.py [--host <tree>]... [--out <path>]
    python <kit>/house_index.py --slot <slug> <unit> --role <role>
    python <kit>/house_index.py --graded-scouts <slug>
    python <kit>/house_index.py --bench <cases> --src-root <dir> --out <dir> [--only <ids>]
    python <kit>/house_index.py --fixture --plant <sections|ranked|slot|bench>

THE INDEX (S2 to S4), `render_house_index`, ported from aScoutedSeam's M1c `render_house_index`: one markdown
document per tree, deterministic and run by no agent, opening `# House index`, its `**Index:** <sha8>` line (the
tree's HEAD) and `## Steps`, the sketch, census, search and return steps (S3), then one `### <section>` per source: shared
libraries, canonical copies, symbols and callers, gate legs, bug classes, dossier seams, reuse entries and the
conf listings. A section whose source is absent prints `### <section>: absent — <why>`, so an empty index never
reads as a house with no conventions. Symbols rank by `map_lib.fan_in` at or above the seam threshold, up to
CALLERS_MAX of them with three caller files each from the playbook kit's `gov_code.py callers`; dossier seams and
reuse entries rank by the memory-tree kit's `record_origin.py --of`, `reconstructed` last, then by fan-in. The
document stays under HOUSE_INDEX_MAX_BYTES: past it, the largest section cuts its lowest-ranked line first, again
and again, and each cut section ends `… <n> more`. `--host <tree>` adds a second document for a host tree.

THE SLOT (S7), `--slot <slug> <unit> --role <role>`: the `task:reuse` block from the newest scout record
`gen_build_index.py --reuse-scouts <slug>` names `<unit>` in, `matched`, `searched` or `not searched`. Under
`reuse.delivery` (S9, `read_policy_value`) `rendered` it prints for every role but `gov-reuse-scout`; under
`on-demand` only for a role whose `reads` names `field.task.reuse`, and nothing otherwise. A record's index is
stale where a file under the map's dossier and entry homes or its symbols changed since its `**Index:**` sha.

THE GRADE (TOOL-dLinkedLibrary-116 S1, S2), `derive_scout_grade`: one record's state, `matched`, `searched`,
`stale` or `not-searched`, which the slot renders and `--graded-scouts <slug>` prints as one
`<record> TAB <ids> TAB <state> TAB <why>` row per row of the reader, in its order. The unattended kit's
`reuse-probed` item counts `matched`, `searched` and `stale`; the slot prints `stale` as not searched.

THE BENCH TREES (S10), `--bench`: every case's `slug`, `short` and `repo` is checked as one plain path segment
and every clone the cases name under `--src-root` before any tree is built, then each case's tree is cloned at
its `sha` through a transient ref (aScoutedSeam's `build_tree`, ported) and `<out>/<short>/house-index.md`
written. A build folder is removed only where `check_inside` finds it under the tree's `memory/builds`.

Sibling kits are found by the inline `resolve_kit_dir` below and run as processes; none is imported.
Exit: 0 an answer · 1 a fixture that failed · 2 a refusal naming it: no policy reader, no scout-record reader,
a bench case field that is no plain path segment, a missing clone, a build folder outside its tree, a usage.
WHAT IT DOES NOT CHECK: that a listed seam fits a request, which the scout judges; that a scout record's lines
are true; a bench case's ground truth, which the scorer grades.
"""
from __future__ import annotations

import concurrent.futures
import contextlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

KIT = Path(os.path.abspath(__file__)).parent
sys.path.insert(0, str(KIT))
import map_lib as m  # noqa: E402

# >>> remove_tree_py — canonical copy: owned_scratch.py in gov's lib dir (byte-identical; gated)
# A TREE REMOVAL THAT NEVER SWALLOWS A READ-ONLY FILE (TOOL-dQuietDisk-9 S1). git writes its objects
# read-only, and on Windows an unlink of one raises, so `rmtree(..., ignore_errors=True)` left every
# fixture repository's objects in the temp folder. The hook clears the bit on the failing path and
# retries it once; a removal that still fails raises nothing and answers False, as `ignore_errors` did.
def remove_tree(path) -> bool:
    """`path` removed, read-only files included; True when it is gone. Never raises."""
    def set_writable(func, failed, _exc):
        try:
            os.chmod(failed, 0o700)
            func(failed)
        except OSError:
            pass
    try:
        shutil.rmtree(path, onexc=set_writable)
    except OSError:
        pass
    return not os.path.lexists(path)


@contextlib.contextmanager
def build_scratch_dir(prefix=None):
    """A fresh `tempfile.mkdtemp` directory for the `with` block, removed by `remove_tree` on exit."""
    made = tempfile.mkdtemp(prefix=prefix)
    try:
        yield made
    finally:
        remove_tree(made)
# <<< remove_tree_py

#: The whole document's ceiling: the M1c trial's largest index (33 KB) rounded to 34 KiB (S4, PINNED).
HOUSE_INDEX_MAX_BYTES = 34816
#: The symbols given caller files, so one index makes at most this many `gov_code.py callers` calls.
CALLERS_MAX = 45
#: The slot's `matched` lines' ceiling, 2 KiB (TOOL-dLinkedLibrary-52 S45, PINNED).
SLOT_MAX_BYTES = 2048
SCOUT_ROLE = "gov-reuse-scout"
DELIVERY_KEY = "reuse.delivery"
SECTIONS = ("Shared libraries", "Canonical copies", "Symbols and callers", "Gate legs", "Bug classes",
            "Dossier seams", "Reuse entries", "Conf listings")
GENERIC_NAMES = {"main", "run", "check", "read", "write", "load", "parse", "render", "default", "test", "init",
                 "key", "keys", "value", "values", "name", "path", "data", "props", "type", "fields", "config"}
STEPS = """## Steps

1. Sketch. Before any search, list the 6 to 15 components a builder would write for the request: each
   function, constant, field, file, test, fixture, wiring or registration, config read, launcher call,
   status or vocabulary decision, I/O format and UI element. Most reinvention happens in this plumbing.
2. Census. Where the request builds an instance of a kind that has siblings (a check, hook, CLI verb, conf
   key, test, section), open at least five siblings and tabulate how they set each shared choice, one
   `<choice>: <majority> (<n> of <m>)` line each. The majority binds; name the outliers not to imitate.
3. Search every sketched component, not only the headline need: start from the entries below, then search
   by concept across every file type, and run the bug-class CLI for the paths you expect to touch. A gate
   leg that bans an idiom names the helper the build must call.
4. Return. Eight sections in this order, one line per item, a section with nothing to say holding `none`:
   `## Needs`: `- <need>`, 3 to 10 of them.
   `## Sketch`: `- c<n> — <component>`, step 1's components.
   `## Anchors`: `- <named thing> — <path>[ :: <symbol>]`, each thing the request names, at its path in this
   tree. Read a thing named as a tag through the memory-tree kit's `design_lib.py --bundle <tag>`,
   given ten minutes: a clone holding no tag index builds it inside the first call. Where that does not
   answer, give the path alone and say so in `evidence`.
   `## Census`: step 2's lines, its outliers in `evidence`.
   `## Matches`: at most 12, MUSTs first and at most 5 of them.
   `- MUST <path> :: <symbol> — <how> · duplicates c<n>[; not <stale copy>]`: an implementation that exists,
   `<symbol>` spelled in `<path>`, which building sketch line c<n> would write a second time.
   `- SHOULD <path> :: <symbol> — <how>[; not <stale copy>]`: an existing seam that serves a need, where
   building beside it would copy no sketched component.
   `## Unmet`: `- <need> — searched <what>`, each need no match serves.
   `## Bug classes`: `none`.
   `## Establishes`: `- seam-<n> · seam · <path> :: <symbol>`, one per match, n its place under `## Matches`.
"""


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


def run_git(root, *args) -> tuple:
    """`(exit, stdout)` of `git -C <root> <args>`, never raising."""
    p = subprocess.run(["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", errors="replace",
                       stdin=subprocess.DEVNULL)
    return p.returncode, p.stdout


def read_tree_sha(root) -> str:
    """The tree's HEAD as 8 hex digits, `-` where it has no commit."""
    rc, out = run_git(root, "rev-parse", "--short=8", "HEAD")
    return out.strip()[:8] if rc == 0 and out.strip() else "-"


def read_head_comment(path) -> str:
    """The first comment or docstring line of a file longer than 12 characters, for its one-line description."""
    try:
        for line in Path(path).read_text(encoding="utf-8", errors="replace").splitlines()[:25]:
            s = line.strip().lstrip("#/*\"' ").strip()
            if len(s) > 12 and not s.startswith(("!", "usr/bin", "-*-")):
                return s[:140]
    except OSError:
        return ""
    return ""


def run_kit(home, script, args, root, timeout=None) -> subprocess.CompletedProcess:
    """`<sys.executable> <kit>/<script> <args>` run in `root`, the sibling kit found by `resolve_kit_dir`;
    LookupError where none resolves."""
    kit = resolve_kit_dir(home, script, KIT)
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    return subprocess.run([sys.executable, str(kit / script), *args], cwd=str(root), env=env, capture_output=True,
                          encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=timeout)


def read_policy_value(key, root, many=False):
    """`key` as `policy.py get <key> --explain` answers it in `root` (S9, PLAY-dOrderedCharter-7 section 4 "The
    policy reads"): the policy kit found by the inline resolver and run as a process. LookupError where no
    policy kit resolves; ValueError, the reader's last stderr line in it, where it refuses. Under `many`, a list
    key's members, `get`'s stdout lines, zero or more (TOOL-dLinkedLibrary-52 S44, its section 8 F9); else
    exactly one token."""
    p = run_kit("policy", "policy.py", ["get", key, "--explain"], root)
    said = p.stdout.split()
    if p.returncode != 0 or (not many and len(said) != 1):
        why = [ln for ln in p.stderr.splitlines() if ln.strip()]
        raise ValueError(f"{key} did not read: {why[-1] if why else f'exit {p.returncode}'}")
    return [ln.strip() for ln in p.stdout.splitlines() if ln.strip()] if many else said[0]


def read_origin_ranks(root, paths) -> tuple:
    """`({path: rank}, note)` from one `record_origin.py --of` call over `paths`; every rank 0 and a note naming
    why where the reader does not resolve or refuses."""
    if not paths:
        return {}, ""
    try:
        p = run_kit("memory-tree", "record_origin.py", ["--of", *paths], root)
    except LookupError as exc:
        return {}, f"origin: unranked — {exc}"
    if p.returncode != 0:
        why = (p.stdout + p.stderr).strip().splitlines()
        return {}, f"origin: unranked — {why[-1] if why else f'exit {p.returncode}'}"
    ranks = {}
    for line in p.stdout.splitlines():
        parts = line.split("\t")
        if len(parts) == 3 and parts[2].isdigit():
            ranks[parts[0]] = int(parts[2])
    return ranks, ""


def read_callers(root, names) -> tuple:
    """`({target: [file, ...]}, note)`, up to three caller files per `<path>::<name>` target from
    `gov_code.py callers`, the calls run eight at a time; an empty map and a note where no playbook kit
    resolves."""
    try:
        resolve_kit_dir("playbook", "gov_code.py", KIT)
    except LookupError as exc:
        return {}, f"callers: absent — {exc}"

    def read_one(name):
        try:
            p = run_kit("playbook", "gov_code.py", ["callers", name], root, timeout=120)
        except (subprocess.TimeoutExpired, OSError):
            return name, []
        files = []
        for line in p.stdout.splitlines():
            if line.startswith("calls — ") and "::" in line:
                f = line[len("calls — "):].split("::", 1)[0]
                if f not in files:
                    files.append(f)
        return name, files[:3]

    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        return dict(pool.map(read_one, names)), ""


def read_shared_libraries(root) -> tuple:
    _rc, out = run_git(root, "ls-files")
    libs = sorted(p for p in out.splitlines() if re.fullmatch(r"(?:[^/]+/)?lib/[^/]+", p))
    if not libs:
        return [], "no tracked file sits in a `lib` directory at the root or one level below it"
    return [f"- `{p}` — {read_head_comment(root / p)}" for p in libs], ""


def read_canonical_copies(root) -> tuple:
    marks = {}
    _rc, out = run_git(root, "grep", "-n", "-o", "-E", "# >>> [A-Za-z_][A-Za-z0-9_-]*")
    for line in out.splitlines():
        path, _, rest = line.partition(":")
        marks.setdefault(rest.split("# >>> ", 1)[-1], set()).add(path)
    if not marks:
        return [], "no tracked file carries a `# >>> <name>` marker"
    ranked = sorted(marks.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    return [f"- `{n}` — {len(ps)} install site(s), e.g. `{sorted(ps)[0]}`" for n, ps in ranked], ""


def read_symbol_lines(root, corpus, ref_index) -> tuple:
    if not corpus.has_symbols:
        return [], f"no {m.CONF_NAME} map holds generated/symbols.json"
    ranked = []
    for name, cand in corpus.candidates.items():
        if "symbol" in cand.sources and cand.files and len(name) > 4 and name not in GENERIC_NAMES:
            fan = m.fan_in(ref_index, name, cand.files)
            if fan >= corpus.threshold:
                ranked.append((-fan, name, cand))
    if not ranked:
        return [], f"no symbol reaches the seam threshold, fan-in {corpus.threshold}"
    ranked.sort()
    callers, note = read_callers(root, [f"{c.files[0]}::{name}" for _f, name, c in ranked[:CALLERS_MAX]])
    lines = [note] if note else []
    for fan, name, cand in ranked:
        by = callers.get(f"{cand.files[0]}::{name}")
        lines.append(f"- `{name}` ({cand.kind}) — `{cand.files[0]}` · fan-in {-fan}"
                     + (" · callers " + ", ".join(f"`{f}`" for f in by) if by else ""))
    return lines, ""


def read_gate_legs(root) -> tuple:
    """The leg names `gotchas.py --leg-names` prints, the memory-tree kit's one manifest read run as a process
    (TOOL-dLinkedLibrary-52 S42): no reader of its own here. Absent, with why, where that kit does not resolve,
    the verb refuses, or it names no leg."""
    try:
        p = run_kit("memory-tree", "gotchas.py", ["--leg-names"], root)
    except LookupError as exc:
        return [], f"no leg-name reader: {exc}"
    said = [ln.strip() for ln in p.stdout.splitlines() if ln.strip()]
    if p.returncode != 0:
        return [], said[-1] if said else f"gotchas.py --leg-names exited {p.returncode}"
    return ([f"- {n}" for n in said], "") if said else ([], "the leg manifest names no leg")


def read_bug_classes(root) -> tuple:
    memory = m.load_conf(root, ".memory-tree.conf").get("MEMORY_ROOT") or "memory"
    gdir = root / memory / "gotchas"
    stems = sorted(p.stem for p in gdir.glob("*.md") if p.stem.lower() not in ("readme", "index"))
    if not stems:
        return [], f"no bug class under {memory}/gotchas/"
    try:
        cli = (resolve_kit_dir("memory-tree", "gotchas.py", KIT) / "gotchas.py").resolve().relative_to(root.resolve()).as_posix()
    except (LookupError, ValueError):
        cli = ""
    head = [f"run `python {cli} --for-paths <paths>` for the classes your paths can hit"] if cli else []
    return head + [f"- {s}" for s in stems], ""


def read_dossier_seams(root, corpus, ref_index, ranks) -> tuple:
    features = m.map_root(root) / "features"
    rows = []
    for path in sorted(features.glob("*.md")):
        rel = path.relative_to(root).as_posix()
        for kind, lines in m.read_affordance_paragraphs(path.read_text(encoding="utf-8", errors="replace")):
            if kind != "seam":
                continue
            text = " ".join(ln.strip() for ln in lines)
            seam = text[len("seam:"):].split()[0] if text[len("seam:"):].split() else ""
            cand = corpus.candidates.get(seam)
            fan = m.fan_in(ref_index, seam, cand.files) if cand and cand.files else 0
            rows.append((ranks.get(rel, 0), -fan, path.stem, f"- {path.stem}: {text[:200]}"))
    if not rows:
        return [], f"no dossier under {features.relative_to(root).as_posix()} declares a `seam:` line"
    return [r[3] for r in sorted(rows)], ""


def read_reuse_paths(root) -> list:
    homes = (m.map_root(root) / "features", m.map_root(root) / "conventions")
    return sorted(p for h in homes for p in h.glob("*.reuse.toml"))


def read_entry_lines(root, ranks) -> tuple:
    rows = []
    for path in read_reuse_paths(root):
        rel = path.relative_to(root).as_posix()
        try:
            units = tomllib.loads(path.read_text(encoding="utf-8")).get("unit") or []
        except (OSError, ValueError) as exc:
            rows.append((0, rel, f"- `{rel}` — does not read: {exc}"))
            continue
        for unit in units:
            facts = (unit.get("reuse") or {}) if isinstance(unit, dict) else {}
            said = {k: ", ".join(map(str, v)) if isinstance(v, list) else str(v or "")
                    for k, v in facts.items() if k in ("tag", "needs", "anchors")}
            rows.append((ranks.get(rel, 0), rel, f"- `{said.get('tag', '?')}` — needs {said.get('needs', '?')} · "
                                                 f"anchors {said.get('anchors', '?')} · `{rel}`"))
    if not rows:
        return [], "no *.reuse.toml under the map's features or conventions"
    return [r[2] for r in sorted(rows)], ""


def read_conf_listings(root) -> tuple:
    """The listings the policy list keys `reuse.house-index-dirs` and `reuse.house-index-kinds` name
    (TOOL-dLinkedLibrary-52 S44); absent, with why, where both are empty or a read is refused."""
    try:
        dirs = read_policy_value("reuse.house-index-dirs", root, many=True)
        kinds = read_policy_value("reuse.house-index-kinds", root, many=True)
    except (LookupError, ValueError) as exc:
        return [], f"the listing keys did not read: {exc}"
    if not dirs and not kinds:
        return [], "the policy keys reuse.house-index-dirs and reuse.house-index-kinds are both empty"
    lines = []
    for d in dirs:
        lines += [f"- `{p.relative_to(root).as_posix()}` — {read_head_comment(p)}"
                  for p in sorted((root / d).glob("*")) if p.is_file()]
    for pair in kinds:
        rel, _, pattern = pair.partition("=")
        try:
            found = sorted(set(re.findall(pattern, (root / rel).read_text(encoding="utf-8", errors="replace"),
                                          flags=re.M)))
        except (OSError, re.error) as exc:
            lines.append(f"- `{rel}` — does not read: {exc}")
            continue
        lines.append(f"- `{rel}` kinds: " + " ".join(f"`{k if isinstance(k, str) else k[0]}`" for k in found))
    return lines, ""


def derive_capped_document(head, sections, cap) -> str:
    """`head` and each `(title, lines, why)` section rendered, cut below `cap` bytes: while over it, the section
    largest in bytes drops its last, lowest-ranked line and ends `… <n> more`."""
    def render_section(title, lines, why, cut):
        if why:
            return f"### {title}: absent — {why}\n\n"
        return f"### {title}\n\n" + "".join(ln + "\n" for ln in lines) + (f"… {cut} more\n" if cut else "") + "\n"
    keep = [list(lines) for _t, lines, _w in sections]
    cuts = [0] * len(sections)
    size = [len(render_section(t, keep[i], w, 0).encode("utf-8")) for i, (t, _l, w) in enumerate(sections)]
    total = len(head.encode("utf-8")) + sum(size)
    while total >= cap:
        i = max((j for j in range(len(sections)) if len(keep[j]) > 1), key=lambda j: size[j], default=None)
        if i is None:
            break
        keep[i].pop()
        cuts[i] += 1
        new = len(render_section(sections[i][0], keep[i], sections[i][2], cuts[i]).encode("utf-8"))
        total += new - size[i]
        size[i] = new
    return head + "".join(render_section(t, keep[i], w, cuts[i]) for i, (t, _l, w) in enumerate(sections))


def render_house_index(root, label) -> str:
    """The house index of the tree at `root`, titled `label` (S2 to S4): what a scout should know exists before
    it searches, each section ranked and the whole under HOUSE_INDEX_MAX_BYTES."""
    root = Path(root)
    sha = read_tree_sha(root)
    corpus = m.load_corpus(root)
    ref_index = m.build_reference_index(corpus.symbol_files, root=root) if corpus.symbol_files else {}
    dossiers = [p.relative_to(root).as_posix() for p in sorted((m.map_root(root) / "features").glob("*.md"))]
    entries = [p.relative_to(root).as_posix() for p in read_reuse_paths(root)]
    ranks, note = read_origin_ranks(root, dossiers + entries)
    seams, seams_why = read_dossier_seams(root, corpus, ref_index, ranks)
    built = [read_shared_libraries(root), read_canonical_copies(root), read_symbol_lines(root, corpus, ref_index),
             read_gate_legs(root), read_bug_classes(root), (([note] if note and seams else []) + seams, seams_why),
             read_entry_lines(root, ranks), read_conf_listings(root)]
    head = f"# House index — {label} at {sha}\n\n**Index:** {sha}\n\n{STEPS}\n"
    return derive_capped_document(head, [(t, *b) for t, b in zip(SECTIONS, built)], HOUSE_INDEX_MAX_BYTES)


# ------------------------------------------------------------------------------------------------ the slot
def read_role_reads(role) -> set:
    """The `reads` keys of `role`'s file in the roles kit, each without its `?`; empty where none resolves."""
    try:
        text = (resolve_kit_dir("roles", "roles_lib.py", KIT) / "agents" / f"{role}.agent.md").read_text(
            encoding="utf-8")
    except (LookupError, OSError):
        return set()
    hit = re.search(r"^reads:(.*)$", text, re.M)
    return {k.strip().rstrip("?") for k in hit.group(1).split(",")} if hit else set()


def read_matches(text) -> list | None:
    """The `## Matches` section's non-blank lines, or None where the record has none."""
    lines = text.replace("\r\n", "\n").split("\n")
    at = next((i for i, ln in enumerate(lines) if ln.strip() == "## Matches"), None)
    if at is None:
        return None
    out = []
    for ln in lines[at + 1:]:
        if ln.startswith("## ") or ln.startswith("# "):
            break
        if ln.strip():
            out.append(ln.rstrip())
    return out


def measure_index_staleness(root, sha) -> tuple:
    """`(resolves, why)`: whether `sha` names a commit in `root`, and why the index at it is stale for `root`'s
    HEAD, `` where no file under the dossier and entry homes or the map's symbols changed since."""
    rc, full = run_git(root, "rev-parse", "--verify", "-q", f"{sha}^{{commit}}")
    if rc != 0:
        return False, f"the index was rendered at {sha}, which names no commit here"
    rel = m.map_root(root).relative_to(root).as_posix()
    _rc, out = run_git(root, "diff", "--name-only", full.strip(), "HEAD", "--", f"{rel}/features",
                       f"{rel}/conventions", f"{rel}/generated/symbols.json")
    n = len([p for p in out.splitlines() if p.strip()])
    return True, (f"the index was rendered at {sha}, and {n} file(s) under the dossier and entry homes or the "
                  "map's symbols changed since") if n else ""


def derive_capped_lines(lines, cap) -> list:
    """`lines` while their UTF-8 bytes, a newline each, fit `cap`, then `… <n> more` for the rest: a scout's
    agent-written text reaches a prompt bounded (TOOL-dLinkedLibrary-52 S45)."""
    out, size = [], 0
    for ln in lines:
        size += len(ln.encode("utf-8")) + 1
        if size > cap:
            return out + [f"… {len(lines) - len(out)} more"]
        out.append(ln)
    return out


def read_scout_rows(root, slug) -> list:
    """`[(record, ids, sha)]` as `gen_build_index.py --reuse-scouts <slug>` prints them, in its order;
    LookupError where no reader resolves, ValueError naming the reader's last stderr line where it refuses."""
    try:
        p = run_kit("memory-tree", "gen_build_index.py", ["--reuse-scouts", slug], root)
    except LookupError as exc:
        raise LookupError(f"no scout-record reader: {exc}") from exc
    if p.returncode != 0:
        why = p.stderr.strip().splitlines()
        raise ValueError(f"the scout records did not read: {why[-1] if why else f'exit {p.returncode}'}")
    return [tuple((line.split("\t") + ["", "", ""])[:3]) for line in p.stdout.splitlines() if line.strip()]


def derive_scout_grade(root, rel, sha) -> tuple:
    """`(state, why, seams)` of the scout record `rel` whose index sha is `sha` (TOOL-dLinkedLibrary-116 S1): the
    one grade the slot and `--graded-scouts` both read, `matched`, `searched`, `stale` or `not-searched`, the first
    rule that decides in its spec's order. `why` is empty for `matched` and `searched`."""
    matches = read_matches((Path(root) / rel).read_text(encoding="utf-8", errors="replace"))
    if matches is None:
        return "not-searched", "the record has no Matches section", []
    if sha == "-":
        return "not-searched", "the record carries no **Index:** line", []
    resolves, stale = measure_index_staleness(root, sha)
    if not resolves:
        return "not-searched", stale, []
    seams = [ln for ln in matches if ln.lstrip().startswith("- ")]
    if [ln.strip() for ln in matches] == ["none"]:
        return ("stale", stale, []) if stale else ("searched", "", [])
    if seams:
        return ("stale", stale, seams) if stale else ("matched", "", seams)
    return "not-searched", "the record's Matches section holds neither match lines nor none", []


def render_slot(root, slug, unit) -> str:
    """The `task:reuse` block for `unit` from the newest scout record naming it (S7), in one of three states:
    `derive_scout_grade`'s `stale` and `not-searched` both print as not searched."""
    try:
        rows = read_scout_rows(root, slug)
    except (LookupError, ValueError) as exc:
        return f"not searched — {exc}"
    for rel, ids, sha in rows:
        if unit not in ids.split():
            continue
        state, why, seams = derive_scout_grade(root, rel, sha)
        if state == "searched":
            return f"searched — no match · {rel}"
        if state == "matched":
            return "\n".join([f"matched — {len(seams)} seam(s) · {rel}", *derive_capped_lines(seams, SLOT_MAX_BYTES)])
        return f"not searched — {why} · {rel}"
    return f"not searched — no reuse scout record of {slug} names {unit}"


def print_graded_scouts(root, slug) -> int:
    """`--graded-scouts <slug>` (S2): one `<record> TAB <ids> TAB <state> TAB <why>` row per scout record row, in
    the reader's order; exit 2 naming why on stderr where the reader does not resolve or refuses."""
    try:
        rows = read_scout_rows(root, slug)
    except (LookupError, ValueError) as exc:
        print(f"house-index: --graded-scouts: {exc}", file=sys.stderr)
        return 2
    for rel, ids, sha in rows:
        state, why, _seams = derive_scout_grade(root, rel, sha)
        print(f"{rel}\t{ids}\t{state}\t{why}")
    return 0


def print_slot(root, slug, unit, role) -> int:
    try:
        delivery = read_policy_value(DELIVERY_KEY, root)
    except (LookupError, ValueError) as exc:
        print(f"house-index: --slot: {DELIVERY_KEY} did not read: {exc}", file=sys.stderr)
        return 2
    if role == SCOUT_ROLE or (delivery == "on-demand" and not {"field.task.reuse", "task:reuse"}
                              & read_role_reads(role)):
        return 0
    print(render_slot(root, slug, unit))
    return 0


# ------------------------------------------------------------------------------------------------ the bench
#: A bench case's `slug`, `short` and `repo`: one plain path segment, since each joins a path the bench builds
#: and one of them a path it removes (TOOL-dLinkedLibrary-116 S9).
CASE_SEGMENT_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")


def read_cases(path) -> list:
    """A case file's list, its leading `//` head lines skipped as aScoutedSeam's `read_json` skips them; ValueError
    naming the case id and the field where a `slug`, `short`, `repo` or `core_repo` is no plain path segment (S9);
    `core_repo`, the host core tree's clone, is read only where the case carries a `core_point_sha`."""
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    while lines and lines[0].startswith("//"):
        lines.pop(0)
    cases = json.loads("\n".join(lines))
    for c in cases:
        for field in ("slug", "short", "repo", "core_repo"):
            value = c.get(field)
            if field == "slug" and value is None:   # a case with no build folder to blind
                continue
            if field == "core_repo" and not c.get("core_point_sha"):   # no host core tree to build
                continue
            if not (isinstance(value, str) and CASE_SEGMENT_RE.fullmatch(value)):
                raise ValueError(f"case {c.get('id')}: {field} {value!r} is no plain path segment")
    return cases


def check_inside(path, top) -> bool:
    """Whether `path`, resolved, sits strictly under `top`, resolved: the containment a tree removal asks first."""
    return Path(top).resolve() in Path(path).resolve().parents


def build_bench_tree(src, sha, dest) -> None:
    """A single-branch clone of `src` at `sha` into `dest` through a transient ref, deleted after (bench.py's
    `build_tree`, ported): no ref and no object after `sha` is reachable from the tree."""
    if dest.exists():
        return
    branch = f"bench-{dest.parent.name}-{dest.name}"
    rc, _ = run_git(src, "update-ref", f"refs/heads/{branch}", sha)
    if rc:
        raise RuntimeError(f"update-ref {branch} at {sha} in {src}")
    try:
        url = "file:///" + str(Path(src).resolve()).replace(chr(92), "/").lstrip("/")
        out = subprocess.run(["git", "clone", "-q", "--origin", "bench-src", "--no-local", "--single-branch", "--no-tags", "--branch", branch,
                              url, str(dest)], capture_output=True, encoding="utf-8", errors="replace")
        if out.returncode != 0:
            raise RuntimeError(f"clone {dest}: {out.stderr.strip()}")
        run_git(dest, "remote", "remove", "bench-src")
    finally:
        run_git(src, "update-ref", "-d", f"refs/heads/{branch}")


def run_bench(cases_path, src_root, out_root, only) -> int:
    """S10: every clone the cases name checked before any tree is built, exit 2 naming each missing one; then
    each case's trees and its `<out>/<short>/house-index.md`. A case field that is no plain path segment exits 2
    before either, and a build folder outside its tree's `memory/builds` exits 2 before its removal (S9)."""
    try:
        cases = [c for c in read_cases(cases_path) if not only or c["id"] in only]
    except ValueError as exc:
        print(f"house-index: --bench: {exc}", file=sys.stderr)
        return 2
    repos = sorted({c["repo"] for c in cases} | {c["core_repo"] for c in cases if c.get("core_point_sha")})
    missing = [(src_root / r).as_posix() for r in repos if not (src_root / r).is_dir()]
    for path in missing:
        print(f"house-index: --bench: no clone at {path}; clone the repository there first", file=sys.stderr)
    if missing:
        return 2
    for c in cases:
        base = out_root / c["short"]
        tree = base / c["repo"]
        build_bench_tree(src_root / c["repo"], c["sha"], tree)
        if c.get("core_point_sha"):
            build_bench_tree(src_root / c["core_repo"], c["core_point_sha"], base / c["core_repo"])
        bdir = tree / "memory" / "builds" / (c.get("slug") or "-")
        if c.get("point") == "in-build" and c.get("slug") and bdir.exists():
            if not check_inside(bdir, tree / "memory" / "builds"):
                print(f"house-index: --bench: {bdir.as_posix()} is not under {tree.as_posix()}/memory/builds; "
                      "nothing removed", file=sys.stderr)
                return 2
            shutil.rmtree(bdir)
            run_git(tree, "add", "-A")
            run_git(tree, "-c", "user.name=bench", "-c", "user.email=bench@local", "commit", "-q", "-m",
                    f"bench: blind {c['slug']}")
        parts = [render_house_index(tree, "primary tree")]
        if c.get("core_point_sha"):
            parts.append(render_house_index(base / c["core_repo"], f"host core tree ({c['core_repo']})"))
        text = "\n".join(parts)
        (base / "house-index.md").write_text(text, encoding="utf-8", newline="\n")
        print(f"{c['short']} {c['id']} {len(text.encode('utf-8'))} bytes")
    return 0


# ------------------------------------------------------------------------------------------------ the fixtures
def write_files(top, files) -> None:
    for rel, text in files.items():
        (top / rel).parent.mkdir(parents=True, exist_ok=True)
        (top / rel).write_text(text, encoding="utf-8", newline="\n")


def build_fixture_repo(files) -> Path:
    """A scratch git repository on `main` holding `files`, committed once."""
    top = Path(tempfile.mkdtemp(prefix="hi-"))
    for args in (("init", "-q"), ("symbolic-ref", "HEAD", "refs/heads/main"), ("config", "user.name", "t"),
                 ("config", "user.email", "t@t.test"), ("config", "core.autocrlf", "false")):
        run_git(top, *args)
    write_files(top, files)
    write_fixture_commit(top, "fixture")
    return top


def write_fixture_commit(top, msg) -> str:
    run_git(top, "add", "-A")
    run_git(top, "commit", "-q", "-m", msg)
    return read_tree_sha(top)


def run_cli(top, kit, *args) -> subprocess.CompletedProcess:
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    return subprocess.run([sys.executable, str(kit / "house_index.py"), *args], cwd=str(top), env=env,
                          capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)


def check_sections(add_result) -> None:
    """Every section of an empty tree prints its absent line, and the head opens as S2 says."""
    top = build_fixture_repo({"README.md": "x\n"})
    try:
        p = run_cli(top, KIT, "--out", "hi.md")
        text = (top / "hi.md").read_text(encoding="utf-8") if (top / "hi.md").is_file() else ""
        add_result(p.returncode == 0 and text.startswith("# House index") and "\n**Index:** " in text
            and "\n## Steps\n" in text, "the head: `# House index`, `**Index:**` and `## Steps`")
        for t in SECTIONS:
            add_result(f"\n### {t}: absent — " in text, f"`### {t}` prints its absent line on an empty tree")
    finally:
        remove_tree(top)


def check_ranked(add_result) -> None:
    """A `written` seam lists above a `reconstructed` one of higher fan-in and earlier name, and symbols past
    the cap are cut with `… <n> more` while the document stays under it."""
    names = [f"fixture_symbol_with_a_long_name_{i:04d}" for i in range(700)]
    files = {".codebase-map.conf": "MAP_ROOT=memory/map\n", ".memory-tree.conf": "MEMORY_ROOT=memory\n",
             "src/defs.py": "".join(f"def {n}():\n    pass\n" for n in names),
             "memory/map/generated/symbols.json": json.dumps({"symbols": [
                 {"id": n, "kind": "function", "file": "src/defs.py"} for n in names]})}
    files.update({f"src/use{k}.py": " ".join(names) + "\n" for k in range(3)})
    top = build_fixture_repo(files)
    try:
        sha = read_tree_sha(top)
        dossier = "# {f}\n\n**Origin:** {o}\n\n## Reuse affordance\n\nseam: {s} — reuse for {f}; extend via {s}\n"
        write_files(top, {
            "memory/map/features/a-recon.md": dossier.format(f="a-recon", o=f"reconstructed@{sha} src/defs.py",
                                                             s=names[0]),
            "memory/map/features/b-written.md": dossier.format(f="b-written", o="written", s="helper_b")})
        write_fixture_commit(top, "dossiers")
        p = run_cli(top, KIT, "--out", "hi.md")
        text = (top / "hi.md").read_text(encoding="utf-8") if (top / "hi.md").is_file() else ""
        add_result(p.returncode == 0, f"the index renders, exit {p.returncode} {p.stderr.strip()[-200:]}")
        at_w, at_r = text.find("- b-written: seam:"), text.find("- a-recon: seam:")
        add_result(0 <= at_w < at_r, "the `written` seam lists above the `reconstructed` one")
        add_result(len(text.encode("utf-8")) < HOUSE_INDEX_MAX_BYTES, f"the document stays under {HOUSE_INDEX_MAX_BYTES}")
        add_result(re.search(r"^… \d+ more$", text, re.M) is not None, "a cut section ends `… <n> more`")
    finally:
        remove_tree(top)


def build_kit_copies(top) -> Path:
    """This kit, the memory-tree and policy kits and the roles kit's library and role files, copied under
    `<top>/tools/`, so the copy's resolver finds them there and a removed one is hidden from it."""
    tools = top / KIT.parent.name
    skip = shutil.ignore_patterns("__pycache__")
    shutil.copytree(KIT, tools / KIT.name, ignore=skip)
    for home, anchor in (("memory-tree", "gen_build_index.py"), ("policy", "policy.py")):
        shutil.copytree(resolve_kit_dir(home, anchor, KIT), tools / home, ignore=skip)
    roles = resolve_kit_dir("roles", "roles_lib.py", KIT)
    shutil.copytree(roles / "agents", tools / roles.name / "agents")
    shutil.copy2(roles / "roles_lib.py", tools / roles.name / "roles_lib.py")
    return tools / KIT.name


def check_slot(add_result) -> None:
    """The three states rendered distinctly, a stale index, `on-demand` by role, and no policy reader."""
    dossier = "# x\n\n## Reuse affordance\n\nseam: helper — reuse for x; extend via helper\n"
    top = build_fixture_repo({".memory-tree.conf": 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\n',
                              ".codebase-map.conf": "MAP_ROOT=memory/map\n", "memory/map/features/x.md": dossier})
    try:
        old = read_tree_sha(top)
        write_files(top, {"memory/map/features/x.md": dossier + "seam: other — reuse for y; extend via other\n"})
        new = write_fixture_commit(top, "dossier moved")
        rec = "**Serves:** research TOOL-tFix-{n}\n\n# Reuse scout\n\n{body}"  # census: kept cause-writer fixture: the scout records its grade reads
        build = "memory/builds/tFix/build/2026-01-01-build-TOOL-tFix-{n}-reuse-scout.md"
        bodies = {1: f"**Index:** {new}\n\n## Matches\n\n- a.py#f — a need — call f\n- b.py#g — b need — call g\n",
                  2: f"**Index:** {new}\n\n## Matches\n\nnone\n", 3: f"**Index:** {new}\n\nno section\n",
                  4: f"**Index:** {old}\n\n## Matches\n\n- a.py#f — a need — call f\n",
                  # TOOL-dLinkedLibrary-52 S45: a 9 KiB Matches section, a hundred 92-byte lines
                  5: f"**Index:** {new}\n\n## Matches\n\n" + "".join(f"- m{i:03d}.py#f — {'x' * 76}\n"
                                                                    for i in range(100)),
                  # TOOL-dLinkedLibrary-116 S1: no `**Index:**` line, and an index naming no commit here
                  6: "## Matches\n\n- a.py#f — a need — call f\n", 7: "**Index:** 0badc0de\n\n## Matches\n\nnone\n"}
        write_files(top, {build.format(n=n): rec.format(n=n, body=b) for n, b in bodies.items()})
        write_fixture_commit(top, "records")
        kit = build_kit_copies(top)
        want = {1: "matched — 2 seam(s)", 2: "searched — no match", 3: "not searched — the record has no Matches section",
                4: "not searched — the index was rendered at", 6: "not searched — the record carries no **Index:** line",
                7: "not searched — the index was rendered at 0badc0de, which names no commit here",
                9: "not searched — no reuse scout record", 5: "matched — 100 seam(s)"}
        runs = [("--slot", "tFix", f"TOOL-tFix-{n}", "--role", "gov-builder") for n in want] + [
            ("--slot", "tFix", "TOOL-tFix-1", "--role", SCOUT_ROLE), ("--graded-scouts", "tFix")]
        with concurrent.futures.ThreadPoolExecutor(max_workers=len(runs)) as pool:   # independent reads
            done = list(pool.map(lambda argv: run_cli(top, kit, *argv), runs))
        graded = done.pop()
        # S2: the verb's rows, one per record in the reader's order, each the grade the slot rendered above
        grades = {1: ("matched", ""), 2: ("searched", ""), 3: ("not-searched", "the record has no Matches section"),
                  4: ("stale", f"the index was rendered at {old}, and "), 5: ("matched", ""),
                  6: ("not-searched", "the record carries no **Index:** line"),
                  7: ("not-searched", "the index was rendered at 0badc0de, which names no commit here")}
        rows = [ln.split("\t") for ln in graded.stdout.splitlines()]
        got = {int(r[1].rsplit("-", 1)[1]): (r[2], r[3]) for r in rows if len(r) == 4}
        add_result(graded.returncode == 0 and len(rows) == len(grades) == len(got),
                   f"--graded-scouts prints one four-field row per record: exit {graded.returncode}, {len(rows)} row(s)")
        for n, (state, why) in grades.items():
            have = got.get(n, ("", ""))
            add_result(have[0] == state and have[1].startswith(why) and bool(why) == bool(have[1]),
                       f"--graded-scouts grades TOOL-tFix-{n} `{state}`: {have}")
        for (n, line), p in zip(want.items(), done):
            add_result(p.returncode == 0 and p.stdout.startswith(line), f"TOOL-tFix-{n} reads `{line}`: "
                f"{(p.stdout or p.stderr).strip().splitlines()[:1]}")
        kept, _nl, more = done[len(want) - 1].stdout.split("\n", 1)[-1].rstrip("\n").rpartition("\n")
        size = len(kept.encode("utf-8")) + 1
        add_result(SLOT_MAX_BYTES // 2 < size <= SLOT_MAX_BYTES and re.fullmatch(r"… \d+ more", more),
                   f"a 9 KiB Matches section prints at most {SLOT_MAX_BYTES} bytes of it, then `… <n> more`: "
                   f"{size} bytes, {more!r}")
        add_result(done[-1].returncode == 0 and not done[-1].stdout.strip(), "the scout itself is handed no block")
        write_files(top, {".governance/policy.toml": 'reuse.delivery = "on-demand"\n'})
        write_fixture_commit(top, "on-demand")
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            built, wrote = pool.map(lambda role: run_cli(top, kit, "--slot", "tFix", "TOOL-tFix-1", "--role", role),
                                    ("gov-builder", "gov-spec-writer"))
        add_result(built.returncode == 0 and not built.stdout.strip(),
            f"on-demand hands gov-builder nothing: {built.stdout.strip()[:80]}")
        add_result(wrote.returncode == 0 and wrote.stdout.startswith("matched — 2 seam(s)"),
            "on-demand hands gov-spec-writer the block")
        policy = kit.parent / resolve_kit_dir("policy", "policy.py", KIT).name
        policy.rename(policy.with_name(policy.name + "-hidden"))
        p = run_cli(top, kit, "--slot", "tFix", "TOOL-tFix-1", "--role", "gov-builder")
        add_result(p.returncode == 2 and DELIVERY_KEY in p.stderr, f"no policy reader exits 2 naming {DELIVERY_KEY}")
    finally:
        remove_tree(top)


def check_bench(add_result) -> None:
    """A case naming a repository with no clone under `--src-root` exits 2 naming it, and builds no tree."""
    top = Path(tempfile.mkdtemp(prefix="hi-"))
    try:
        (top / "src" / "gov").mkdir(parents=True)
        cases = [{"id": "gov-a", "short": "h01", "repo": "gov", "sha": "0" * 40},
                 {"id": "host-b", "short": "h02", "repo": "host", "sha": "0" * 40}]
        (top / "cases.json").write_text("// **Serves:** research TOOL-tFix-1\n" + json.dumps(cases), encoding="utf-8")  # census: kept cause-writer fixture: a bench case file's comment head
        p = run_cli(top, KIT, "--bench", str(top / "cases.json"), "--src-root", str(top / "src"),
                    "--out", str(top / "out"))
        add_result(p.returncode == 2 and f"{(top / 'src' / 'host').as_posix()}" in p.stderr,
            f"a missing clone exits 2 naming it: {p.stderr.strip()[:160]}")
        add_result(not (top / "out").exists(), "no tree is built before every clone is found")
        # TOOL-dLinkedLibrary-116 S9: a field that is no plain path segment exits 2 naming the case and the field,
        # before any clone is checked, and a sentinel a traversal could reach stands
        (top / "x" / "kept").mkdir(parents=True)
        for cid, field, value in (("gov-s", "slug", "../../x"), ("gov-h", "short", "../h"), ("gov-r", "repo", "..")):
            case = {"id": cid, "short": "h01", "repo": "gov", "sha": "0" * 40, "point": "in-build", "slug": "s"}
            case[field] = value
            (top / "cases.json").write_text(json.dumps([case]), encoding="utf-8")
            p = run_cli(top, KIT, "--bench", str(top / "cases.json"), "--src-root", str(top / "src"),
                        "--out", str(top / "out"))
            add_result(p.returncode == 2 and cid in p.stderr and field in p.stderr and "no clone" not in p.stderr,
                       f"a {field} of {value!r} exits 2 naming {cid} and {field}: {p.stderr.strip()[:160]}")
            add_result(not (top / "out").exists() and (top / "x" / "kept").is_dir(),
                       f"a {field} of {value!r} builds no tree and removes nothing")
        builds = top / "memory" / "builds"
        add_result(not check_inside(builds / ".." / ".." / "x", builds) and check_inside(builds / "a", builds)
                   and not check_inside(builds, builds), "check_inside refuses a path out of the builds folder "
                   "and the folder itself, and admits one under it")
    finally:
        remove_tree(top)


PLANTS = {"sections": check_sections, "ranked": check_ranked, "slot": check_slot, "bench": check_bench}


def run_fixture(plant) -> int:
    failed = []

    def add_result(ok, what):
        print(("ok — " if ok else "FAIL — ") + what)
        if not ok:
            failed.append(what)
    PLANTS[plant](add_result)
    print(f"house-index fixture {plant}: {'FAILED ' + str(len(failed)) if failed else 'passed'}")
    return 1 if failed else 0


def main(argv) -> int:
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    if argv[:2] == ["--fixture", "--plant"] and len(argv) == 3 and argv[2] in PLANTS:
        return run_fixture(argv[2])
    if argv[:1] == ["--bench"]:
        opts = dict(zip(argv[2::2], argv[3::2]))
        if len(argv) < 6 or set(opts) - {"--src-root", "--out", "--only"} or not {"--src-root", "--out"} <= set(opts):
            print("usage: house_index.py --bench <cases> --src-root <dir> --out <dir> [--only <ids>]", file=sys.stderr)
            return 2
        only = set(opts.get("--only", "").split(",")) - {""}
        return run_bench(argv[1], Path(opts["--src-root"]), Path(opts["--out"]), only)
    rc, top = run_git(os.getcwd(), "rev-parse", "--show-toplevel")
    if rc != 0:
        print("house-index: the working directory is in no git repository", file=sys.stderr)
        return 2
    root = Path(top.strip())
    if argv[:1] == ["--slot"] and len(argv) == 5 and argv[3] == "--role":
        return print_slot(root, argv[1], argv[2], argv[4])
    if argv[:1] == ["--graded-scouts"] and len(argv) == 2:
        return print_graded_scouts(root, argv[1])
    hosts, out = [], None
    for flag, value in zip(argv[::2], argv[1::2] + [None]):
        if flag == "--host" and value:
            hosts.append(value)
        elif flag == "--out" and value:
            out = value
        else:
            print(__doc__.split("\n\n")[1], file=sys.stderr)
            return 2
    docs = [render_house_index(root, root.name)] + [render_house_index(Path(h).resolve(), f"host tree {Path(h).name}")
                                                     for h in hosts]
    text = "\n".join(docs)
    if out:
        Path(out).write_text(text, encoding="utf-8", newline="\n")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
