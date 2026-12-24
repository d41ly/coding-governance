"""run_bounded -- run one child under a bound no descendant of it can outlast (TOOL-dFurnishedOrders-39 S1).

The canonical copy of the file-backed runner, extracted from `run_command` of the run-gates kit's
`regen.py`. `<prefix>/lib/` is gov-internal and ships nothing, so a consumer carries the block below
INLINE, byte-identical, beside the `run_tree_kill_py` block whose function it calls, and
`<prefix>/lib/resolve-python.test.sh`'s parity table reds a copy that drifts.

WHY A FILE. A pipe is read until every writer closes it, and a descendant is a writer, so on Windows a
timeout over a pipe waits for the last holder. The wait here is on the direct child alone. It reaps no
descendant that outlives a child which exited: that is the process-monitor kit's to find.
"""
import os
import subprocess
import tempfile

from run_tree_kill import run_tree_kill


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
