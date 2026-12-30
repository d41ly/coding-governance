#!/usr/bin/env python3
"""compose_systemd.py — the deploy engine `compose-systemd`: signed container images on compose and systemd hosts
(DEPL-dShippedRelease-6).

    python compose_systemd.py read-current <environment>
    python compose_systemd.py promote <environment> <sha> --expect <id>
    python compose_systemd.py rollback <environment> <sha> --expect <id>
    python compose_systemd.py read-back <environment> <sha>
    each with [--root <path>]
    python compose_systemd.py --fixture (--case <name> | --all)

A DEPLOYMENT ID is an image's digest, `sha256:<hex>`, or `none` for an environment with no deployment. `read-current` prints
the digest that runs, asked of the host's daemon at every call. Where the deployment is down, or its containers run two digests,
it prints the one in the file this engine wrote on the host, else the one the daemon still holds. `none` is the daemon's own
answer that it holds nothing: a read that failed exits 4. `read-back` is stricter and never reads the file. It prints the digest
where that commit's image runs, and exits 2 where another does or the deployment is down.

`promote` and `rollback` are one compare-and-swap: they change nothing where `--expect` is not what `read-current` prints inside
the host's lock. A target that runs already, which the file does not contradict, is done, whatever `--expect` says. One that is
configured and down is swapped in again. A swap whose file is written and whose image does not run exits 5, `swap written ·
restart failed` with why, and its file stays, so the next `read-current` has an id for the rollback. Exit 2 is then always a
refusal that swapped nothing. Where the swap was made and nothing could say what runs, it is unreachable, exit 4.

THE HOST HALF is `compose-systemd-host.sh` beside this file, sent to `sh` on the host through the environment's `transport`,
its values as arguments. An exit counts only with the script's own answer line behind it, so a transport that swallowed the
script, or failed with an exit of its own, is unreachable and never done.

THE VALUES are the project's, `release.engine.compose-systemd.<environment>.<field>` of its landed policy file. Each reaches a
host as an argument of its own, quoted again where a transport's far shell reads it; the row's pattern, which admits no shell
metacharacter, is the second fence.

SIGNED IMAGES ONLY. The commit's tag is resolved to a digest, and the project's own `verify-signature` command runs on that
digest before any lock. No command, one that does not start and one that fails each refuse.

Exit 0 done, 2 refused and nothing swapped, 3 refused by the compare-and-swap, 4 unreachable or locked, 5 written and not
running, of `promote` and `rollback` alone. `--fixture` runs the cases over stub
daemons on a scratch PATH and never asks a real one: exit 0 where every check held, 1 where one missed.

WHAT IT DOES NOT CHECK: that `verify-signature` checks a signature; what a person changes on the host between the comparison and
the swap, who takes no lock; whether an active unit was started again after its override was reloaded; and that the project's
compose file or unit takes its image from `GOV_IMAGE` before a swap has shown that it does not. A change a person made by hand
is seen while it runs one digest, and not where it is down or left the containers running two. A `GOV_IMAGE` that a unit takes
from an `EnvironmentFile` is not seen at all.
"""
import argparse
import contextlib
import io
import os
import pathlib
import re
import shlex
import subprocess
import sys
import tempfile
import traceback

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).absolute().parent
if str(HERE.parent) not in sys.path:
    sys.path.insert(0, str(HERE.parent))
import adapters  # noqa: E402  which puts the loop and the runtime kit on the import path
import deploy_items as di  # noqa: E402
import hosts  # noqa: E402
import redaction  # noqa: E402
from loop_witness import remove_tree, run_fixture_git, write_fixture_files  # noqa: E402

ENGINE = "compose-systemd"
DONE, REFUSED, STALE, UNREACHABLE, WRITTEN = 0, 2, 3, 4, 5
#: Each answer of the host script and the exit that goes with it.
ANSWERS = {"live": DONE, "resolved": DONE, "done": DONE, "already": DONE, "refused": REFUSED, "stale": STALE,
           "locked": UNREACHABLE, "unreachable": UNREACHABLE, "written": WRITTEN}
ANSWER_HEAD = "gov-host "
#: The seconds a read, a signature check and a swap may take. All three together stay under the bound of the engine's own run.
READ_BOUND_S, SIGNATURE_BOUND_S, SWAP_BOUND_S = 50, 300, 1200
#: Where systemd reads a unit's overrides from.
UNIT_DIR = "/etc/systemd/system"
DIGEST = re.compile(r"sha256:[0-9a-f]{64}")
#: The id of an environment with no deployment, as the release program spells it.
EMPTY = "none"
COMMIT = re.compile(r"[0-9a-f]{40}(?:[0-9a-f]{24})?")


class EngineStop(Exception):
    """A verb that ends with an exit other than 0, and why."""

    def __init__(self, code, why):
        super().__init__(why)
        self.code = code


# ------------------------------------------------------------------------------------------------ the values
def render_environment(environment):
    """`environment` as a policy key spells it."""
    return di.read_policy_kit()[0].render_dotted((environment,))


def read_engine_values(environment, root, needs=()):
    """The nine values of `environment` by their field, as the landed policy file holds them. `EngineStop` naming the key
    where one of `needs` is empty; ValueError where `environment` is not listed or a value is refused."""
    if environment not in di.read_policy_value("release.environments", root):
        raise ValueError("%r is no environment of release.environments" % environment)
    at = render_environment(environment)
    values = {
        "host-kind": di.read_policy_value(f"release.engine.compose-systemd.{at}.host-kind", root),
        "image": di.read_policy_value(f"release.engine.compose-systemd.{at}.image", root),
        "unit": di.read_policy_value(f"release.engine.compose-systemd.{at}.unit", root),
        "state-dir": di.read_policy_value(f"release.engine.compose-systemd.{at}.state-dir", root),
        "tag": di.read_policy_value(f"release.engine.compose-systemd.{at}.tag", root),
        "transport": di.read_policy_value(f"release.engine.compose-systemd.{at}.transport", root),
        "verify-signature": di.read_policy_value(f"release.engine.compose-systemd.{at}.verify-signature", root),
        "service": di.read_policy_value(f"release.engine.compose-systemd.{at}.service", root),
        "project-dir": di.read_policy_value(f"release.engine.compose-systemd.{at}.project-dir", root)}
    for field in needs:
        if not values[field]:
            raise EngineStop(REFUSED, "release.engine.%s.%s.%s is not set" % (ENGINE, at, field))
    return values


# -------------------------------------------------------------------------------------------------- the host
def resolve_node_sh():
    """This node's POSIX shell: on Windows the one beside Git's bash, since the name alone may start another system's."""
    return "sh" if os.name != "nt" else pathlib.Path(hosts.resolve_bash()).with_name("sh.exe").as_posix()


def render_host_script(transport, words):
    """The argv that hands `words` to the host script: this node's `sh` with no transport, else the transport's words first and
    each of the script's quoted, since the shell on the far side reads them again. On Windows it is a command line with every
    word in double quotes: Git's programs, its ssh among them, take a single quote or a line break outside them as syntax."""
    argv = [*shlex.split(transport), "sh", "-s", "--", *(shlex.quote(word) for word in words)] if transport else [
        resolve_node_sh(), "-s", "--", *words]
    return " ".join('"%s"' % word.replace('"', '\\"') for word in argv) if os.name == "nt" else argv


def run_host_script(transport, *words, bound=READ_BOUND_S):
    """`(answer, text)` of the host script run with `words`. `EngineStop` with its exit on any answer that is not done, and as
    unreachable where the script's own answer and its exit are not both there."""
    text = (HERE / "compose-systemd-host.sh").read_text(encoding="utf-8")
    try:
        status, out, err = adapters.run_bounded(render_host_script(transport, words), None, bound, stdin=text)
    except (OSError, LookupError) as e:
        raise EngineStop(UNREACHABLE, "unreachable · the host's shell did not start: %s" % e) from None
    said = [ln for ln in out.splitlines() if ln.strip()]
    end = said[-1] if said and said[-1].startswith(ANSWER_HEAD) else ANSWER_HEAD
    answer, _space, text = end.removeprefix(ANSWER_HEAD).partition(" ")
    last = [ln.strip() for ln in err.splitlines() if ln.strip()][-1:]
    if ANSWERS.get(answer) != status:
        raise EngineStop(UNREACHABLE, " · ".join(["unreachable · the host gave no answer, %s" % (
            "cut off after %d s" % bound if status == "TIMEOUT" else "exit %s" % status), *last]))
    if status != DONE:
        raise EngineStop(status, " · ".join([*([] if status == WRITTEN else [answer]), text, *(   # its text opens with the swap
            last if answer in ("refused", "unreachable", "written") else ())]))
    return answer, text


def run_host_call(environment, values, verb, *words, bound=READ_BOUND_S):
    """`run_host_script` of `verb` for one environment, its kind and its unit first. The host has no word of the policy file, so
    a key it names gets the environment's name here."""
    try:
        return run_host_script(values["transport"], verb, values["host-kind"], values["unit"].removesuffix(".service"), *words,
                               bound=bound)
    except EngineStop as e:
        raise EngineStop(e.code, str(e).replace("<environment>", render_environment(environment))) from None


def read_current_digest(environment, values):
    """The environment's deployment id: the digest that runs, else the one that is configured, else `none`."""
    live = run_host_call(environment, values, "read-current", values["service"], environment, values["state-dir"], UNIT_DIR)[1]
    if live != EMPTY and not DIGEST.fullmatch(live):
        raise EngineStop(UNREACHABLE, "unreachable · the host answered no deployment id")
    return live


def read_running_digest(environment, values):
    """The digest that runs in the environment now. `EngineStop` as refused where the deployment is down."""
    live = run_host_call(environment, values, "read-running", values["service"])[1]
    if not DIGEST.fullmatch(live):
        raise EngineStop(UNREACHABLE, "unreachable · the host answered no digest")
    return live


def derive_image_digest(values, sha):
    """The digest a registry holds for the image of the commit `sha`, asked with the node's own docker."""
    if not COMMIT.fullmatch(sha):
        raise ValueError("%r is no full commit id" % sha)
    ref = "%s:%s" % (values["image"], values["tag"].replace("{sha}", sha).replace("{sha12}", sha[:12]))
    digest = run_host_script("", "resolve", ref)[1]
    if not DIGEST.fullmatch(digest):
        raise EngineStop(UNREACHABLE, "unreachable · the registry answered no digest for %s" % ref)
    return digest


def check_signature(values, ref, root):
    """`EngineStop` unless the environment's `verify-signature` command, its `{image}` the image `ref`, exits 0 in `root`."""
    argv = [word.replace("{image}", ref) for word in shlex.split(values["verify-signature"])]
    try:
        status, out, err = adapters.run_bounded(argv, str(root), SIGNATURE_BOUND_S)
    except OSError as e:
        raise EngineStop(REFUSED, "refused · verify-signature did not start: %s" % e) from None
    if status != 0:
        raise EngineStop(REFUSED, " · ".join(["refused · the signature of %s does not hold, %s" % (
            ref, "cut off after %d s" % SIGNATURE_BOUND_S if status == "TIMEOUT" else "exit %s" % status),
            *(out + err).strip().splitlines()[-1:]]))


# ------------------------------------------------------------------------------------------------- the verbs
def cmd_read_current(environment, root):
    """`read-current`: the environment's deployment id."""
    return read_current_digest(environment, read_engine_values(environment, root, ("unit",)))


def cmd_read_back(environment, sha, root):
    """`read-back`: the deployment id where the image of `sha` runs."""
    values = read_engine_values(environment, root, ("unit", "image"))
    digest, live = derive_image_digest(values, sha), read_running_digest(environment, values)
    if live != digest:
        raise EngineStop(REFUSED, "refused · %s runs %s, and %s is %s" % (environment, live, sha[:12], digest))
    return live


def cmd_promote(environment, sha, expect, root, said="promoted"):
    """`promote`: the signed image of `sha` swapped in over the deployment `expect` -> what was done."""
    values = read_engine_values(environment, root, ("unit", "image", "verify-signature"))
    if not (expect == EMPTY or DIGEST.fullmatch(expect)):
        raise ValueError("--expect %r is no deployment id" % expect)
    ref = "%s@%s" % (values["image"], derive_image_digest(values, sha))
    check_signature(values, ref, root)
    answer, live = run_host_call(environment, values, "swap", environment, values["state-dir"], UNIT_DIR, ref, expect,
                                 values["service"], values["project-dir"], bound=SWAP_BOUND_S)
    return "already there" if answer == "already" else "%s %s" % (said, live)


def cmd_rollback(environment, sha, expect, root):
    """`rollback`: `promote` of a commit that ran there before, the same compare-and-swap."""
    return cmd_promote(environment, sha, expect, root, "rolled back to")


# ----------------------------------------------------------------------------------------------- the fixture
FX_ENV, FX_IMAGE = "staging", "registry.example/team/app"
FX_KEY = "release.engine.%s.%s." % (ENGINE, FX_ENV)
#: Three commits, and the digest the stub registry holds for each one's image.
FX_A, FX_B, FX_C = ("%x" % n * 40 for n in (10, 11, 12))
FX_DIGESTS = {sha: "sha256:" + sha[0] * 64 for sha in (FX_A, FX_B, FX_C)}
#: The stub `docker`: a registry in `tags`, a container a line of `containers`, each call a line of `calls`. `up` makes one
#: container of what the last --env-file names, in the state `up-state` holds, unless `deaf` says the project does not read it,
#: and the lines of `up-more` beside it. With `up-mute` the daemon answers nothing after it. With `fail-up` it fails, and changes
#: a container only where `up-state` is there.
FX_DOCKER = r'''#!/bin/sh
cd "$GOV_STUB" || exit 9
printf 'docker %s\n' "$*" >>calls
[ ! -f down ] || { echo "Cannot connect to the Docker daemon" >&2; exit 1; }
for last; do :; done
printf '%s' "$last" >last-argument
case "$1 $2" in
"buildx imagetools")
  while read -r ref digest; do [ "$ref" != "$last" ] || { echo "$digest"; exit 0; }; done <tags
  echo "ERROR: $last: not found" >&2; exit 1 ;;
"ps --all") while read -r id service rest; do echo "$id=$service"; done <containers ;;
"image inspect") cat repo-digests ;;
"inspect --type")
  case $5 in
  *working_dir*) echo /srv/app ;;
  *config_files*) echo /srv/app/compose.yaml,/srv/app/live.yaml ;;
  *environment_file*) echo /srv/app/live.env ;;
  *) while read -r id service state image ref; do [ "$id" != "$last" ] || echo "$state $image $ref"; done <containers ;;
  esac ;;
"compose -p")
  printf 'up with %s and %s\n' "$GOV_IMAGE" "${COMPOSE_FILE-no compose file named}" >>calls
  printf '%s' "$5" >project-directory
  while [ "$#" -gt 0 ]; do [ "$1" != --env-file ] || file=$2; shift; done
  if [ -f up-state ] || [ ! -f fail-up ] && [ ! -f deaf ]; then
    . "$file"
    echo "c1 web $(cat up-state 2>/dev/null || echo running) sha256:0 $GOV_IMAGE" >containers
    [ ! -f up-more ] || cat up-more >>containers
  fi
  [ ! -f up-mute ] || : >down
  [ ! -f fail-up ] || { echo "Error response from daemon: pull failed" >&2; exit 1; } ;;
*) exit 9 ;;
esac
'''
#: The stub `systemctl`: whether the unit is loaded in `load-state`, its state in `unit-state`, and its environment in
#: `unit-env`, which a reload takes from the override. `fail-reload` fails that. A restart takes `up-state` and `fail-up` as
#: `up` does.
FX_SYSTEMCTL = r'''#!/bin/sh
cd "$GOV_STUB" || exit 9
printf 'systemctl %s\n' "$*" >>calls
[ ! -f down ] || { echo "Failed to connect to bus" >&2; exit 1; }
case "$1 ${4-}" in
"show LoadState") echo "LoadState=$(cat load-state)" ;;
"show ActiveState") echo "ActiveState=$(cat unit-state)" ;;
"show Environment") echo "Environment=LANG=C $(cat unit-env) TZ=UTC" ;;
"daemon-reload ")
  [ ! -f fail-reload ] || { echo "Failed to reload daemon" >&2; exit 1; }
  sed -n 's/^Environment=//p' units/*.d/gov-image.conf >unit-env ;;
"restart ")
  state=$(cat up-state 2>/dev/null || echo active)
  echo "$state" >unit-state
  [ ! -f fail-up ] || { echo "Job for $2 failed" >&2; exit 1; } ;;
*) exit 9 ;;
esac
'''
#: The project's stub signature command, and a stub of a transport that, as ssh does, joins its words for the far shell.
FX_SIGNATURE = r'''#!/bin/sh
echo "signature $*" >>"$GOV_STUB/calls"
[ ! -f "$GOV_STUB/unsigned" ] || { echo "no signature" >&2; exit 1; }
'''
FX_TRANSPORT = '#!/bin/sh\necho "transport $1" >>"$GOV_STUB/calls"\nshift\nexec sh -c "$*"\n'
#: Words no value may hold, each put through every argument.
FX_HOSTILE = ("a b", "a'b", 'a"b', "$(touch made)", "a\nb", "-x", "a;b", "`touch made`")


def derive_posix_path(path):
    """`path` as a POSIX shell of this node spells it, `/c/x` for a Windows `C:/x`."""
    text = pathlib.Path(path).as_posix()
    return "/%s%s" % (text[0].lower(), text[2:]) if text[1:2] == ":" else text


class StubHost:
    """A repository whose landed policy names one environment, and a host whose daemons are the stubs above."""

    def __init__(self, top, **values):
        self.top, self.stub, self.repo, self.missed = top, top / "stub", top / "repo", 0
        self.read_value, self.values_read = di.read_policy_value, {}
        self.values = {"image": FX_IMAGE, "unit": "app", "state-dir": derive_posix_path(self.stub / "state"),
                       "verify-signature": "sh %s {image}" % (top / "bin/signature").as_posix(), **values}
        write_fixture_files(top, {"bin/docker": FX_DOCKER, "bin/systemctl": FX_SYSTEMCTL, "bin/signature": FX_SIGNATURE,
                                  "bin/transport": FX_TRANSPORT})
        for path in (top / "bin").iterdir():
            path.chmod(0o755)
        write_fixture_files(self.stub, {
            "calls": "", "load-state": "loaded", "unit-state": "active", "repo-digests": "",
            "unit-env": "GOV_IMAGE=%s\n" % self.render_ref(FX_A),
            "tags": "".join("%s:%s %s\n" % (FX_IMAGE, sha, digest) for sha, digest in FX_DIGESTS.items())})
        self.set_containers("running")
        self.repo.mkdir()
        run_fixture_git(self.repo, "init", "-q", "--template=", "-b", "main")
        self.set_policy()

    def render_ref(self, sha):
        """The image of the commit `sha` by its digest."""
        return "%s@%s" % (FX_IMAGE, FX_DIGESTS[sha])

    def set_policy(self, *more, **values):
        """The landed policy: this host's values, `values` over them, and the lines `more`."""
        self.values_read.clear()
        self.values.update(values)
        lines = ['release.environments = ["%s"]' % FX_ENV, 'release.env.%s.engine = "%s"' % (FX_ENV, ENGINE), *more, *(
            "%s%s = %s" % (FX_KEY, field, adapters.render_toml_value(value)) for field, value in self.values.items())]
        write_fixture_files(self.repo, {".governance/policy.toml": "\n".join(lines) + "\n"})
        run_fixture_git(self.repo, "add", "-A")
        run_fixture_git(self.repo, "commit", "-q", "--allow-empty", "-m", "policy")

    def set_containers(self, *states, ref=None):
        """The project's containers, one a state, each of the service `web` with the image `ref`, by default the first commit's.
        A state may be `(service, state, ref)` instead."""
        rows = [state if isinstance(state, tuple) else ("web", state, ref or self.render_ref(FX_A)) for state in states]
        write_fixture_files(self.stub, {"containers": "".join(
            "c%d %s %s sha256:0 %s\n" % (n, *row) for n, row in enumerate(rows, 1))})

    def add_flag(self, name, text=""):
        """The file `name` by which a stub misbehaves from now on, holding `text`."""
        write_fixture_files(self.stub, {name: text})

    def remove_flags(self, *names):
        """The stubs behave again."""
        for name in names:
            (self.stub / name).unlink(missing_ok=True)

    def derive_image_file(self):
        """The file a swap writes on this kind of host."""
        return self.stub / ("units/app.service.d/gov-image.conf" if self.values.get("host-kind") == "systemd" else
                            "state/%s.env" % FX_ENV)

    def read_image_file(self):
        """The image that file names, None where there is no file."""
        path = self.derive_image_file()
        return path.read_text(encoding="utf-8").strip().rpartition("GOV_IMAGE=")[2] if path.exists() else None

    def set_deployment(self, sha, runs):
        """The host as a swap to `sha` leaves it, its file written, and up where `runs`."""
        kind, ref = self.values.get("host-kind"), self.render_ref(sha)
        path = self.derive_image_file()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("[Service]\nEnvironment=GOV_IMAGE=%s\n" % ref if kind == "systemd" else "GOV_IMAGE=%s\n" % ref,
                        encoding="utf-8", newline="\n")
        self.set_containers("running", "running" if runs else "exited", ref=ref)
        write_fixture_files(self.stub, {"unit-state": "active" if runs else "failed", "unit-env": "GOV_IMAGE=%s\n" % ref})

    def read_calls(self, *heads):
        """The stub calls that open with one of `heads`, in order."""
        return [ln for ln in (self.stub / "calls").read_text(encoding="utf-8").splitlines() if ln.startswith(heads)]

    def read_swaps(self):
        """Every call that changes what runs."""
        return self.read_calls("up with ", "systemctl restart", "systemctl daemon-reload")

    def read_value_once(self, key, root):
        """The policy value of `key`, read once from each landed file, since a read is several git calls."""
        if key not in self.values_read:
            self.values_read[key] = self.read_value(key, root)
        return self.values_read[key]

    def run(self, *argv):
        """`(exit, stdout, stderr)` of the engine's own command line in the repository."""
        from unittest import mock
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err), mock.patch.object(
                di, "read_policy_value", self.read_value_once):
            try:
                rc = main([*argv, "--root", str(self.repo)])
            except SystemExit as e:   # argparse, on a word that opens with a dash
                rc = e.code
        return rc, out.getvalue().strip(), err.getvalue().strip()

    def run_kit(self, script, *argv):
        """`(exit, output)` of the program `script` run in the repository."""
        p = subprocess.run([sys.executable, str(script), *argv], cwd=self.repo, stdin=subprocess.DEVNULL, capture_output=True,
                           text=True, encoding="utf-8", errors="replace")
        return p.returncode, p.stdout + p.stderr

    def check(self, what, got, want):
        """One line: what was seen beside what the case expects."""
        held = got == want
        self.missed += not held
        print("  %s · %s · saw %s%s" % ("held" if held else "MISSED", what, got, "" if held else " · expected %s" % (want,)),
              flush=True)

    def check_run(self, what, argv, rc, says):
        """One line: the engine's exit, and `says` in what it printed."""
        got, out, err = self.run(*argv)
        self.check(what, (got, says if says in out + err else out + err), (rc, says))

    def check_stop(self, what, argv, rc, says):
        """One line: the engine's exit, nothing on stdout and `says` as the whole of what it printed on stderr."""
        self.check(what, self.run(*argv), (rc, "", "%s — %s" % (ENGINE, says)))


def check_promote(w):
    """AC1: read, swap and read back, and the read is the daemon's and not the file's."""
    a, b = FX_DIGESTS[FX_A], FX_DIGESTS[FX_B]
    w.check("read-current is the running digest", w.run("read-current", FX_ENV), (DONE, a, ""))
    w.check("promote swaps it", w.run("promote", FX_ENV, FX_B, "--expect", a), (DONE, "promoted " + b, ""))
    w.check("read-back prints the new one", w.run("read-back", FX_ENV, FX_B), (DONE, b, ""))
    w.check("rollback goes back over it", w.run("rollback", FX_ENV, FX_A, "--expect", b), (DONE, "rolled back to " + a, ""))
    w.set_containers("running", ref=w.render_ref(FX_C))   # by hand, the env file left as it was
    w.check_run("a container a person replaced is what is read", ("read-back", FX_ENV, FX_A), REFUSED, FX_DIGESTS[FX_C])


def check_read_back_other(w):
    """AC1: a commit whose image does not run, and one the registry does not know."""
    w.check_run("another commit is refused", ("read-back", FX_ENV, FX_B), REFUSED, "runs " + FX_DIGESTS[FX_A])
    w.check_run("a commit with no image is unreachable, which is not another commit", ("read-back", FX_ENV, "d" * 40),
                UNREACHABLE, "no registry gave a digest")


def check_stale_rollback(w):
    """AC2: a holder taken over rolls nothing back."""
    held = w.run("read-current", FX_ENV)[1]
    w.run("promote", FX_ENV, FX_B, "--expect", held)
    before = w.read_swaps()
    w.check_run("the first holder's rollback is stale", ("rollback", FX_ENV, FX_C, "--expect", held), STALE, "stale · " +
                FX_DIGESTS[FX_B])
    w.check("nothing was swapped", w.read_swaps(), before)
    w.check("the second holder's image runs", w.run("read-current", FX_ENV)[1], FX_DIGESTS[FX_B])
    w.check("and the lock is gone", (w.stub / "state" / (FX_ENV + ".lock")).exists(), False)


def check_already_there(w):
    """AC3: a promote of what runs already."""
    w.check("done, whatever --expect says", w.run("promote", FX_ENV, FX_A, "--expect", FX_DIGESTS[FX_C]),
            (DONE, "already there", ""))
    w.check("with no swap", w.read_swaps(), [])


def check_locked(w):
    """AC4: a lock that is held."""
    lock = w.stub / "state" / (FX_ENV + ".lock")
    lock.mkdir(parents=True)
    w.check_run("a promote stops at it", ("promote", FX_ENV, FX_B, "--expect", FX_DIGESTS[FX_A]), UNREACHABLE, "locked · ")
    w.check("the lock stands and nothing was swapped", (lock.is_dir(), w.read_swaps()), (True, []))


def check_lock_released(w):
    """AC4: a swap that fails, and one that changes nothing."""
    lock, argv = w.stub / "state" / (FX_ENV + ".lock"), ("promote", FX_ENV, FX_B, "--expect", FX_DIGESTS[FX_A])
    w.add_flag("fail-up")
    w.check_run("a swap that fails is written and not running, with the daemon's own word", argv, WRITTEN, "pull failed")
    w.check("and leaves no lock", (len(w.read_swaps()), lock.exists()), (1, False))
    (w.stub / "fail-up").unlink()
    w.add_flag("deaf")
    w.check_stop("a compose file that does not name GOV_IMAGE is said, never promoted", argv, WRITTEN, "swap written · app "
                 "still runs %s, so its file does not take its image from GOV_IMAGE" % FX_DIGESTS[FX_A])
    w.check("and leaves no lock either", lock.exists(), False)


def check_compose_promote(w):
    """AC5: the compose host's swap, from the files the project was made from, over a transport."""
    w.set_policy(transport="sh %s far" % (w.top / "bin/transport").as_posix())
    ref, state = w.render_ref(FX_B), w.values["state-dir"]
    w.check("promoted", w.run("promote", FX_ENV, FX_B, "--expect", FX_DIGESTS[FX_A])[0], DONE)
    w.check("one up -d, its own env files kept and the new one last", w.read_calls("docker compose", "up with "), [
        "docker compose -p app --project-directory /srv/app --env-file /srv/app/live.env --env-file %s/%s.env up -d" % (
            state, FX_ENV), "up with %s and /srv/app/compose.yaml,/srv/app/live.yaml" % ref])
    w.check("the env file names the image", (w.stub / "state" / (FX_ENV + ".env")).read_text(encoding="utf-8"),
            "GOV_IMAGE=%s\n" % ref)
    w.check("the transport was used once, and systemd not asked", w.read_calls("transport", "systemctl"), ["transport far"])


def check_systemd_promote(w):
    """AC5: the systemd host's swap."""
    w.check("promoted", w.run("promote", FX_ENV, FX_B, "--expect", FX_DIGESTS[FX_A])[0], DONE)
    w.check("a reload, then a restart", w.read_swaps(), ["systemctl daemon-reload", "systemctl restart app.service"])
    w.check("the override names the image", w.derive_image_file().read_text(encoding="utf-8"),
            "[Service]\nEnvironment=GOV_IMAGE=%s\n" % w.render_ref(FX_B))
    w.check("read back from the unit", w.run("read-back", FX_ENV, FX_B)[:2], (DONE, FX_DIGESTS[FX_B]))
    w.check("and docker was asked for no container", w.read_calls("docker ps", "docker compose"), [])
    w.derive_image_file().unlink()
    for state in ("failed", "activating"):
        write_fixture_files(w.stub, {"unit-state": state})
        w.check("a unit that is %s has the id of its environment" % state, w.run("read-current", FX_ENV),
                (DONE, FX_DIGESTS[FX_B], ""))
        w.check_stop("and does not run it", ("read-back", FX_ENV, FX_B), REFUSED, "refused · the unit app is " + state)
    write_fixture_files(w.stub, {"unit-state": "active", "unit-env": ""})
    w.check("a unit with no GOV_IMAGE is an empty deployment", w.run("read-current", FX_ENV), (DONE, "none", ""))
    w.check_stop("which runs no commit", ("read-back", FX_ENV, FX_B), REFUSED, "refused · the unit app has no GOV_IMAGE")
    write_fixture_files(w.stub, {"unit-env": "GOV_IMAGE=%s:v1" % FX_IMAGE})
    w.check_stop("one that runs a tag is refused", ("read-current", FX_ENV), REFUSED,
                 "refused · the unit app has the image %s:v1, which names no digest" % FX_IMAGE)
    write_fixture_files(w.stub, {"unit-env": "GOV_IMAGE=%s GOV_IMAGE=%s" % (w.render_ref(FX_A), w.render_ref(FX_B))})
    w.check_stop("one that has two images is refused", ("read-current", FX_ENV), REFUSED,
                 "refused · the unit app names GOV_IMAGE twice")


def check_unsigned(w):
    """AC6: the signature command fails, does not start, or checks what will run."""
    argv = ("promote", FX_ENV, FX_B, "--expect", FX_DIGESTS[FX_A])
    w.add_flag("unsigned")
    w.check_run("an unsigned image is refused", argv, REFUSED, "no signature")
    w.check("it was asked about the digest", w.read_calls("signature"), ["signature " + w.render_ref(FX_B)])
    w.set_policy(**{"verify-signature": "no-such-command {image}"})
    w.check_run("a command that is not there refuses too", argv, REFUSED, "did not start")
    w.set_policy(**{"verify-signature": "true"})
    w.check_run("one that never names the image is refused by its key", argv, REFUSED, FX_KEY + "verify-signature")
    w.check("no lock was taken and nothing swapped", ((w.stub / "state").exists(), w.read_swaps()), (False, []))


def check_no_verify_value(w):
    """AC6: no signature command."""
    w.set_policy(**{"verify-signature": ""})
    w.check_run("the empty value refuses, naming its key", ("promote", FX_ENV, FX_B, "--expect", FX_DIGESTS[FX_A]), REFUSED,
                FX_KEY + "verify-signature is not set")
    w.check("no lock was taken and nothing swapped", ((w.stub / "state").exists(), w.read_swaps()), (False, []))


def check_planted_policy(w):
    """AC7: the values are the landed file's, and a file with a metacharacter is refused."""
    planted = {"host-kind": "systemd", "image": "localhost:5000/team/app", "unit": "app@live", "state-dir": "/srv/gov",
               "tag": "release-{sha12}", "transport": "ssh -p 2222 deploy@host.example",
               "verify-signature": "cosign verify --key /etc/app.pub {image}", "service": "web", "project-dir": "/srv/app"}
    w.set_policy(**planted)
    w.check("the nine values", read_engine_values(FX_ENV, w.repo), planted)
    policy = di.read_policy_kit()[0]
    other = StubHost(w.top / "other", transport="ssh host;reboot")   # its one policy revision is the refused one
    rc, said = other.run_kit(policy.__file__, "check")
    w.check("policy.py check refuses a transport with a semicolon", (rc, "policy: refused" in said), (REFUSED, True))
    w.check_run("an environment the project does not list is refused", ("read-current", "elsewhere"), REFUSED, "elsewhere")


def check_unset_image(w):
    """AC7: a value the verb needs and the project never set."""
    w.set_policy(image="")
    w.check_run("promote names the key", ("promote", FX_ENV, FX_B, "--expect", FX_DIGESTS[FX_A]), REFUSED, FX_KEY +
                "image is not set")
    w.check("and nothing was asked", w.read_calls("docker"), [])


def check_unreadable(w):
    """Containers that do not run have an id and no commit reads back from them. What has no id is unreachable or refused by
    name, and none of it is an empty deployment."""
    for states, at, why in (((), "none", "the project app has no container"), (("restarting",), FX_DIGESTS[FX_A],
                            "the container c1 of app is restarting"), (("running", "exited"), FX_DIGESTS[FX_A],
                                                                       "the container c2 of app is exited")):
        w.set_containers(*states)
        w.check("containers %s" % (states or "none",), w.run("read-current", FX_ENV), (DONE, at, ""))
        w.check_stop("run no commit", ("read-back", FX_ENV, FX_A), REFUSED, "refused · " + why)
    w.set_containers("running", ref=FX_IMAGE + ":v1")
    w.check_run("an image built here has no digest", ("read-current", FX_ENV), REFUSED, "no digest of a registry")
    write_fixture_files(w.stub, {"repo-digests": w.render_ref(FX_C) + "\n"})
    w.check("one started by its tag has the daemon's", w.run("read-current", FX_ENV)[:2], (DONE, FX_DIGESTS[FX_C]))
    write_fixture_files(w.stub, {"repo-digests": "%s\n%s\n" % (w.render_ref(FX_C), w.render_ref(FX_B))})
    w.check_stop("one the daemon holds two for is refused", ("read-current", FX_ENV), REFUSED,
                 "refused · the container c1 runs %s:v1, which has more than one digest" % FX_IMAGE)
    w.remove_flags("repo-digests")
    w.check_run("an image the daemon does not describe is unreachable", ("read-current", FX_ENV), UNREACHABLE,
                "unreachable · the daemon did not describe the image of the container c1")
    for transport, says in (("true", "gave no answer, exit 0"), ("false", "gave no answer, exit 1"), (
            "no-such-transport", "did not start")):
        w.set_policy(transport=transport)
        w.check_run("a transport that is %s" % transport, ("read-current", FX_ENV), UNREACHABLE, says)
    w.add_flag("down")
    w.set_policy(transport="")
    w.check_run("a daemon that does not answer", ("read-current", FX_ENV), UNREACHABLE, "Cannot connect")


def check_first_deploy(w):
    """DEPL-dShippedRelease-77 AC1: an environment with no deployment, on each kind of host."""
    b, argv = FX_DIGESTS[FX_B], ("promote", FX_ENV, FX_B, "--expect", "none")
    w.set_containers()
    w.check("a project with no container is an empty deployment", w.run("read-current", FX_ENV), (DONE, "none", ""))
    w.check_stop("with nowhere to start it is refused by the key", argv, REFUSED, "refused · the project app has no container "
                 "to name its compose file, and %sproject-dir is not set" % FX_KEY)
    w.check("with no file, no swap and no lock", (sorted((w.stub / "state").iterdir()), w.read_swaps()), ([], []))
    write_fixture_files(w.stub, {"project/.env": "LEVEL=1\n"})
    place, state = derive_posix_path(w.stub / "project"), w.values["state-dir"]
    w.set_policy(**{"project-dir": place})
    w.check("with one it is promoted", w.run(*argv), (DONE, "promoted " + b, ""))
    w.check("by one up -d there, its own .env kept and no compose file named", w.read_calls("docker compose", "up with "), [
        "docker compose -p app --project-directory %s --env-file %s/.env --env-file %s/%s.env up -d" % (
            place, place, state, FX_ENV), "up with %s and no compose file named" % w.render_ref(FX_B)])
    w.set_policy(**{"host-kind": "systemd"})
    write_fixture_files(w.stub, {"unit-env": ""})
    w.check("so is a unit with no GOV_IMAGE", w.run("read-current", FX_ENV), (DONE, "none", ""))
    w.check("and it is promoted", w.run(*argv), (DONE, "promoted " + b, ""))
    for kind in ("systemd", "compose"):
        w.set_policy(**{"host-kind": kind})
        before = w.read_swaps()
        w.check_stop("%s · none is not equal to a deployment" % kind, ("promote", FX_ENV, FX_C, "--expect", "none"), STALE,
                     "stale · " + b)
        w.check("and nothing was swapped", w.read_swaps(), before)


def check_two_services(w):
    """DEPL-dShippedRelease-77 AC2: which service of a project is the deployment."""
    w.set_containers(("db", "running", "postgres:16"), ("web", "running", w.render_ref(FX_A)))
    argv, key = ("read-current", FX_ENV), FX_KEY + "service"
    w.check_stop("two services and no word of which", argv, REFUSED,
                 "refused · app runs the services db web, and %s does not say which is the deployment" % key)
    w.check_stop("and no promote", ("promote", FX_ENV, FX_B, "--expect", FX_DIGESTS[FX_A]), REFUSED,
                 "refused · app runs the services db web, and %s does not say which is the deployment" % key)
    w.set_policy(service="wbe")
    w.check_stop("a name no container carries is no empty deployment", argv, REFUSED,
                 "refused · app has no container of the service %s names, but of db web" % key)
    w.set_policy(service="web")
    w.check("the service's own digest", w.run(*argv), (DONE, FX_DIGESTS[FX_A], ""))
    w.check("and it is what runs", w.run("read-back", FX_ENV, FX_A), (DONE, FX_DIGESTS[FX_A], ""))
    w.set_containers()
    w.check("with no container at all the name is not asked", w.run(*argv), (DONE, "none", ""))
    first = ("promote", FX_ENV, FX_B, "--expect", "none")
    for service, more, why in (
            ("wbe", "", "app has no container of the service %s names, but of web"),
            ("", "c2 db running sha256:0 postgres:16\n",
             "app runs the services web db, and %s does not say which is the deployment")):
        w.set_containers()
        w.add_flag("up-more", more)
        w.set_policy(**{"service": service, "project-dir": "/srv/app"})
        w.check_stop("a first deployment the value %r does not name is made, and not read" % service, first, UNREACHABLE,
                     "unreachable · swap written · " + why % key)
        w.set_policy(service="web")
        w.check("with the service named it is there", (w.run("read-back", FX_ENV, FX_B), w.run(*first)), (
            (DONE, FX_DIGESTS[FX_B], ""), (DONE, "already there", "")))
        w.derive_image_file().unlink()


def check_restart_fails(w):
    """DEPL-dShippedRelease-105 AC1: a swap whose restart fails exits 5 and never as a refusal, and it leaves an id to roll back
    over, which is DEPL-dShippedRelease-77 AC3."""
    a, b, failed = FX_DIGESTS[FX_A], FX_DIGESTS[FX_B], "swap written · restart failed · "
    forward, argv = ("promote", FX_ENV, FX_B, "--expect", a), ("read-current", FX_ENV)
    for kind, state, down, word, holds, held in (
            ("compose", "exited", "the container c1 of app is exited", "Error response from daemon: pull failed", "fail-up",
             "Error response from daemon: pull failed"),
            ("systemd", "failed", "the unit app is failed", "Job for app.service failed", "fail-reload",
             "Failed to reload daemon")):
        w.set_policy(**{"host-kind": kind})
        for flags, why in ((("fail-up",), word), ((), down)):   # exit 1, then exit 0
            w.set_deployment(FX_A, True)
            w.add_flag("up-state", state)
            for flag in flags:
                w.add_flag(flag)
            w.check_stop("%s · the deployment is down after it" % kind, forward, WRITTEN, failed + why)
            w.check("the file stays and is the id", (w.read_image_file(), w.run(*argv)), (w.render_ref(FX_B), (DONE, b, "")))
            w.remove_flags("up-state", *flags)
            w.check("a rollback over that id is done", w.run("rollback", FX_ENV, FX_A, "--expect", b),
                    (DONE, "rolled back to " + a, ""))
        w.add_flag(holds)
        w.check_stop("%s · the old deployment still runs after it" % kind, forward, WRITTEN, failed + held)
        w.check("the file stays and the old one is the id", (w.read_image_file(), w.run(*argv)), (
            w.render_ref(FX_B), (DONE, a, "")))
        w.remove_flags(holds)
        before = len(w.read_swaps())
        w.check("a rollback to it is done", w.run("rollback", FX_ENV, FX_A, "--expect", a), (DONE, "rolled back to " + a, ""))
        w.check("by a swap, and the file names it again", (len(w.read_swaps()) > before, w.read_image_file()), (
            True, w.render_ref(FX_A)))
        w.add_flag("up-state", state)
        w.check_stop("%s · a rollback that does not run exits the same" % kind, ("rollback", FX_ENV, FX_B, "--expect", a),
                     WRITTEN, failed + down)
        w.remove_flags("up-state")
    w.set_policy(**{"host-kind": "compose"})
    w.set_deployment(FX_A, True)
    w.add_flag("up-mute")
    w.check_stop("a daemon that falls silent after the swap is unreachable, since nothing says what runs", forward, UNREACHABLE,
                 "unreachable · swap written · the daemon did not list the containers of app · Cannot connect to the Docker "
                 "daemon")
    w.remove_flags("up-mute", "down")
    w.check("and the swap was made", w.run("read-back", FX_ENV, FX_B), (DONE, b, ""))


def check_target_stopped(w):
    """DEPL-dShippedRelease-77 AC4: a promote of what is configured and down."""
    a = FX_DIGESTS[FX_A]
    for kind in ("compose", "systemd"):
        w.set_policy(**{"host-kind": kind})
        w.set_deployment(FX_A, False)
        before = w.read_swaps()
        w.check_stop("%s · another --expect is stale" % kind, ("promote", FX_ENV, FX_A, "--expect", FX_DIGESTS[FX_C]), STALE,
                     "stale · " + a)
        w.check("with no swap", w.read_swaps(), before)
        w.check("the configured one swaps it in again", w.run("promote", FX_ENV, FX_A, "--expect", a), (
            DONE, "promoted " + a, ""))
        w.check("with a swap", len(w.read_swaps()) > len(before), True)


def check_read_back_stopped(w):
    """DEPL-dShippedRelease-77 AC5: a commit that is configured and down is not read back."""
    a, argv = FX_DIGESTS[FX_A], ("read-back", FX_ENV, FX_A)
    for kind, why in (("systemd", "the unit app is failed"), ("compose", "the container c2 of app is exited")):
        w.set_policy(**{"host-kind": kind})
        w.set_deployment(FX_A, False)
        w.check_stop("%s · down it is refused" % kind, argv, REFUSED, "refused · " + why)
        w.check("while read-current prints its id", w.run("read-current", FX_ENV), (DONE, a, ""))
        w.set_deployment(FX_A, True)
        w.check("up it is printed", w.run(*argv), (DONE, a, ""))


def check_daemon_down(w):
    """DEPL-dShippedRelease-77 AC6: a read that failed is no id, with the engine's file there and without it."""
    argv = ("read-current", FX_ENV)
    for kind, why in (("compose", "the daemon did not list the containers of app · Cannot connect to the Docker daemon"),
                      ("systemd", "systemd did not describe the unit app · Failed to connect to bus")):
        w.set_policy(**{"host-kind": kind})
        w.set_deployment(FX_A, False)
        for has in ("with the file", "without it"):
            if has == "without it":
                w.derive_image_file().unlink()
            w.add_flag("down")
            w.check_stop("%s · a silent daemon %s" % (kind, has), argv, UNREACHABLE, "unreachable · " + why)
            w.remove_flags("down")
            if kind == "systemd":
                w.add_flag("load-state", "not-found")
                w.check_stop("a unit that is not there %s" % has, argv, UNREACHABLE, "unreachable · the unit app is not-found")
                w.add_flag("load-state", "loaded")


def check_two_replicas(w):
    """DEPL-dShippedRelease-77 AC6: two running containers of two digests, and a file that gives no id."""
    argv, file = ("read-current", FX_ENV), "%s/%s.env" % (w.values["state-dir"], FX_ENV)
    split = [("web", "running", w.render_ref(sha)) for sha in (FX_A, FX_B)]
    w.set_containers(*split)
    why = "refused · the containers of the service web of app hold %s and %s" % (FX_DIGESTS[FX_A], FX_DIGESTS[FX_B])
    w.check_stop("with no file they are refused", argv, REFUSED, why)
    w.set_deployment(FX_B, True)
    w.set_containers(*split)
    w.check("with one it is the id", w.run(*argv), (DONE, FX_DIGESTS[FX_B], ""))
    w.check_stop("which does not run", ("read-back", FX_ENV, FX_B), REFUSED, why)
    w.set_containers("exited")
    for text in ("", "GOV_IMAGE=%s\n" % FX_IMAGE, "GOV_IMAGE=%s\n" % w.render_ref(FX_B)[:-1], "%s\n" % w.render_ref(FX_B)):
        w.derive_image_file().write_text(text, encoding="utf-8", newline="\n")
        w.check_stop("a file of %r names no digest" % text[:40], argv, REFUSED, "refused · %s names no digest" % file)
    w.derive_image_file().unlink()
    w.derive_image_file().mkdir()
    w.check_run("one that cannot be read is not one that is not there", argv, UNREACHABLE,
                "unreachable · %s is not read" % file)


def check_hand_change(w):
    """DEPL-dShippedRelease-77 AC8: what a person put there is what runs, and no promote takes it for the engine's own."""
    w.set_deployment(FX_A, True)
    w.set_containers("running", "running", ref=w.render_ref(FX_C))
    w.check("the one that runs is the id", w.run("read-current", FX_ENV), (DONE, FX_DIGESTS[FX_C], ""))
    w.check_stop("the file's is stale", ("promote", FX_ENV, FX_B, "--expect", FX_DIGESTS[FX_A]), STALE, "stale · " +
                 FX_DIGESTS[FX_C])
    w.check("with no swap, and the file as it was", (w.read_swaps(), w.read_image_file()), ([], w.render_ref(FX_A)))
    w.check("over the one that runs it is done", w.run("promote", FX_ENV, FX_B, "--expect", FX_DIGESTS[FX_C]),
            (DONE, "promoted " + FX_DIGESTS[FX_B], ""))


def check_dead_probe(w):
    """AC8: the registered row passes the header check, answers through the release program's own caller, and its probe is
    dead where the host does not answer."""
    rc, said = w.run_kit(HERE.parent / "adapters.py", "--check")
    w.check("the header holds and says how it compares", (rc, "%s/%s · cas built" % (di.RELEASE_POINT, ENGINE) in said),
            (0, True))
    row = adapters.resolve_adapter(di.RELEASE_POINT, ENGINE, "deploy-engine")
    w.check("the probe holds while the host answers", adapters.check_adapter_probe(row, w.repo, (FX_ENV,)), None)
    rc, out, _err = adapters.run_adapter_argv(row, "run", ("read-current", FX_ENV), w.repo)
    w.check("run by its row it prints one id", (rc, out), (DONE, FX_DIGESTS[FX_A] + "\n"))
    w.add_flag("down")
    why = adapters.check_adapter_probe(row, w.repo, (FX_ENV,)) or "alive"
    w.check("and is dead where it does not", why.split(" · ")[0], "its probe is dead, exit 4")


def check_adapter_cases(w):
    """What every caller of an adapter rests on: the cases of `adapters.py`, which no leg of its own runs."""
    rc, said = w.run_kit(HERE.parent / "adapters.py", "--fixture")
    print(said, end="", flush=True)
    w.check("every case of the header, its factory and a run holds", (rc, said.rstrip().endswith(" case(s) · 0 missed")), (0, True))


def check_cas_rule(w):
    """AC9: where an engine that cannot compare and swap may run, over a planted registry."""
    row = {"point": di.RELEASE_POINT, "name": "planted", "kind": "deploy-engine", "run": ["x"], "witness-source": "x",
           "probe": ["x"], "fallback": "x", "tenancy": "local", "retention": "none", "region": "local",
           "grant": {"service": "local", "scopes": [], "secret": "anonymous"}}
    for cas, runs, rc, says in (("none", "landing-node", 1, "deploy.runs"), ("none", "operator", 0, "cas none"),
                                ("none", "adopter-ci", 1, "deploy.runs"), ("built", "landing-node", 0, "cas built"),
                                ("maybe", "operator", 1, "cas 'maybe'")):
        fields = "".join("%s = %s\n" % (k, adapters.render_toml_value(v)) for k, v in {**row, "cas": cas}.items())
        write_fixture_files(w.top, {"points.toml": '[[point]]\nname = "%s"\npurpose = "x"\ncontract = "x"\n\n[[adapter]]\n%s' % (
            di.RELEASE_POINT, fields)})
        w.set_policy('deploy.runs = "%s"' % runs)
        got, said = w.run_kit(HERE.parent / "adapters.py", "--check", str(w.top / "points.toml"))
        w.check("cas %s under %s" % (cas, runs), (got, "/planted" in said and says in said), (rc, True))


def check_hostile_words(w):
    """No value becomes a command: the pattern of each row and the engine's own arguments refuse it, and one that came past
    them would reach the host whole, as one argument, quoted for a transport's far shell."""
    policy = di.read_policy_kit()[0]
    rows = policy.load_catalogue(policy.KIT)
    for field in ("host-kind", "image", "unit", "state-dir", "tag", "transport", "verify-signature", "service", "project-dir"):
        row = policy.read_catalogue_row(("release", "engine", ENGINE, FX_ENV, field), rows)
        fine = {"state-dir": "/srv%s", "project-dir": "/srv%s", "tag": "{sha}%s",
                "verify-signature": "check%s {image}"}.get(field, "%s")
        admitted = [bad for bad in FX_HOSTILE if policy.check_value(row, fine % bad) is None]
        # A value of words may hold a space, and a later word a dash: neither is more than another argument of its program.
        want = {"transport": ["a b", "-x"], "verify-signature": ["a b", "-x"], "state-dir": ["-x"], "tag": ["-x"],
                "project-dir": ["-x"]}
        w.check("%s admits none of them but as a word of its own" % field, admitted, want.get(field, []))
    for bad in FX_HOSTILE:
        w.check("%r as an environment, a commit and an id" % bad, [w.run(*argv)[0] for argv in (
            ("read-current", bad), ("read-back", FX_ENV, bad), ("promote", FX_ENV, FX_B, "--expect", bad))], [REFUSED] * 3)
    w.check("and nothing was asked for any of them", [ln for ln in w.read_calls("docker", "systemctl")], [])
    for transport in ("", "sh %s far" % (w.top / "bin/transport").as_posix()):
        for bad in FX_HOSTILE:
            try:
                run_host_script(transport, "resolve", bad)
            except EngineStop as e:
                got = e.code
            w.check("%r past the fences%s is one argument" % (bad, " and a transport" if transport else ""), (
                got, (w.stub / "last-argument").read_text(encoding="utf-8")), (UNREACHABLE, bad))
    w.check("the transport carried each", len(w.read_calls("transport far")), len(FX_HOSTILE))
    for bad in FX_HOSTILE:   # the two last words of a swap: a service no container carries, and where a first `up` starts
        w.set_containers()
        w.remove_flags("state/%s.env" % FX_ENV)
        code, why = DONE, "the swap was done"
        try:
            run_host_script(transport, "swap", "compose", "app", FX_ENV, w.values["state-dir"], UNIT_DIR, w.render_ref(FX_B),
                            "none", bad, bad)
        except EngineStop as e:
            code, why = e.code, str(e)
        w.check("%r past the fences names no service and one directory" % bad, (
            code, "has no container of the service" in why, (w.stub / "project-directory").read_text(encoding="utf-8")),
            (UNREACHABLE, True, bad))
    w.check("and no word ran", [str(p) for p in (w.stub / "made", w.repo / "made", pathlib.Path("made")) if p.exists()], [])


def check_adopter_names(w):
    """AC10: no project's name in a shipped engine file. The list is gov's own, so an install has none to read."""
    found = sorted(HERE.parents[1].glob("*/adopters.toml"))
    if not found:
        print("  not graded · this tree holds no adopter list")
        return
    names = [name for row in adapters.tomllib.loads(found[0].read_text(encoding="utf-8"))["adopter"] for name in row["names"]]
    w.check("the list names somebody", bool(names), True)
    for name in ("compose_systemd.py", "compose-systemd-host.sh"):
        text = (HERE / name).read_text(encoding="utf-8").lower()
        w.check("%s names no adopter" % name, [n for n in names if n.lower() in text], [])


CASES = {
    "promote": ("read, promote, read back and roll back", check_promote),
    "read-back-other": ("a commit whose image does not run", check_read_back_other),
    "stale-rollback": ("a holder taken over between its read and its rollback", check_stale_rollback),
    "already-there": ("a promote of the image that runs", check_already_there),
    "locked": ("a lock another run holds", check_locked),
    "lock-released": ("a swap that fails and one that changes nothing", check_lock_released),
    "compose-promote": ("the swap of a compose host", check_compose_promote),
    "systemd-promote": ("the swap of a systemd host, and a unit that is no deployment", check_systemd_promote),
    "unsigned": ("an image whose signature does not hold", check_unsigned),
    "no-verify-value": ("no signature command", check_no_verify_value),
    "planted-policy": ("the values of a landed policy file", check_planted_policy),
    "unset-image": ("a value the project never set", check_unset_image),
    "unreadable": ("containers, a transport and a daemon that give no digest", check_unreadable),
    "first-deploy": ("an environment with no deployment", check_first_deploy),
    "two-services": ("a project of two services", check_two_services),
    "restart-fails": ("a swap whose restart fails, and one nothing can read after", check_restart_fails),
    "target-stopped": ("a promote of what is configured and down", check_target_stopped),
    "read-back-stopped": ("a read-back of what is configured and down", check_read_back_stopped),
    "daemon-down": ("a silent daemon and a unit that is not there", check_daemon_down),
    "two-replicas": ("containers of two digests, and a file with none", check_two_replicas),
    "hand-change": ("a deployment a person replaced", check_hand_change),
    "dead-probe": ("the registered row, its header and its probe", check_dead_probe),
    "adapter-cases": ("the header's refusals, its factory, and what a run may see", check_adapter_cases),
    "cas-rule": ("an engine with no compare-and-swap under each deploy.runs", check_cas_rule),
    "hostile-words": ("shell metacharacters through every argument", check_hostile_words),
    "adopter-names": ("the shipped files against the adopter list", check_adopter_names),
}


def run_case(case):
    """The case over a scratch host of its own -> 0 held, 1 missed; one that raises is a miss, its trace printed."""
    from unittest import mock
    text, check = CASES[case]
    top = pathlib.Path(tempfile.mkdtemp(prefix="cs-")).resolve()
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GOV_")) or k == "GOV_BASH"}
    sh = pathlib.Path(resolve_node_sh()).parent
    env.update(GOV_STUB=(top / "stub").as_posix(), PYTHONIOENCODING="utf-8", PATH=os.pathsep.join(
        [str(top / "bin"), *([str(sh)] if sh.is_absolute() else []), os.environ.get("PATH", "")]))
    print("%s: fixture · %s · %s" % (ENGINE, case, text), flush=True)
    missed = 1
    try:
        with mock.patch.dict(os.environ, env, clear=True), mock.patch.dict(globals(), UNIT_DIR=derive_posix_path(
                top / "stub/units")):
            w = StubHost(top, **({"host-kind": "systemd"} if case == "systemd-promote" else {}))
            check(w)
            missed = w.missed
    except Exception:   # one broken case must not hide the ones after it
        traceback.print_exc(file=sys.stdout)
    finally:
        remove_tree(top)
    print("%s: fixture · %s · %s" % (ENGINE, case, "MISSED" if missed else "held"), flush=True)
    return 1 if missed else 0


# >>> suite_grant_py — canonical copy: suite_grant.py in gov's lib dir (byte-identical; gated)
def check_suite_grant(name, covers):
    """Return when this launch may run the suite <name>; else print the refusal and exit 77."""
    import os
    import re
    import sys
    import time
    if not os.environ.get("CLAUDECODE"):
        return
    life = 43200
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", sid):
        sid = ""
    now = int(time.time())
    common = ""
    if sid:
        # walk up from the suite's own directory to the nearest .git; a FILE means a linked
        # worktree: its gitdir line, then the commondir file beside it, relative to the file's dir
        d = os.path.abspath(os.path.dirname(sys.argv[0]) or ".")
        while True:
            dot = os.path.join(d, ".git")
            if os.path.isdir(dot):
                common = dot
                break
            if os.path.isfile(dot):
                try:
                    with open(dot, encoding="utf-8", errors="replace") as fh:
                        line = fh.readline().rstrip("\n").rstrip("\r")
                except OSError:
                    line = ""
                if not line.startswith("gitdir: ") or len(line) == len("gitdir: "):
                    break
                g = line[len("gitdir: "):]
                if not re.match(r"/|[A-Za-z]:", g):
                    g = os.path.join(d, g)
                try:
                    with open(os.path.join(g, "commondir"), encoding="utf-8", errors="replace") as fh:
                        line = fh.readline().rstrip("\n").rstrip("\r")
                except OSError:
                    line = ""
                common = g if not line else line if re.match(r"/|[A-Za-z]:", line) else os.path.join(g, line)
                break
            up = os.path.dirname(d)
            if up == d:
                break
            d = up
    if common:
        try:
            with open(os.path.join(common, "suite-grants", sid + ".tsv"), encoding="utf-8",
                      errors="replace", newline="") as fh:
                for raw in fh:
                    at, s, names = (re.split(r"\t+", raw.rstrip("\n").strip("\t"), maxsplit=2) + ["", ""])[:3]
                    names = names.rstrip("\r")
                    if not at.isdigit() or not at.isascii():
                        continue
                    if s == sid and 0 <= now - int(at) <= life:
                        if (" %s " % name) in (" %s " % names) or " all " in (" %s " % names):
                            return
        except OSError:
            pass
    sys.stdout.flush()
    sys.stdout.buffer.write(("skipped — %s · owner opt-in absent\n  %s covers %s. To let an agent run it "
                             "in this session, the owner types this line in chat: slow suites: %s\n"
                             % (name, name, covers, name)).encode("utf-8"))
    sys.stdout.buffer.flush()
    sys.exit(77)
# <<< suite_grant_py


def run_fixture(argv):
    """`--fixture`: one case or every one -> 0 where each held, else 1."""
    ap = argparse.ArgumentParser(prog="compose_systemd.py --fixture", description="Run the engine's cases over stub daemons.")
    how = ap.add_mutually_exclusive_group(required=True)
    how.add_argument("--all", action="store_true", help="run every case")
    how.add_argument("--case", choices=list(CASES))
    args = ap.parse_args(argv)
    if args.all:
        check_suite_grant(os.path.basename(sys.argv[0]), "the compose-systemd engine fixtures leg")
        os.environ.pop("CLAUDECODE", None)   # a child this suite starts is not asked again
    names = list(CASES) if args.all else [args.case]
    missed = [name for name in names if run_case(name)]
    print("%s: fixture · %d case(s) · %d missed%s" % (ENGINE, len(names), len(missed), "".join(" " + name for name in missed)))
    return 1 if missed else 0


def main(argv):
    """The command line -> the exit."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):   # a fixture runs a verb under a captured stream
            stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    if argv[:1] == ["--fixture"]:
        return run_fixture(argv[1:])
    ap = argparse.ArgumentParser(prog="compose_systemd.py", description="Promote a signed image on a compose or systemd host.")
    sub = ap.add_subparsers(dest="verb", required=True)
    for verb, words, text in (("read-current", (), "print the id of the deployment that runs"),
                              ("promote", ("sha", "--expect"), "put a commit's image there, over the expected deployment"),
                              ("rollback", ("sha", "--expect"), "put an earlier commit's image back, over the expected one"),
                              ("read-back", ("sha",), "print that id where it is the commit's image")):
        parser = sub.add_parser(verb, help=text)
        for word in ("environment", *words):
            parser.add_argument(word, **({"required": True} if word.startswith("-") else {}))
        parser.add_argument("--root", default=".")
    args = ap.parse_args(argv)
    root = pathlib.Path(args.root)
    try:
        if args.verb == "read-current":
            print(cmd_read_current(args.environment, root))
        elif args.verb == "read-back":
            print(cmd_read_back(args.environment, args.sha, root))
        else:
            print({"promote": cmd_promote, "rollback": cmd_rollback}[args.verb](args.environment, args.sha, args.expect, root))
        return DONE
    except EngineStop as e:
        code, why = e.code, str(e)
    except (ValueError, LookupError) as e:
        code, why = REFUSED, "refused · %s" % e
    print("%s — %s" % (ENGINE, redaction.render_redacted(why)), file=sys.stderr)
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
