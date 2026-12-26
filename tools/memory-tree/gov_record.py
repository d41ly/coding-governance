#!/usr/bin/env python3
"""gov_record.py — the one `record` write door (TOOL-dTotalRecall-2).

    python <prefix>/memory-tree/gov_record.py new <kind> --build <slug> --unit <id> --title <text>
                                              [--caused-by <target>] [--name <stem>] [--field <Name>=<value>]...
                                              [--edge "<anchor> <type>=<target>[,<target>]"]...
                                              [--reconstructed-from <sha> --source <path>... | --imported-from <path>]
    python <prefix>/memory-tree/gov_record.py new build-readme <slug> --asks <IDLIST>
    python <prefix>/memory-tree/gov_record.py new spec <id> --tier 1|2 [--order <n>] [--base <sha>]
    python <prefix>/memory-tree/gov_record.py new ask --build <slug> --family <FAMILY> --text <text> --sev <LEVEL> <why>
                                              [--clause <label> <value>]... [--unit] [--pointer <path>] [--keep <why>]
    python <prefix>/memory-tree/gov_record.py new shape-run --review <path>
    python <prefix>/memory-tree/gov_record.py new shape-run --act <act id> --build <slug> --unit <anchor unit id>
                                              [--field <Name>=<value>]...
    python <prefix>/memory-tree/gov_record.py find [<question> --terms <words>] [--kind <k>] [--tag <t>] [--build <slug>] [--paths <glob>] [--all]
    python <prefix>/memory-tree/gov_record.py show <key>[#<tag>][@<blob>]
    python <prefix>/memory-tree/gov_record.py budget --role <role> <key>...
    python <prefix>/memory-tree/gov_record.py door [--node <tag>] <ref> <expected sha or empty> <src or empty>

It stands in for `gov record` the way `gov_tag.py` stands in for `gov tag`, and runs in the repository at
the current directory. A kind is written here only where its `[[record-kind]]` row in `record-kinds.toml`
names `gov_record.py new <kind>` its writer: a kind with no row, or another door, exits 2 naming the
registry or that door, so a factory door's kind (`build_records.py new <kind>`) is refused naming it.

A `fields` kind is `build_records.write_new_record`: the row's template filled with each `--field`, a key
the row does not name following in the caller's order; the bytes parsed back by the kind's own check
before anything is written; a record of the kind whose content key matches is the same write, `exists`, the
key holding everything the caller supplies, the build, the unit, the title, the cause, the edges and the
fields, and neither `Made-by`, the date nor the minted `<n>` (TOOL-dTotalRecall-117);
then the build's lease or claim is read, the id minted by the row's `id-rule` (a typed kind's `<n>`
through `write_record`, an empty rule's `--name`, a `<FAMILY>-<slug>-<seq>` counter through
`gov-claim.sh ask`, the family the unit's) and the file written and staged, never committed. Its header
(TOOL-dTotalRecall-19): `**Made-by:**` and `**Caused-by:**` after the Serves line, a typed kind's as its
last fields; `--caused-by` (or a `Caused-by` field) is refused absent on a kind whose row is no `root`, and
refused where it is neither a family id the corpus defines nor a tracked record's stem; `Made-by` is
`lease-<slug>` under the build lease this session holds, else `owner`. Each `--edge` is a column-0
`**Edges:** <type>=<targets>` line under the heading of that anchor, refused for a type `edges.toml` lacks,
an anchor the record does not carry, a second line of one type under one heading or a target the edge
grammar cannot classify, nothing written. Every record it writes carries one origin, derived and never typed
(TOOL-dLinkedLibrary-8 S2): `written`; `reconstructed@<sha8> <sources>` under `--reconstructed-from <sha>
--source <path>...`, the sha a commit and each source a file at it; or `imported:<path>` under
`--imported-from <path>`, a tracked file outside the memory root; a typed kind's `- **Origin:**` field after
its `- **Made-by:**`, an untyped kind's `**Origin:**` line after its header lines, and `--field Origin=` refused
as `--field Made-by=` is. A kind whose
input is not a field list takes its handler in `KIND_HANDLERS`: `build-readme` and `spec` run the
`--new-build` and `--new-spec` scaffolds of `gen_build_index.py`, imported, every flag passed through, a new
README's front matter carrying `caused-by:`, its claim's `content-key` or else the writing session's id
(`derive_readme_cause`, TOOL-dWellOiledMachine-27 S5);
`ask` refuses a line break or row separator in any value and grades the clauses parsed back from the row
it would write by `asks.acceptance` before any mint (TOOL-dTotalRecall-41), then writes its ask and `SEV` rows
into the build's `BACKLOG.md` under an id the `--family` counter mints (TOOL-dTotalRecall-7), and under
`--keep <why>` a `KEEP` row after them, so a finished build may hold the ask (TOOL-aQueuedLanding-2), printing
`wrote <path> <id> key <key>` or `exists <path> <id> key <key>`, and `graded: not ready (R5)` under `grade`;
an ask already filed whose rows lack the `--sev` or the `--keep` supplied is refused, never `exists`, naming the row
to edit, or the row to write by hand where the ask has none of its class;
`shape-run` takes exactly one of two forms: `--review <path>` alone, a tracked review record whose one
`review-shape` line `shape_run.py` parses, its fields written through `write_new_record` (TOOL-dTotalRecall-11);
or `--act <act id> --build <slug> --unit <anchor unit id>` with the act form's `--field`s, `Kind` `act`, `Act`
and `Caused-by` the door's own (TOOL-dWellOiledMachine-962), each graded by `check_shape_run_fields`.

`new <kind> --help` of a kind with no handler also prints the kind's fields, its closed sets and one command line
that passes, each read from the row and `build_records.KINDS` (`render_kind_help`, TOOL-aStraightErrand-2).

Exit and stdout: 0 `wrote <path> key <content key>` · 0 `exists <path> key <content key>` · 2 `refused
<kind>: <why>` · 4 `waiting offline <ref>`, nothing written. A handler prints its scaffold's lines.
The read verbs write nothing in the tree (TOOL-dTotalRecall-9): `find` lists at most 40 records, or every
match under `--all`, which is refused beside a question, and never their content; `show` prints one record or
one section of it, and `budget` sums a role's read set against `memory.item-budget`; `record_find.py` beside
this door holds all three and says what each prints.
`door` is the coordination write's door (TOOL-dWellOiledMachine-58), `check_writer_binding`: exit 0 admitted, 1
`door — refused · <ref> · <reason>`, 2 `door — unread · <ref> · <why>` where git cannot say what the write is.
An admitted write whose messages hold a token shape is refused `token-shape <class id> …` (TOOL-dWellOiledMachine-57).
Under `build.unit-holders = "driver-only"`, read through `tree_lib.read_policy_value` and taken as `driver-only` where
it does not read, a unit lease written for a session that does not hold the build lease is refused `driver-only`
(`check_holder_lease`, TOOL-dWellOiledMachine-41 S3).
A write with no session id is the node writer's (TOOL-dWellOiledMachine-63), admitted under `--node <tag>` for
this node's records naming no session or the session of the run this host holds, and refused `no-session`
with no `--node`.
THE LIMIT: a process outside the door that holds push rights to the remote is not stopped; under Codex the git
boundary is the floor. A process on this host that unsets its session id writes as the node writer, for this
node's records and the hosted run's session only, the reach the `mine` row of `check_claim_writable` grants.
WHAT IT DOES NOT CHECK: whether a cause is reached
from a root, which `record_causes.py --check` grades; whether a record written by hand in a spelling the door
does not render says what a call says, since it keys as another record.
"""
from __future__ import annotations

import argparse
import pathlib
import subprocess
import sys

sys.dont_write_bytecode = True
KIT = pathlib.Path(__file__).resolve().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
import build_records  # noqa: E402  the record factory this door is grown from


def run_build_readme(root, argv):
    """`new build-readme <slug> --asks <IDLIST>`: the `--new-build` scaffold, whose slug claim is its
    authority (§4 "Minting")."""
    import gen_build_index as gbi  # noqa: E402  the scaffold, imported, never copied
    return gbi.cmd_new_build(str(root), gbi.load_conf(str(root)), gbi.read_new_build_args(argv))


def run_spec(root, argv):
    """`new spec <id> --tier 1|2 [--order <n>] [--base <sha>]`: the `--new-spec` scaffold, after the build's
    lease or claim reads."""
    import gen_build_index as gbi  # noqa: E402  the scaffold, imported, never copied
    from id_grammar import parse_id_parts  # noqa: E402  the one id parser (TOOL-dTotalRecall-53 S16)
    args = gbi.read_new_spec_args(argv)
    try:
        slug = parse_id_parts(args["id"], root)[1]
    except ValueError:   # an id the grammar refuses names no build; the scaffold refuses it with its reason
        slug = None
    if slug is not None:
        for line in build_records.check_mint_authority(root, slug):
            print(line)
    return gbi.cmd_new_spec(str(root), gbi.load_conf(str(root)), args)


def derive_ask_key(text, unit, pointer, clauses):
    """The content key of one ask: `build_records.derive_content_key("ask", …)` over its text, its `unit`
    marker (`unit` or empty), its pointer and each clause pair in written order. Its id, filed date and
    `SEV` and `KEEP` rows are not keyed, so a replayed filing derives the key the filed row re-derives, and
    `write_new_ask` compares those rows itself before it answers `exists`."""
    fields = [("text", text), ("unit", "unit" if unit else ""), ("pointer", pointer or "")]
    return build_records.derive_content_key("ask", fields + [(label, value) for label, value in clauses])


def render_backlog_text(prior, slug, ask_row, sev_row):
    """The build's `BACKLOG.md` with `ask_row` after the last row under `## Asks` and `sev_row`, which may carry
    a `KEEP` row on a line of its own, after the last row under `## Dispositions`, each heading made where
    absent and the file with its H1 where `prior` is None: the layout `unattended.sh#write_backlog_rows`
    writes, so both writers append alike."""
    import backlog  # noqa: E402  the headings, spelled once
    if prior is None:
        return f"# {slug} — asks\n\n{backlog.H_ASKS}\n{ask_row}\n\n{backlog.H_DISPOSITIONS}\n{sev_row}\n"
    lines = [ln[:-1] if ln.endswith("\r") else ln for ln in prior.split("\n")]
    if lines and lines[-1] == "":
        lines.pop()
    ai = next((i for i, ln in enumerate(lines) if ln == backlog.H_ASKS), None)
    di = next((i for i, ln in enumerate(lines) if ln == backlog.H_DISPOSITIONS), None)
    at = dl = None
    if ai is not None:
        stop = di if di is not None and di > ai else len(lines)
        at = max([ai] + [i for i in range(ai + 1, stop) if lines[i].strip()])
    if di is not None:
        dl = max([di] + [i for i in range(di + 1, len(lines)) if lines[i].strip()])
    out = []
    for i, ln in enumerate(lines):
        if ai is None and i == di:
            out += [backlog.H_ASKS, ask_row, ""]
        out.append(ln)
        if i == at:
            out.append(ask_row)
        if i == dl:
            out.append(sev_row)
    if ai is None and di is None:
        out += ["", backlog.H_ASKS, ask_row]
    if di is None:
        out += ["", backlog.H_DISPOSITIONS, sev_row]
    return "\n".join(out) + "\n"


def check_rows_added(before, after, ask_id, level, keep=False):
    """What `after` adds to `before` (two `backlog.parse_file` results, `before` None for an absent file),
    where the ask door writes exactly one ask `ask_id` and one verb row, its `SEV` row at `level`, and under
    `keep` a second verb row, its `KEEP` row: an empty string where it adds exactly those, else what it added
    (TOOL-dTotalRecall-41 S3, TOOL-aQueuedLanding-2 S8).
    WHAT IT DOES NOT CHECK: a row of `before` that `after` rewrites in place, since it counts and names."""
    import backlog  # noqa: E402  the SEV verb, spelled once
    asks = len(after.asks) - (len(before.asks) if before is not None else 0)
    rows = len(after.rows) - (len(before.rows) if before is not None else 0)
    named = [x for x in after.asks if x.id == ask_id]
    sevs = [r for r in after.rows if r.verb == backlog.SEV_VERB and r.target == ask_id and r.value == level]
    keeps = [r for r in after.rows if r.verb == "KEEP" and r.target == ask_id]
    if asks == 1 and rows == 1 + keep and len(named) == 1 and len(sevs) == 1 and len(keeps) == keep:
        return ""
    return (f"add {asks} ask(s) and {rows} verb row(s), {len(named)} ask(s) {ask_id}, {len(sevs)} SEV row(s) "
            f"at {level} and {len(keeps)} KEEP row(s) naming it, where one ask, one SEV row and "
            f"{'one' if keep else 'no'} KEEP row are added")


def write_new_ask(root, argv):
    """`new ask --build <slug> --family <FAMILY> --text <text> --sev <LEVEL> <why> [--clause <label> <value>]…
    [--unit] [--pointer <path>] [--keep <why>]`: the ask kind's handler (TOOL-dTotalRecall-7 S2, §4 "The door
    verb";
    TOOL-dTotalRecall-41 §4 "The handler's order"). In order: the arguments, `--family` one the conf's
    `FAMILIES` declares; `backlog.check_row_value` on every value; `asks.acceptance` read; the build's
    `BACKLOG.md` parsed once, both rows rendered under the provisional id `<FAMILY>-<slug>-0` into the
    would-be file and parsed, which must add exactly that ask, its `SEV` row and the `KEEP` row `--keep`
    asks for (`check_rows_added`); that
    parsed ask's clauses, through `derive_clauses`, graded by `backlog.check_ask_acceptable`, a false grade
    under `refuse` the refusal, before any listing, mint or write; the listing of the before-parse, an ask of
    the content key `exists` where its rows in this file hold the `--sev` and any `--keep` supplied, and a
    refusal where they do not, naming the ask and each row not written, beside the filed row of its class
    (severity or status) to edit, since two of one class on one ask are V4; the counter mint
    `build_records.write_seq_mint`; both rows rendered under the minted id, written by compare-and-swap (TOOL-dTotalRecall-53 S40): the file re-read just before the
    write, a refusal where its bytes moved since the parse, then `legacy_ledger._write_atomic`'s temp file
    and `os.replace`; staged and parsed back to the same count, the file put back as it was where git will
    not stage it, the ValueError naming git's refusal (TOOL-dTotalRecall-121 S3), or where the read-back
    fails, which prints `refused ask:` naming the file and exits 3; each undo is
    `build_records.write_prior_bytes`, which leaves a file another writer moved as it stands and says so
    (TOOL-dTotalRecall-122 S1). ValueError for every other refusal, exit 2; a refusal after the mint leaves
    the minted id unused.
    WHAT IT DOES NOT CHECK: a SEV or KEEP row for a filed ask in another build's file, which a replay reads as
    missing; an ask of the same key filed on another branch, which the counter hands the
    same id; an ask of the same text whose clauses differ, which is another key; the rows rendered under the
    minted id, which are counted and keyed, never graded; an ask the file already holds under the
    provisional id, which the offline mint never hands out and whose clauses would merge into the grade."""
    import datetime
    import backlog  # noqa: E402  the predicate, the renderers and the parser, spelled once
    from tree_lib import read_policy_value  # noqa: E402  the kit's one policy read
    ap = argparse.ArgumentParser(prog="gov_record.py new ask", allow_abbrev=False)
    for flag in ("--build", "--family", "--text", "--pointer"):
        ap.add_argument(flag)
    ap.add_argument("--sev", nargs=2, metavar=("LEVEL", "WHY"))
    ap.add_argument("--clause", nargs=2, action="append", default=[], metavar=("LABEL", "VALUE"))
    ap.add_argument("--unit", action="store_true")
    ap.add_argument("--keep", metavar="WHY")
    a = ap.parse_args(argv)
    conf = build_records.read_design_conf(root)
    families = [p.split(":", 1)[1] for p in (conf.get("FAMILIES") or "").split() if ":" in p]
    if not a.family:
        raise ValueError(f"--family <FAMILY> is required, one of the conf's FAMILIES: {' '.join(families) or 'none'}")
    if a.family not in families:
        raise ValueError(f"--family {a.family} is no family the conf's FAMILIES declare: "
                         f"{' '.join(families) or 'none'}")
    for flag, value in (("--build", a.build), ("--text", a.text)):
        if not value:
            raise ValueError(f"{flag} is required")
    if not a.sev:
        raise ValueError(f"--sev <LEVEL> <why> is required, LEVEL one of {' '.join(backlog.SEVERITIES)}")
    if not build_records.SLUG.match(a.build):
        raise ValueError(f"--build {a.build!r} is not a build slug")
    level, why = a.sev
    if level not in backlog.SEVERITIES:
        raise ValueError(f"--sev {level} is no level of {' '.join(backlog.SEVERITIES)}")
    bad = [label for label, _ in a.clause if label not in backlog.CLAUSE_LABELS]
    if bad:
        raise ValueError(f"--clause {' '.join(bad)} is no label of {' '.join(backlog.CLAUSE_LABELS)}")
    pairs = [(label, value) for label, value in a.clause]
    keep = a.keep is not None
    given = [("--text", a.text), ("--sev why", why)] + ([("--pointer", a.pointer)] if a.pointer is not None else [])
    given += [("--keep", a.keep)] if keep else []
    for name, value in given + [(f"--clause {label}", value) for label, value in pairs]:
        if not value.strip():
            raise ValueError(f"{name}: a value is not empty")
        backlog.check_row_value(name, value)
    memory_root = (conf.get("MEMORY_ROOT") or "memory").strip().strip("/")
    if not pathlib.Path(root, memory_root, "builds", a.build).is_dir():
        raise ValueError(f"{memory_root}/builds/{a.build}/ is no build folder of this tree")
    try:
        grammar = backlog.build_grammar(families)
    except backlog.Problem as exc:
        raise ValueError(f"the conf's FAMILIES do not compile: {exc}") from None

    try:
        value = read_policy_value("asks.acceptance", root)
    except (LookupError, ValueError) as exc:
        raise ValueError(f"asks.acceptance did not read, so no ask is filed on a guessed value: {exc}") from None
    if value not in ("refuse", "grade"):
        raise ValueError(f"asks.acceptance reads {value!r}, neither refuse nor grade")
    key = derive_ask_key(a.text, a.unit, a.pointer, pairs)

    rel = f"{memory_root}/builds/{a.build}/BACKLOG.md"
    path = pathlib.Path(root, rel)
    held = path.read_bytes() if path.is_file() else None
    prior = held.decode("utf-8") if held is not None else None
    before = backlog.parse_file(rel, prior, grammar) if prior is not None else None
    today = datetime.date.today().isoformat()

    def render_rows(ask_id):
        """The would-be file with the ask, its `SEV` row and any `KEEP` row rendered under `ask_id`, through the
        module so a rebound renderer is the one read."""
        kept = "\n" + backlog.render_status_row("KEEP", ask_id, a.keep) if keep else ""
        return render_backlog_text(prior, a.build, backlog.render_ask_row(ask_id, today, a.text, a.unit,
                                                                          a.pointer or "", pairs),
                                   backlog.render_sev_row(ask_id, level, why) + kept)

    provisional = f"{a.family}-{a.build}-0"
    would = backlog.parse_file(rel, render_rows(provisional), grammar)
    wrong = check_rows_added(before, would, provisional, level, keep)
    if wrong:
        raise ValueError(f"the rows rendered under the provisional id {provisional} {wrong}, so nothing was "
                         f"minted or written")
    ready = backlog.check_ask_acceptable(
        backlog.derive_clauses(backlog.build_corpus([would])).get(provisional, {}))
    if not ready and value == "refuse":
        raise ValueError(f"asks.acceptance is refuse and the ask {a.text!r} states no acceptance: it states "
                         f"`accept <what done looks like>` or a `seen … run`, `seen <locator> run <command>`, "
                         f"each a --clause")
    for ask in before.asks if before is not None else ():
        if derive_ask_key(ask.text, ask.unit, ask.pointer, ask.clauses) == key:
            rows, cure = [r for r in before.rows if r.target == ask.id], []
            for r in would.rows:
                if r.target == provisional and (r.verb, r.value, r.why) not in {(h.verb, h.value, h.why) for h in rows}:
                    new, old = r.raw.replace(provisional, ask.id, 1), next((h.raw for h in rows if h.cls == r.cls), "")
                    cure.append(f"edit its row `{old}` to `{new}`" if old else   # a second row of one class is V4
                                f"write by hand, under {backlog.H_DISPOSITIONS}, `{new}`")
            if cure:   # the key leaves these out, so `exists` alone would drop them unsaid
                raise ValueError(f"{rel} already holds this ask as {ask.id}, and its rows there lack what this call "
                                 f"supplies, so {' and '.join(cure)}")
            print(f"exists {rel} {ask.id} key {key}")
            return 0

    word, said, lines = build_records.write_seq_mint(root, a.family, a.build, key)
    for line in lines:
        print(line)
    if word == "waiting":
        print(said)
        return 4
    from legacy_ledger import _write_atomic  # noqa: E402  the kit's one temp-file-and-replace write
    now = path.read_bytes() if path.is_file() else None   # S40: compare, then swap, the file as parsed or nothing
    if now != held:
        raise ValueError(f"{rel} moved since it was parsed, another writer's bytes in it, so nothing was written and "
                         f"{said} stays unused: file the ask again")
    wrote = render_rows(said).encode("utf-8")
    _write_atomic(path, wrote)
    refused = build_records.add_to_index(root, rel)
    if refused:   # TOOL-dTotalRecall-121 S3: the file as it was, the minted id unused
        undone = build_records.write_prior_bytes(root, rel, wrote, held)
        raise ValueError(f"{rel} was not staged, {undone} and {said} stays unused: {refused}")
    back = backlog.parse_file(rel, path.read_bytes().decode("utf-8"), grammar)
    wrong = check_rows_added(before, back, said, level, keep)
    asks = [x for x in back.asks if x.id == said]
    if wrong or derive_ask_key(asks[0].text, asks[0].unit, asks[0].pointer, asks[0].clauses) != key:
        undone, refused = build_records.write_prior_bytes(root, rel, wrote, held), ""
        if not undone.startswith("so it was "):   # TOOL-dTotalRecall-122 S1: another writer's bytes, staged with these
            undone = undone.removesuffix(", unstaged") + ", still staged"
        else:
            undone = "so the rows were removed and the file put back as it was"
            if held is None:
                subprocess.run(["git", "rm", "-q", "--cached", "-f", "--", rel], cwd=str(root), capture_output=True,
                               check=False)
            else:
                refused = build_records.add_to_index(root, rel)
        print(f"refused ask: {rel} did not read {said} back as one ask of key {key} and one SEV row at {level}"
              f"{' and one KEEP row' if keep else ''}: "
              f"the written rows {wrong or 'read another key'}, {undone}" + (f", not staged: {refused}" if refused else ""))
        return 3
    print(f"wrote {rel} {said} key {key}")
    if not ready:
        print("graded: not ready (R5)")
    return 0


def write_shape_run(root, review):
    """`new shape-run --review <path>`: one review exit's `review-shape` line as a shape-run record
    (TOOL-dTotalRecall-11 S4). `review` is a tracked file of a `<memory root>/builds/<slug>/reviews/` folder,
    read from the working copy; its one column-0 line is taken by `shape_run.read_shape_line` and parsed by
    `parse_shape_line`, and the record written by `build_records.write_new_record` under `<slug>`, serving
    the first id of the review's `**Serves:**` line with its `@rev-<N>` pin cut (§8 F5), titled with the
    review's stem, its fields the line's in line order and `Caused-by` that stem. The content key makes a
    second call for the same line `exists`. ValueError for every refusal, nothing written.
    WHAT IT DOES NOT CHECK: that the line is the one the review's harness printed."""
    import re
    import shape_run  # noqa: E402  the line's one grammar
    from tree_lib import read_bindings  # noqa: E402  the Serves line's one reader
    conf = build_records.read_design_conf(root)
    memory_root = (conf.get("MEMORY_ROOT") or "memory").strip().strip("/")
    where = f"a tracked file of a {memory_root}/builds/<slug>/reviews/ folder"
    path = pathlib.Path(review)
    path = (path if path.is_absolute() else pathlib.Path.cwd() / path).resolve()
    try:
        rel = path.relative_to(pathlib.Path(root).resolve()).as_posix()
    except ValueError:
        raise ValueError(f"--review {review} is not {where}") from None
    m = re.fullmatch(re.escape(memory_root) + r"/builds/(?P<slug>[^/]+)/reviews/(?P<stem>[^/]+)\.md", rel)
    tracked = subprocess.run(["git", "ls-files", "--", f":(literal){rel}"], cwd=str(root), capture_output=True,
                             text=True, encoding="utf-8").stdout.strip()
    if not m or tracked != rel or not path.is_file():
        raise ValueError(f"--review {review} is not {where}")
    try:
        line = shape_run.read_shape_line(path.read_bytes().decode("utf-8"))
    except UnicodeDecodeError:
        raise ValueError(f"{rel} is not UTF-8 text") from None
    except ValueError as exc:
        raise ValueError(f"{rel} carries {exc}") from None
    try:
        parsed = shape_run.parse_shape_line(line)
    except ValueError as exc:
        raise ValueError(f"the {shape_run.LINE_HEAD} line of {rel} is refused at {exc}") from None
    binding = read_bindings(str(root), [rel], dict(conf, MEMORY_ROOT=memory_root)).get(rel) or {}
    if binding.get("state") != "bound":
        raise ValueError(f"{rel} binds no unit on its **Serves:** line: {binding.get('why') or 'not read'}")
    fields = [(shape_run.derive_record_field(name), parsed[name.replace("-", "_")])
              for name, _p, _o in shape_run.SHAPE_FIELDS if name.replace("-", "_") in parsed]
    fields.append(("Caused-by", m.group("stem")))
    return print_written(*build_records.write_new_record(root, shape_run.KIND, m.group("slug"), binding["ids"][0],
                                                         m.group("stem"), fields))


def write_act_shape_run(root, act, build, unit, fields):
    """`new shape-run --act <act> --build <slug> --unit <unit> --field <Name>=<value>...`: one non-review act's
    row as a shape-run record's act form (TOOL-dWellOiledMachine-962 S3), `Kind` `act`, `Act` the act id and
    `Caused-by` the anchor unit, each the door's and refused as a `--field`, the fields in `SHAPE_ACT_FIELDS`'
    order, written by `build_records.write_new_record` titled with the act id, so a second call with the same
    arguments is `exists`. The form's own refusals are `check_shape_run_fields`', through the door's check.
    ValueError for every refusal, nothing written."""
    import shape_run  # noqa: E402  the kind's name
    door = [k for k, _v in fields if k in ("Kind", "Act", "Caused-by")]
    if door:
        raise ValueError(f"--field {door[0]}: the door writes Kind, Act and Caused-by, from --act and --unit")
    rank = {f: i for i, f in enumerate(build_records.SHAPE_ACT_FIELDS)}
    ordered = sorted([("Kind", "act"), *fields, ("Act", act), ("Caused-by", unit)],
                     key=lambda kv: rank.get(kv[0], len(rank)))
    return print_written(*build_records.write_new_record(root, shape_run.KIND, build, unit, act, ordered))


def read_field_flags(spelled):
    """`[(Name, value)]` of the `--field <Name>=<value>` values, in the order given; ValueError for one that is
    not `<Name>=<value>`."""
    fields = []
    for flag in spelled:
        key, eq, value = flag.partition("=")
        if not eq or not key:
            raise ValueError(f"--field {flag!r} is not <Name>=<value>")
        fields.append((key, value))
    return fields


def run_shape_run(root, argv):
    """`new shape-run`, exactly one of `--review <path>` (`write_shape_run`) and `--act <act>` with `--build`,
    `--unit` and its `--field`s (`write_act_shape_run`); any other mix is a usage refusal."""
    ap = argparse.ArgumentParser(prog="gov_record.py new shape-run", allow_abbrev=False)
    one = ap.add_mutually_exclusive_group(required=True)
    one.add_argument("--review")
    one.add_argument("--act")
    ap.add_argument("--build")
    ap.add_argument("--unit")
    ap.add_argument("--field", action="append", default=[])
    a = ap.parse_args(argv)
    if a.review is not None:
        if a.build or a.unit or a.field:
            ap.error("--review takes no --build, --unit or --field: its review record gives them")
        return write_shape_run(root, a.review)
    if not a.build or not a.unit:
        ap.error("--act takes --build <slug> and --unit <anchor unit id>")
    return write_act_shape_run(root, a.act, a.build, a.unit, read_field_flags(a.field))


def render_kind_help(row):
    """What the kind of the registry `row` wants, the epilog of `new <kind> --help` (TOOL-aStraightErrand-2): its
    fields in order without `Serves`, which the door writes, each closed set of its `build_records.KINDS` entry, the
    `--name` a row with an empty `id-rule` needs, and one command line, a closed field at its set's first value,
    any other at the entry's `example` or `<text>`."""
    kind, entry = row["name"], build_records.KINDS.get(row["name"], {})
    fields = [f for f in (row.get("schema") or {}).get("fields", []) if f != "Serves"]
    closed = dict(entry.get("closed", ()))
    values = {**{f: allowed[0] for f, allowed in closed.items()}, **entry.get("example", {})}
    lines = [f"the fields of {kind}, each required, in order: {' · '.join(fields) or 'none'}"]
    lines += [f"  {f} is one of: {' · '.join(allowed)}" for f, allowed in closed.items()]
    command = [f'python "{pathlib.Path(sys.argv[0]).as_posix()}" new {kind} --build "<slug>" --unit "<unit id>"',
               '--title "<text>" --caused-by "<unit id>"']
    fill = "<slug> and <unit id>"
    if not row.get("id-rule"):
        fill = "<slug>, <unit id> and <stem>"
        lines.append(f"--name <stem> is needed: the record is <stem>.md, and its path matches {row['home']}")
        command.append('--name "<stem>"')
    command += [f'--field "{f}={values.get(f, "<text>")}"' for f in fields if f != "Caused-by"]
    return "\n".join([*lines, "", f"a command line that passes once {fill} are filled in, <text> being any one line:", "  " + " ".join(command)])


def print_written(word, said, key, lines):
    """The door's report of one `write_new_record` result: the authority's lines, then `waiting <ref>` exit 4,
    or `<word> <path> key <key>` exit 0."""
    for line in lines:
        print(line)
    if word == "waiting":
        print(said)
        return 4
    print(f"{word} {said} key {key}")
    return 0


#: The kinds whose input is no field list, each a handler taking the repository and its own arguments.
KIND_HANDLERS = {"build-readme": run_build_readme, "spec": run_spec, "ask": write_new_ask, "shape-run": run_shape_run}


def run_read_verb(root, verb, argv):
    """`find`, `show` and `budget` (TOOL-dTotalRecall-9 S3, S5, S6): `record_find`'s, printed; a refusal
    exits 2 naming what refused."""
    import record_find  # noqa: E402  the finder, beside this door
    ap = argparse.ArgumentParser(prog=f"gov_record.py {verb}", allow_abbrev=False)
    if verb == "find":
        ap.add_argument("question", nargs="?")
        ap.add_argument("--terms", action="append", default=[])
        for flag in ("--kind", "--tag", "--build", "--paths"):
            ap.add_argument(flag)
        ap.add_argument("--all", action="store_true")
    elif verb == "show":
        ap.add_argument("address")
    else:
        ap.add_argument("--role", required=True)
        ap.add_argument("keys", nargs="+")
    a = ap.parse_args(argv)
    try:
        if verb == "find":
            terms = [t for spelled in a.terms for t in spelled.split()]
            lines, rc = record_find.run_find(root, a.question, terms, kind=a.kind, tag=a.tag, build=a.build,
                                             paths=a.paths, uncapped=a.all), 0
        elif verb == "show":
            sec = record_find.read_section(root, a.address)
            lines, rc = [f"origin {sec['origin']}", sec["text"]], 0   # TOOL-dLinkedLibrary-9 S5: every slice opens with it
        else:
            rc, lines = record_find.check_read_set(root, a.role, a.keys)
    except record_find.FindError as exc:
        print(f"refused {verb}: {exc}")
        return 2
    for line in lines:
        print(line)
    return rc


#: The closing verbs (TOOL-dWellOiledMachine-58 S6): a `GOV_DOOR_VERB` named here may prune its own build's mail
#: and tombstone a unit lease its quiesce record names; dShippedRelease's `deploy.unlease` and dTendedCadence's
#: prune each join in their own unit. A name outside the tuple is no closing verb.
DOOR_CLOSING_VERBS = ("life.unlease",)
#: The coordination namespaces the session rule judges (S2); TOOL-dWellOiledMachine-992 S3 adds the life requests and
#: the one attendance ref, spelled exact because no ref sits under it.
DOOR_NAMESPACES = ("refs/gov/leases/", "refs/gov/mail/", "refs/gov/requests/", "refs/gov/runs/", "refs/gov/life/",
                   "refs/gov/attendance")
#: The namespaces the fleet-tag rule judges (TOOL-dWellOiledMachine-992 S3), which reads no session, so the sessionless
#: supervisor's binding write is admitted as the node writer's is; every other ref under `refs/gov/` is scanned only.
FLEET_NAMESPACES = ("refs/gov/bindings/", "refs/gov/decisions/")
#: The scan population of each namespace (TOOL-dWellOiledMachine-90 S52), one per namespace the door scans; a lease or
#: run record, matched by none, is `beat` under a beat or renew verb and `lease` otherwise.
PAYLOAD_NAMESPACES = (("refs/gov/mail/", "mail"), ("refs/gov/requests/", "request"), ("refs/gov/life/", "life"),
                      ("refs/gov/attendance", "attendance"), ("refs/gov/bindings/", "binding"),
                      ("refs/gov/decisions/", "decision"))


def resolve_door_entry(ref, entries):
    """TWO ENTRY KINDS (TOOL-dWellOiledMachine-84 S1): the first of `entries` that `ref` falls under, else None. An
    entry ending in `/` is a prefix, matching every ref under it; any other entry is one ref, matching it exactly, so
    `refs/gov/attendance` matches that ref and never a longer one it begins."""
    return next((e for e in entries if (ref.startswith(e) if e.endswith("/") else ref == e)), None)


#: Seconds each of the door's local reads, a git call or the binding read, may take before it reads unread
DOOR_BOUND = 120


class DoorUnread(Exception):
    """git could not say what the write is: the door's exit 2."""


def run_door_git(args):
    """git's stdout for `args` in the working directory; DoorUnread naming the call where git refuses."""
    try:
        p = subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=DOOR_BOUND)
    except subprocess.TimeoutExpired:
        raise DoorUnread(f"git {' '.join(args)} did not exit within {DOOR_BOUND}s") from None
    if p.returncode != 0:
        raise DoorUnread(f"git {' '.join(args)} exited {p.returncode}: {p.stderr.strip()[-160:]}")
    return p.stdout


def read_door_record(sha):
    """The `key: value` lines of commit `sha`'s message body, the first of each key kept."""
    text = run_door_git(["cat-file", "commit", sha]).replace("\r\n", "\n")
    body = text.split("\n\n", 1)[1] if "\n\n" in text else ""
    keys = {}
    for line in body.split("\n"):
        key, sep, value = line.partition(": ")
        if sep and key and " " not in key and key not in keys:
            keys[key] = value.strip()
    return keys


def derive_ref_segment(text):
    """`unattended.sh#derive_ref_segment` in Python: every byte outside [A-Za-z0-9_-] as %HH."""
    ok = set(b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_-")
    return "".join(chr(b) if b in ok else f"%{b:02X}" for b in text.encode("utf-8"))


def read_lease_slug(ref):
    """The build slug of a `refs/gov/leases/<slug>/build` or `.../<slug>/unit/<id>` ref, else None."""
    parts = ref[len("refs/gov/leases/"):].split("/")
    if len(parts) == 2 and parts[1] == "build" or len(parts) == 3 and parts[1] == "unit":
        return parts[0]
    return None


def read_writer_binding(sid):
    """The header of `sid`'s I17 session binding (TOOL-dWellOiledMachine-12 S1) read through `session_binding.py
    read <sid>`, a subprocess, since a kit imports no sibling kit; None where there is none."""
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    try:
        rt = resolve_kit_dir("runtime", "session_binding.py", KIT)
    except LookupError as exc:
        raise DoorUnread(f"no runtime kit resolves, so no session binding reads: {exc}") from None
    try:
        p = subprocess.run([sys.executable, str(pathlib.Path(rt, "session_binding.py")), "read", sid],
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=DOOR_BOUND)
    except subprocess.TimeoutExpired:
        raise DoorUnread(f"the binding of {sid} did not read within {DOOR_BOUND}s") from None
    if p.returncode != 0:
        return None
    header = {}
    for line in p.stdout.replace("\r\n", "\n").split("\n"):
        if line.startswith("## ") or line == "<!-- card -->":
            break
        key, sep, value = line.partition(": ")
        if sep:
            header[key] = value.strip()
    return header


def read_build_holder(root, slug, sessions=None):
    """True where this session holds the build lease of `slug`: `placement.read_lease_class` reads it `mine`, as
    `build_records.read_mint_authority` reads it; `free` or any fact is no holder. `sessions`, the node writer's,
    is compared in place of this session: a holder where any of them reads `mine`, `absent` never one."""
    from backlog import resolve_kit_dir   # noqa: E402
    try:
        loop = resolve_kit_dir("loop", "placement.py", KIT)
    except LookupError:
        return False
    if str(loop) not in sys.path:
        sys.path.insert(0, str(loop))
    import placement  # noqa: E402  the loop kit's lease comparison, kept one
    if sessions is None:
        return placement.read_lease_class(root, slug) == "mine"
    return any(placement.read_lease_class(root, slug, s) == "mine" for s in sessions if s != "absent")


def read_node_writer(root, ref, node):
    """THE NODE WRITER (TOOL-dWellOiledMachine-63 S2): the writer `(sessions, node, prior, keepalive)` of a
    coordination write made with no `CLAUDE_CODE_SESSION_ID`, `node` the door's `--node` tag, this node's
    `resolve_fleet_tag`, and `sessions` the literal `absent` plus, where `ref` names a build slug (a build or unit
    lease, a legacy run record, a mail ref), the session `build_records.read_run_facts` answers for it, the run this
    host holds. TOOL-dWellOiledMachine-87 S1, S2: `prior` that run's `prior-session` members, split on single spaces,
    an empty value or a missing line the empty set, and `keepalive` its `keepalive:` fact, a missing line the empty
    value, as `unattended.sh#check_claim_writable` reads both.
    None where `node` is no fleet tag, one lower-case letter, so the door refuses `no-session` as with no `--node`.
    THE LIMIT: a process on this host that unsets its session id writes as this writer, for this node's records
    and the hosted run's sessions under its keepalive only, the reach `check_claim_writable`'s `mine` row grants
    the tick, `door_fixture.py --case node-parity` pinning the two."""
    if len(node or "") != 1 or not "a" <= node <= "z":
        return None
    parts = ref.split("/")
    if ref.startswith("refs/gov/leases/"):
        slug = read_lease_slug(ref)
    elif ref.startswith(("refs/gov/mail/", "refs/gov/runs/")) and len(parts) > 3:
        slug = parts[3]
    else:
        slug = None
    facts = (build_records.read_run_facts(root, slug) if slug and build_records.SLUG.match(slug) else None) or {}
    run = facts.get("session")
    prior = tuple(s for s in facts.get("prior-session", "").split(" ") if s)
    return ("absent",) + ((run,) if run and run != "absent" else ()), node, prior, facts.get("keepalive", "")


def check_node_keepalive(rec, keepalive, claim=False):
    """TOOL-dWellOiledMachine-87 S2: True where the node writer's record or tip `rec` passes the run's keepalive bound.
    Its `session` a run session, never `absent`, and its `keepalive` key carried, that key must equal `keepalive`,
    the hosted run's fact. A CLAIM record, a lease or run record `check_claim_writable` reads (`claim`), carrying
    no `keepalive` key, or read under a missing or empty fact, refuses, as the `mine` rows refuse it
    (TOOL-dWellOiledMachine-94 S34); any other record carrying no key, or under `session: absent`, is judged by its
    `fleet-tag` and `session` alone. The caller has already found `rec`'s session among the writer's sessions."""
    if claim and ("keepalive" not in rec or not keepalive):
        return False
    return rec.get("session", "absent") == "absent" or "keepalive" not in rec or rec["keepalive"] == keepalive


def read_build_files(root, slug, kind):
    """The text of each `<memory root>/builds/<slug>/build/<date>-build-<id>-<kind>-<n>.md` record in the working
    tree, oldest first: by its date, then its `<n>`."""
    import re
    conf = build_records.read_design_conf(root)
    folder = pathlib.Path(root, (conf.get("MEMORY_ROOT") or "memory").strip().strip("/"), "builds", slug, "build")

    def derive_order(p):
        m = re.search(r"-(\d+)\.md$", p.name)
        return p.name[:10], int(m.group(1)) if m else 0
    return [p.read_bytes().decode("utf-8", "replace") for p in sorted(folder.glob(f"*-{kind}-*.md"), key=derive_order)]


def read_field_lines(text, name):
    """Each value of a `**<name>:**` line of a record's text, bare or as a `- ` list item."""
    head = f"**{name}:**"
    lines = (ln[2:] if ln.startswith("- ") else ln for ln in text.replace("\r\n", "\n").split("\n"))
    return [ln[len(head):].strip() for ln in lines if ln.startswith(head)]


def check_quiesce_names(root, slug, ref):
    """True where the build's newest `quiesce` record (S8) names `ref` `ack` or `ceiling` on its `Unit-leases`
    line, one `<ref> ack <id>` or `<ref> ceiling <utc>` entry per held unit lease, `;`-separated."""
    recs = read_build_files(root, slug, "quiesce")
    if not recs:
        return False
    for line in read_field_lines(recs[-1], "Unit-leases"):
        for entry in line.split(";"):
            words = entry.split()
            if len(words) >= 2 and words[0] in (ref, ref[len("refs/gov/leases/"):]) and words[1] in ("ack", "ceiling"):
                return True
    return False


def check_writer_binding(ref, expected, src, binding, verb, node=""):
    """THE DOOR (TOOL-dWellOiledMachine-58 S1, I32): None where the write of `ref` from `expected` (the tip read,
    empty for a create) to `src` (empty for a delete) is admitted to the writer whose session binding header is
    `binding`, under `GOV_DOOR_VERB` `verb`; else the one reason word. DoorUnread where git cannot say.
    THE NODE WRITER (TOOL-dWellOiledMachine-63 S3, S4): `binding` None with a `node` tag is the sessionless writer
    `read_node_writer` reads, `(sessions, node)`, judged by the rules below with a session of `sessions` standing
    wherever they name the writer's session: its mail ref's segment and sender, its record's `session`, its
    tombstone's tip, which must also carry `fleet-tag` `node`, and its holder clause; its closing build is the
    ref's own, and it has no owner path. With no `node` and no binding, `no-binding`. TOOL-dWellOiledMachine-87 S1 to
    S3: its record's `session` and its tombstone's tip may also name a prior-session member, outside
    `lease.take-over`, and either under a run session carrying a `keepalive` must carry the run's, a lease or run
    record always (`check_node_keepalive`, TOOL-dWellOiledMachine-94 S34), else `cross-session` and
    `forged-tombstone` as before.
    S3, THE WRITE RULE: each first-parent commit of `<expected>..<src>` is judged, and on a create the chain down
    to its root, except under `refs/gov/leases/` and `refs/gov/runs/`, whose create is parented on the feed's or
    the legacy tip, so `src` alone is judged there. A mail write is admitted only on
    `refs/gov/mail/<slug>/<binding node>/<derive_ref_segment(binding session)>`, its `from-tag` and
    `from-session` naming the same; a lease, run or request record only where its `session` and `fleet-tag`
    keys, those it carries, name the writer, so a run claim's `session` copied from its run-state file is
    compared with the writer alone (§8 F9); else `cross-session`.
    S4, THE TOMBSTONE RULE: a `refs/gov/leases/` record whose `status` is `landed` or `withdrawn` is admitted
    where the tip read names the writer, under `lease.take-over`, or under a closing verb with the writer
    holding the build lease and, for a unit lease another holds, the build's newest quiesce record naming it
    `ack` or `ceiling`; else `forged-tombstone`.
    S5, THE PRUNE RULE: an empty `src` deletes. A mail ref of a build other than the binding's `build`, the
    closing build, is `delete-refused` before any holder check; of that build it is admitted under a closing
    verb (`not-closing-verb`), every message id on it copied to a `mailbox-message` record (`not-copied`) and
    the writer holding the build lease or acting as the owner's guarded command, an `owner: yes` binding
    with the door's stderr a terminal (`not-holder`). `lease.prune` of a `refs/gov/leases/run/` or legacy
    `refs/gov/runs/` ref is admitted as TOOL-dPlacedRequest-16 S7 states it; every other delete is
    `delete-refused`.
    THE LIMIT: a process outside the door that holds push rights to the remote is not stopped, and
    `GOV_DOOR_VERB` and the binding file are this node's to forge; the git boundary is the floor.
    THE TOKEN-SHAPE ARM (TOOL-dWellOiledMachine-57 S2): a write the rules above admit, its `src` non-empty, is
    then scanned by `check_payload_shape`, a hit refusing `token-shape <class id> … · population <population>`.
    WHAT IT DOES NOT CHECK: an act binding (TOOL-dWellOiledMachine-7)."""
    if binding is None and not node:
        return "no-binding"
    root = pathlib.Path(run_door_git(["rev-parse", "--show-toplevel"]).strip())
    held = None   # the holder clause's sessions: None is this session's own
    keepalive = None   # the node writer's run keepalive (TOOL-dWellOiledMachine-87 S2): None binds none
    if binding is None:
        writer = read_node_writer(root, ref, node)
        if writer is None:
            return "no-session"
        sessions, node, prior, keepalive = writer
        held = sessions
    else:
        sessions, node, prior = (binding.get("session", ""),), binding.get("node", ""), ()
    # TOOL-dWellOiledMachine-87 S1, S3: the write rule and tombstone rule (a) read the prior-session members too,
    # never under a take-over, as the `mine` row reads one only outside `take-over` mode; the holder clause and a
    # mail ref's segment keep `sessions` alone.
    judged = sessions + (prior if verb != "lease.take-over" else ())
    if not src:
        if ref.startswith("refs/gov/mail/"):
            slug = ref[len("refs/gov/mail/"):].split("/")[0]
            if binding is not None and slug != binding.get("build"):
                return "delete-refused"
            if verb not in DOOR_CLOSING_VERBS:
                return "not-closing-verb"
            chain = run_door_git(["rev-list", "--first-parent", expected]).split()
            ids = {read_door_record(c).get("id") for c in chain}
            copied = {i for t in read_build_files(root, slug, "mailbox-message") for i in read_field_lines(t, "Id")}
            if not ids <= copied:
                return "not-copied"
            owner = binding is not None and binding.get("owner") == "yes" and sys.stderr.isatty()
            return None if owner or read_build_holder(root, slug, held) else "not-holder"
        if verb == "lease.prune" and ref.startswith(("refs/gov/leases/run/", "refs/gov/runs/")):
            return None
        return "delete-refused"
    if expected:
        span = [src, f"^{expected}"]
    elif ref.startswith(("refs/gov/leases/", "refs/gov/runs/")):
        span = ["--max-count=1", src]
    else:
        span = [src]
    commits = run_door_git(["rev-list", "--first-parent", *span]).split()
    if ref.startswith("refs/gov/mail/"):
        parts = ref.split("/")
        segments = {derive_ref_segment(s): s for s in sessions}
        if len(parts) != 6 or parts[4] != node or parts[5] not in segments:
            return "cross-session"
        sid = segments[parts[5]]
        for c in commits:
            rec = read_door_record(c)
            if rec.get("from-tag", node) != node or rec.get("from-session", sid) != sid:
                return "cross-session"
        return check_payload_shape(ref, commits, verb)
    claim = ref.startswith(("refs/gov/leases/", "refs/gov/runs/"))   # the records check_claim_writable reads
    for c in commits:
        rec = read_door_record(c)
        if "session" in rec and rec["session"] not in judged or rec.get("fleet-tag", node) != node or (
                keepalive is not None and not check_node_keepalive(rec, keepalive, claim)):
            return "cross-session"
        if ref.startswith("refs/gov/leases/") and rec.get("status") in ("landed", "withdrawn"):
            tip = read_door_record(expected) if expected else {}
            if tip.get("session") in judged and tip.get("fleet-tag", node if held is None else None) == node and (
                    keepalive is None or check_node_keepalive(tip, keepalive, claim)):
                continue
            if verb == "lease.take-over":
                continue
            slug = read_lease_slug(ref)
            if verb in DOOR_CLOSING_VERBS and slug and read_build_holder(root, slug, held) and (
                    ref.endswith("/build") or check_quiesce_names(root, slug, ref)):
                continue
            return "forged-tombstone"
    if ref.startswith("refs/gov/leases/") and "/unit/" in ref:
        from tree_lib import read_policy_value  # noqa: E402  the kit's one policy read
        try:
            value = read_policy_value("build.unit-holders", root)
        except (LookupError, ValueError, OSError):
            value = "driver-only"   # an unread key is the narrower value: deny by default
        why = check_holder_lease(ref, read_door_record(src), value)
        if why:
            return why
    return check_payload_shape(ref, commits, verb)


def check_holder_lease(ref, record, value):
    """TOOL-dWellOiledMachine-41 S3: None where `value`, `build.unit-holders`, admits the write of the unit lease
    `ref` whose record is `record`; else `driver-only`. Under `driver-only` the record's `session` must hold the build
    lease of the ref's slug, `read_build_holder` reading it `mine` on this node; its `fleet-tag` is this node's, which
    the write rule above already holds. Under `any-session` the door's other rules decide."""
    parts = ref[len("refs/gov/leases/"):].split("/")
    if value == "any-session" or len(parts) != 3 or parts[1] != "unit":
        return None
    root = pathlib.Path(run_door_git(["rev-parse", "--show-toplevel"]).strip())
    session = record.get("session", "")
    return None if session and read_build_holder(root, parts[0], (session,)) else "driver-only"


def check_payload_shape(ref, commits, verb):
    """THE TOKEN-SHAPE ARM (TOOL-dWellOiledMachine-57 S2): None where the messages of `commits`, the write's judged
    first-parent span, `src` first, scan clean under the runtime kit's `secret_scan.py payload <population>`, a
    subprocess; else `token-shape <class id> … · population <population>`. The population is the ref's namespace's
    in `PAYLOAD_NAMESPACES`, and for a lease or run record `beat` under `GOV_DOOR_VERB` `lease.beat` or
    `lease.renew`, `lease` otherwise; a scan exit 2 naming an unknown population is `scan-unknown-population`
    (TOOL-dWellOiledMachine-90 S52). DoorUnread where the scan does not answer otherwise.
    WHAT IT DOES NOT CHECK: a value outside the core's closed class list; the scan names classes, never values."""
    import os
    import tempfile
    from backlog import resolve_kit_dir   # noqa: E402
    population = next((pop for prefix, pop in PAYLOAD_NAMESPACES if ref.startswith(prefix)), None)
    if population is None:
        population = "beat" if verb in ("lease.beat", "lease.renew") else "lease"
    try:
        rt = resolve_kit_dir("runtime", "secret_scan.py", KIT)
    except LookupError as exc:
        raise DoorUnread(f"no runtime kit resolves, so no payload scan runs: {exc}") from None
    text = "\n".join(run_door_git(["cat-file", "commit", c]).replace("\r\n", "\n").partition("\n\n")[2]
                     for c in commits)
    fd, path = tempfile.mkstemp(prefix="door-payload-", suffix=".txt")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(text.encode("utf-8"))
        p = subprocess.run([sys.executable, str(pathlib.Path(rt, "secret_scan.py")), "payload", population, path],
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=DOOR_BOUND)
    except subprocess.TimeoutExpired:
        raise DoorUnread(f"the payload scan did not exit within {DOOR_BOUND}s") from None
    finally:
        os.unlink(path)
    if p.returncode == 0:
        return None
    said = (p.stdout.strip().splitlines() or [""])[-1]
    if p.returncode == 1 and said.startswith(f"scan — refused · {population} · "):
        return f"token-shape {said.rsplit(' · ', 1)[1]} · population {population}"
    if p.returncode == 2 and "unknown population" in said:
        return "scan-unknown-population"   # 90 S52: a namespace the scan cannot read is refused, never read as clean
    raise DoorUnread(f"the payload scan exited {p.returncode}: {said[-160:]}")


def read_judged_commits(expected, src):
    """The first-parent commits of `<expected>..<src>`, or of `src`'s whole chain on a create; none for a delete."""
    if not src:
        return []
    return run_door_git(["rev-list", "--first-parent", src, *([f"^{expected}"] if expected else [])]).split()


def check_fleet_writer(commits, node):
    """THE FLEET-TAG RULE (TOOL-dWellOiledMachine-992 S3): None where each of `commits` names the `--node` tag
    `node` in its `node` key, else its `fleet-tag`; `cross-node` where one names another or neither, `no-node`
    where the door was given no tag. It reads no session."""
    if not node:
        return "no-node"
    for c in commits:
        rec = read_door_record(c)
        if rec.get("node", rec.get("fleet-tag")) != node:
            return "cross-node"
    return None


def run_door(argv):
    """`door [--node <tag>] <ref> <expected or empty> <src or empty>`: the writer `CLAUDE_CODE_SESSION_ID`, its
    binding read through `read_writer_binding`, the verb `GOV_DOOR_VERB`; exit 0 admitted, 1 refused, 2 unread.
    With that id unset, empty or `absent`, the writer is the node writer of `--node`, this node's fleet tag
    (TOOL-dWellOiledMachine-63 S1), and with no `--node` the write is refused `no-session`.
    EVERY REF UNDER `refs/gov/` (TOOL-dWellOiledMachine-992 S3): only the first arm, `DOOR_NAMESPACES`, reads a
    session; `FLEET_NAMESPACES` take `check_fleet_writer`; every other ref is scanned only. Each arm ends in
    `check_payload_shape`. A ref outside `refs/gov/` is admitted unread."""
    import os
    node = ""
    if argv[:1] == ["--node"] and len(argv) >= 2:
        node, argv = argv[1], argv[2:]
    if len(argv) != 3:
        print("door — unread · the form is door [--node <tag>] <ref> <expected sha or empty> <src or empty>")
        return 2
    ref, expected, src = argv
    if not ref.startswith("refs/gov/"):
        return 0
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    verb = os.environ.get("GOV_DOOR_VERB", "")
    try:
        if not resolve_door_entry(ref, DOOR_NAMESPACES):
            commits = read_judged_commits(expected, src)
            why = check_fleet_writer(commits, node) if resolve_door_entry(ref, FLEET_NAMESPACES) else None
            why = why or (check_payload_shape(ref, commits, verb) if commits else None)
        elif sid and sid != "absent":
            why = check_writer_binding(ref, expected, src, read_writer_binding(sid), verb)
        elif node:
            why = check_writer_binding(ref, expected, src, None, verb, node)
        else:
            why = "no-session"
    except DoorUnread as exc:
        print(f"door — unread · {ref} · {exc}")
        return 2
    if why:
        print(f"door — refused · {ref} · {why}")
        return 1
    return 0


def main(argv):
    if argv[:1] == ["door"]:
        return run_door(argv[1:])
    if argv[:1] in (["find"], ["show"], ["budget"]):
        p = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, encoding="utf-8")
        if p.returncode != 0:
            print(f"refused {argv[0]}: the working directory is in no git repository")
            return 2
        return run_read_verb(pathlib.Path(p.stdout.strip()), argv[0], argv[1:])
    if len(argv) < 2 or argv[0] != "new" or argv[1].startswith("-"):
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    kind, rest = argv[1], argv[2:]
    p = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, encoding="utf-8")
    if p.returncode != 0:
        print(f"refused {kind}: the working directory is in no git repository")
        return 2
    root = pathlib.Path(p.stdout.strip())
    try:
        row = build_records.read_kind_row(root, kind)
        if kind in KIND_HANDLERS:
            import gen_build_index as gbi  # noqa: E402  its Problem is a handler's refusal
            try:
                return KIND_HANDLERS[kind](root, rest)
            except gbi.Problem as exc:
                raise ValueError(str(exc)) from None
        ap = argparse.ArgumentParser(prog=f"gov_record.py new {kind}", allow_abbrev=False,
                                     epilog=render_kind_help(row), formatter_class=argparse.RawDescriptionHelpFormatter)
        for flag in ("--build", "--unit", "--title", "--name", "--caused-by", "--reconstructed-from", "--imported-from"):
            ap.add_argument(flag)
        ap.add_argument("--field", action="append", default=[])
        ap.add_argument("--edge", action="append", default=[])
        ap.add_argument("--source", action="extend", nargs="+", default=[])
        a = ap.parse_args(rest)
        fields = read_field_flags(a.field)
        rebuilt = (a.reconstructed_from, a.source) if a.reconstructed_from is not None or a.source else None
        written = build_records.write_new_record(root, kind, a.build, a.unit, a.title, fields, a.name, a.caused_by,
                                                 a.edge, reconstructed_from=rebuilt, imported_from=a.imported_from)
    except ValueError as exc:
        print(f"refused {kind}: {exc}")
        return 2
    return print_written(*written)


if __name__ == "__main__":
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv[1:]))
