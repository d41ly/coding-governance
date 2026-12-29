#!/usr/bin/env python3
"""session_node.py — the session node, derived from the bindings alone (TOOL-dWellOiledMachine-35).

A session is a node read beside the tree's index, never written into it. Its sources: the I17 session
binding `<git-common-dir>/gov/session-bindings/<session>.md` (`session_binding.read_binding`) for `node`,
`build`, `owner`, `started-utc` and `after`; the acts that run in it, the binding's `act` and every act record
(`<memory root>/builds/*/build/*-act-*.md`) whose `Session` names it, as `runs-in` edges from act to session;
its predecessor, the binding's `after`, as an `after` edge from session to session; and the commits whose
`Gov-Session` trailer names it, or under `trace.identity` `salted` its digest, read through the one trailer
reader `bindings.read_commits`, as `runs-in` edges from commit to session.

    python session_node.py show <session|act>   the node: `session — <id> · node <tag> · build <slug> · owner
                                                <yes|act|machine>`, one `runs-in — <act>` per act, `after —
                                                <session|none>`, one `commit — <sha8>` per commit; or the one line
                                                `not-local: node <x>` or `unresolved`
    python session_node.py ring <ref> <id>      the live inbox: one `ring —` line, exit 0 on every path
    python session_node.py sessions <slug>      one `sessions — <session8> <status> · …` line, exit 0

`show` hands a token opening `act-` to `resolve_act`, any other to `resolve_session`. An act resolves to the
session a binding on this node names it in, by the binding's `act` or an act record's `Session`; else, where
its I16 binding (`bindings.read_binding`, one fetch at most) reads bound, to `not-local: node <the binding's
node>`; else, where its binding is malformed or an act record names it, `not-local: node unknown`; else
`unresolved`. A declared landing branch nobody can follow leaves the binding unfetched, so an act not found
here is then refused with the remote ladder's reason. Exit 0 resolved or not-local, 1 `unresolved`, 2 refused.

`ring` reads the message's `to:` from the commit on `<ref>`'s first-parent chain whose subject is
`gov-mail <slug>/<id>`, read at `<ref>` or at this node's cache of it, `refs/gov/remote/<tail>`. It selects the
sessions bound on this node to that recipient: `build:<slug>` and `unit:<id>` by the slug against the
binding's `build`, `node:<tag>` by its `node`, `project` every one. Each session's harness adapter is
`conformance.resolve_owner_harness` for an owner's (`owner` not an act id) and `runtime.act-harness` for an
act's; a refusal prints `ring — none · <its line>`. Where the adapter's `live-inbox` row reads `yes`, the one
line `mail — <id> · <ref>` is passed to its `[inbox] argv`, `{session}` and `{line}` filled, and nothing else
is; a `no` row, or none, since an `unmeasured` row reads as absent, posts nothing.

`sessions` lists every binding whose `build` is the slug, each with the status its adapter's `[sessions]
argv` reports in its JSON id-to-status map, `unlisted` where the map or the table lacks it: `sessions — none`
with no binding and `sessions — skipped: <why>` on a failure.

WHAT IT DOES NOT CHECK: that a bound session is alive, since a binding outlives its session and a ring posts to
a stale one, whose inbox argv answers for it; an act record's `Session` under `salted` against a local
binding, a digest no binding can be read back from; a commit that is not an ancestor of HEAD; and what the
harness does with the posted line.
"""
from __future__ import annotations

import json
import os
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import bindings  # noqa: E402 - the I16 binding reader and the one trailer reader
import harness  # noqa: E402 - the adapter tables and the live-inbox row
import session_binding  # noqa: E402 - the I17 session binding

SAY = "session-node"
NONE = "none"
ACT_RE = bindings.ACT_RE
MAIL_SUBJECT = "gov-mail "
#: seconds an adapter's `[sessions]` or `[inbox]` argv may take, a bound and not a measure
ARGV_BOUND = 20
ACT_RECORDS = ":(glob)**/builds/*/build/*-act-*.md"


class Refused(Exception):
    """A refusal by name."""


def run_git_text(repo, *args):
    """git's stdout in `repo` as text with no inherited location variable, or None where it exits non-zero."""
    env = {k: v for k, v in os.environ.items() if k not in bindings.GIT_ENV_LEAKS}
    p = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", env=env, stdin=subprocess.DEVNULL, timeout=120)
    return p.stdout if p.returncode == 0 else None


def read_session_headers(repo) -> list:
    """The header of every session binding on this node, in session order."""
    home = session_binding.resolve_bindings_dir(repo)
    out = []
    for path in sorted(home.glob("*.md")) if home.is_dir() else []:
        head = session_binding.extract_card(path.read_bytes().decode("utf-8", "replace"))[0]
        header = session_binding.parse_binding(head)[0]
        if header.get("session") == path.stem:
            out.append(header)
    return out


def read_act_records(repo) -> list:
    """`(act, session)` of every tracked act record, its `Act` and `Session` fields, from one `git grep`."""
    raw = run_git_text(repo, "grep", "-z", "--no-color", "-E", r"^- \*\*(Act|Session):\*\* ", "--", ACT_RECORDS) or ""
    fields = {}
    for line in raw.splitlines():
        path, _nul, text = line.partition("\0")
        key, _sep, value = text[len("- **"):].partition(":** ")
        fields.setdefault(path, {})[key] = value.strip()
    return [(f.get("Act"), f.get("Session")) for _p, f in sorted(fields.items()) if f.get("Act")]


def read_session_key(repo, session) -> str:
    """The value a commit's `Gov-Session` and an act record's `Session` carry for `session` under
    `trace.identity`: the digest under `salted`, the id itself otherwise or where the key is unread."""
    import commit_keys  # imported here: it reads the policy kit and the node salt
    try:
        identity = commit_keys.read_trace_identity(repo)
    except ValueError:
        return session
    if identity != "salted":
        return session
    try:
        return commit_keys.derive_session_digest(session, repo)
    except LookupError:
        return session


def read_session_commits(repo, key) -> list:
    """The sha of each commit HEAD reaches whose `Gov-Session` trailer reads `key`, one `read_commits` call."""
    try:
        commits = bindings.read_commits(repo, ["--fixed-strings", f"--grep=Gov-Session: {key}", "HEAD"],
                                        ["Gov-Session"])
    except (OSError, ValueError):   # ponytail: an unborn HEAD or an unreadable log joins no commit
        return []
    return [c["sha"] for c in commits if key in c["trailers"]["Gov-Session"]]


def read_session_node(repo, session):
    """S2: the node of `session` from its binding, its acts, its predecessor and its commits; None where this
    node holds no binding for it."""
    held = session_binding.read_binding(session, repo)
    if held is None:
        return None
    header = held[0]
    key = read_session_key(repo, session)
    acts = [header["act"]] if ACT_RE.fullmatch(header.get("act", "")) else []
    acts += [a for a, s in read_act_records(repo) if s in (session, key) and ACT_RE.fullmatch(a) and a not in acts]
    return {"session": session, "node": header.get("node", NONE), "build": header.get("build", NONE),
            "owner": header.get("owner", NONE), "started-utc": header.get("started-utc", NONE),
            "after": header.get("after", NONE) or NONE, "acts": acts, "commits": read_session_commits(repo, key)}


def resolve_session(repo, token):
    """S3: the node of session `token`, or None where no binding on this node names it."""
    session_binding.check_session_id(token)
    return read_session_node(repo, token)


def resolve_act(repo, token):
    """S3: `("node", the session's node)`, `("not-local", <node>|unknown)` or `("unresolved", None)`; Refused with
    the reason `read_binding` gives for a fetch it did not make, since that fetch could have named the node."""
    if not ACT_RE.fullmatch(token):
        raise Refused(f"{token!r} is not an act id, act- and twelve hex digits")
    heads, records = read_session_headers(repo), read_act_records(repo)
    local = {h["session"] for h in heads}
    sessions = [h["session"] for h in heads if h.get("act") == token]
    sessions += [s for a, s in records if a == token and s in local and s not in sessions]
    if sessions:
        return "node", read_session_node(repo, sessions[0])
    held = bindings.read_binding(str(repo), token)
    if held["source"] in ("local", "ref"):
        return "not-local", held["fields"]["node"]
    if held.get("why"):
        raise Refused(held["why"])
    if held["source"] == "malformed" or any(a == token for a, _s in records):
        return "not-local", "unknown"
    return "unresolved", None


def render_session_lines(node) -> list:
    """S4: the node's lines, in their order."""
    owner = "act" if ACT_RE.fullmatch(node["owner"]) else node["owner"]
    return ([f"session — {node['session']} · node {node['node']} · build {node['build']} · owner {owner}"]
            + [f"runs-in — {a}" for a in node["acts"]] + [f"after — {node['after']}"]
            + [f"commit — {sha[:8]}" for sha in node["commits"]])


def check_recipient_bound(to, header) -> bool:
    """Whether the binding `header` is bound to the mail recipient `to`, in the forms the driver admits."""
    if to == "project":
        return True
    kind, _sep, name = to.partition(":")
    if kind == "build":
        return header.get("build") == name
    if kind == "unit":
        return header.get("build") == name.split("-", 1)[-1].rsplit("-", 1)[0]
    return kind == "node" and header.get("node") == name


def read_live_sessions(repo, to) -> list:
    """The session bindings on this node bound to recipient `to`."""
    # ponytail: a binding on this node is read as live; its harness's inbox argv answers for a dead one
    return [h for h in read_session_headers(repo) if check_recipient_bound(to, h)]


def read_mail_to(repo, ref, msg_id):
    """The `to:` of message `msg_id` on `ref`'s first-parent chain, read at `ref` or this node's cache of it;
    None where neither holds it."""
    for r in (ref, "refs/gov/remote/" + ref[len("refs/gov/"):]):
        raw = run_git_text(repo, "log", "--first-parent", "--format=%x1e%s%x1f%B", r, "--") or ""
        for rec in raw.split("\x1e")[1:]:
            subject, _sep, body = rec.partition("\x1f")
            if subject.startswith(MAIL_SUBJECT) and subject.endswith("/" + msg_id):
                return next((ln[len("to: "):].strip() for ln in body.splitlines() if ln.startswith("to: ")), None)
    return None


def resolve_session_harness(repo, header, cache) -> str:
    """F6: an act's session takes `runtime.act-harness`; the owner's, `owner: yes`, and a machine-launched one's,
    `owner: machine`, read as `yes` (TOOL-dWellOiledMachine-90 S31), take `resolve_owner_harness`; any other owner
    is refused. ValueError or ConformanceRefused carrying the refusal's line."""
    owner = header.get("owner", "")
    if owner in ("yes", "machine"):
        kind = "owner"
    elif ACT_RE.fullmatch(owner):
        kind = "act"
    else:
        raise ValueError(f"{SAY} — refused · owner {owner or NONE} is neither yes, machine nor an act id")
    if kind not in cache:
        import conformance  # imported here: the owner's and the act's harness readers
        try:
            if kind == "owner":
                cache[kind] = conformance.resolve_owner_harness(cwd=repo)
            else:
                value = conformance.read_key_value("runtime.act-harness", "act-harness", repo)
                if value not in harness.read_adapter_rows():
                    raise ValueError(f"act-harness — refused · {value} · no adapter is registered by that name")
                cache[kind] = value
        except (conformance.ConformanceRefused, ValueError, LookupError) as exc:
            cache[kind] = exc
    if isinstance(cache[kind], Exception):
        raise ValueError(str(cache[kind]))
    return cache[kind]


def run_adapter_argv(argv, fill=None) -> str:
    """An adapter table's argv, each `{name}` of `fill` substituted, run under ARGV_BOUND; its stdout, or
    ValueError naming why it failed."""
    if not isinstance(argv, list) or not argv or not all(isinstance(a, str) for a in argv):
        raise ValueError("its argv is not a list of strings")
    for k, v in (fill or {}).items():
        argv = [a.replace("{" + k + "}", v) for a in argv]
    try:
        p = subprocess.run(argv, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=ARGV_BOUND)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ValueError(f"{argv[0]} did not run within {ARGV_BOUND}s: {exc}") from None
    if p.returncode:
        raise ValueError(f"{argv[0]} exited {p.returncode}")
    return p.stdout


def run_ring(repo, ref, msg_id) -> str:
    """S5: post `mail — <id> · <ref>` into each live session bound to the message's recipient whose adapter's
    `live-inbox` row reads `yes`. -> the one `ring —` line."""
    to = read_mail_to(repo, ref, msg_id)
    if to is None:
        return f"ring — none · no message {msg_id} on {ref}"
    sessions = read_live_sessions(repo, to)
    if not sessions:
        return f"ring — none · no live session bound to {to}"
    line, cache, posted, said = f"mail — {msg_id} · {ref}", {}, {}, None
    for header in sessions:
        try:
            adapter = resolve_session_harness(repo, header, cache)
            row = harness.read_capability(adapter, "live-inbox")
            value = str(row["value"]) if row else harness.UNMEASURED
            if value != "yes":
                said = said or f"ring — none · {adapter} live-inbox reads {value}"
                continue
            argv = (harness.read_adapter_table(adapter).get("inbox") or {}).get("argv")
            run_adapter_argv(argv, {"session": header["session"], "line": line})
        except ValueError as exc:
            said = said or (f"ring — none · {exc}" if str(exc).startswith(("owner-harness", "act-harness"))
                            else f"ring — none · inbox not posted: {exc}")
            continue
        posted[adapter] = posted.get(adapter, 0) + 1
    if not posted:
        return said
    return f"ring — posted {sum(posted.values())} · " + ", ".join(f"{a} live-inbox reads yes" for a in posted)


def read_session_listing(adapter):
    """The adapter's `[sessions] argv` map of session id to status; None where the table holds none."""
    argv = (harness.read_adapter_table(adapter).get("sessions") or {}).get("argv")
    if argv is None:
        return None
    try:
        listing = json.loads(run_adapter_argv(argv))
    except ValueError as exc:
        raise ValueError(f"{adapter} [sessions] argv: {exc}") from None
    if not isinstance(listing, dict):
        raise ValueError(f"{adapter} [sessions] argv printed no id-to-status map")
    return listing


def render_sessions_line(repo, slug) -> str:
    """S6: the card's one `sessions —` line for build `slug`."""
    heads = [h for h in read_session_headers(repo) if h.get("build") == slug]
    if not heads:
        return "sessions — none"
    cache, listings, cells = {}, {}, []
    try:
        for header in heads:
            adapter = resolve_session_harness(repo, header, cache)
            if adapter not in listings:
                listings[adapter] = read_session_listing(adapter)
            status = "".join(str((listings[adapter] or {}).get(header["session"], "unlisted")).split())[:40]
            cells.append(f"{header['session'][:8]} {status or 'unlisted'}")
    except ValueError as exc:
        return f"sessions — skipped: {str(exc).splitlines()[0][:160] if str(exc) else 'the listing failed'}"
    return "sessions — " + " · ".join(cells)


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    repo = pathlib.Path(os.getcwd())
    try:
        if len(argv) == 2 and argv[0] == "show":
            if argv[1].startswith("act-"):
                kind, answer = resolve_act(repo, argv[1])
            else:
                answer = resolve_session(repo, argv[1])
                kind = "node" if answer else "unresolved"
            if kind == "unresolved":
                print("unresolved")
                return 1
            print(f"not-local: node {answer}" if kind == "not-local" else "\n".join(render_session_lines(answer)))
            return 0
        if len(argv) == 3 and argv[0] == "ring":
            print(run_ring(repo, argv[1], argv[2]))
            return 0
        if len(argv) == 2 and argv[0] == "sessions":
            print(render_sessions_line(repo, argv[1]))
            return 0
    except (Refused, session_binding.Refused) as exc:
        print(f"{SAY} — refused · {exc}")
        return 2
    print(__doc__.split("\n\n")[1], file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
