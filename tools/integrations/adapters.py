#!/usr/bin/env python3
"""adapters.py — the header every adapter to an outside service carries, its check and its factory (DEPL-dShippedRelease-15).

    python adapters.py --check [<points file>]
    python adapters.py new <point> <name> --kind <k> --run <argv> --witness-source <text> --probe <argv> --fallback <text>
                       [--grant <table>] [--cas native|built|none] [--target spool] [--kit <home> --anchor <file>]
                       [--tenancy <t>] [--retention <r>] [--region <r>] [--points <points file>]
    python adapters.py --fixture [--case <name>]

THE HEADER is on the adapter's own `[[adapter]]` row of the runtime kit's point registry, `points.toml`:

    kind            what it is, one of `ADAPTER_KINDS`; a row that carries none carries no header and is not graded here
    grant           the service and the scopes it needs, its `secret` a reference to where the secret lives or `anonymous`,
                    never a value: `grants.py`'s `check_adapter_grant` grades it
    witness-source  where its outcome is read back from, keyed by the commit or a receipt
    probe           an argv that exits 0 where the adapter can answer: the adapter's own liveness, apart from `grant.probe`,
                    which prints the scopes the credential holds; a `deploy-engine`'s is handed the environment after it
    fallback        what the core does without it
    run             the argv the adapter is run by, its words after it the kind's own; `{python}`, `{prefix}` and `{tool}` in it
                    and in `probe` are filled as the runtime kit's command adapters fill them, `{tool}` from `kit` and `anchor`
    cas             a `deploy-engine` row's: how it compares and swaps, `native`, `built` around it, or `none`
    target          a `tracker` row's: where it writes, one of `TRACKER_TARGETS`

`check_adapter_header(row)` answers why a row is refused, or None. `--check` runs it over every row that carries a `kind`, one
line per refusal, and over a deploy engine's `check_engine_runs` too, the rule that joins its `cas` to the project's
`deploy.runs`; `new` appends a row that passes it, the registry's own check and the grant's, and writes nothing else.

A FAILED READ IS A DEAD PROBE, never an answer: `run_adapter_argv` gives a run that did not start, was cut off or was killed
an exit of its own, 127 or 124, so no caller reads silence as green, and `check_adapter_probe` answers why a probe is dead, in
the probe's last line with every value shaped like a secret taken out: a probe that fails may print the credential it sent. A
run's environment holds no `GOV_SECRET_*` variable but the row's own.

Exit 0 every header holds, the row is written or every case held, 1 a refused row or a case that missed, 2 an unreadable
registry, a registry with no header to grade, or a usage refusal. The leg `compose-systemd engine fixtures` runs `--fixture`.

WHAT IT DOES NOT CHECK: that a probe asks the service its grant names, that a witness source holds what it says, or that an
engine whose `cas` is `native` or `built` compares anything, which only a stale promotion against it can show.
"""
import argparse
import contextlib
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import tomllib

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).absolute().parent
KIT_INTEGRATIONS_VERSION = "1.0"  # gov:kit integrations@1.0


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


# >>> run_bounded_py -- canonical copy: run_bounded.py in the gov lib dir (byte-identical; gated)
def run_bounded(argv, cwd, bound, env=None, merge=False, stdin=None, text=True):
    """`(status, out, err)` of `argv` run in `cwd` for at most `bound` seconds: status the exit code, or
    'TIMEOUT' for a run cut off, its tree killed. Output goes to files, so a descendant holding it never
    holds the call. `merge` puts stderr in `out`, `stdin` is a text to hand over, `text=False` gives bytes.
    A start that fails raises OSError."""
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err, tempfile.TemporaryFile() as sent:
        if stdin is not None:
            sent.write(stdin.encode("utf-8", "replace"))
            sent.seek(0)
        proc = subprocess.Popen(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL if stdin is None else sent,
                                stdout=out, stderr=subprocess.STDOUT if merge else err,
                                **({} if os.name == "nt" else {"start_new_session": True}))
        try:
            status = proc.wait(timeout=bound)
        except subprocess.TimeoutExpired:
            run_tree_kill(proc)
            status = "TIMEOUT"
        except BaseException:   # an interrupt or any other exit: no child outlives the caller
            run_tree_kill(proc)
            raise
        said = []
        for sink in (out, err):
            sink.seek(0)
            data = sink.read()
            said.append(data.decode("utf-8", "replace").replace("\r\n", "\n").replace("\r", "\n") if text else data)
    return status, said[0], said[1]
# <<< run_bounded_py


def add_kit_path(home, anchor):
    """The directory of the kit gov homes at `home`, put on the import path. LookupError where it does not resolve."""
    kit = resolve_kit_dir(home, anchor, HERE)
    if str(kit) not in sys.path:
        sys.path.insert(0, str(kit))
    return kit


RUNTIME = add_kit_path("runtime", "points.py")
add_kit_path("loop", "loop_witness.py")
import grants  # noqa: E402
import points  # noqa: E402
import redaction  # noqa: E402
import secret_scan  # noqa: E402
from loop_witness import read_clean_env, run_tree_kill  # noqa: E402

SAY = "adapter"
#: The kinds a header may name, each later one joined by the unit that builds its first adapter.
ADAPTER_KINDS = ("deploy-engine", "verify", "release-runner", "ci-job", "tracker")
#: How a deploy engine compares and swaps. `none` is the gap it declares: it then runs only where the operator runs it.
CAS_VALUES = ("native", "built", "none")
#: Where a tracker writes. `spool` is a file of this clone, and nothing that could send it on is a value.
TRACKER_TARGETS = ("spool",)
#: The registry a row is read from where the caller names none.
POINTS_FILE = RUNTIME / "points.toml"
#: The seconds one run and one probe may take, and the exits given to a run cut off there and to one that never started.
RUN_BOUND_S, PROBE_BOUND_S = 1800, 60
EXIT_CUT_OFF, EXIT_NOT_STARTED = 124, 127


def check_argv(value):
    """Whether `value` is an argv: a list of words, none empty."""
    return isinstance(value, list) and bool(value) and all(isinstance(word, str) and word for word in value)


def check_adapter_header(row):
    """Why the header of the adapter row `row` is refused, or None. The reason names the field and never echoes a value of
    `grant`."""
    if row.get("kind") not in ADAPTER_KINDS:
        return "kind %r is none of %s" % (row.get("kind"), ", ".join(ADAPTER_KINDS))
    why = grants.check_adapter_grant(row)
    if why:
        return why if why.startswith("grant.") else "grant: %s" % why
    for field in ("witness-source", "fallback"):
        if not (isinstance(row.get(field), str) and row[field].strip()):
            return "%s is empty" % field
    for field in ("probe", "run"):
        if not check_argv(row.get(field)):
            return "%s is no argv of non-empty words" % field
    if any("{tool}" in word for word in row["run"] + row["probe"]) and not (row.get("kit") and row.get("anchor")):
        return "{tool} is named with no kit and anchor"
    if row["kind"] == "tracker" and row.get("target") not in TRACKER_TARGETS:
        return "target %r is none of %s" % (row.get("target"), ", ".join(TRACKER_TARGETS))
    # the operator may run any engine, so only a `cas` that is no word of `CAS_VALUES` is refused here
    return check_engine_runs(row, "operator") if row["kind"] == "deploy-engine" else None


def check_engine_runs(row, runs):
    """Why the deploy engine `row` may not run where `deploy.runs` reads `runs`, or None: one that cannot compare and swap would
    let a stale holder's promotion stand, so a person runs it."""
    if row.get("cas") not in CAS_VALUES:
        return "cas %r is none of %s, and an engine that cannot compare and swap says none" % (
            row.get("cas"), ", ".join(CAS_VALUES))
    if row["cas"] == "none" and runs != "operator":
        return "the engine %s declares cas = none, so it cannot refuse a stale promotion and runs only under " \
               "deploy.runs = operator, which reads %s" % (row.get("name"), runs)
    return None


def read_header_rows(path=None):
    """The adapter rows of the registry that carry a `kind`. ValueError where it does not read."""
    try:
        return [row for row in points.read_points(path or POINTS_FILE)[1] if "kind" in row]
    except (OSError, tomllib.TOMLDecodeError) as e:
        raise ValueError("%s does not read: %s" % (pathlib.Path(path or POINTS_FILE).as_posix(), e)) from None


def resolve_adapter(point, name, kind, path=None):
    """The one row `name` of `kind` at `point`, its header graded. ValueError where there is none, or its header is refused."""
    row = next((r for r in read_header_rows(path) if (r.get("point"), r.get("name"), r["kind"]) == (point, name, kind)), None)
    if row is None:
        raise ValueError("no %s adapter named %s is registered at %s" % (kind, name, point))
    why = check_adapter_header(row)
    if why:
        raise ValueError("the %s adapter %s is refused: %s" % (kind, name, why))
    return row


def run_adapter_argv(row, field, words, root, bound=RUN_BOUND_S):
    """`(exit, stdout, stderr)` of the argv `field` of `row` with `words` after it, run in `root` in a process of its own whose
    environment holds the row's own secret alone. A run past `bound` seconds is cut off with what it started, `EXIT_CUT_OFF`,
    and one that cannot start is `EXIT_NOT_STARTED`: neither is an answer of the adapter."""
    import supervise  # here and not at the top: its imports are most of what `--check` would take
    try:
        argv = supervise.render_adapter_argv(row[field], row, RUNTIME, root) + [str(word) for word in words]
        status, out, err = run_bounded(argv, str(root), bound, env={
            k: v for k, v in secret_scan.derive_child_env(row["grant"]["secret"]).items() if k in read_clean_env()})
    except (OSError, LookupError) as e:
        return EXIT_NOT_STARTED, "", "it did not start: %s" % e
    return (EXIT_CUT_OFF, out, "cut off after %d s" % bound) if status == "TIMEOUT" else (status, out, err)


def check_adapter_probe(row, root, words=()):
    """Why the adapter `row` cannot answer now, by its own `probe` with `words` after it, or None. Any exit but 0 is a dead
    probe. What it said is redacted here, whole and before its last line is taken, so no caller prints it as it came."""
    rc, _out, err = run_adapter_argv(row, "probe", words, root, PROBE_BOUND_S)
    said = redaction.render_redacted(err).strip().splitlines()[-1:]
    return None if rc == 0 else " · ".join(["its probe is dead, exit %d" % rc, *said])


def check_headers(path):
    """`--check`: one line per refused header and per deploy engine that holds, then the count -> 0, 1 with a refusal, 2 where
    no row carries a header. `deploy.runs` is read, for the project at the cwd, only where an engine declares no
    compare-and-swap: under every value the others run."""
    rows, refused = read_header_rows(path), 0
    runs = None
    if any(row["kind"] == "deploy-engine" and row.get("cas") == "none" for row in rows):
        from deploy_items import read_policy_value  # here and not at the top: a registry without such a row needs none of it
        runs = read_policy_value("deploy.runs", ".")
    for row in rows:
        engine = row["kind"] == "deploy-engine"
        why = check_adapter_header(row) or (check_engine_runs(row, runs) if engine else None)
        if why:
            refused += 1
        if why or engine:
            print("%s — %s/%s · %s" % (SAY, row.get("point"), row.get("name"), "refused · %s" % why if why else
                                       "cas %s" % row["cas"]))
    if not rows:
        print("%s — no row of %s carries a kind, so no header was graded" % (SAY, pathlib.Path(path or POINTS_FILE).name))
        return 2
    print("%s — %d header(s) · %d refused" % (SAY, len(rows), refused))
    return 1 if refused else 0


def render_toml_value(value):
    """`value` as TOML on one line: a basic string takes JSON's escapes, and a table is written inline."""
    if isinstance(value, dict):
        return "{ %s }" % ", ".join("%s = %s" % (key, render_toml_value(v)) for key, v in value.items())
    if isinstance(value, list):
        return "[%s]" % ", ".join(render_toml_value(v) for v in value)
    return json.dumps(value, ensure_ascii=False)


def write_adapter_row(row, path, declared=None):
    """`row` appended to the registry at `path` -> the line that says so. ValueError, nothing written, where its header, its
    grant or the registry's own check refuses it, or where the text would not read back as the row. `declared` is the `[[point]]`
    rows it is checked against where the file at `path` holds adapter rows alone."""
    why = check_adapter_header(row)
    if why:
        raise ValueError(why)
    held, adapters = points.read_points(path)
    held = held if declared is None else declared
    known = points.check_points(held, adapters)
    found = [f for f in points.check_points(held, [*adapters, row]) if f not in known]
    if found:
        raise ValueError(found[0])
    old = pathlib.Path(path).read_bytes().decode("utf-8")
    lead = old.rstrip("\r\n") + "\n\n" if old.strip() else ""
    text = lead + "[[adapter]]\n" + "".join("%s = %s\n" % (k, render_toml_value(v)) for k, v in row.items())
    if tomllib.loads(text)["adapter"][-1] != row:
        raise ValueError("the row does not read back as it was given")
    pathlib.Path(path).write_bytes(text.replace("\r\n", "\n").encode("utf-8"))
    return "%s — new · %s/%s · %s" % (SAY, row["point"], row["name"], row["kind"])


def parse_flag_value(flag, text):
    """The JSON `text` of the flag `flag`. ValueError naming the flag where it does not parse."""
    try:
        return json.loads(text)
    except ValueError as e:
        raise ValueError("%s takes JSON: %s" % (flag, e)) from None


# ----------------------------------------------------------------------------------------------------------- the cases
#: The point of every planted row, a row whose header holds, and the two secrets a run may see one of.
FX_POINT = "point.fixture"
FX_ROW = {"point": FX_POINT, "name": "planted", "kind": "verify", "run": ["run-it"], "witness-source": "a page", "probe": ["ask-it"],
          "fallback": "nothing", "grant": {"service": "local", "scopes": [], "secret": "anonymous"}, "tenancy": "local",
          "retention": "none", "region": "local"}
FX_REGISTRY = "[[point]]\nname = \"%s\"\npurpose = \"the fixture\"\ncontract = \"the fixture's\"\n" % FX_POINT
FX_OWN, FX_OTHER = "fx-own", "fx-other"
#: An adapter that prints the name of every secret variable it was given.
FX_PRINTER = "import os\nprint(*sorted(name for name in os.environ if name.startswith('GOV_SECRET_')))"
#: Each header that is refused: what is wrong, the fields it sets, and the reason, whole.
FX_REFUSED = (
    ("a kind nobody knows", {"kind": "mailer"}, "kind 'mailer' is none of " + ", ".join(ADAPTER_KINDS)),
    ("a grant with no service", {"grant": {**FX_ROW["grant"], "service": ""}}, "grant.service is empty"),
    ("no witness source", {"witness-source": ""}, "witness-source is empty"),
    ("no fallback", {"fallback": "  "}, "fallback is empty"),
    ("no probe", {"probe": []}, "probe is no argv of non-empty words"),
    ("a run with an empty word", {"run": ["run-it", ""]}, "run is no argv of non-empty words"),
    ("{tool} in the run and no kit", {"run": ["{python}", "{tool}"], "anchor": "x.py"}, "{tool} is named with no kit and anchor"),
    ("{tool} in the probe and no anchor", {"probe": ["{python}", "{tool}"], "kit": "x"}, "{tool} is named with no kit and anchor"),
    ("a tracker that writes nowhere", {"kind": "tracker"}, "target None is none of " + ", ".join(TRACKER_TARGETS)),
    ("an engine that does not say how it compares", {"kind": "deploy-engine"},
     "cas None is none of %s, and an engine that cannot compare and swap says none" % ", ".join(CAS_VALUES)),
)


def render_planted_registry(*rows):
    """The text of a registry that declares `FX_POINT` and holds `rows`, whatever their headers say."""
    return FX_REGISTRY + "".join("\n[[adapter]]\n" + "".join("%s = %s\n" % (k, render_toml_value(v)) for k, v in row.items())
                                 for row in rows)


def render_new_argv(row, path):
    """The `new` command line that asks for `row` in the registry at `path`."""
    flags = [word for key, value in row.items() if key not in ("point", "name") for word in (
        "--" + key, value if isinstance(value, str) else json.dumps(value))]
    return ["new", row["point"], row["name"], *flags, "--points", str(path)]


def run_captured(argv):
    """`(exit, its lines)` of this command line run in this process."""
    said = io.StringIO()
    with contextlib.redirect_stdout(said):
        status = main([str(word) for word in argv])
    return status, said.getvalue().splitlines()


def check_own_secret(top, check):
    """A run sees its own secret and no other's, and none where its grant is anonymous."""
    from unittest import mock
    planted = {secret_scan.derive_env_name(ref): "planted" for ref in (FX_OWN, FX_OTHER)}
    with mock.patch.dict(os.environ, planted):
        for secret, want in ((FX_OWN, secret_scan.derive_env_name(FX_OWN)), ("anonymous", "")):
            row = {**FX_ROW, "run": [sys.executable, "-c", FX_PRINTER], "grant": {**FX_ROW["grant"], "secret": secret}}
            check("a row whose secret is %s" % secret, run_adapter_argv(row, "run", (), top)[:2], (0, want + "\n"))


def check_dead_run(top, check):
    """A run cut off and one that never started have an exit of their own, and as a probe each is dead."""
    from unittest import mock
    for what, argv, code in (("one past its bound", [sys.executable, "-c", "import time\ntime.sleep(60)"], EXIT_CUT_OFF),
                             ("a program that is not there", [str(top / "no-such-program")], EXIT_NOT_STARTED)):
        row = {**FX_ROW, "run": argv, "probe": argv}
        check("%s ends" % what, run_adapter_argv(row, "run", (), top, 1)[0], code)
        with mock.patch.dict(globals(), PROBE_BOUND_S=1):
            why = check_adapter_probe(row, top) or "alive"
        check("and is a dead probe", why.split(" · ")[0], "its probe is dead, exit %d" % code)
    check("a probe that exits 0 is alive", check_adapter_probe({**FX_ROW, "probe": [sys.executable, "-c", "pass"]}, top), None)


def check_refused(top, check):
    """Each header of `FX_REFUSED`: `new` refuses it by its reason and writes nothing, and `--check` names the row and the reason."""
    path = top / "points.toml"
    for what, fields, why in FX_REFUSED:
        row, held = {**FX_ROW, **fields}, render_planted_registry().encode("utf-8")
        path.write_bytes(held)
        check("new · %s" % what, (*run_captured(render_new_argv(row, path)), path.read_bytes() == held), (
            1, ["%s — refused · %s/planted · %s" % (SAY, FX_POINT, why)], True))
        path.write_text(render_planted_registry({**FX_ROW, "name": "holds"}, row), encoding="utf-8", newline="\n")
        check("--check · %s" % what, run_captured(["--check", path]), (1, [
            "%s — %s/planted · refused · %s" % (SAY, FX_POINT, why), "%s — 2 header(s) · 1 refused" % SAY]))


def check_new(top, check):
    """`new` writes a row that reads back whole and passes `--check`. Its double, a flag that is no JSON and a point nobody declared
    are refused, and nothing is written."""
    path = top / "points.toml"
    path.write_text(render_planted_registry(), encoding="utf-8", newline="\n")
    check("a row that holds is written", run_captured(render_new_argv(FX_ROW, path)), (
        0, ["%s — new · %s/planted · verify" % (SAY, FX_POINT)]))
    check("whole", read_header_rows(path), [FX_ROW])
    check("and passes the check", run_captured(["--check", path]), (0, ["%s — 1 header(s) · 0 refused" % SAY]))
    held = path.read_bytes()
    argv = render_new_argv({**FX_ROW, "name": "second"}, path)
    for what, words, says in (("its double", render_new_argv(FX_ROW, path), "adapter planted is registered twice at " + FX_POINT),
                              ("a run that is no JSON", [*argv, "--run", "run-it"], "--run takes JSON: "),
                              ("a point nobody declared", ["new", "point.absent", *argv[2:]], "names no [[point]] row")):
        status, said = run_captured(words)
        check(what, (status, len(said) == 1 and says in said[0], path.read_bytes() == held), (1, True, True))


def check_no_verdict(top, check):
    """A registry `--check` can say nothing of is exit 2 and never a pass: no row, rows with no header, and one that does not read."""
    path, bare = top / "points.toml", {k: v for k, v in FX_ROW.items() if k != "kind"}
    for what, text in (("no adapter row", render_planted_registry()), ("a row with no kind", render_planted_registry(bare))):
        path.write_text(text, encoding="utf-8", newline="\n")
        check(what, run_captured(["--check", path]), (2, [
            "%s — no row of points.toml carries a kind, so no header was graded" % SAY]))
    path.write_text("[[adapter]\n", encoding="utf-8", newline="\n")
    for what, at in (("a registry that is no TOML", path), ("one that is not there", top / "absent.toml")):
        status, said = run_captured(["--check", at])
        check(what, (status, said[0].startswith("%s — not read · %s does not read: " % (SAY, at.as_posix()))), (2, True))


CASES = {"own-secret": check_own_secret, "dead-run": check_dead_run, "refused": check_refused, "new": check_new,
         "no-verdict": check_no_verdict}


def run_fixture(argv):
    """`--fixture`: one case or every one, each in a scratch folder -> 0 where every check held, else 1. One that raises is a miss."""
    ap = argparse.ArgumentParser(prog="adapters.py --fixture", description="Run the cases of the header, its factory and a run.")
    ap.add_argument("--case", choices=list(CASES))
    case, missed = ap.parse_args(argv).case, []

    def check(what, got, want):
        """One line: what was seen, and what was expected where it is not that."""
        print("  %s · %s" % ("ok" if got == want else "MISSED", what) + ("" if got == want else " · saw %r, not %r" % (got, want)))
        if got != want:
            missed.append(what)
    for name in [case] if case else CASES:
        print("%s: fixture · %s" % (SAY, name), flush=True)
        try:
            with tempfile.TemporaryDirectory(prefix="ad-") as top:
                CASES[name](pathlib.Path(top).resolve(), check)
        except Exception as e:   # one broken case must not hide the ones after it
            check("%s runs to its end" % name, "%s: %s" % (type(e).__name__, e), None)
    print("%s: fixture · %d case(s) · %d missed" % (SAY, 1 if case else len(CASES), len(missed)))
    return 1 if missed else 0


def main(argv):
    """The command line -> the exit."""
    if hasattr(sys.stdout, "reconfigure"):   # a fixture runs a verb under a captured stream
        sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    if argv[:1] == ["--fixture"]:
        return run_fixture(argv[1:])
    if argv[:1] == ["--check"] and len(argv) <= 2:
        try:
            return check_headers(argv[1] if len(argv) == 2 else None)
        except (ValueError, LookupError) as e:
            print("%s — not read · %s" % (SAY, e))
            return 2
    ap = argparse.ArgumentParser(prog="adapters.py", description="Grade the headers with --check, or append a row with new.")
    pn = ap.add_subparsers(dest="verb", required=True).add_parser("new", help="append an adapter row that passes the check")
    pn.add_argument("point")
    pn.add_argument("name")
    for flag in ("--kind", "--run", "--witness-source", "--probe", "--fallback"):
        pn.add_argument(flag, default="")
    pn.add_argument("--grant", default='{"service": "local", "scopes": [], "secret": "anonymous"}')
    for flag in ("--cas", "--target", "--kit", "--anchor"):
        pn.add_argument(flag)
    for flag, value in (("--tenancy", "local"), ("--retention", "none"), ("--region", "local")):
        pn.add_argument(flag, default=value)
    pn.add_argument("--points", default=str(POINTS_FILE))
    args = ap.parse_args(argv)
    try:
        row = {"point": args.point, "name": args.name, "kind": args.kind, "run": parse_flag_value("--run", args.run or "[]"),
               "witness-source": args.witness_source, "probe": parse_flag_value("--probe", args.probe or "[]"),
               "fallback": args.fallback, "grant": parse_flag_value("--grant", args.grant),
               **{k: v for k, v in (("cas", args.cas), ("target", args.target), ("kit", args.kit), ("anchor", args.anchor)) if v is not None},
               "tenancy": args.tenancy, "retention": args.retention, "region": args.region}
        print(write_adapter_row(row, args.points))
        return 0
    except (ValueError, OSError) as e:   # tomllib.TOMLDecodeError is a ValueError
        print("%s — refused · %s/%s · %s" % (SAY, args.point, args.name, e))
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
