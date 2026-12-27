#!/usr/bin/env python3
"""compose_systemd.py — the deploy engine `compose-systemd`: signed container images on compose and systemd hosts
(DEPL-dShippedRelease-6).

    python compose_systemd.py read-current <environment>
    python compose_systemd.py promote <environment> <sha> --expect <id>
    python compose_systemd.py rollback <environment> <sha> --expect <id>
    python compose_systemd.py read-back <environment> <sha>
    each with [--root <path>]
    python compose_systemd.py --fixture (--case <name> | --all)

A DEPLOYMENT ID is the digest of the image that runs, `sha256:<hex>`, read from the host's daemon at every call and never from
a file this engine wrote. `read-current` prints it. `read-back` prints it where that commit's image is the one that runs, and
exits 2 where it is another. `promote` and `rollback` are one compare-and-swap: they change nothing where `--expect` is not the
id the host reads inside its lock, and a promote of the image that runs already is done, whatever `--expect` says.

THE HOST HALF is `compose-systemd-host.sh` beside this file, sent to `sh` on the host through the environment's `transport`,
its values as arguments. An exit counts only with the script's own answer line behind it, so a transport that swallowed the
script, or failed with an exit of its own, is unreachable and never done.

THE VALUES are the project's, `release.engine.compose-systemd.<environment>.<field>` of its landed policy file. Each reaches a
host as an argument of its own, quoted again where a transport's far shell reads it; the row's pattern, which admits no shell
metacharacter, is the second fence.

SIGNED IMAGES ONLY. The commit's tag is resolved to a digest, and the project's own `verify-signature` command runs on that
digest before any lock. No command, one that does not start and one that fails each refuse.

Exit 0 done, 2 refused, 3 refused by the compare-and-swap, 4 unreachable or locked. `--fixture` runs the cases over stub
daemons on a scratch PATH and never asks a real one: exit 0 where every check held, 1 where one missed.

WHAT IT DOES NOT CHECK: that `verify-signature` checks a signature; what a person changes on the host between the comparison and
the swap, who takes no lock; whether an active unit was started again after its override was reloaded; and that the project's
compose file or unit takes its image from `GOV_IMAGE` before a swap has shown that it does not.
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
DONE, REFUSED, STALE, UNREACHABLE = 0, 2, 3, 4
#: Each answer of the host script and the exit that goes with it.
ANSWERS = {"live": DONE, "resolved": DONE, "done": DONE, "already": DONE, "refused": REFUSED, "stale": STALE,
           "locked": UNREACHABLE, "unreachable": UNREACHABLE}
ANSWER_HEAD = "gov-host "
#: The seconds a read, a signature check and a swap may take. All three together stay under the bound of the engine's own run.
READ_BOUND_S, SIGNATURE_BOUND_S, SWAP_BOUND_S = 50, 300, 1200
#: Where systemd reads a unit's overrides from.
UNIT_DIR = "/etc/systemd/system"
DIGEST = re.compile(r"sha256:[0-9a-f]{64}")
COMMIT = re.compile(r"[0-9a-f]{40}(?:[0-9a-f]{24})?")


class EngineStop(Exception):
    """A verb that ends with an exit other than 0, and why."""

    def __init__(self, code, why):
        super().__init__(why)
        self.code = code


# ------------------------------------------------------------------------------------------------ the values
def read_engine_values(environment, root, needs=()):
    """The seven values of `environment` by their field, as the landed policy file holds them. `EngineStop` naming the key
    where one of `needs` is empty; ValueError where `environment` is not listed or a value is refused."""
    if environment not in di.read_policy_value("release.environments", root):
        raise ValueError("%r is no environment of release.environments" % environment)
    at = di.read_policy_kit()[0].render_dotted((environment,))
    values = {
        "host-kind": di.read_policy_value(f"release.engine.compose-systemd.{at}.host-kind", root),
        "image": di.read_policy_value(f"release.engine.compose-systemd.{at}.image", root),
        "unit": di.read_policy_value(f"release.engine.compose-systemd.{at}.unit", root),
        "state-dir": di.read_policy_value(f"release.engine.compose-systemd.{at}.state-dir", root),
        "tag": di.read_policy_value(f"release.engine.compose-systemd.{at}.tag", root),
        "transport": di.read_policy_value(f"release.engine.compose-systemd.{at}.transport", root),
        "verify-signature": di.read_policy_value(f"release.engine.compose-systemd.{at}.verify-signature", root)}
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
        raise EngineStop(status, " · ".join([answer, text, *(last if answer in ("refused", "unreachable") else ())]))
    return answer, text


def read_live_digest(values):
    """The digest that runs on the host now."""
    live = run_host_script(values["transport"], "read", values["host-kind"], values["unit"].removesuffix(".service"))[1]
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
    return read_live_digest(read_engine_values(environment, root, ("unit",)))


def cmd_read_back(environment, sha, root):
    """`read-back`: the deployment id where it is the image of `sha`."""
    values = read_engine_values(environment, root, ("unit", "image"))
    digest, live = derive_image_digest(values, sha), read_live_digest(values)
    if live != digest:
        raise EngineStop(REFUSED, "refused · %s runs %s, and %s is %s" % (environment, live, sha[:12], digest))
    return live


def cmd_promote(environment, sha, expect, root, said="promoted"):
    """`promote`: the signed image of `sha` swapped in over the deployment `expect` -> what was done."""
    values = read_engine_values(environment, root, ("unit", "image", "verify-signature"))
    if not (expect == "none" or DIGEST.fullmatch(expect)):
        raise ValueError("--expect %r is no deployment id" % expect)
    ref = "%s@%s" % (values["image"], derive_image_digest(values, sha))
    check_signature(values, ref, root)
    answer, live = run_host_script(values["transport"], "swap", values["host-kind"], values["unit"].removesuffix(".service"),
                                   environment, values["state-dir"], UNIT_DIR, ref, expect, bound=SWAP_BOUND_S)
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
#: The stub `docker`: a registry in `tags`, a container a line of `containers`, each call a line of `calls`. `up` fails where
#: `fail-up` is there, and makes what the last --env-file names run otherwise, unless `deaf` says the project does not read it.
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
"ps --all") while read -r id rest; do echo "$id"; done <containers ;;
"image inspect") cat repo-digests ;;
"inspect --type")
  case $5 in
  *working_dir*) echo /srv/app ;;
  *config_files*) echo /srv/app/compose.yaml,/srv/app/live.yaml ;;
  *environment_file*) echo /srv/app/live.env ;;
  *) while read -r id state image ref; do [ "$id" != "$last" ] || echo "$state $image $ref"; done <containers ;;
  esac ;;
"compose -p")
  printf 'up with %s and %s\n' "$GOV_IMAGE" "$COMPOSE_FILE" >>calls
  [ ! -f fail-up ] || { echo "Error response from daemon: pull failed" >&2; exit 1; }
  while [ "$#" -gt 0 ]; do [ "$1" != --env-file ] || file=$2; shift; done
  [ -f deaf ] || { . "$file"; echo "c1 running sha256:0 $GOV_IMAGE" >containers; } ;;
*) exit 9 ;;
esac
'''
#: The stub `systemctl`: the unit's state in `unit-state`, the environment it started with in `unit-env`.
FX_SYSTEMCTL = r'''#!/bin/sh
cd "$GOV_STUB" || exit 9
printf 'systemctl %s\n' "$*" >>calls
[ ! -f down ] || { echo "Failed to connect to bus" >&2; exit 1; }
case "$1 ${4-}" in
"show ActiveState") echo "ActiveState=$(cat unit-state)" ;;
"show Environment") echo "Environment=LANG=C $(cat unit-env) TZ=UTC" ;;
"daemon-reload ") ;;
"restart ") sed -n 's/^Environment=//p' "units/$2.d/gov-image.conf" >unit-env ;;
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
        self.values = {"image": FX_IMAGE, "unit": "app", "state-dir": derive_posix_path(self.stub / "state"),
                       "verify-signature": "sh %s {image}" % (top / "bin/signature").as_posix(), **values}
        write_fixture_files(top, {"bin/docker": FX_DOCKER, "bin/systemctl": FX_SYSTEMCTL, "bin/signature": FX_SIGNATURE,
                                  "bin/transport": FX_TRANSPORT})
        for path in (top / "bin").iterdir():
            path.chmod(0o755)
        write_fixture_files(self.stub, {
            "calls": "", "unit-state": "active", "unit-env": "GOV_IMAGE=%s\n" % self.render_ref(FX_A), "repo-digests": "",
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
        self.values.update(values)
        lines = ['release.environments = ["%s"]' % FX_ENV, 'release.env.%s.engine = "%s"' % (FX_ENV, ENGINE), *more, *(
            "%s%s = %s" % (FX_KEY, field, adapters.render_toml_value(value)) for field, value in self.values.items())]
        write_fixture_files(self.repo, {".governance/policy.toml": "\n".join(lines) + "\n"})
        run_fixture_git(self.repo, "add", "-A")
        run_fixture_git(self.repo, "commit", "-q", "--allow-empty", "-m", "policy")

    def set_containers(self, *states, ref=None):
        """The project's containers, one a state, each running `ref`, the image of the first commit by default."""
        write_fixture_files(self.stub, {"containers": "".join(
            "c%d %s sha256:0 %s\n" % (n, state, ref or self.render_ref(FX_A)) for n, state in enumerate(states, 1))})

    def add_flag(self, name):
        """The file `name` by which a stub misbehaves from now on."""
        write_fixture_files(self.stub, {name: ""})

    def read_calls(self, *heads):
        """The stub calls that open with one of `heads`, in order."""
        return [ln for ln in (self.stub / "calls").read_text(encoding="utf-8").splitlines() if ln.startswith(heads)]

    def read_swaps(self):
        """Every call that changes what runs."""
        return self.read_calls("up with ", "systemctl restart", "systemctl daemon-reload")

    def run(self, *argv):
        """`(exit, stdout, stderr)` of the engine's own command line in the repository."""
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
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
    w.check_run("a swap that fails is refused, with the daemon's own word", argv, REFUSED, "pull failed")
    w.check("and leaves no lock", (len(w.read_swaps()), lock.exists()), (1, False))
    (w.stub / "fail-up").unlink()
    w.add_flag("deaf")
    w.check_run("a compose file that does not name GOV_IMAGE is said, never promoted", argv, REFUSED, "GOV_IMAGE")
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
    from unittest import mock
    with mock.patch.dict(globals(), UNIT_DIR=derive_posix_path(w.stub / "units")):
        w.check("promoted", w.run("promote", FX_ENV, FX_B, "--expect", FX_DIGESTS[FX_A])[0], DONE)
        w.check("a reload, then a restart", w.read_swaps(), ["systemctl daemon-reload", "systemctl restart app.service"])
        w.check("the override names the image", (w.stub / "units/app.service.d/gov-image.conf").read_text(encoding="utf-8"),
                "[Service]\nEnvironment=GOV_IMAGE=%s\n" % w.render_ref(FX_B))
        w.check("read back from the unit", w.run("read-back", FX_ENV, FX_B)[:2], (DONE, FX_DIGESTS[FX_B]))
        w.check("and docker was asked for no container", w.read_calls("docker ps", "docker compose"), [])
    for state in ("failed", "activating"):
        write_fixture_files(w.stub, {"unit-state": state})
        w.check_run("a unit that is %s is unreachable" % state, ("read-current", FX_ENV), UNREACHABLE, "is " + state)
    write_fixture_files(w.stub, {"unit-state": "active", "unit-env": ""})
    w.check_run("a unit with no GOV_IMAGE is no empty deployment", ("read-current", FX_ENV), UNREACHABLE, "no GOV_IMAGE")
    write_fixture_files(w.stub, {"unit-env": "GOV_IMAGE=%s:v1" % FX_IMAGE})
    w.check_run("one that runs a tag is refused", ("read-current", FX_ENV), REFUSED, "names no digest")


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
               "verify-signature": "cosign verify --key /etc/app.pub {image}"}
    w.set_policy(**planted)
    w.check("the seven values", read_engine_values(FX_ENV, w.repo), planted)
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
    """What is no deployment id: each is unreachable or refused by name, and none is an empty deployment."""
    for states, rc, says in (((), UNREACHABLE, "has no container"), (("restarting",), UNREACHABLE, "is restarting"),
                             (("running", "exited"), UNREACHABLE, "is exited")):
        w.set_containers(*states)
        w.check_run("containers %s" % (states or "none",), ("read-current", FX_ENV), rc, says)
    write_fixture_files(w.stub, {"containers": "c1 running sha256:0 %s\nc2 running sha256:1 %s\n" % (
        w.render_ref(FX_A), w.render_ref(FX_B))})
    w.check_run("two containers with two digests", ("read-current", FX_ENV), REFUSED, "run %s and %s" % (
        FX_DIGESTS[FX_A], FX_DIGESTS[FX_B]))
    w.set_containers("running", ref=FX_IMAGE + ":v1")
    w.check_run("an image built here has no digest", ("read-current", FX_ENV), REFUSED, "no digest of a registry")
    write_fixture_files(w.stub, {"repo-digests": w.render_ref(FX_C) + "\n"})
    w.check("one started by its tag has the daemon's", w.run("read-current", FX_ENV)[:2], (DONE, FX_DIGESTS[FX_C]))
    for transport, says in (("true", "gave no answer, exit 0"), ("false", "gave no answer, exit 1"), (
            "no-such-transport", "did not start")):
        w.set_policy(transport=transport)
        w.check_run("a transport that is %s" % transport, ("read-current", FX_ENV), UNREACHABLE, says)
    w.add_flag("down")
    w.set_policy(transport="")
    w.check_run("a daemon that does not answer", ("read-current", FX_ENV), UNREACHABLE, "Cannot connect")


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
    for field in ("host-kind", "image", "unit", "state-dir", "tag", "transport", "verify-signature"):
        row = policy.read_catalogue_row(("release", "engine", ENGINE, FX_ENV, field), rows)
        fine = {"state-dir": "/srv%s", "tag": "{sha}%s", "verify-signature": "check%s {image}"}.get(field, "%s")
        admitted = [bad for bad in FX_HOSTILE if policy.check_value(row, fine % bad) is None]
        # A value of words may hold a space, and a later word a dash: neither is more than another argument of its program.
        want = {"transport": ["a b", "-x"], "verify-signature": ["a b", "-x"], "state-dir": ["-x"], "tag": ["-x"]}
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
    "dead-probe": ("the registered row, its header and its probe", check_dead_probe),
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
        with mock.patch.dict(os.environ, env, clear=True):
            w = StubHost(top, **({"host-kind": "systemd"} if case == "systemd-promote" else {}))
            check(w)
            missed = w.missed
    except Exception:   # one broken case must not hide the ones after it
        traceback.print_exc(file=sys.stdout)
    finally:
        remove_tree(top)
    print("%s: fixture · %s · %s" % (ENGINE, case, "MISSED" if missed else "held"), flush=True)
    return 1 if missed else 0


def run_fixture(argv):
    """`--fixture`: one case or every one -> 0 where each held, else 1."""
    ap = argparse.ArgumentParser(prog="compose_systemd.py --fixture", description="Run the engine's cases over stub daemons.")
    how = ap.add_mutually_exclusive_group(required=True)
    how.add_argument("--all", action="store_true", help="run every case")
    how.add_argument("--case", choices=list(CASES))
    args = ap.parse_args(argv)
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
