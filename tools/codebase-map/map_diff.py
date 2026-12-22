"""Feature-level digest of a git range via the codebase map (codebase-map kit).

    python <kit>/map_diff.py <base>..<head> [--verbose] [--drop-affordance-exempt]
    python <kit>/map_diff.py <base> <head>  [--verbose]
    python <kit>/map_diff.py [<base>..<head>] --stale-dossiers [--json]
    python <kit>/map_diff.py --tree
    python <kit>/map_diff.py --list-empty-decisions
    python <kit>/map_diff.py --stale-records <record>...

Attributes every changed file to its claiming feature(s) — keyed attributors first (from
map_extractors.KEYED_ATTRIBUTORS), then dossier path globs, then foundation globs — and rolls
up the rest as UNMAPPED (per-top-level-dir counts by default; full list behind --verbose).
Beneath the header's mixed figure, the population is split by the conf's RECORD_ROOTS into a
`# code:` line and a `# records:` line. The CODE line is the map's convergence-visibility
metric; the mixed header measures how much of a range was record writing. RECORD_ROOTS blank
prints an `undeclared` line instead, and an entry naming no tracked path a DEAD PROBE line.

--tree: attribute every tracked file instead of a range, and print the header and the code and
record lines only, no per-feature list. Refused with a range, --stale-dossiers or
--drop-affordance-exempt (a whole tree would clear every grace).

--list-empty-decisions: one `<feature> TAB 1` row per feature dossier whose `decisions` list is empty,
the `dossier-decisions-empty` population's seed, graded by `ratchet (both ways)` (TOOL-dWitnessedBar-17
S1, its section 8 F10 and F12). A dossier's list starts empty and is filled as the ids governing it are
learned, never guessed, since a guessed id resolves and is worse than a visibly empty list. Prints
nothing over a tree holding no dossier and writes no file. Takes no range, and is refused beside
--stale-dossiers, --tree or --drop-affordance-exempt.

--drop-affordance-exempt (S4a): after attribution, rewrite <MAP_ROOT>/affordance-exempt.txt,
dropping every feature the range TOUCHED (shrink-only). Touching a graced feature's files
mechanically removes its grace, so the next gate run demands its `## Reuse affordance` block —
no human remembering. Commit the rewritten file with the change.

--stale-dossiers: the feature dossiers OLDER THAN THEIR PATHS — a commit touching a path a dossier
claims is not an ancestor of the dossier's own last commit. Derived from git, no stamp: one
`git log` over the history reachable from HEAD, or with `<base>..<head>` the commits in that range,
which lists the dossiers a range touched and did not refresh. Paths under the map root are never a
claim, and a merge commit carries no paths (a conflict-resolution-only change is not seen). A
shallow clone prints `live` false instead of a count over an amputated history. `--json` prints
one object: scope, of, stale, live, note, dossiers. Exit 1 when git cannot read the range.
A dossier whose `[paths]` carries `symbols`, `<path>::<qualified name>` keys, grades each anchored file
by its anchored definitions' hashes: a change to that file stales it only when an anchored definition's
body hash at HEAD differs from its hash at the dossier's last commit, read from both blobs through this
kit's `extract_ranges`. Every other claimed path stays on commit ancestry (TOOL-dTotalRecall-125 S3). A key
HEAD's blob does not define exits 1 naming it (TOOL-dTotalRecall-8 S12).

--stale-records <record>...: is each memory record older than the sources it cites, by the rule a dossier is
read by (TOOL-dFurnishedOrders-1)? A record's sources are the tracked paths its code spans name. One line
per record, repo-relative as given: `<record> fresh`, `<record> stale=<source>@<blob12>`, the source its
newest unseen commit touched and that source's blob at HEAD, or `@absent` where HEAD holds none, or
`<record> unmeasured: <why>` for a record untracked, unread or never committed, or a shallow clone. It
reads no map, so it needs no conf; exit 1 when git cannot answer. What it does not check: whether the
moved source matters to the record, since a path only mentioned counts, or a record cited by its id.

Exit 2 is the one exception, and it is a REFUSAL rather than a result: the resolved repo root
carries no .codebase-map.conf. At a root that was never adopted the digest would report every
file UNMAPPED and --stale-dossiers every dossier fresh, both at exit 0.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

# `abspath`, NOT `resolve()`: this insert decides which path string `map_lib.__file__` carries,
# and map_lib.kit_dir()/the gate template both use abspath. Under a junctioned kit dir resolve()
# yields the LINK TARGET, so this entrypoint would stamp one prefix into the byte-compared
# artifacts while the gate re-renders another — a permanently STALE gate whose own printed
# remedy re-writes the wrong spelling and never converges (measured).
sys.path.insert(0, str(Path(os.path.abspath(__file__)).parent))

try:  # a non-UTF-8 stdout (stripped CI locale) must degrade a non-ASCII print, not crash it
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

import extract_code as xc  # noqa: E402
import map_lib as m  # noqa: E402
import coverage_join as cj  # noqa: E402 - memory-tree's, on the path map_lib's import appends

# map_extractors (the project layer) is imported LAZILY inside the paths that need it, so the
# module stays importable in the kit repo, where selftest.py exercises it without a project
# map_extractors.py present.


def _changed_files(base: str, head: str) -> list[str]:
    """Changed files in base..head. Fails SOFT (a notice + []) when git cannot resolve the range —
    a first commit's parent, a typo'd ref, a shallow clone missing the base — so the digest degrades
    to 'nothing to diff' and honors its advisory intent, never a raw traceback."""
    out = subprocess.run(
        ["git", "-C", str(m.repo_root()), "diff", "--name-only", f"{base}..{head}"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if out.returncode != 0:
        print(f"# map-diff: cannot resolve range {base}..{head} (bad ref / shallow clone?) - nothing to diff")
        return []
    return [line.strip() for line in out.stdout.splitlines() if line.strip()]


def derive_record_roots(root: Path, conf: dict[str, str]) -> tuple[list[str], str | None]:
    """``(roots, dead)`` from the conf's ``RECORD_ROOTS`` (space- or comma-separated, repo-relative
    directories whose files are records rather than code). ``dead`` names the first entry that
    matches no tracked path, so the split cannot be trusted; ``([], None)`` when undeclared.
    ONE ``git ls-files`` call over every entry."""
    roots = [r.strip("/") for r in conf.get("RECORD_ROOTS", "").replace(",", " ").split() if r.strip("/")]
    if not roots:
        return [], None
    out = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z", "--", *roots],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    tracked = [p for p in out.stdout.split("\0") if p] if out.returncode == 0 else []
    for r in roots:
        if not any(p == r or p.startswith(r + "/") for p in tracked):
            return roots, r
    return roots, None


def measure_empty_decisions(tree) -> list[str]:
    """The features whose dossier declares an empty `decisions` list, sorted: the
    `dossier-decisions-empty` population's measurement (TOOL-dWitnessedBar-17 S1)."""
    return sorted(d.feature for d in tree.dossiers if not d.decisions)


def render_coverage_line(label: str, mapped: int, total: int) -> str:
    """``# <label>: mapped <m>/<n> (<p>%)``, or ``n/a (0 files)`` over an empty population."""
    if not total:
        return f"# {label}: n/a (0 files)"
    return f"# {label}: mapped {mapped}/{total} ({100 * mapped // total}%)"


def _drop_affordance_exempt(touched: dict[str, list[str]]) -> None:
    """S4a: rewrite affordance-exempt.txt, dropping every feature the range touched (shrink-only).
    Writes only when the set actually shrinks, through the ledger factory's `write_rows`, each kept
    row with the sha and disposition it carried (TOOL-dWitnessedBar-16); a drain to no row writes the
    header and the factory's unarmed line. The dropped dossiers must carry a `## Reuse affordance`
    block on the next gate run."""
    exempt = m.load_affordance_exempt()
    kept = cj.drop_touched_exemptions(exempt, touched)
    dropped = sorted(exempt - kept)
    if not dropped:
        print("\n# affordance-exempt: no touched feature was graced - unchanged")
        return
    path = m.map_root() / m.AFFORDANCE_FILE
    rows, _bad = m.LL.read_rows(path, 1)
    reg = m.derive_list_registration(m.AFFORDANCE_FILE)
    if kept:
        m.LL.write_rows(m.map_root(), reg, {k: (r[0], r[1]) for k, r in rows.items() if k[0] in kept})
    else:
        sha, why = m.LL.read_head_sha(m.repo_root())
        m.LL._write_atomic(path, m.render_affordance_exempt((), sha or m.LL.NULL_SHA))
    print(
        f"\n# affordance-exempt: dropped {dropped} (touched) - {len(kept)} still graced. "
        "They must now carry a '## Reuse affordance' block (commit the rewritten file)."
    )


# ======================================================================================
# --stale-dossiers: dossier freshness, derived from git
# ======================================================================================


def read_commit_paths(root: Path, base: str | None, head: str = "HEAD"):
    """``(commits, scope)`` for ``measure_dossier_staleness``, or ``None`` on a SHALLOW clone.

    ONE ``git log --topo-order`` over the history reachable from the tips — ``head``, plus ``base``
    in range scope — printing each commit's sha, parents and touched paths. ``scope`` is ``None``
    for the whole history, else the commits reachable from head and not from base, which is
    git's own ``base..head``, derived in process from the printed parents so a dossier committed
    before the range still names its true last commit. ``--no-renames`` so a rename shows both
    the path it left and the path it took; a dossier claiming either was moved by it.

    The shallow probe resolves the tips in the same call. A shallow history is unmeasurable, not
    clean: its first commit has parents the clone never fetched, so every ancestry answer is cut.
    Raises ``MapError`` when git cannot resolve a tip or print the log."""
    tips = [head] + ([base] if base is not None else [])
    probe = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "--is-shallow-repository", *tips],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    lines = probe.stdout.split()
    if probe.returncode != 0 or len(lines) != 1 + len(tips):
        raise m.MapError(f"git cannot resolve {' and '.join(tips)}: "
                         f"{(probe.stderr.strip().splitlines() or ['no output'])[-1]}")
    if lines[0] == "true":
        return None
    shas = lines[1:]
    # Every flag below that restates a default is there because a config key can change it, and
    # the parse reads stdout as data: `log.showSignature` prints gpg text into it.
    out = subprocess.run(
        ["git", "-C", str(root), "-c", "core.quotePath=false", "log", "--topo-order",
         "--no-renames", "--no-show-signature", "--no-color", "--format=%x00%H %P", "--name-only",
         *shas, "--"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if out.returncode != 0:
        raise m.MapError(f"git log failed: {(out.stderr.strip().splitlines() or ['no output'])[-1]}")
    commits = []
    for chunk in out.stdout.split("\0")[1:]:
        head_line, _, body = chunk.partition("\n")
        sha, *parents = head_line.split()
        commits.append((sha, tuple(parents), tuple(p for p in body.splitlines() if p.strip())))
    if base is None:
        return commits, None
    # Topological order: a commit is reachable from a tip exactly when the tip is it, or a commit
    # already known reachable names it as a parent — one forward pass per tip, no graph walk.
    from_head, from_base = {shas[0]}, {shas[1]}
    for sha, parents, _ in commits:
        if sha in from_head:
            from_head.update(parents)
        if sha in from_base:
            from_base.update(parents)
    return [c for c in commits if c[0] in from_head], frozenset(from_head - from_base)


def measure_stale_records(root: Path, records: list[str]) -> list[str]:
    """One ``--stale-records`` line per record of ``records``, in order (TOOL-dFurnishedOrders-1 S3), under the
    repository top level ``root``: one history read, then ``measure_claim_staleness`` over each record's
    ``read_cited_paths``. Raises ``MapError`` when git cannot list the tree or print the history."""
    def read_rows(*args) -> list[str]:
        out = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True,
                             encoding="utf-8", errors="replace")
        if out.returncode != 0:
            raise m.MapError(f"git {args[0]} failed: {(out.stderr.strip().splitlines() or ['no output'])[-1]}")
        return [row for row in out.stdout.split("\0") if row]

    read = read_commit_paths(root, None)
    if read is None:
        return [f"{r} unmeasured: the clone is shallow, so its history is cut" for r in records]
    tracked = set(read_rows("ls-files", "-z"))
    blobs = {path: meta.split()[2] for meta, _, path in
             (row.partition("\t") for row in read_rows("ls-tree", "-r", "-z", "HEAD"))}
    lines = []
    for record in records:
        if record not in tracked:
            lines.append(f"{record} unmeasured: not tracked")
            continue
        refreshed = m.measure_claim_staleness(read[0], record, frozenset())["refreshed"]
        if refreshed is None:
            lines.append(f"{record} unmeasured: never committed")
            continue
        if not (root / record).is_file():
            lines.append(f"{record} unmeasured: not in the working tree")
            continue
        got = m.measure_claim_staleness(read[0], record, m.read_cited_paths(root, record, refreshed))
        source = got["newest_path"]
        lines.append(f"{record} stale={source}@{blobs.get(source, 'absent')[:12]}" if got["stale"]
                     else f"{record} fresh")
    return lines


def read_anchor_hashes(root: Path, commits, tree, map_rel: str, head: str = "HEAD") -> dict:
    """``measure_dossier_staleness``'s ``anchors``: each anchored dossier's `(hashes at head, hashes at the
    dossier's own last commit)`, `{symbol key: body hash, or None where that blob defines no such name}`.
    ``head`` is a rev, or ``""`` for the index. Every blob comes from ONE `git cat-file --batch`; a dossier
    no commit carries is left out. Raises ``MapError`` when git cannot answer."""
    wanted = []
    for d in tree.dossiers:
        refreshed = m.read_refreshed(commits, map_rel, d.feature) if d.symbols else None
        if refreshed:
            wanted.append((d, refreshed))
    specs = sorted({(rev, key.split("::")[0]) for d, at in wanted for key in d.symbols for rev in (head, at)})
    if not specs:
        return {}
    out = subprocess.run(["git", "-C", str(root), "cat-file", "--batch"], capture_output=True,
                         input="".join(f"{rev}:{path}\n" for rev, path in specs).encode("utf-8"))
    if out.returncode != 0:
        raise m.MapError("git cat-file --batch failed: "
                         f"{(out.stderr.decode('utf-8', 'replace').strip().splitlines() or ['no output'])[-1]}")
    held, at = {}, 0
    for rev, path in specs:
        end = out.stdout.find(b"\n", at)
        if end < 0:
            raise m.MapError(f"git cat-file --batch ended before {rev}:{path}")
        fields = out.stdout[at:end].rsplit(b" ", 2)
        at, held[(rev, path)] = end + 1, {}
        if len(fields) != 3 or not fields[2].isdigit():
            continue  # `<rev>:<path> missing`: the rev holds no such path, so it defines nothing
        body, at = out.stdout[at:at + int(fields[2])], at + int(fields[2]) + 1
        try:
            got = xc.extract_ranges(body.decode("utf-8"), xc.ext_of(path))
        except (SyntaxError, ValueError, RecursionError):
            got = None
        for name, _kind, _line, _end, digest in (got or {"defs": []})["defs"]:
            held[(rev, path)].setdefault(name, digest)

    def read_hashes(d, rev):
        return {key: held[(rev, key.split("::")[0])].get(key.split("::")[1]) for key in d.symbols}

    return {d.feature: (read_hashes(d, head), read_hashes(d, at)) for d, at in wanted}


def read_unheld_anchors(root: Path, tree, map_rel: str) -> list[str] | None:
    """The sorted `<feature>: <key>` rows, one per `[paths].symbols` key whose INDEX blob defines no such name,
    or ``None`` on a shallow clone. The index is the tree the next commit carries, so a merge's pre-commit
    grades the merge, not the branch's old tip (TOOL-aIndexedAnchor-1)."""
    read = read_commit_paths(root, None)
    if read is None:
        return None
    anchors = read_anchor_hashes(root, read[0], tree, map_rel, head="")  # "" = the index
    return [f"{feature}: {key}" for feature, (now, _then) in sorted(anchors.items())
            for key, digest in sorted(now.items()) if digest is None]


def render_stale_dossiers(scope: str, rows: list[dict] | None, *, as_json: bool) -> str:
    """The ``--stale-dossiers`` answer as text or as one JSON object, from the measured rows.

    ``rows`` is ``None`` for a shallow clone. ``of`` is every dossier with a commit of its own in
    whole-history scope, and the dossiers whose claimed paths the range touched in range scope; a
    dossier no commit carries is named in ``note`` and left out of ``of``. ``live`` is false for a
    shallow clone, and in whole-history scope when no commit touched any claimed path — a count
    over nothing touched is not a measurement. An untouched RANGE is a true empty answer."""
    whole = scope == "HEAD"
    notes: list[str] = []
    if rows is None:
        live, measured = False, []
        notes.append("the clone is shallow, so its history is cut and no dossier's ancestry can "
                     "be measured; fetch the full history (git fetch --unshallow)")
    else:
        uncommitted = sorted(r["feature"] for r in rows if r["refreshed"] is None
                             and (whole or r["touched"]))
        measured = [r for r in rows if r["refreshed"] is not None and (whole or r["touched"])]
        live = not whole or any(r["touched"] for r in rows)
        if not live:
            notes.append("no commit in the history touched any path a dossier claims")
        if uncommitted:
            notes.append("left out of `of`, no commit carries them yet: " + ", ".join(uncommitted))
    measured.sort(key=lambda r: (-r["behind"], r["feature"]))
    doc = {
        "scope": scope, "of": len(measured), "stale": sum(1 for r in measured if r["stale"]),
        "live": live, "note": "; ".join(notes),
        "dossiers": [{k: r[k] for k in ("feature", "dossier", "refreshed", "stale", "behind", "newest")}
                     for r in measured],
    }
    if as_json:
        return json.dumps(doc, indent=1)
    if not live:
        return f"# map-diff --stale-dossiers {scope}: DEAD PROBE - {doc['note']}"
    lines = [f"# map-diff --stale-dossiers {scope}: {doc['stale']} of {doc['of']} dossiers older "
             "than their paths (report only)"]
    lines += [f"- {r['feature']} · {r['dossier']} · {r['behind']} behind · newest {(r['newest'] or 'none')[:8]}"
              for r in doc["dossiers"] if r["stale"]]
    if doc["note"]:
        lines.append(f"note: {doc['note']}")
    return "\n".join(lines)


def main() -> int:
    # `<kit>` resolved, so every command --help prints is copy-pasteable from the repo root at
    # whatever prefix this kit is installed at, not only at the default one.
    parser = argparse.ArgumentParser(description=__doc__.replace("<kit>", m.kit_rel()))
    parser.add_argument("range", nargs="*",
                        help="<base>..<head> or <base> <head>; optional with --stale-dossiers only")
    parser.add_argument("--verbose", action="store_true", help="full unmapped file list")
    parser.add_argument(
        "--drop-affordance-exempt",
        action="store_true",
        help="S4a: after attribution, drop every touched feature from the affordance-exempt list "
        "(shrink-only) so the next gate run demands its '## Reuse affordance' block",
    )
    parser.add_argument(
        "--stale-dossiers",
        action="store_true",
        help="list the feature dossiers older than their paths: a commit touching a claimed path "
        "is not an ancestor of the dossier's last commit. With no range, the whole history at HEAD; "
        "with <base>..<head>, the dossiers that range touched and did not refresh. Report only.",
    )
    parser.add_argument("--json", action="store_true", help="--stale-dossiers: one JSON object")
    parser.add_argument(
        "--tree",
        action="store_true",
        help="attribute every tracked file instead of a range; prints the header and the code and "
        "record coverage lines only. Takes no range, --stale-dossiers or --drop-affordance-exempt.",
    )
    parser.add_argument(
        "--list-empty-decisions",
        action="store_true",
        help="print one `<feature> TAB 1` row per dossier declaring no decisions, the "
        "`dossier-decisions-empty` seed; writes nothing. Takes no range, --stale-dossiers, --tree or "
        "--drop-affordance-exempt.",
    )
    parser.add_argument(
        "--stale-records",
        nargs="+",
        metavar="RECORD",
        help="print one line per memory record, repo-relative: fresh, stale=<source>@<blob12> or "
        "unmeasured: <why>, by the rule --stale-dossiers reads. Reads no map and takes no other argument.",
    )
    args = parser.parse_args()

    if args.stale_records:
        if (args.range or args.stale_dossiers or args.tree or args.list_empty_decisions or args.json
                or args.verbose or args.drop_affordance_exempt):
            parser.error("--stale-records takes records and no other argument")
        # Before `require_adopted_root`: it reads no map. The top level is git's, since with no conf
        # `repo_root` of a prefixed install is the prefix directory, where no repo-relative path holds.
        top = subprocess.run(["git", "-C", str(m.repo_root()), "rev-parse", "--show-toplevel"],
                             capture_output=True, text=True, encoding="utf-8", errors="replace")
        try:
            if top.returncode != 0:
                raise m.MapError(f"{m.repo_root()} is in no git checkout")
            print("\n".join(measure_stale_records(Path(top.stdout.strip()), args.stale_records)))
        except m.MapError as exc:
            print(f"map-diff: {exc}", file=sys.stderr)
            return 1
        return 0

    if args.list_empty_decisions:
        if args.range or args.stale_dossiers or args.tree or args.drop_affordance_exempt:
            parser.error("--list-empty-decisions takes no range, --stale-dossiers, --tree or "
                         "--drop-affordance-exempt")
        try:
            m.require_adopted_root()
        except m.MapError as exc:
            print(f"map-diff refused: {exc}", file=sys.stderr)
            return 2
        import map_extractors as ext  # project layer — the dossiers need the inventory ids

        try:
            tree = m.load_map_tree(ext.inventory_ids(), decision_id_re=getattr(
                ext, "DECISION_ID_RE", m.DEFAULT_DECISION_ID_RE))
        except m.MapError as exc:
            print(f"map-diff: {exc}", file=sys.stderr)
            return 1
        for feature in measure_empty_decisions(tree):
            print(f"{feature}\t1")
        return 0

    if args.tree:
        if args.range or args.stale_dossiers or args.drop_affordance_exempt:
            parser.error("--tree takes no range, --stale-dossiers or --drop-affordance-exempt")
        base = head = None
    elif len(args.range) == 1 and ".." in args.range[0]:
        base, head = args.range[0].split("..", 1)
    elif len(args.range) == 2:
        base, head = args.range
    elif not args.range and args.stale_dossiers:
        base, head = None, "HEAD"
    else:
        parser.error("pass <base>..<head> or two refs")
        return 2

    # Refuse BEFORE any git call or artifact read: at a root that was never adopted the digest
    # reports every file UNMAPPED and --stale-dossiers would report every dossier fresh, both at
    # exit 0.
    try:
        m.require_adopted_root()
    except m.MapError as exc:
        print(f"map-diff refused: {exc}", file=sys.stderr)
        return 2

    if args.stale_dossiers:
        scope = "HEAD" if base is None else f"{base}..{head}"
        if base is not None:
            base = base or "HEAD"  # git's own spelling: an empty side of `..` is HEAD
        root = m.repo_root()
        rows = None
        try:
            read = read_commit_paths(root, base, head or "HEAD")
            if read is not None:
                import map_extractors as ext  # project layer — the claims need the inventory ids

                tree = m.load_map_tree(ext.inventory_ids(), root=root, decision_id_re=getattr(
                    ext, "DECISION_ID_RE", m.DEFAULT_DECISION_ID_RE))
                map_rel = m.load_conf(root)["MAP_ROOT"]
                anchors = read_anchor_hashes(root, read[0], tree, map_rel, head or "HEAD")
                unheld = [(f, key) for f, (now, _then) in sorted(anchors.items()) for key in now if now[key] is None]
                for feature, key in unheld:
                    print(f"map-diff: dossier {feature} anchors {key}, which {head or 'HEAD'} does not define",
                          file=sys.stderr)
                if unheld:
                    return 1
                rows = m.measure_dossier_staleness(
                    read[0], tree, map_rel, keyed_attributors=getattr(ext, "KEYED_ATTRIBUTORS", ()),
                    scope=read[1], anchors=anchors)
        except m.MapError as exc:
            print(f"map-diff: {exc}", file=sys.stderr)
            return 1
        print(render_stale_dossiers(scope, rows, as_json=args.json))
        return 0

    root = m.repo_root()
    if args.tree:
        listing = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z"],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        if listing.returncode != 0:
            print("map-diff --tree: git ls-files failed", file=sys.stderr)
            return 1
        files = [p for p in listing.stdout.split("\0") if p]
        scope = "--tree"
    else:
        files = _changed_files(base, head)
        scope = f"{base}..{head}"

    if not files:
        print(f"map-diff {scope}: no changes")
        return 0

    import map_extractors as ext  # project layer — only the attribution digest needs it

    ids = ext.inventory_ids()
    tree = m.load_map_tree(ids, decision_id_re=getattr(ext, "DECISION_ID_RE", m.DEFAULT_DECISION_ID_RE))
    attributed = m.attribute_paths(
        files, tree, keyed_attributors=getattr(ext, "KEYED_ATTRIBUTORS", ())
    )
    unmapped = attributed.pop("UNMAPPED", [])
    by_feature = {d.feature: d for d in tree.dossiers}

    mapped_count = len(files) - len(unmapped)
    print(
        f"# map-diff {scope} — {len(files)} files, mapped {mapped_count}/{len(files)} "
        f"({100 * mapped_count // len(files)}%)"
    )
    roots, dead = derive_record_roots(root, m.load_conf(root))
    if dead is not None:
        print(f"# code/records: DEAD PROBE - RECORD_ROOTS entry {dead} names no tracked path")
    elif not roots:
        print("# code/records: undeclared - set RECORD_ROOTS in .codebase-map.conf")
    else:
        unmapped_set = set(unmapped)
        records = [p for p in files if any(p == r or p.startswith(r + "/") for r in roots)]
        record_set = set(records)
        code = [p for p in files if p not in record_set]
        print(render_coverage_line("code", sum(p not in unmapped_set for p in code), len(code)))
        print(render_coverage_line("records", sum(p not in unmapped_set for p in records), len(records))
              + f" under RECORD_ROOTS {' '.join(roots)}")
    if args.tree:
        return 0
    for owner in sorted(attributed):
        paths = attributed[owner]
        d = by_feature.get(owner)
        meta = f" · {d.status} · {', '.join(d.decisions[:3])}" if d else ""
        print(f"\n## {owner} — {len(paths)} file(s){meta}")
        for p in sorted(paths):
            print(f"- {p}")
    if unmapped:
        print(f"\n## UNMAPPED — {len(unmapped)} file(s)")
        if args.verbose:
            for p in sorted(unmapped):
                print(f"- {p}")
        else:
            tops = Counter(p.split("/", 1)[0] if "/" in p else "(root)" for p in unmapped)
            for top, n in sorted(tops.items()):
                print(f"- {top}: {n} file(s)")
            print("(full list: --verbose)")
    if args.drop_affordance_exempt:
        _drop_affordance_exempt(attributed)
    return 0


if __name__ == "__main__":
    sys.exit(main())
