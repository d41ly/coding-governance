#!/usr/bin/env python3
"""visual_capture.py — the `visual.capture` command adapter: a pinned tree served, the cache busted, each viewport
taken, and each screenshot kept by its hash only after the secret scan (TOOL-dWellOiledMachine-29).

    python visual_capture.py run --sha <sha> --root <dir> --page <path>... --viewport <W>x<H>...
                                 [--probe <name>=<expression>...]
        extract the tree at <sha> under <dir> by `git archive` into a fresh scratch directory, serve it on
        127.0.0.1 at a free port, and open each page at each viewport, its URL carrying `?v=<sha8>`, through the
        DevTools driver `visual-capture.js` (`GOV_VISUAL_DRIVER` names another). Prints one JSON object: `sha`,
        `browser`, `version`, and per page and viewport its `screenshot` hash or null, `console` (each entry's
        `level` and `text`), `probes` (each probe's value) and `scan`. Exit 0 every probe returned true and no
        console entry is an error · 1 one did not or one is · 2 the tree could not be served, a page never
        loaded or the browser failed · 3 `visual — unrunnable · no browser`, no browser resolved.
    python visual_capture.py --fixture [--plant <case>] [--live]
        the acceptance plants over a scratch repository holding the fixture page at two commits: offline `token`,
        `no-browser` and `adapter`, and with `--live`, on a node with a browser, `page`, `pinned` and `cache`.

The browser is `resolve_browser`'s: `GOV_BROWSER` when set, else the first existing path the adapter row's
`browsers` globs match. Each page's text and console text pass the core's `scan_secrets` first: a span found keeps
no screenshot (`screenshot: null`, `scan: hit <class ids>`, the console redacted), and a clean capture is written
once to `<git common dir>/gov/captures/<sha256>.png`, node-local and never committed. The scratch directory is
cleared at exit.

WHAT IT DOES NOT CHECK: what a screenshot shows, which an agent's or the owner's judgment reads; layout beyond
what a probe expression returns; and a capture's lifetime, kept forever as the row's `retention` states.
"""
from __future__ import annotations

import argparse
import functools
import glob
import hashlib
import http.server
import io
import json
import os
import pathlib
import re
import shutil
import socket
import subprocess
import sys
import tarfile
import tempfile
import threading
import time
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import points  # noqa: E402
import redaction  # noqa: E402
import secret_scan  # noqa: E402
import spike  # noqa: E402

VISUAL_BOUND_SECONDS = 60  # per navigation; PINNED 2026-10-26, the 4 MB atlas page loading in under ten on node a
VISUAL_POINT, VISUAL_ROW = "point.command-adapters", "visual-capture"
VISUAL_MARK = "gov-visual"  # the fixture page's planted console entry
UNRUNNABLE = "visual — unrunnable · no browser"
GIT_BOUND = 120
VIEWPORT_RE = re.compile(r"([1-9][0-9]{1,4})x([1-9][0-9]{1,4})")
FIXTURE_PAGE = HERE / "fixtures" / "visual" / "page"
REPLAY_DRIVER = HERE / "fixtures" / "visual" / "replay-driver.js"
OFFLINE_PLANTS, LIVE_PLANTS = ("token", "no-browser", "adapter"), ("page", "pinned", "cache")


class TreePages(http.server.SimpleHTTPRequestHandler):
    """The pinned tree's pages, served with no access line on stderr: the stdlib names the override."""
    log_message = staticmethod(lambda *_args: None)


def read_visual_row(path=None) -> dict:
    """The `visual-capture` row at point.command-adapters, or {} where the registry holds none."""
    return next((a for a in points.read_points(path)[1]
                 if a.get("point") == VISUAL_POINT and a.get("name") == VISUAL_ROW), {})


def resolve_browser(row, env=None):
    """S3: `GOV_BROWSER` when set, else the first existing path of `row`'s `browsers` globs; None where none exists."""
    env = os.environ if env is None else env
    named = env.get("GOV_BROWSER")
    if named:
        return named if os.path.isfile(named) else None
    for pat in (row or {}).get("browsers") or []:
        for path in sorted(glob.glob(os.path.expanduser(pat))):
            if os.path.isfile(path):
                return path
    return None


def run_visual_driver(req, env=None):
    """One driver run over `req` -> (its `{version, captures}`, '') or (None, why)."""
    env = os.environ if env is None else env
    node = shutil.which("node")
    if node is None:
        return None, "node is not on PATH"
    driver = env.get("GOV_VISUAL_DRIVER") or str(HERE / "visual-capture.js")
    bound = VISUAL_BOUND_SECONDS * (len(req["pages"]) * len(req["viewports"]) + 1) + 30
    proc = subprocess.Popen([node, driver], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            env=dict(env), start_new_session=os.name != "nt")
    try:
        out, _err = proc.communicate(json.dumps(req).encode("utf-8"), timeout=bound)
    except subprocess.TimeoutExpired:
        spike.run_tree_kill(proc)
        return None, f"the driver overran its {bound}s bound"
    try:
        got = json.loads((out.decode("utf-8", "replace").strip().splitlines() or [""])[-1])
    except ValueError:
        return None, f"the driver printed no result (exit {proc.returncode})"
    if proc.returncode or not isinstance(got, dict) or "error" in got:
        return None, (got.get("error") if isinstance(got, dict) else None) or f"the driver exited {proc.returncode}"
    return got, ""


def write_capture(png, captures):
    """S4: the PNG at `png` written once under `captures` by the SHA-256 of its bytes -> that hash."""
    data = pathlib.Path(png).read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    dest = captures / f"{digest}.png"
    if not dest.is_file():
        captures.mkdir(parents=True, exist_ok=True)
        part = captures / f".{digest}.{os.getpid()}.part"
        part.write_bytes(data)
        os.replace(part, dest)
    return digest


def remove_scratch(path):
    """The scratch directory removed, read-only git objects too; a browser that has just exited can hold its
    profile a moment on Windows, so a refused removal is retried for five seconds."""
    for _ in range(10):
        try:
            spike.remove_tree(path)
            return
        except OSError:
            time.sleep(0.5)


def run_visual_capture(sha, root, pages, viewports, probes=(), row=None, profile=None, port=0, env=None):
    """S1: -> (exit, result); the result is None at exit 3, and carries `error` at exit 2. `profile` reuses a
    browser profile and `port` a server port across runs, for the fixture's cache plant."""
    root = pathlib.Path(root)
    browser = resolve_browser(read_visual_row() if row is None else row, env)
    if browser is None:
        return 3, None
    out = {"sha": sha, "browser": pathlib.Path(browser).as_posix(), "version": None, "captures": []}

    def run_git_read(*args):
        return subprocess.run(["git", "-C", str(root), *args], stdin=subprocess.DEVNULL, capture_output=True,
                              timeout=GIT_BOUND)

    p = run_git_read("rev-parse", "--verify", "--quiet", f"{sha}^{{commit}}")
    if p.returncode:
        out["error"] = f"{sha} names no commit under {root.as_posix()}"
        return 2, out
    out["sha"] = full = p.stdout.decode().strip()
    captures = root / run_git_read("rev-parse", "--git-common-dir").stdout.decode().strip() / "gov" / "captures"
    scratch = pathlib.Path(tempfile.mkdtemp(prefix="vc-"))
    server = None
    try:
        tree, shots = scratch / "tree", scratch / "shots"
        shots.mkdir()
        arc = run_git_read("archive", "--format=tar", full)
        if arc.returncode:
            out["error"] = f"git archive {full[:8]} failed: {arc.stderr.decode(errors='replace').strip()}"
            return 2, out
        with tarfile.open(fileobj=io.BytesIO(arc.stdout)) as tar:
            tar.extractall(tree, filter="data")
        try:
            server = http.server.ThreadingHTTPServer(("127.0.0.1", port),
                                                     functools.partial(TreePages, directory=str(tree)))
        except OSError as exc:
            out["error"] = f"the server could not bind 127.0.0.1:{port}: {exc}"
            return 2, out
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_address[1]}/"
        req = {"browser": browser, "profile": str(profile or scratch / "profile"), "out": str(shots),
               "bound": VISUAL_BOUND_SECONDS, "viewports": [list(v) for v in viewports],
               "probes": [list(p) for p in probes],
               "pages": [{"page": pg, "url": f"{base}{urllib.parse.quote(pg.lstrip('/'))}?v={full[:8]}"} for pg in pages]}
        got, why = run_visual_driver(req, env)
        if got is None:
            out["error"] = why
            return 2, out
        out["version"] = got.get("version")
        for c in got.get("captures") or []:
            cons = [{"level": e.get("level"), "text": str(e.get("text") or "")} for e in c.get("console") or []]
            found = secret_scan.scan_payload("adapter", "\n".join([str(c.get("text") or "")] + [e["text"] for e in cons]))
            entry = {"page": c.get("page"), "viewport": c.get("viewport"), "navigated": c.get("navigated") is True,
                     "measured": c.get("measured"), "screenshot": None, "console": cons,
                     "probes": c.get("probes") or {}, "scan": "hit " + " ".join(found) if found else "clean"}
            if found:
                for e in cons:
                    e["text"] = redaction.render_redacted(e["text"])
            elif c.get("png") and os.path.isfile(c["png"]):
                entry["screenshot"] = write_capture(c["png"], captures)
            out["captures"].append(entry)
    finally:
        if server is not None:
            server.shutdown()
            server.server_close()
        remove_scratch(scratch)
    unloaded = [f"{e['page']} at {e['viewport']}" for e in out["captures"] if not e["navigated"]]
    if unloaded or not out["captures"]:
        out["error"] = f"never loaded: {', '.join(unloaded) or 'no page was captured'}"
        return 2, out
    ok = all(v is True for e in out["captures"] for v in e["probes"].values()) and \
        not any(x["level"] == "error" for e in out["captures"] for x in e["console"])
    return (0 if ok else 1), out


# ---- the fixture ------------------------------------------------------------------------------------

def build_fixture_repo(repo) -> tuple[str, str]:
    """A scratch repository holding the fixture page at two commits, the second rewriting its version marker ->
    the two shas; the working tree holds the second."""
    page = repo / "page"
    page.mkdir(parents=True)
    for f in FIXTURE_PAGE.iterdir():
        shutil.copyfile(f, page / f.name)
    spike.run_git(repo, "init", "-q")
    shas = []
    for n in (1, 2):
        if n == 2:
            js = page / "app.js"
            js.write_text(js.read_text(encoding="utf-8").replace("marker-1", "marker-2"), encoding="utf-8", newline="\n")
        spike.run_git(repo, "add", "-A")
        spike.run_git(repo, "commit", "-q", "--no-verify", "-m", f"fixture page {n}")
        shas.append(spike.run_git(repo, "rev-parse", "HEAD").stdout.strip())
    return shas[0], shas[1]


def read_capture_files(repo):
    d = repo / ".git" / "gov" / "captures"
    return sorted(p.name for p in d.glob("*.png")) if d.is_dir() else []


def read_free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def run_fixture_plant(name, repo, first, second):
    """One plant -> (held, detail)."""
    page = ["page/index.html"]
    if name == "token":
        env = dict(os.environ, GOV_VISUAL_DRIVER=str(REPLAY_DRIVER), GOV_BROWSER=str(REPLAY_DRIVER))
        before = read_capture_files(repo)
        code, res = run_visual_capture(second, repo, page, [(1440, 900)], (), {}, env=env)
        c = (res or {}).get("captures") or [{}]
        leaked = any("ghp_" in e["text"] and "redacted" not in e["text"] for e in c[0].get("console") or [])
        held = c[0].get("screenshot", 0) is None and c[0].get("scan") == "hit github-token" \
            and read_capture_files(repo) == before and not leaked
        return held, f"exit {code} · screenshot {c[0].get('screenshot', 'absent')} · scan {c[0].get('scan')}"
    if name == "no-browser":
        env = dict(os.environ, GOV_BROWSER=str(repo / "no-such-browser"))
        code, _res = run_visual_capture(second, repo, page, [(1440, 900)], (), {"browsers": []}, env=env)
        p = subprocess.run([sys.executable, str(HERE / "visual_capture.py"), "run", "--sha", second, "--root", str(repo),
                            "--page", page[0], "--viewport", "1440x900"], env=env, stdin=subprocess.DEVNULL,
                           capture_output=True, text=True, encoding="utf-8", timeout=GIT_BOUND)
        held = code == 3 and p.returncode == 3 and p.stdout.strip() == UNRUNNABLE
        return held, f"exit {code}, the command exit {p.returncode} printing {p.stdout.strip()!r}"
    if name == "adapter":
        def check(path):
            return subprocess.run([sys.executable, str(HERE / "supervise.py"), "--check-adapters", str(path)],
                                  stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                                  timeout=GIT_BOUND)
        whole = check(HERE / "points.toml")
        lines = (HERE / "points.toml").read_text(encoding="utf-8").splitlines(keepends=True)
        at = next(i for i, ln in enumerate(lines) if ln.strip() == f'name = "{VISUAL_ROW}"')
        cut = next(i for i in range(at, len(lines)) if lines[i].startswith("class = "))
        planted = repo / "points-no-class.toml"
        planted.write_text("".join(lines[:cut] + lines[cut + 1:]), encoding="utf-8", newline="\n")
        bare = check(planted)
        row = read_visual_row()
        held = whole.returncode == 0 and row.get("class") == "idempotent" and bare.returncode == 1 \
            and f"{VISUAL_POINT}/{VISUAL_ROW} · no class" in bare.stdout
        return held, f"the registry exits {whole.returncode}, class {row.get('class')}; with no class exits {bare.returncode}"
    if name == "page":
        code, res = run_visual_capture(second, repo, page, [(1440, 900), (375, 812)],
                                       [("fits", "document.documentElement.scrollWidth <= window.innerWidth")])
        caps = (res or {}).get("captures") or []
        shots = [c["screenshot"] for c in caps]
        held = code == 0 and len(caps) == 2 and None not in shots and len(set(shots)) == 2 \
            and all(f"{s}.png" in read_capture_files(repo) for s in shots) \
            and all(any(e["text"] == f"{VISUAL_MARK} marker-2" for e in c["console"]) for c in caps) \
            and all(c["probes"].get("fits") is True for c in caps)
        return held, f"exit {code} · {(res or {}).get('version')} · screenshots {shots}"
    if name == "pinned":
        code, res = run_visual_capture(first, repo, page, [(1440, 900)],
                                       [("first", "document.body.innerText.includes('marker-1')")])
        caps = (res or {}).get("captures") or [{}]
        return code == 0 and caps[0].get("probes", {}).get("first") is True, \
            f"exit {code} · the probe first reads {caps[0].get('probes', {}).get('first')}"
    if name == "cache":
        profile, port = repo.parent / f"{repo.name}-profile", read_free_port()
        try:
            one, _ = run_visual_capture(first, repo, page, [(1440, 900)], [], profile=profile, port=port)
            code, res = run_visual_capture(second, repo, page, [(1440, 900)],
                                           [("second", "document.body.innerText.includes('marker-2')")],
                                           profile=profile, port=port)
        finally:
            remove_scratch(profile)
        caps = (res or {}).get("captures") or [{}]
        return one == 0 and code == 0 and caps[0].get("probes", {}).get("second") is True, \
            f"first run exit {one}, second exit {code} · the probe second reads {caps[0].get('probes', {}).get('second')}"
    raise ValueError(f"unknown plant {name}")


def run_fixture(plant=None, live=False) -> int:
    names = [plant] if plant else list(LIVE_PLANTS if live else OFFLINE_PLANTS)
    if any(n in LIVE_PLANTS for n in names) and not live:
        print(f"visual — refused · plant {plant} needs --live and a browser on this node")
        return 2
    if live and resolve_browser(read_visual_row()) is None:
        print(UNRUNNABLE)
        return 3
    repo = pathlib.Path(tempfile.mkdtemp(prefix="vcf-"))
    broken = 0
    try:
        first, second = build_fixture_repo(repo)
        for n in names:
            held, detail = run_fixture_plant(n, repo, first, second)
            broken += not held
            print(f"visual — plant {n} · {'held' if held else 'BROKEN'} · {detail}", flush=True)
    finally:
        remove_scratch(repo)
    print(f"visual — {len(names) - broken} of {len(names)} plant(s) held")
    return 1 if broken else 0


def parse_viewport(text):
    m = VIEWPORT_RE.fullmatch(text)
    if not m:
        raise argparse.ArgumentTypeError(f"{text!r} is not <W>x<H>")
    return int(m.group(1)), int(m.group(2))


def parse_probe(text):
    name, sep, expr = text.partition("=")
    if not (sep and name and expr):
        raise argparse.ArgumentTypeError(f"{text!r} is not <name>=<expression>")
    return name, expr


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if argv[:1] == ["--fixture"]:
        ap = argparse.ArgumentParser(prog="visual_capture.py --fixture")
        ap.add_argument("--plant", choices=OFFLINE_PLANTS + LIVE_PLANTS)
        ap.add_argument("--live", action="store_true")
        args = ap.parse_args(argv[1:])
        return run_fixture(args.plant, args.live)
    ap = argparse.ArgumentParser(prog="visual_capture.py")
    sub = ap.add_subparsers(dest="verb", required=True)
    r = sub.add_parser("run")
    r.add_argument("--sha", required=True)
    r.add_argument("--root", required=True)
    r.add_argument("--page", action="append", required=True)
    r.add_argument("--viewport", action="append", required=True, type=parse_viewport)
    r.add_argument("--probe", action="append", default=[], type=parse_probe)
    args = ap.parse_args(argv)
    code, res = run_visual_capture(args.sha, args.root, args.page, args.viewport, args.probe)
    print(UNRUNNABLE if res is None else json.dumps(res, indent=2))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
