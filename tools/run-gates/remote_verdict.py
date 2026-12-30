#!/usr/bin/env python3
"""remote_verdict.py — the `remote-ci` verdict slot's reader and the held-CI reader (TOOL-dWitnessedBar-6).

    python remote_verdict.py read [--responses <dir>] --sha <sha>
    python remote_verdict.py held [--responses <dir>] <anchor URL> <workflow file>
    python remote_verdict.py pin

ONE BOUNDED GET, `read_api`: https to the literal host `api.github.com`, no redirect followed, 30 seconds
and 4 MiB. It reads no credential, and it sends one only where its caller hands it as `token`: no reader of
this file does, and the integrations kit's reader of an imported CI job alone does (DEPL-dShippedRelease-19).
A non-200, an oversize body or a non-JSON body is a DEAD PROBE. `--responses <dir>` points it at canned JSON files named by `derive_response_name` of the request
path, a missing file answering 404: an arm seam, never a conf key.

A WHOLE LIST, `read_listing`: page after page until it holds as many rows as the host's `total_count`. A list that stops
short, runs past `LIST_PAGES` or states no total is a DEAD PROBE, so a row that is missing is a fact and no cut. The held
reader and the integrations kit's reader of an imported CI job ask it (DEPL-dShippedRelease-179).

THE REPOSITORY, `read_remote_repo`: the ladder's remote, its address, and the owner and name in it. No message repeats an
address, since one may hold a credential: `read_anchor` says that it does and how to take it out.

THE WITNESS RULE, `read_remote_verdict`, for the SHA judged: KEY, a push run of the row's declared
workflow whose `head_sha` is the SHA, the SHA's tree resolved in this clone; WRITER, the run's check suite
app slug `github-actions`, its `path` the declared workflow and its `event` `push`, and the declared job;
LIVENESS, the job's declared bar step concluded `success`, not `skipped`; SOURCE, the files
`verdict.remote.pin-scope` names derive at the SHA the id `verdict.remote.pin` holds, as
`verdict.remote.trust` says. The three keys are read at the landed revision, never at the SHA. Under
`app-only` the source check is skipped and a passing read is GREEN with witness `claimed`, never
`witnessed`; under the other two values pinned files that differ read HELD. No pin set reads HELD, `no
pin`; any other refusal of a key is a DEAD PROBE. The pinned blobs are read from the local object database
and a SHA the clone lacks is a DEAD PROBE, never fetched. The SOURCE field is ONE function,
`check_pin_source`, which `peer-node`'s reader calls too (TOOL-dWitnessedBar-43).

THE PIN, `derive_pin`: `git hash-object --stdin`, which writes nothing, over one `<path> <blob id>` line per
file the scope names, sorted by path, each ending LF. `workflow` names each declared workflow the commit holds:
the `remote-ci` row's and the one the integrations kit emits, whose jobs `platforms.verify = "ci"` reads. The key
holds one id, so every reader of it derives that id over the same files, whichever workflow it judges.
`dispatch-closure` adds this kit's `run-gates.sh`, the leg manifest and `.githooks/gate-env.sh`. `pin`
prints the lines and the id the owner would set at HEAD, and writes nothing; the owner sets it through the
loop kit's `policy_edit.py set verdict.remote.pin <id>`.

THE HELD READER, `read_held_runs`, moved whole from the unattended kit's bash function: the latest
completed scheduled run of the workflow, one TAB row per `held <suite>` job and ONE liveness line, or ONE
DEAD PROBE line. The unattended kit's `write_held_asks` files each red.

WHAT THIS DOES NOT CHECK: that the pinned files are all the bar job executes (`dispatch-closure` pins its
dispatch, never the floor preflight or a leg's own script), or that GitHub's API tells the truth.
"""
import argparse
import json
import os
import pathlib
import re
import subprocess
import sys
import urllib.error
import urllib.request

sys.dont_write_bytecode = True
HERE = pathlib.Path(os.path.abspath(__file__)).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
from verdict_backends import (SHA, TOOL_ROOT, Refusal, Verdict, check_backend, read_backends,  # noqa: E402
                              read_policy_value, read_tree_of, run_git)

SAY = "remote-verdict"
API = "https://api.github.com"
CAP = 4 << 20
GET_BOUND = 30
#: The pages of one list that are read, at most.
LIST_PAGES = 50
APP_SLUG = "github-actions"
TRUST = ("pinned-workflow", "owner-reviews-workflow-change", "app-only")
SCOPES = ("workflow", "dispatch-closure")
TRUST_KEY = "verdict.remote.trust"  # the three keys, passed by name so the policy check's reader scan sees each read
SCOPE_KEY = "verdict.remote.pin-scope"
PIN_KEY = "verdict.remote.pin"
#: The workflow of the `remote-ci` row, where a reader is handed a row that names none, and the one `ci_emit.py` writes.
ROW_WORKFLOW, EMITTED_WORKFLOW = ".github/workflows/remote-ci.yml", ".github/workflows/gov-bar.yml"
ANCHOR = re.compile(r"(?:https://github\.com/|ssh://git@github\.com/|git@github\.com:)([A-Za-z0-9._-]+)/([A-Za-z0-9._-]+?)(?:\.git)?/?")
WORKFLOW_FILE = re.compile(r"[A-Za-z0-9._-]+\.ya?ml")
DERIVED_REFUSAL = "a derived default no reader computes yet"  # the policy kit's DERIVED_WHY


class DeadProbe(Exception):
    """A read that could not see what it was asked: its message is why."""


class RefuseRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


OPENER = urllib.request.build_opener(RefuseRedirect)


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


def derive_response_name(path):
    """The canned file `--responses` answers `path` from: the path after `/repos/<owner>/<repo>/`, query
    included, every character outside [A-Za-z0-9._-] an underscore, then `.json`."""
    rest = re.sub(r"^/repos/[^/]+/[^/]+/", "", path)
    return re.sub(r"[^A-Za-z0-9._-]", "_", rest) + ".json"


def read_api(path, responses=None, token=None):
    """The JSON one bounded GET of `path` under api.github.com answers, or its canned file under `responses`;
    a DeadProbe naming the request otherwise, never the `token` the request carried."""
    if responses is not None:
        f = pathlib.Path(responses, derive_response_name(path))
        if not f.is_file():
            raise DeadProbe(f"GET {path} answered HTTP 404")
        body = f.read_bytes()[:CAP + 1]
    else:
        headers = {"Accept": "application/vnd.github+json", "User-Agent": "gov-remote-verdict"}
        if token is not None:
            headers["Authorization"] = "Bearer " + token
        req = urllib.request.Request(API + path, headers=headers)
        try:
            with OPENER.open(req, timeout=GET_BOUND) as r:
                status, body = r.status, r.read(CAP + 1)
        except urllib.error.HTTPError as e:
            raise DeadProbe(f"GET {path} answered HTTP {e.code}") from None
        except Exception as e:
            raise DeadProbe(f"GET {path} did not answer: {type(e).__name__}") from None
        if status != 200:
            raise DeadProbe(f"GET {path} answered HTTP {status}")
    if len(body) > CAP:
        raise DeadProbe(f"GET {path} answered more than the 4 MiB cap")
    try:
        return json.loads(body)
    except ValueError:
        raise DeadProbe(f"GET {path} answered something that is not JSON") from None


def read_listing(read, path, key):
    """Every row of the list `key` that `path` answers page by page, `read` a one-argument read over `read_api`; a DeadProbe
    where a page holds no list of objects, or where the rows are not as many as the host's own `total_count`."""
    rows = []
    for page in range(1, LIST_PAGES + 1):
        got = read(f"{path}&page={page}")
        batch = got.get(key) if isinstance(got, dict) else None
        if not isinstance(batch, list) or not all(isinstance(row, dict) for row in batch):
            raise DeadProbe(f"GET {path} answered no list of {key}")
        rows += batch
        total = got.get("total_count")
        if not batch or type(total) is not int or len(rows) >= total:
            break
    if type(total) is not int or len(rows) != total:
        raise DeadProbe(f"GET {path} declares {total} {key} and {len(rows)} were read")
    return rows


def check_userinfo(text):
    """Whether `text`, or an address that is one word of it, holds a user name, a token or a password ahead of a host. The
    kit's own reader of an address says so. It is imported here, since a fixture may copy this file without that one."""
    from receipt_fields import test_remote_userinfo  # noqa: PLC0415
    return any(test_remote_userinfo(word) for word in (text, *text.split()))


def read_anchor(url):
    """(owner, repo) of a github.com repository URL; a DeadProbe otherwise, which never repeats the URL."""
    m = ANCHOR.fullmatch((url or "").strip())
    if m:
        return m.group(1), m.group(2)
    if check_userinfo(url or ""):
        raise DeadProbe("the remote's address is not a github.com repository as this reads one: it holds a user name, a token or "
                        "a password ahead of its host. Take it out: git remote set-url <remote> <address without it>")
    raise DeadProbe("the remote's address is not a github.com repository, so there is no public run listing to read")


def read_remote_repo(root):
    """(owner, repo) of the remote the ladder resolves for the repository at `root`; a DeadProbe with the ladder's own refusal,
    or naming what is missing. A refusal that quotes an address with a credential in it is not repeated."""
    remote, _branch, _observed, refusal = resolve_remote(root)
    if refusal and check_userinfo(refusal):
        raise DeadProbe("the remote this repository is set to use is an address, and one that holds a user name, a token or a "
                        "password. Give a remote's name in its place: export GOV_REMOTE=<remote>, or git config "
                        "branch.<branch>.remote <remote>")
    if refusal:
        raise DeadProbe(refusal)
    if not remote:
        raise DeadProbe("this repository has no remote, so there is no public run listing to read")
    rc, url = run_git(root, "remote", "get-url", remote)
    if rc != 0 or not url:
        raise DeadProbe(f"the remote {remote} has no address, so there is no public run listing to read")
    return read_anchor(url)


# ------------------------------------------------------------------------------------------ the held reader
def read_held_runs(anchor_url, workflow, responses=None):
    """The latest completed scheduled run of `workflow` at the anchor -> one `held` TAB row per held job and
    ONE liveness line, or ONE DEAD PROBE line."""
    try:
        if not WORKFLOW_FILE.fullmatch(workflow or ""):
            raise DeadProbe("the workflow file name is outside [A-Za-z0-9._-]+ ending .yml or .yaml: " + repr(workflow))
        owner, repo = read_anchor(anchor_url)
        base = f"/repos/{owner}/{repo}/actions"
        runs = read_api(f"{base}/workflows/{workflow}/runs?event=schedule&status=completed&per_page=1",
                        responses).get("workflow_runs") or []
        if not runs:
            raise DeadProbe(f"no completed scheduled run of {workflow} exists at {owner}/{repo}")
        rid, sha = runs[0].get("id"), str(runs[0].get("head_sha") or "")
        # EVERY FIELD BEFORE THE LAST IS NON-EMPTY: the writer splits on TAB, which bash collapses, so an
        # empty sha would shift the conclusion out of its field and a red would read as no verdict at all.
        if not re.fullmatch(r"[0-9a-f]{40}", sha) or not isinstance(rid, int):
            raise DeadProbe("the latest completed scheduled run carries no 40-hex head sha or integer id: %r %r"
                            % (sha, rid))
        jobs = read_listing(lambda path: read_api(path, responses), f"{base}/runs/{rid}/jobs?per_page=100", "jobs")
        held = [j for j in jobs if str(j.get("name") or "").startswith("held ") and str(j.get("name"))[5:].strip()]
        if not held:
            raise DeadProbe("run %s at %s carries %d job(s) and none is named held <suite>" % (rid, sha[:8], len(jobs)))
    except DeadProbe as e:
        return ["held reader: DEAD PROBE — %s" % e]
    out, red = [], 0
    for j in held:
        c = str(j.get("conclusion") or "")
        red += c in ("failure", "timed_out")
        # A TAB, a newline, a CR or a NUL in a name would split the row; each becomes U+001F, a control
        # character the writer refuses by name, so the row grammar holds and the refusal stays visible.
        out.append("held\t%s\t%s\t%s\t%s" % (str(j["name"])[5:].translate({0: 31, 9: 31, 10: 31, 13: 31}), sha, rid, c))
    out.append("held reader: run %s at %s · %d held job(s) read · %d red" % (rid, sha[:8], len(held), red))
    return out


# ------------------------------------------------------------------------------------------ the pin
def read_closure_paths():
    """The three files `dispatch-closure` adds to the workflows, this kit's spelled from where it sits."""
    rc, kit_rel = run_git(HERE, "rev-parse", "--show-prefix")
    kit_rel = kit_rel if rc == 0 else f"{HERE.parent.name}/{HERE.name}/"
    tool_rel = kit_rel.rstrip("/").rpartition("/")[0]
    return [kit_rel + "run-gates.sh", (tool_rel + "/" if tool_rel else "") + "gate-legs.json", ".githooks/gate-env.sh"]


def read_scope_paths(repo, sha, scope, judged=""):
    """The repository paths `verdict.remote.pin-scope` = `scope` names at `sha` of `repo`: each declared workflow it holds,
    the registry's `remote-ci` row's and the emitted one, and `judged`, the workflow whose run is read, held there or not.
    One key holds one id, so the answer is the same for each workflow that is judged. A DeadProbe where `scope` names no file."""
    try:
        row = check_backend("remote-ci", read_backends(TOOL_ROOT))
    except Refusal as e:
        raise DeadProbe(f"the declared workflows do not read: {e}") from None
    declared = {row.get("workflow") or ROW_WORKFLOW, EMITTED_WORKFLOW}
    paths = {p for p in declared if run_git(repo, "rev-parse", "--verify", "-q", f"{sha}:{p}")[0] == 0}
    paths |= {judged} if judged else set()
    if scope == "dispatch-closure":
        paths |= set(read_closure_paths())
    if not paths:
        raise DeadProbe(f"{sha[:8]} holds no declared workflow, so there is none to pin: {', '.join(sorted(declared))}")
    return sorted(paths)


def derive_pin(repo, sha, paths):
    """(lines, id): one `<path> <blob id>` line per path at `sha`, sorted by path, and the object id
    `git hash-object --stdin` gives them; a DeadProbe naming a path `sha` lacks."""
    lines = []
    for p in sorted(paths):
        rc, blob = run_git(repo, "rev-parse", "--verify", "-q", f"{sha}:{p}")
        if rc != 0 or not blob:
            raise DeadProbe(f"{sha[:8]} holds no {p}, so the pinned files do not derive")
        lines.append(f"{p} {blob}\n")
    rc, oid = run_git(repo, "hash-object", "--stdin", data="".join(lines))
    if rc != 0 or not oid:
        raise DeadProbe(f"git hash-object --stdin exited {rc}")
    return lines, oid


def read_remote_keys(repo):
    """(trust, scope, pin or None) at the landed revision; a DeadProbe naming any refusal but the pin's
    derived default, which is no pin."""
    got = {}
    for key, default, (value, refused) in ((TRUST_KEY, TRUST[0], read_policy_value(repo, TRUST_KEY)),
                                           (SCOPE_KEY, SCOPES[0], read_policy_value(repo, SCOPE_KEY)),
                                           (PIN_KEY, None, read_policy_value(repo, PIN_KEY))):
        if refused and not (key == PIN_KEY and DERIVED_REFUSAL in refused):
            raise DeadProbe(f"{key} does not read: {refused}")
        got[key] = value if value is not None or refused else default
    return got[TRUST_KEY], got[SCOPE_KEY], got[PIN_KEY]


def check_pin_source(backend, sha, keys, repo="."):
    """THE SOURCE RULE both off-node readers apply (TOOL-dWitnessedBar-43 S1), `keys` being `read_remote_keys`'
    triple -> Verdict: GREEN witness `claimed` under `app-only`, the check skipped; HELD `no pin` where no pin
    is set; HELD naming the pinned files and both ids where the files `verdict.remote.pin-scope` names at
    `sha` derive another id; GREEN witness `witnessed` where they derive the pin. A DeadProbe for a SHA this
    clone lacks, never fetched."""
    trust, scope, pin = keys
    if trust == "app-only":
        return Verdict("GREEN", "claimed", "its source unchecked under verdict.remote.trust = app-only")
    if not pin:
        return Verdict("HELD", "", "no pin: verdict.remote.pin is unset, so no file is pinned; the owner pins "
                                   "it with policy_edit.py set verdict.remote.pin <id>, which `remote_verdict.py pin` prints")
    # SOURCE, from this clone's object database: the scope's files at the SHA derive the pin.
    if not read_tree_of(repo, sha):
        raise DeadProbe(f"this clone lacks {sha[:8]}, so its pinned files are unread")
    paths = read_scope_paths(repo, sha, scope, backend.get("workflow") or "")
    _lines, oid = derive_pin(repo, sha, paths)
    if oid != pin:
        ask = "until the owner re-pins" if trust == "owner-reviews-workflow-change" else "the owner re-pins or refuses it"
        return Verdict("HELD", "", f"the files verdict.remote.pin-scope = {scope} names ({', '.join(paths)}) derive "
                                   f"{oid[:12]} at {sha[:8]}, not the pin {pin[:12]}; {ask}")
    return Verdict("GREEN", "witnessed", f"its pinned files at {sha[:8]} deriving the pin")


# ------------------------------------------------------------------------------------------ the slot's reader
def read_remote_verdict(backend, sha, tree, repo=".", responses=None):
    """`remote-ci`: the witness rule over `sha`, whose tree is `tree` -> Verdict."""
    try:
        keys = read_remote_keys(repo)
        trust, _scope, pin = keys
        if trust != "app-only" and not pin:
            return check_pin_source(backend, sha, keys, repo)
        owner, name = read_remote_repo(repo)
        workflow = backend.get("workflow") or ROW_WORKFLOW
        base = f"/repos/{owner}/{name}"
        runs = read_api(f"{base}/actions/workflows/{workflow.rsplit('/', 1)[-1]}/runs?head_sha={sha}&event=push"
                        "&per_page=10", responses).get("workflow_runs") or []
        # KEY and WRITER, the run's half: the SHA judged, a push, the declared workflow file.
        run = next((r for r in runs if r.get("head_sha") == sha and r.get("event") == "push"
                    and str(r.get("path") or "").split("@")[0] == workflow), None)
        if run is None:
            return Verdict("NONE", "", f"no push run of {workflow} at {sha[:8]} is listed")
        if run.get("status") != "completed":
            return Verdict("NONE", "", f"run {run.get('id')} of {workflow} is {run.get('status')}, not completed")
        jobs = read_api(f"{base}/actions/runs/{run.get('id')}/jobs?per_page=100", responses).get("jobs") or []
        suite = read_api(f"{base}/check-suites/{run.get('check_suite_id')}", responses)
        # WRITER, the platform's own app (§8 F4): the check suite's app slug, never the pusher.
        slug = str((suite.get("app") or {}).get("slug") or "")
        if slug != APP_SLUG:
            return Verdict("NONE", "", f"run {run.get('id')}'s check suite was written by {slug or 'no app'}, not {APP_SLUG}")
        job = next((j for j in jobs if j.get("name") == backend.get("job", "bar")), None)
        if job is None:
            return Verdict("NONE", "", f"run {run.get('id')} carries no job {backend.get('job', 'bar')}")
        # LIVENESS: the declared bar step ran and passed; skipped is no verdict.
        step = next((s for s in job.get("steps") or [] if s.get("name") == backend.get("step")), None)
        concl = str((step or {}).get("conclusion") or "")
        if step is None or concl in ("", "skipped"):
            return Verdict("NONE", "", f"job {job.get('name')}'s bar step " + ("is absent" if step is None else
                                                                               f"concluded {concl or 'nothing'}"))
        if concl != "success":
            return Verdict("RED", "", f"run {run.get('id')}'s bar step concluded {concl}")
        v = check_pin_source(backend, sha, keys, repo)
        return v._replace(why=f"run {run.get('id')} of {workflow}, {v.why}") if v.state == "GREEN" else v
    except DeadProbe as e:
        return Verdict("DEAD PROBE", "", str(e))


# ------------------------------------------------------------------------------------------ the verbs
def run_read(sha, responses, repo="."):
    """The `read` verb -> 0 GREEN, 1 any other state, 2 refused."""
    try:
        backend = check_backend("remote-ci", read_backends(TOOL_ROOT))
    except Refusal as e:
        print(f"{SAY}: refused · {e}")
        return 2
    full = sha
    if not SHA.fullmatch(sha or ""):
        rc, full = run_git(repo, "rev-parse", "--verify", "-q", f"{sha}^{{commit}}")
        full = full if rc == 0 else ""
    tree = read_tree_of(repo, full)
    v = (read_remote_verdict(backend, full, tree, repo=repo, responses=responses) if tree else
         Verdict("DEAD PROBE", "", f"this clone lacks {sha[:8]}, so its tree is unknown"))
    why = f"witness {v.witness}: {v.why}" if v.witness else v.why
    print(f"verdict: remote-ci · {v.state} · {(full or sha)[:8]} · {why}")
    return 0 if v.state == "GREEN" else 1


def run_pin(repo="."):
    """The `pin` verb: a line for each pinned file and the one id the owner would set at HEAD, which every reader of the key
    derives; writes nothing."""
    try:
        scope, refused = read_policy_value(repo, SCOPE_KEY)
        if refused:
            raise Refusal(f"verdict.remote.pin-scope does not read: {refused}")
        rc, head = run_git(repo, "rev-parse", "--verify", "-q", "HEAD")
        if rc != 0:
            raise Refusal("HEAD names no commit here")
        lines, oid = derive_pin(repo, head, read_scope_paths(repo, head, scope or SCOPES[0]))
    except (Refusal, DeadProbe) as e:
        print(f"{SAY}: refused · {e}")
        return 2
    sys.stdout.write("".join(lines))
    print(f'verdict.remote.pin = "{oid}"')
    return 0


def main(argv):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    ap = argparse.ArgumentParser(prog="remote_verdict.py", description=__doc__.split("\n\n")[0])
    ap.add_argument("verb", choices=["read", "held", "pin"])
    ap.add_argument("args", nargs="*", help="held: <anchor URL> <workflow file>")
    ap.add_argument("--sha", help="read: the commit judged")
    ap.add_argument("--responses", help="an arm seam: canned JSON files answering read_api")
    a = ap.parse_args(argv)
    if a.verb == "read":
        if not a.sha or a.args:
            ap.error("read takes --sha <sha> and no positional argument")
        return run_read(a.sha, a.responses)
    if a.verb == "held":
        if len(a.args) != 2:
            ap.error("held takes <anchor URL> <workflow file>")
        print("\n".join(read_held_runs(a.args[0], a.args[1], a.responses)))
        return 0
    if a.args or a.sha or a.responses:
        ap.error("pin takes no argument")
    return run_pin()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
