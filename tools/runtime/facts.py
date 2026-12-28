#!/usr/bin/env python3
"""facts.py — the node's runtime facts at its home, and the clock offset each beat publishes (TOOL-dWellOiledMachine-15).

The facts file is `facts.toml` in the node home, `resolve_node_home()` of the inline `node_home_py` block:
`GOV_NODE_HOME`, else the per-user state dir + `gov`. It lives outside every repository and is never
committed. `schema = "1.0"`, then:

    [clock]        offset-seconds (whole seconds, or "-" unmeasured), read-utc, source
    [git]          autocrlf ("-" where unset)
    [process]      start-ms (the median of five `python -c pass` launches), measured-utc
    [[user-guard]] event, command, on-failure: one row per hook in the user's harness settings
    [[binary]]     binary, version, os, shell, bash, path, interpreters, measured-utc (TOOL-dWellOiledMachine-36)
    [load]         idle, kernel, user (GetSystemTimes' 100 ns units), read-utc: the Windows load sample the
                   node beat's next reading is taken against (`beat.measure_node_load`, TOOL-dWellOiledMachine-52)

`write_node_fact(section, value)` is the one writer: it reads the whole file, replaces that section, or
the `[[binary]]` row keyed by `binary` and `path`, and writes through a temp file and an atomic replace.
A value in which `scan_secrets` finds a credential shape is refused, named by its class, never its value.
`read_node_facts()` returns the parsed file, `{}` where absent, and refuses one that does not parse or
whose `schema` major is newer than FACTS_SCHEMA_MAJOR, naming the file.

    python facts.py measure-clock [--repo <root>]        [clock] through run.host's remote-time reader
    python facts.py measure-node [--repo <root>] [--due] [git], [process], [[user-guard]]; --due skips
                                                         a file whose [process] measured-utc is under a day old
    python facts.py offset                               [clock] offset-seconds, or `-`; never fails

Each measure prints one `facts — ...` line, exit 0 written or not due, 2 refused.

THE CLOCK OFFSET. `run.host` is read by a bounded `policy.py get run.host`; its `point.host-adapters` row's
`remote-time` names the reader. `http-date` maps the remote the remote ladder resolves, an `https://` or
ssh URL, to its host and sends one HTTPS `HEAD /`, redirects never followed, each socket step bounded at
REMOTE_TIME_BOUND seconds, and reads `Date`. The offset is the remote time minus the midpoint of the send
and the receive, rounded to whole seconds. Anything unmeasured writes "-" with the reason as `source`,
never 0. WHAT IT DOES NOT CHECK: the `Date` header's one-second resolution, and a remote behind a CDN,
which reports the edge's clock.
"""
from __future__ import annotations

import datetime
import email.utils
import http.client
import json
import os
import pathlib
import re
import statistics
import subprocess
import sys
import tempfile
import time
import tomllib
from urllib.parse import urlsplit

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hosts  # noqa: E402
import launch  # noqa: E402
import redaction  # noqa: E402

FACTS_SCHEMA_MAJOR = 1
FACTS_NAME = "facts.toml"
REMOTE_TIME_BOUND = 5  # seconds each step of the HEAD request may take
POLICY_BOUND = 60  # seconds `policy.py get run.host` may take
NODE_FACTS_DUE = 86400  # seconds after which `measure-node --due` measures again
_SCHEMA_RE = re.compile(r"([0-9]+)\.([0-9]+)")
_SECTION_RE = re.compile(r"[a-z][a-z-]*")
_INT_RE = re.compile(r"-?[0-9]+")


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


def read_utc_now():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def read_node_facts(home=None):
    """-> the parsed facts file, `{}` where absent; ValueError naming the file where it does not parse,
    carries no `<major>.<minor>` schema, or names a major newer than FACTS_SCHEMA_MAJOR."""
    path = pathlib.Path(resolve_node_home() if home is None else home) / FACTS_NAME
    try:
        doc = tomllib.loads(path.read_bytes().decode("utf-8"))
    except FileNotFoundError:
        return {}
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as e:
        raise ValueError(f"{path.as_posix()} does not parse: {e}") from None
    schema = doc.get("schema")
    m = _SCHEMA_RE.fullmatch(schema) if isinstance(schema, str) else None
    if not m:
        raise ValueError(f"{path.as_posix()} carries no `schema` of the shape <major>.<minor>")
    if int(m.group(1)) > FACTS_SCHEMA_MAJOR:
        raise ValueError(f"{path.as_posix()} names schema {schema}, newer than this reader's {FACTS_SCHEMA_MAJOR}")
    return doc


def scan_fact_secrets(node, where):
    """-> the first key or string under `node` that `scan_secrets` flags, named by place and class; ''."""
    if isinstance(node, dict):
        for key, val in node.items():
            hit = scan_fact_secrets(str(key), where) or scan_fact_secrets(val, f"{where}.{key}")
            if hit:
                return hit
    elif isinstance(node, list):
        for n, val in enumerate(node, 1):
            hit = scan_fact_secrets(val, f"{where}[{n}]")
            if hit:
                return hit
    elif isinstance(node, str):
        spans = redaction.scan_secrets(node)
        if spans:
            return f"`{where}` carries a value scan_secrets classes as {spans[0][2]}"
    return ""


def render_fact_value(value):
    """A TOML value: an int or bool as written, a list of values, else a basic string (JSON's escapes are TOML's)."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, list):
        return "[" + ", ".join(render_fact_value(v) for v in value) + "]"
    return json.dumps(str(value), ensure_ascii=False)


def render_facts(doc):
    """The facts file's TOML: top-level values, then each table, then each array of tables. The stdlib
    writes no TOML, and these sections hold only scalars and lists of scalars."""
    lines = [f"{k} = {render_fact_value(v)}" for k, v in doc.items() if not isinstance(v, (dict, list))
             or (isinstance(v, list) and not any(isinstance(x, dict) for x in v))]
    for name, table in doc.items():
        if isinstance(table, dict):
            lines += ["", f"[{name}]"] + [f"{k} = {render_fact_value(v)}" for k, v in table.items()]
    for name, rows in doc.items():
        if isinstance(rows, list) and any(isinstance(x, dict) for x in rows):
            for row in rows:
                lines += ["", f"[[{name}]]"] + [f"{k} = {render_fact_value(v)}" for k, v in row.items()]
    return "\n".join(lines) + "\n"


def write_node_fact(section, value, home=None):
    """Replace `[section]` with the table `value`, `[[section]]` with the list of tables `value`, or, for
    `binary`, the one `[[binary]]` row whose `binary` and `path` equal `value`'s. The whole file is read
    first and written through a sibling temp file and `os.replace`. ValueError where the file is refused,
    the section is no name, a value is nested, or a credential shape is found; nothing is written then."""
    if not (isinstance(section, str) and _SECTION_RE.fullmatch(section)) or section == "schema":
        raise ValueError(f"`{section}` is no section name")
    rows = value if isinstance(value, list) else [value]
    if not all(isinstance(r, dict) and all(not isinstance(v, dict) for v in r.values()) for r in rows):
        raise ValueError(f"`{section}` takes a table of values, or a list of them")
    if section == "binary" and not (isinstance(value, dict) and value.get("binary") and value.get("path")):
        raise ValueError("a `[[binary]]` row is keyed by `binary` and `path`, and names both")
    hit = scan_fact_secrets(value, section)
    if hit:
        raise ValueError(hit)
    home = pathlib.Path(resolve_node_home() if home is None else home)
    doc = read_node_facts(home)
    doc.setdefault("schema", f"{FACTS_SCHEMA_MAJOR}.0")
    if section == "binary":
        kept = [r for r in doc.get("binary", []) if (r.get("binary"), r.get("path")) != (value["binary"], value["path"])]
        doc["binary"] = kept + [value]
    else:
        doc[section] = value
    home.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=home, prefix=FACTS_NAME + ".", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(render_facts(doc))
        os.replace(tmp, home / FACTS_NAME)
    except BaseException:
        pathlib.Path(tmp).unlink(missing_ok=True)
        raise


def read_remote_time(host, port=443):
    """-> the remote host's time, epoch seconds, from the `Date` header of one HTTPS `HEAD /`. http.client
    follows no redirect, so a 3xx's own header is read. OSError, HTTPException or ValueError where the
    request fails, times out or the header is absent or unreadable."""
    conn = http.client.HTTPSConnection(host, port, timeout=REMOTE_TIME_BOUND)
    try:
        conn.request("HEAD", "/")
        date = conn.getresponse().getheader("Date")
    finally:
        conn.close()
    if not date:
        raise ValueError("the response carries no Date header")
    try:
        return email.utils.parsedate_to_datetime(date).timestamp()
    except (TypeError, ValueError):
        raise ValueError("the Date header does not parse") from None


def derive_remote_host(url):
    """-> (host, port, '') for an `https://` or ssh URL, or ('', 0, why) for anything else."""
    if re.match(r"[A-Za-z]:[\\/]", url) or url.startswith(("/", ".", "\\", "file:")):
        return "", 0, "a local path"
    if "://" in url:
        parts = urlsplit(url)
        if parts.scheme == "https" and parts.hostname:
            return parts.hostname, parts.port or 443, ""
        if parts.scheme in ("ssh", "git+ssh", "ssh+git") and parts.hostname:
            return parts.hostname, 443, ""
        return "", 0, f"a {parts.scheme} URL, and only https or ssh is read"
    m = re.fullmatch(r"(?:[^@/]+@)?([^:/]+):.*", url)
    if m:
        return m.group(1), 443, ""
    return "", 0, "a local path"


def read_run_host(root):
    """-> (host name, '') from `policy.py get run.host`, or ('', why)."""
    try:
        kit = launch.resolve_kit_dir("policy", "policy.py", HERE)
    except LookupError:
        return "", "no policy kit resolves, so run.host is unread"
    try:
        p = subprocess.run([sys.executable, str(kit / "policy.py"), "get", "run.host"], cwd=root,
                           stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=POLICY_BOUND)
    except (OSError, subprocess.TimeoutExpired) as e:
        return "", f"policy.py get run.host did not answer: {type(e).__name__}"
    name = p.stdout.strip()
    if p.returncode != 0 or not name:
        return "", f"policy.py get run.host refused, exit {p.returncode}"
    return name, ""


def measure_clock_offset(root="."):
    """-> the `[clock]` table: `offset-seconds` the remote host's time less this node's, whole seconds, or
    "-" with `source` naming why it was not measured; `read-utc` now. Writes nothing."""
    def build_unmeasured(why):
        return {"offset-seconds": "-", "read-utc": read_utc_now(), "source": why}
    name, why = read_run_host(root)
    if why:
        return build_unmeasured(why)
    try:
        row = next((r for r in hosts.read_host_rows() if r.get("name") == name), None)
    except (OSError, tomllib.TOMLDecodeError) as e:
        return build_unmeasured(f"the host registry is unreadable: {type(e).__name__}")
    if row is None:
        return build_unmeasured(f"run.host {name} has no row at {hosts.POINT}")
    reader = row.get("remote-time")
    if reader == "none":
        return build_unmeasured("none")
    if reader != "http-date" or reader not in hosts.REMOTE_TIME_READERS:
        return build_unmeasured(f"remote-time {reader} is no reader this kit implements")
    remote, _branch, _observed, refusal = resolve_remote(root)
    if refusal or not remote:
        return build_unmeasured("no remote: the remote ladder refused" if refusal else "no remote")
    try:
        url = subprocess.run(["git", "-C", str(root), "remote", "get-url", remote], stdin=subprocess.DEVNULL,
                             capture_output=True, text=True, encoding="utf-8", errors="replace",
                             timeout=60).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        url = ""
    host, port, why = derive_remote_host(url) if url else ("", 0, "no URL")
    if why:
        return build_unmeasured(f"remote {remote} is {why}" if url else f"remote {remote} has no URL")
    t0 = time.time()
    try:
        there = read_remote_time(host, port)
    except (OSError, http.client.HTTPException, ValueError) as e:
        return build_unmeasured(f"http-date: {e if isinstance(e, ValueError) else type(e).__name__}")
    t1 = time.time()
    return {"offset-seconds": round(there - (t0 + t1) / 2), "read-utc": read_utc_now(), "source": "http-date"}


def read_user_guards():
    """-> one `[[user-guard]]` row per hook in the user's harness settings, `CLAUDE_CONFIG_DIR`, else
    `~/.claude`, `settings.json`: its event, its command, and its `onFailure` or `absent`. An absent or
    unreadable file holds none."""
    base = os.environ.get("CLAUDE_CONFIG_DIR") or pathlib.Path.home() / ".claude"
    try:
        hooks = json.loads((pathlib.Path(base) / "settings.json").read_text(encoding="utf-8")).get("hooks") or {}
    except (OSError, ValueError, AttributeError):
        return []
    rows = []
    for event, groups in (hooks.items() if isinstance(hooks, dict) else ()):
        for group in groups if isinstance(groups, list) else ():
            for hook in (group.get("hooks") or []) if isinstance(group, dict) else ():
                if isinstance(hook, dict):
                    rows.append({"event": str(event), "command": str(hook.get("command", "-")),
                                 "on-failure": str(hook["onFailure"]) if "onFailure" in hook else "absent"})
    return rows


def measure_node_facts(root="."):
    """-> {section: value} for `[git]`, `[process]` and `[[user-guard]]`. Writes nothing."""
    try:
        p = subprocess.run(["git", "-C", str(root), "config", "--get", "core.autocrlf"], stdin=subprocess.DEVNULL,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        autocrlf = p.stdout.strip() if p.returncode == 0 and p.stdout.strip() else "-"
    except (OSError, subprocess.TimeoutExpired):
        autocrlf = "-"
    spans = []
    for _ in range(5):
        t0 = time.perf_counter()
        subprocess.run([sys.executable, "-c", "pass"], stdin=subprocess.DEVNULL, capture_output=True, timeout=60)
        spans.append((time.perf_counter() - t0) * 1000)
    return {"git": {"autocrlf": autocrlf},
            "process": {"start-ms": round(statistics.median(spans)), "measured-utc": read_utc_now()},
            "user-guard": read_user_guards()}


def check_node_facts_due(doc):
    """True where `[process] measured-utc` is absent, unreadable, or NODE_FACTS_DUE seconds old."""
    stamp = (doc.get("process") or {}).get("measured-utc")
    try:
        then = datetime.datetime.strptime(str(stamp), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc)
    except ValueError:
        return True
    return time.time() - then.timestamp() > NODE_FACTS_DUE


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    verb, rest = (argv[0], argv[1:]) if argv else ("", [])
    root, due = os.getcwd(), False
    while rest:
        if rest[0] == "--repo" and len(rest) > 1:
            root, rest = rest[1], rest[2:]
        elif rest[0] == "--due" and verb == "measure-node":
            due, rest = True, rest[1:]
        else:
            verb = ""
            break
    if verb == "offset":
        try:
            value = (read_node_facts().get("clock") or {}).get("offset-seconds")
        except ValueError:
            value = None
        print(value if isinstance(value, int) and not isinstance(value, bool) else "-")
        return 0
    if verb not in ("measure-clock", "measure-node"):
        print("usage: python facts.py measure-clock [--repo <root>] | measure-node [--repo <root>] [--due] | offset",
              file=sys.stderr)
        return 2
    try:
        if verb == "measure-clock":
            clock = measure_clock_offset(root)
            write_node_fact("clock", clock)
            print(f"facts — clock · offset {clock['offset-seconds']} · {clock['source']}")
            return 0
        if due and not check_node_facts_due(read_node_facts()):
            print("facts — node · not due")
            return 0
        facts = measure_node_facts(root)
        for section, value in facts.items():
            write_node_fact(section, value)
        print(f"facts — node · autocrlf {facts['git']['autocrlf']} · start-ms {facts['process']['start-ms']}"
              f" · user-guard {len(facts['user-guard'])}")
        return 0
    except ValueError as e:
        print(f"facts — refused · {e}")
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
