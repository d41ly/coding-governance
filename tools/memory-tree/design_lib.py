#!/usr/bin/env python3
"""design_lib.py — the design's clauses and a spec's binding lines, parsed once (TOOL-dTrueNorth-1).

THE ONE PARSER every reader of the design imports: the carries join in the spec-token checker, the
coverage region and the hygiene refusal, the deviation population and the as-built generator. Before
it, the only reader was a bootstrap instrument no gate ran (`carries.py`), and its grammars are lifted
here rather than re-invented, so the product and the instrument read one grammar while both run:
`carries.py:50-56` for the binding lines, `:85-87` for the hash, `:104` for the clause tokens,
`:106-107` for the withdrawn ids, `:108-119` for the owned nodes, and `asbuilt.py:33` for a row of the
as-built view.

WHERE THE DESIGN IS comes from four keys of `.memory-tree.conf`, `DESIGN_KEYS`:
  DESIGN_RECORD     the design record, read ONLY at the baseline blob for its `[clause-ids]` section
  DESIGN_BASELINE   the 40-hex commit the design was pinned at
  DESIGN_VIEW       the as-built view, whose table is the clause population: each row's build, id,
                    text and `since` cell, the hash derived from the text
  DESIGN_NODES      the owned-node deriver, a tracked `.py` file loaded by path: its `derive()` and its
                    own `OWNED` tuple, nothing else in it
THE KEY RULE, `read_design_keys`, the one reading of the four keys (TOOL-dTrueNorth-16 S5), which
`read_design`, the deviation join, the as-built view and its host all take their states from, so no
reader of the keys hand-rolls them: all four blank or absent is OFF, nothing read; some set and some
not is a refusal naming each blank key; all four set is ARMED, `DESIGN_BASELINE` a 40-hex commit pin
that resolves to a commit in the repository or a refusal naming it. `read_design` refuses the off
state as well, naming every key, and the CLI exits 2 on a blank key. The keys are gov's: the kit's
example conf declares them blank, which is off, so an adopter's engines read them as off.
The chain builds are the view's Build column; no build list is typed anywhere.

THE CUTOFF AND THE KEY RULE (S7), applied by the carries join and the coverage read:
`SPEC_CARRIES_CUTOFF` blank is off, one line, whatever the design keys hold; set with every design key
blank, a refusal naming the cutoff and the keys; set over a partial set, the key rule's refusal; set
over all four, armed. The deviation join and the as-built view read the key rule alone.

ONE CONF READ, `read_design_conf`: `.memory-tree.conf` through `tree_lib.parse_conf`, the last
declaration of a key winning and an `export ` prefix read as bash reads it, so the carries join and
the generator read one value of each key (S14).

ONE REVISION READER, `read_spec_revisions` (S10, S12): every non-merge commit that changed a spec,
oldest first, with its text before and after, in two git spawns whatever the revision count or the
path count, the log over one glob pathspec and the blobs through `tree_lib.read_blobs_at`, the kit's
one bytes reader (TOOL-dTrueNorth-20 S18, S33). The deviation population reads it, and so does the
carries join's tally below where its store cannot answer.

THE CARRIES JOIN'S HISTORY, `read_carried_tallies` (TOOL-dLightToll-1): for each path how many revisions
were read and in how many each clause id was carried, the two counts the join uses. The tally of every
spec at one commit is one item of the history verdict store's `carried-clauses` leg, keyed by that
commit's sha, the pathspec, the repository's shallow and graft state, whether the playbook kit resolved, and
the working bytes of every module that decides a binding, `derive_tally_code`'s list. A revision is a non-merge commit and a path it changed against its own first parent,
so the count at HEAD is the stored one plus the revisions only HEAD reaches, less those only the stored
commit reaches, which one `git log --left-right` of the symmetric difference lists, whichever way the
branch moved. An item stale, torn, foreign or no tally, a commit git cannot log from, a blob the object
store lacks and an impossible count are each a miss, read whole. `resolve_revision_paths` holds the one
pathspec and the one refusal both readers open with. WHAT THIS DOES NOT CHECK: an item forged under a
right header, and a change of git's own log configuration between the run that stored and one that reads.

ONE SPEC FILENAME DATE, `SPEC_FILE_DATE`, the spec-token checker's pattern, which its `SPEC_DATE` is
bound to (S32), and one fixture design, `write_design_fixture`, which the deviation join's and the
as-built view's fixtures both write their designs with (S19). ONE SPEC FILE PREDICATE,
`build_spec_file_re`, which the revision reader refuses by and `scan_chain_specs` selects by, and ONE
TRACKED READ of the build folders, `read_tracked_builds`, which `--chain-specs` and the deviation
join's records and specs read (TOOL-dTrueNorth-26 S5, S7).

ONE FOLD PREDICATE, `check_audit_fold` over `read_rev_log`, which the deviation population and the
generator's past-pin line both ask, so a spec revision an audit folded reads alike in each
(TOOL-dFoldedAudit-6 S1).

THE `[chain]` ROWS of a design record are read by `read_chain_clauses` (TOOL-dTrueNorth-4 S9), the
one reader the deviation population's clause-move arm and the as-built generator share; it takes the
record's text, so a caller reads it at whichever commit it measures.

THE BINDING GRAMMAR, the home it has until the spec template carries a section for it. A binding is a
line at column 0, outside a fenced block, opening with one of five bold keys, with optional trailing
whitespace and nothing else on the line:
  **Carries:** <cl-id>@<hash8> whole          the clause, whole, pinned to its text's hash
  **Carries:** <cl-id>@<hash8> part k/n       one of n carriers, 1 <= k <= n and n >= 2
  **Carries:** node:<ns>.<key>                an owned node, <ns> as [a-z-]+
  **Derived:** <decision id>                  a spec no clause asks for, and the decision behind it
  **Moved:** <cl-id> to <build> by <decision id>
  **Retired:** <cl-id> by <decision id>       and likewise **Deferred:**
The shapes are the instrument's: <cl-id> `cl-d[A-Z]\\w+-\\d{4}`, <hash8> eight lowercase hex digits,
<build> `d[A-Z]\\w+`, <decision id> `[A-Z]+-d[A-Z]\\w+-\\d+`. Two tightenings over the instrument's
`RELEASED`, each refusing a line it would misread rather than reading one it refuses: a **Moved:** line
names its receiving build, and a **Retired:** or **Deferred:** line does not. A clause's hash is the
first eight hex digits of the SHA-256 of its UTF-8 text with its trailing id cut off and each
whitespace run folded to one space.

A MALFORMED LINE IS COLLECTED, NOT FIRST-HIT: a line opening with a key and failing its grammar is
gathered with every other, and `parse_binding_lines` raises ONE `DesignRefusal` naming each
`path:line`, the line and the grammar it fails. A text ending inside an open fence is a refusal naming
the fence's line, because every line after it would otherwise go unread. `strict=False` is the one
exception, for history: a revision a later commit corrected is read for what it carried, and its
malformed lines are not this commit's finding. A fenced line is never a binding, which is the house
rule of the spec-token checker's claims join; the instrument reads fences, so a spec author still
keeps a column-0 example out of prose.

THE CUTOFF GATES THE POPULATION, NOT THE PARSER. `SPEC_CARRIES_CUTOFF` reaches this module only as a
parameter of `scan_chain_specs`, its value tested by the caller through `check_cutoff_value` in
`<prefix>/check-spec-tokens.py`, so the date has one test. This module reads no date key.

Usage (from the repository root):
  python design_lib.py --parse <path>...           every binding of each file, or its refusal
  python design_lib.py --design [--build <slug>]   the counts read; with --build, that build's rows
  python design_lib.py --chain-specs <cutoff>      the chain builds' tracked specs dated on or after it
  python design_lib.py --reuse <cutoff> <spec>...  each Tier-2 spec's reuse audit joined to its scout record
  python design_lib.py --reentry <slug> --base <rev>  each feature's interface changes and re-entry level
  python design_lib.py --input <slug> --kind <kind> <path>  the design input pinned at a commit, and its route
Exit 0 clean · 1 on a malformed line or a refusal · 2 when a DESIGN_* key is blank, so nothing was read.

What it does not read: whether a spec carries a clause it names, which is the carries join's; which
statuses carry; and any reader for an adopter — the keys are gov's, declared blank in the example
conf, which is off, so an adopter's engines read them as off.
"""
from __future__ import annotations

import datetime
import hashlib
import importlib.util
import itertools
import json
import os
import pathlib
import re
import signal
import subprocess
import sys
import tempfile
from typing import NamedTuple

KIT =os.path.dirname(os.path.abspath(__file__))
if KIT not in sys.path:
    sys.path.insert(0, KIT)
from tree_lib import (  # noqa: E402
    BIND_HEAD_LINES, BIND_RE, GIT_ENV_LEAKS, STATUS_TOKENS, TERMINAL, _id_alternation, build_git_env, build_spec_path_re,
    kit_rel, parse_conf, parse_spec_h1, read_batch_objects, read_blobs_at, read_git_output, read_reuse_scouts, record_paths,
    scan_scout_sections, unfenced, unfenced_lines)

_CL = r"cl-d[A-Z]\w+-\d{4}"
_DECISION = r"[A-Z]+-d[A-Z]\w+-\d+"
_BUILD = r"d[A-Z]\w+"
# A clause's trailing backticked id, cut off before its text is hashed (`carries.py:50`, `CID`).
CLAUSE_ID = re.compile(r"`(" + _CL + r")`\s*$")
CARRY = re.compile(r"^\*\*Carries:\*\* (?:(" + _CL + r")@([0-9a-f]{8}) (whole|part (\d+)/(\d+))"
                   r"|node:([a-z-]+)\.(\S+))\s*$")
DERIVED = re.compile(r"^\*\*Derived:\*\* (" + _DECISION + r")\s*$")
# The instrument's release grammar, its optional `to` kept: the two tightenings are applied by the
# parser, so the line that fails one is named for the tightening it fails.
RELEASED = re.compile(r"^\*\*(Moved|Retired|Deferred):\*\* (" + _CL + r")(?: to (" + _BUILD + r"))? by ("
                      + _DECISION + r")\s*$")
BINDING_HEAD = re.compile(r"^\*\*(Carries|Derived|Moved|Retired|Deferred):\*\*")
# Built from `_CL` and `_BUILD` as `CARRY` is, so the clause-id grammar is spelled once in the kit and
# the view's two importers read `_CL` from here (TOOL-dTrueNorth-26 S8).
VIEW_ROW = re.compile(r"^\| (" + _BUILD + r") \| `(" + _CL + r")` \| (.*) \| (baseline|deviation `([^`]+)`) \|$")
DESIGN_KEYS = ("DESIGN_RECORD", "DESIGN_BASELINE", "DESIGN_VIEW", "DESIGN_NODES")

# A spec's filename date, the spec-token checker's own pattern, compiled here once: the checker's
# `SPEC_DATE` is bound to this object and `scan_chain_specs` reads it (TOOL-dTrueNorth-16 S32).
SPEC_FILE_DATE = re.compile(r"/([0-9]{4}-[0-9]{2}-[0-9]{2})-spec-")
_TABLE_RULE = re.compile(r"^\|(\s*:?-+:?\s*\|)+\s*$")
_GRAMMARS = {
    "Carries": "`**Carries:** <cl-id>@<hash8> whole`, `**Carries:** <cl-id>@<hash8> part k/n` "
               "(1 <= k <= n, n >= 2) or `**Carries:** node:<ns>.<key>`",
    "Derived": "`**Derived:** <decision id>`",
    "Moved": "`**Moved:** <cl-id> to <build> by <decision id>`",
    "Retired": "`**Retired:** <cl-id> by <decision id>`",
    "Deferred": "`**Deferred:** <cl-id> by <decision id>`",
}


class DesignRefusal(ValueError):
    """Every refusal this module makes. Its message names the key, the path or the `path:line`, so a
    caller prints it whole. `blank` holds the DESIGN_* keys found blank, and is empty for any other
    refusal: the CLI exits 2 on those, because nothing was read."""

    def __init__(self, message, blank=()):
        super().__init__(message)
        self.blank = tuple(blank)


def run_git(root, *args, stdin=None, extra_env=None):
    """One git call at `root` under the kit's pin policy, its stdout as bytes and `stdin` its input;
    never raises on a non-zero exit, so each caller names its own refusal. Pathspecs are literal: a
    conf value is a path, never a glob or a magic signature. Its env is `build_git_env` less
    `tree_lib.GIT_ENV_LEAKS`, the strip `tree_lib.read_git_output` applies, so an exported `GIT_DIR`
    never points the call at another repository than `root` (TOOL-dTrueNorth-26 S1). `extra_env` is laid
    over that stripped env, for the one call whose answer must also not read a node's state the strip
    keeps, as the as-built merge check's attribute read (TOOL-dTrueNorth-31 S3). A None value in it
    reads as "absent from this call's env": its key is taken out, so a caller's exported
    `GIT_ATTR_SOURCE` never reaches that read (TOOL-dTrueNorth-32 S1)."""
    env = {k: v for k, v in build_git_env().items() if k not in GIT_ENV_LEAKS}
    env.update(extra_env or {})
    env = {k: v for k, v in env.items() if v is not None}
    return subprocess.run(["git", "--no-replace-objects", "--literal-pathspecs", "-C", str(root), *args],
                          input=stdin, capture_output=True, env=env)


# >>> run_tree_kill_py -- canonical copy: run_tree_kill.py in the gov lib dir (byte-identical; gated)
def run_tree_kill(proc):
    """Kill a timed-out child and what it started, then reap it: `taskkill /T` on Windows, the child's
    own process group on POSIX. Each step is best-effort, because the child may already be gone."""
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=30)
        else:
            os.killpg(proc.pid, signal.SIGKILL)
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        proc.kill()
    except OSError:
        pass
    try:
        proc.wait(timeout=10)
    except subprocess.TimeoutExpired:
        pass
# <<< run_tree_kill_py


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


# >>> pin_hash_py
def derive_pin_hash(text):
    """THE ONE PIN NORMALISER (PLAY-dOrderedCharter-24 S7): the first eight hex digits of the SHA-256 of
    the UTF-8 text with each whitespace run folded to one space and the ends stripped. Every pin calls it."""
    body = re.sub(r"\s+", " ", text).strip()
    return hashlib.sha256(body.encode("utf-8")).hexdigest()[:8]
# <<< pin_hash_py


def derive_clause_hash(text):
    """A clause's pin: `derive_pin_hash` of its text with its trailing `cl-` id cut off
    (`carries.py:85-87`)."""
    return derive_pin_hash(CLAUSE_ID.sub("", text))


class Violation(NamedTuple):
    """One group of edges past its bound (TOOL-dTotalRecall-22 S3): the type, the end (`source` or
    `target`), the node at that end, the bound, and every member edge `(type, source, target, where)`."""
    type: str
    end: str
    node: str
    bound: int
    members: tuple


def check_edge_bounds(edges, bounds) -> list:
    """THE ONE EDGE COUNTER (TOOL-dTotalRecall-22 S3), generalised from the as-built view's one head per
    clause: `edges` an iterable of `(type, source, target, where)`, `bounds` `{type: (per_source,
    per_target)}`, each `"many"` or a positive int. Groups the edges by `(type, source)` and by `(type,
    target)` and returns one `Violation` per group holding more members than its end's bound, in first-seen
    order. A type `bounds` does not name is not counted. Pure: no I/O."""
    groups: dict = {}
    for edge in edges:
        kind, source, target, _where = edge
        for end, node, bound in zip(("source", "target"), (source, target), bounds.get(kind, ("many", "many"))):
            if bound != "many":
                groups.setdefault((kind, end, node, int(bound)), []).append(tuple(edge))
    return [Violation(kind, end, node, bound, tuple(members))
            for (kind, end, node, bound), members in groups.items() if len(members) > bound]


def extract_clause_tokens(text):
    """A clause's backticked names, sorted and unique, as `carries.py:104` takes them."""
    body = CLAUSE_ID.sub("", text).strip()
    return sorted(set(re.findall(r"`([^`\s][^`]*)`", body)))


#: The seven `design.*` keys `read_design_policy` answers (TOOL-dIndexedDesign-16 S1), `design.reentry` as a list.
DESIGN_POLICY_KEYS = ("design.forks", "design.reentry", "design.handoff", "design.overlap", "design.streams-when",
                      "design.coverage", "design.coverage.semantic")


def read_design_policy(key, root):
    """The value of one of `DESIGN_POLICY_KEYS` at `root`'s landed revision, through the kit's one policy read,
    `tree_lib.read_policy_value` (TOOL-dIndexedDesign-16 S1): a list for `design.reentry`, else a string. Each
    caller passes the key as a string literal first, the shape the policy kit's reader coverage counts. A key
    outside the seven, a read the policy kit refuses and an install without that kit are each a DesignRefusal
    naming the key, never a default."""
    import tree_lib   # noqa: E402  by attribute, so a caller's stand-in for the read is the one called
    if key not in DESIGN_POLICY_KEYS:
        raise DesignRefusal(f"{key} is no design policy key; the keys are {', '.join(DESIGN_POLICY_KEYS)}")
    try:
        return tree_lib.read_policy_value(key, root, many=key == "design.reentry")
    except (LookupError, ValueError, OSError) as e:
        raise DesignRefusal(f"the policy key {key} was not read: {e}") from None


def read_design_view(view, root="."):
    """Every row of the as-built view's table, `[(build, clause id, text, hash8, since)]` in view order.

    `since` is `baseline` or `deviation <record id>`, the view's own cell. The table starts at its
    first `|` line, the header, and its rule line; every later line opening with `|`, after any
    indent, is a row and must match `VIEW_ROW` at column 0, so a hand edit that breaks or indents a
    row, or a blank line that splits the table, cannot shrink the clause population silently. A view
    with no row, a row whose id repeats, or a path naming no readable file is a refusal.

    The file is read as bytes, decoded as UTF-8 with CRLF folded, as the view's writer and its
    `--check` read it, so a bare CR stays in its row's text cell for every reader (TOOL-dTrueNorth-26
    S10); a file that is not UTF-8 is the refusal.
    """
    path = pathlib.Path(root) / view
    try:
        text = path.read_bytes().decode("utf-8").replace("\r\n", "\n")
    except (OSError, UnicodeDecodeError) as e:
        raise DesignRefusal(f"DESIGN_VIEW names {view}, which cannot be read: {e}") from None
    lines = text.split("\n")
    head = next((n for n, ln in enumerate(lines) if ln.startswith("|")), None)
    if head is None or head + 1 >= len(lines) or not _TABLE_RULE.match(lines[head + 1].rstrip("\r")):
        raise DesignRefusal(f"DESIGN_VIEW names {view}, which holds no table: no `|` header line with a "
                            "rule line under it")
    rows, seen, bad = [], {}, []
    for n in range(head + 2, len(lines)):
        ln = lines[n].rstrip("\r")
        if not ln.lstrip().startswith("|"):
            continue
        m = VIEW_ROW.match(ln)
        if not m:
            bad.append(f"{view}:{n + 1}: `{ln[:120]}` is no row of the view's grammar")
            continue
        build, cid, body = m.group(1), m.group(2), m.group(3)
        if cid in seen:
            bad.append(f"{view}:{n + 1}: {cid} repeats the row at line {seen[cid]}")
            continue
        seen[cid] = n + 1
        since = "baseline" if m.group(4) == "baseline" else f"deviation {m.group(5)}"
        rows.append((build, cid, body, derive_clause_hash(body), since))
    if bad:
        raise DesignRefusal(f"DESIGN_VIEW names {view}, whose table holds {len(bad)} line(s) the reader "
                            "refuses:\n" + "\n".join(f"  {b}" for b in bad))
    if not rows:
        raise DesignRefusal(f"DESIGN_VIEW names {view}, whose table holds no row, which is never an "
                            "empty design")
    return rows


def parse_chain_cell(cell):
    """A `[chain]` row's clause cell split into its clauses, on `; ` outside backticks, parentheses
    and double quotes, the clause scan's rule (`carries.py:62-82`)."""
    out, cur, depth, tick, quote, i = [], [], 0, False, False, 0
    while i < len(cell):
        ch = cell[i]
        if ch == "`" and not quote:
            tick = not tick
        elif ch == '"' and not tick:
            quote = not quote
        elif not tick and ch == "(":
            depth += 1
        elif not tick and ch == ")":
            depth = max(0, depth - 1)
        if cell.startswith("; ", i) and not (depth or tick or quote):
            out.append("".join(cur))
            cur, i = [], i + 2
            continue
        cur.append(ch)
        i += 1
    out.append("".join(cur))
    return [c.strip() for c in out if c.strip()]


def read_chain_clauses(text, path="DESIGN_RECORD"):
    """Every clause of a design record's `[chain]` section, `[(build, clause id, text, hash8)]` in row
    and clause order, as `deviations.py:159-170` reads them (TOOL-dTrueNorth-4 S9).

    The section runs from its `## [chain]` heading to the next `## ` heading; a row is
    `| <build> | … | … | <clauses> | … |`, its clause cell split by `parse_chain_cell`, each clause
    kept where it ends in its backticked `cl-` id. `text` is the clause with that id cut off, and the
    hash is `derive_clause_hash`'s. The deviation population's clause-move arm and the as-built
    generator both read the section here, so the two read one grammar. A record with no `[chain]`
    section is a refusal naming `path`, never an empty chain.
    """
    text = text.replace("\r\n", "\n")
    if "\n## [chain]" not in text:
        raise DesignRefusal(f"{path} holds no `## [chain]` section, so no clause of the chain can be read")
    chain = text.split("\n## [chain]", 1)[1].split("\n## ", 1)[0]
    out = []
    for ln in chain.split("\n"):
        m = re.match(r"^\| (d[A-Z]\w+) \| [^|]+ \| [^|]+ \| (.+) \| [^|]+ \|$", ln)
        if not m:
            continue
        for clause in parse_chain_cell(m.group(2)):
            cid = CLAUSE_ID.search(clause)
            if cid:
                out.append((m.group(1), cid.group(1), CLAUSE_ID.sub("", clause).strip(),
                            derive_clause_hash(clause)))
    return out


def read_retired_ids(root, record, baseline):
    """The withdrawn ids the `[clause-ids]` section of `record` lists after `Retired:`, read from the
    blob at `baseline` and never from the working tree, as `carries.py:106-107` reads that list.
    A baseline naming no commit, or a record absent at it, is a refusal."""
    if run_git(root, "cat-file", "-e", f"{baseline}^{{commit}}").returncode:
        raise DesignRefusal(f"DESIGN_BASELINE {baseline} names no commit, so the withdrawn ids cannot be "
                            "read at it")
    r = run_git(root, "show", f"{baseline}:{record}")
    if r.returncode:
        raise DesignRefusal(f"DESIGN_RECORD {record} is absent at DESIGN_BASELINE {baseline}, so the "
                            "withdrawn ids cannot be read")
    text = r.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
    if "\n## [clause-ids]" not in text:
        return set()
    section = text.split("\n## [clause-ids]", 1)[1].split("\n## ", 1)[0]
    if "Retired:" not in section:
        return set()
    return set(re.findall(r"`(" + _CL + r")`", section.split("Retired:", 1)[1]))


def read_owned_nodes(root, deriver, builds):
    """Each chain build's owned nodes, `{build: {"<ns>.<key>", ...}}`, read from the deriver `deriver`
    names: its `derive()` and its own `OWNED` tuple, joined by the `owner` relation exactly as
    `carries.py:111-119` joins them. A deriver that is not a tracked `.py` file is refused before any
    import; one whose load or `derive()` raises, or that declares no `OWNED`, is a refusal."""
    if not deriver.endswith(".py"):
        raise DesignRefusal(f"DESIGN_NODES names {deriver}, which is not a .py file, so no deriver is loaded")
    r = run_git(root, "ls-files", "--", deriver)
    if r.returncode or deriver not in r.stdout.decode("utf-8", "replace").splitlines():
        raise DesignRefusal(f"DESIGN_NODES names {deriver}, which is not a tracked file, and only a tracked "
                            "deriver is loaded")
    spec = importlib.util.spec_from_file_location("design_nodes", pathlib.Path(root) / deriver)
    mod = importlib.util.module_from_spec(spec)
    # No write path: the deriver and what it imports load without a bytecode cache beside them.
    cache, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    try:
        try:
            spec.loader.exec_module(mod)
        except (Exception, SystemExit) as e:
            raise DesignRefusal(f"DESIGN_NODES names {deriver}, which raised on load: "
                                f"{type(e).__name__}: {e}") from None
        try:
            _, ns = mod.derive()
        except (Exception, SystemExit) as e:
            raise DesignRefusal(f"DESIGN_NODES names {deriver}, whose derive() raised: "
                                f"{type(e).__name__}: {e}") from None
    finally:
        sys.dont_write_bytecode = cache
    owned = getattr(mod, "OWNED", None)
    if not isinstance(owned, tuple) or not owned:
        raise DesignRefusal(f"DESIGN_NODES names {deriver}, which declares no OWNED tuple of namespaces")
    nodes = {b: set() for b in builds}
    try:
        for name in owned:
            for n in ns.get(name) or []:
                for k, vs in n["rels"]:
                    if k == "owner":
                        for o in vs:
                            if o in nodes:
                                nodes[o].add(f"{name}.{n['key']}")
    except (AttributeError, KeyError, TypeError, ValueError) as e:
        raise DesignRefusal(f"DESIGN_NODES names {deriver}, whose derive() returned a shape the owner join "
                            f"cannot read: {type(e).__name__}: {e}") from None
    return nodes


def parse_binding_lines(text, path, strict=True):
    """Every binding line of `text`, one dict per line with the fields `kind`, `line`, `clause`,
    `hash`, `part`, `node`, `decision` and `to`.

    Walks `tree_lib.unfenced_lines`, so a fenced line is never a binding. Every line opening with a
    key that fails its grammar is collected, and one `DesignRefusal` names each `path:line`, the line
    and the grammar; a text ending inside an open fence is refused naming the fence's line. With
    `strict=False` the well-formed bindings are returned and the rest passed over, for reading a past
    revision a later one corrected.
    """
    bindings, bad = [], []
    for n, line in unfenced_lines(text):
        if line is None:
            bad.append(f"{path}:{n}: a fence opens here and never closes, so every line after it would "
                       "go unread")
            continue
        head = BINDING_HEAD.match(line)
        if not head:
            continue
        key = head.group(1)
        shown = line.rstrip()
        b = {"kind": key.lower(), "line": n, "clause": None, "hash": None, "part": None, "node": None,
             "decision": None, "to": None}
        why = None
        if key == "Carries":
            m = CARRY.match(line)
            if not m:
                why = "fails"
            elif m.group(6):
                b["node"] = f"{m.group(6)}.{m.group(7)}"
            else:
                b["clause"], b["hash"] = m.group(1), m.group(2)
                if m.group(3) != "whole":
                    k, of = int(m.group(4)), int(m.group(5))
                    if of < 2 or not 1 <= k <= of:
                        why = f"carries part {k}/{of}, outside 1 <= k <= n with n >= 2, and so fails"
                    b["part"] = (k, of)
        elif key == "Derived":
            m = DERIVED.match(line)
            if not m:
                why = "fails"
            else:
                b["decision"] = m.group(1)
        else:
            m = RELEASED.match(line)
            if not m:
                why = "fails"
            elif key == "Moved" and not m.group(3):
                why = "names no receiving build, and so fails"
            elif key != "Moved" and m.group(3):
                why = "names a receiving build, which only a **Moved:** line does, and so fails"
            else:
                b["clause"], b["to"], b["decision"] = m.group(2), m.group(3), m.group(4)
        if why:
            bad.append(f"{path}:{n}: `{shown}` {why} {_GRAMMARS[key]}")
            continue
        bindings.append(b)
    if bad and strict:
        raise DesignRefusal(f"{path}: {len(bad)} binding line(s) refused:\n" + "\n".join(f"  {x}" for x in bad))
    return bindings


def read_clause_bindings(text, path, strict=True):
    """`parse_binding_lines`' bindings of `text`, then one whole `carries` binding per pinned clause an
    `implements=` edge names (TOOL-dIndexedDesign-16 S4), in the same fields. A spec names a clause once: an
    edge whose clause and hash a **Carries:** line or an earlier edge already holds adds nothing, and one at
    another hash is a second pin. An edge line the adapter refuses is a DesignRefusal, or no edge at all
    under `strict=False`, for reading a past revision a later one corrected."""
    bindings = parse_binding_lines(text, path, strict)
    if "**Edges:**" not in text:    # the playbook kit is needed only by a spec that declares an edge
        return bindings
    try:
        edges = read_spec_edge_lines(text, path)
    except DesignRefusal:
        if strict:
            raise
        return bindings
    held = {(b["clause"], b["hash"]) for b in bindings if b["kind"] == "carries" and b["clause"]}
    for edge in edges:
        clause, _, pin = edge["target"].partition("@")
        if edge["type"] != "implements" or edge["form"] != "pinned-id" or (clause, pin) in held:
            continue
        held.add((clause, pin))
        bindings.append({"kind": "carries", "line": edge["line"], "clause": clause, "hash": pin, "part": None,
                         "node": None, "decision": None, "to": None})
    return bindings


def build_spec_file_re(memory_root="memory"):
    """THE ONE PREDICATE of what a spec file is (TOOL-dTrueNorth-26 S5), compiled for `fullmatch`: a
    `.md` under `<memory_root>/builds/<slug>/spec/`, at any depth, whose filename holds `-spec-`, the
    shape the revision log's pathspec `:(glob)<memory_root>/builds/*/spec/**/*-spec-*.md` matches.
    `resolve_revision_paths` refuses a path it does not match, and `scan_chain_specs` passes over a
    spec-folder `.md` it does not match, counted as `unnamed`, so no selector hands the revision reader
    a file it refuses. What bans a free-named spec-folder file is hygiene check 5, not this."""
    memory_root = str(memory_root).replace("\\", "/").rstrip("/")
    return re.compile(re.escape(memory_root) + r"/builds/[^/]+/spec/(?:[^/]+/)*[^/]*-spec-[^/]*\.md")


def scan_chain_specs(paths, builds, cutoff, memory_root="memory"):
    """The chain builds' spec files among `paths`, `([(build, path)], {reason: count})`.

    A path is a spec-folder file when `tree_lib.build_spec_path_re` places it under
    `<memory_root>/builds/<slug>/spec/`, at any depth, and it ends `.md`; any other path is not
    counted. One is kept when its build is one of `builds`, its filename date, read by
    `SPEC_FILE_DATE`, is on or after `cutoff`, and `build_spec_file_re` calls it a spec; what is passed
    over is counted as `other-build`, `pre-cutoff`, `undated` and `unnamed`, the last a spec-folder
    file whose name holds no `-spec-` (TOOL-dTrueNorth-26 S5). A blank `cutoff` reads no date and keeps
    every chain-build spec, as the instrument reads them. Statuses are not read here: which statuses
    carry is the join's choice.
    """
    memory_root = str(memory_root).replace("\\", "/").rstrip("/")   # `memory/` would match no path
    spec_re = build_spec_path_re(memory_root)
    spec_file = build_spec_file_re(memory_root)
    chain = set(builds)
    lead = len(memory_root) + len("/builds/")
    kept, skipped = [], {"other-build": 0, "pre-cutoff": 0, "undated": 0, "unnamed": 0}
    for p in sorted({str(p).replace("\\", "/") for p in paths}):
        if not spec_re.match(p) or not p.endswith(".md"):
            continue
        build = p[lead:].split("/", 1)[0]
        if build not in chain:
            skipped["other-build"] += 1
            continue
        if cutoff:
            m = SPEC_FILE_DATE.search(p)
            if not m:
                skipped["undated"] += 1
                continue
            if m.group(1) < cutoff:
                skipped["pre-cutoff"] += 1
                continue
        if not spec_file.fullmatch(p):
            skipped["unnamed"] += 1
            continue
        kept.append((build, p))
    return kept, skipped


def read_tracked_builds(root, memory_root="memory"):
    """Every TRACKED path under `<memory_root>/builds`, repo-relative POSIX in `git ls-files` order: ONE
    `ls-files` through `run_git`, the read `--chain-specs` makes, lifted here so the deviation join's
    records and spec list read the population `gen_build_index.plan()` reads (TOOL-dTrueNorth-26 S7).

    A path in the index is tracked, so a record staged and not committed is read and a draft never
    staged is not. A failed `ls-files` is a `DesignRefusal` naming it, which each caller maps as it
    maps the design's other refusals."""
    memory_root = str(memory_root).replace("\\", "/").strip("/") or "memory"
    r = run_git(root, "ls-files", "-z", "--", f"{memory_root}/builds")
    if r.returncode:
        first = next((ln.strip() for ln in r.stderr.decode("utf-8", "replace").splitlines() if ln.strip()),
                     "git printed nothing on stderr")
        raise DesignRefusal(f"git ls-files over {memory_root}/builds exited {r.returncode}, so no tracked "
                            f"record or spec was read: {first}")
    return [p for p in r.stdout.decode("utf-8", "replace").split("\0") if p]


def read_design_conf(root):
    """`.memory-tree.conf` at `root` through `tree_lib.parse_conf`, `{}` where there is none (S14).

    The ONE read of the conf for the carries keys and the design keys: the carries join takes it
    when its caller passes no conf, and the generator passes its own parse of the same file, so a key
    declared twice, or behind an `export ` prefix, reads one value in both.
    """
    p = pathlib.Path(root) / ".memory-tree.conf"
    if not p.is_file():
        return {}
    return parse_conf(p.read_bytes().decode("utf-8", "replace").replace("\r\n", "\n"), {})


def read_design_keys(root, conf):
    """THE KEY RULE (S5): the four `DESIGN_KEYS` values of `conf`, validated, or None when all four are
    blank or absent, the off state, read with no git call.

    Some set and some not is a `DesignRefusal` naming each blank key, its `blank` holding them. All
    four set, `DESIGN_BASELINE` must be a 40-hex pin naming a commit in `root`, else a refusal naming
    it; one `git cat-file -e` decides. Returns `{key: value}` for the four. What it does not check:
    that the other three name readable files, which each one's own reader refuses by name.
    """
    values = {k: str(conf.get(k) or "").strip() for k in DESIGN_KEYS}
    blank = [k for k in DESIGN_KEYS if not values[k]]
    if len(blank) == len(DESIGN_KEYS):
        return None
    if blank:
        held = [k for k in DESIGN_KEYS if k not in blank]
        raise DesignRefusal(f"{', '.join(blank)} {'is' if len(blank) == 1 else 'are'} blank while "
                            f"{', '.join(held)} {'is' if len(held) == 1 else 'are'} set, so the design is half "
                            "declared and nothing was read", blank=blank)
    pin = values["DESIGN_BASELINE"]
    if not re.fullmatch(r"[0-9a-f]{40}", pin):
        raise DesignRefusal(f"DESIGN_BASELINE {pin} is not a 40-hex commit pin, so nothing was read")
    if run_git(root, "cat-file", "-e", f"{pin}^{{commit}}").returncode:
        raise DesignRefusal(f"DESIGN_BASELINE {pin} names no commit, so nothing was read")
    return values


# A spec's declared write set and its consumed siblings (TOOL-dGroundRules-25 S37, S38): the one read
# the spec-token checker's guards join and the build-order render share.
FILES_TOUCHED_HEAD = re.compile(r"^### Files touched( \(estimate\))?[ \t]*$", re.M)
TICKED = re.compile(r"`([^`\n]+)`")
EDGE_BULLET = re.compile(r"^(?:-|\*)[ \t]*\*\*([^*]+)\*\*[ \t]+(.*)$")
# A deploy-time token or an env assignment is never a path or a leg: the spec-token checker binds
# this one, read here by `derive_dir_segments` (TOOL-dGroundRules-32 S9).
#: The kit's one bound, in seconds, on a command it runs (TOOL-dIndexedDesign-46 S22); one that outlives it is killed
PROBE_TIMEOUT_SECONDS = 30
#: The bound on one `gov_tag.py bundle`, which builds the tag index first where the clone holds none: twice the 325s such a
#: build took on node d (PINNED, finding M9 of the closing review of TOOL-dIndexedDesign-1's build). A build cut short
#: leaves no index, so a shorter bound would refuse every retry too
BUNDLE_TIMEOUT_SECONDS = 650
#: A citation's trailing line or line range
CITE_TAIL = re.compile(r":\d+(-\d+)?$")
NOT_A_TOKEN = re.compile(r"^(GATE_|\{\{|\$|~|'|\"|<)")
# The spec format's sections, each canonical title and its tag (TOOL-dIndexedDesign-9 S1), in canon order: the
# one table, printed by `--section-table`, which the hygiene engine builds the tagged canon from. A section is
# asked for by its tag, through `read_spec_section`, and found under either heading form, so a tier numbering its
# sections differently reads the same. Another kit's reader imports no sibling and spells its own title and tag
# pair, which contract 4 of `marker-contract.test.sh` holds to this rule. WHAT THIS DOES NOT CHECK: that a spec
# holds every section, or holds them in order, which is check 12's.
SPEC_SECTION_TAGS = {
    "Goal": "section.goal", "Scope (IN)": "section.scope", "Non-goals (OUT)": "section.non-goals",
    "Design": "section.design", "Production-readiness checklist": "section.readiness",
    "Acceptance criteria": "section.acceptance", "Gates": "section.gates",
    "Open questions": "section.open-questions", "Revision log": "section.revision-log",
    "Reuse audit": "section.reuse-audit",
}
SPEC_HEADING = re.compile(r"^## (?:[0-9]+[.]|\[(?P<tag>[^\]]*)\]) (?P<title>.*?)[ \t]*\r?$")
#: What a file nobody has written yet is told from a policy key by, where its write word holds no `/`
ROOT_FILE_EXTENSIONS = frozenset(
    ".cfg .cjs .conf .css .csv .html .ini .js .json .jsonl .jsx .lock .log .md .mjs .py .sh .toml .ts .tsv .tsx .txt .yaml .yml".split())
#: What a numbered heading's title opens with where the section is the Non-goals one, whatever follows it
NON_GOALS_PREFIX = "Non-goals"
# An entry's opening line in a spec's revision log (TOOL-dFoldedAudit-6 S1), the pattern check 12's
# REV_SCOPE_CUTOFF arm reads. The list marker is what stops an indented continuation opening a phantom
# entry. WHOLE_TOKEN is the boundary `deviation_join.check_approver` tests.
REV_ENTRY = re.compile(r"^(?:[ \t]*[-*][ \t]*)?(?:\*\*)?rev-([0-9]+)")
WHOLE_TOKEN = r"(?<![A-Za-z0-9-])%s(?![A-Za-z0-9-])"


def read_spec_writes(text):
    """Every word inside backticks under a spec's `### Files touched` sub-head, in order and without
    repeats, or None when the spec has no such sub-head. The body closes at the next heading of any
    depth, because the sub-head has siblings inside section 4. No shape filter: each caller keeps its own."""
    m = FILES_TOUCHED_HEAD.search(text)
    if not m:
        return None
    rest = text[m.end():]
    nxt = re.search(r"^##+ ", rest, re.M)
    out = []
    for tok in TICKED.findall(rest[:nxt.start()] if nxt else rest):
        out += [w for w in tok.split() if w not in out]
    return out


def read_spec_headings(text):
    """`[(line number, tag, title)]` of every spec section heading outside a fence, in order: `## <n>. <Title>`
    at any ordinal, whose value is never read, or `## [<tag>] <Title>` where `<tag>` is the one
    `SPEC_SECTION_TAGS` gives that title. A tagged heading naming another title's tag, an unknown tag, a
    title the table lacks and an indented line are no section heading (TOOL-dIndexedDesign-9 S1, S2). One numbered
    title is read by its prefix, `NON_GOALS_PREFIX`: the rule the two shell readers of the Edges block hold, the
    unattended kit's `read_consumes_from` and check 12's Edges arm, so `## 3. Non-goals` is that section in all three."""
    out = []
    for n, line in unfenced_lines(text):
        m = SPEC_HEADING.match(line) if line is not None else None
        tag = SPEC_SECTION_TAGS.get(m["title"]) if m else None
        if m and m["tag"] is None and m["title"].startswith(NON_GOALS_PREFIX):
            tag = "section.non-goals"
        if tag and m["tag"] in (None, tag):
            out.append((n, tag, m["title"]))
    return out


def scan_section_ends(text):
    """The number of every line of `text` that ends a section: a `## ` line outside a fence, whatever its title. The one
    test the section readers here ask, so a heading quoted in a fence ends no section for any of them."""
    return {n for n, line in unfenced_lines(text) if line is not None and line.startswith("## ")}


def read_spec_section(text, tag):
    """The body of the FIRST section heading of `text` carrying `tag`, up to the next `## ` line outside a
    fence, or None where no heading carries it; a later duplicate is never read (TOOL-dIndexedDesign-9 S2)."""
    at = next((n for n, held, _title in read_spec_headings(text) if held == tag), None)
    if at is None:
        return None
    lines = text.split("\n")
    end = min((n for n in scan_section_ends(text) if n > at), default=len(lines) + 1)
    return "\n".join(lines[at:end - 1])


def read_spec_edges(text, verb):
    """`[(target, bullet text)]`, in order, for each `**<verb>**` bullet under `### Edges` in a spec's
    Non-goals section, by check 12's grammar in `check-memory-hygiene.sh`: the target is the first
    backticked token after the verb, else its leading run of `[A-Za-z0-9_-]`, and the text is the
    bullet's line with each continuation line indented two spaces under it (TOOL-dGroundRules-32 S17).
    The build-order render's consumes read and the spec-token checker's hands-off join both read
    edges here, so neither holds a grammar of its own. Beside check 12's extractor it must agree with
    the dispatcher's reader, `read_consumes_from` in the unattended kit's lib-unattended.sh, on every
    id-shaped consumes-from target, which that kit's driver suite holds in its `edges-agreement` case
    (KICK-dKeptSession-62 S16, S17). Their one departure is a bare id run: this reads it as the target,
    and `read_consumes_from` reports it unreadable, so `--dispatch` refuses the spec. As in that reader a `## `
    line inside a fence ends no section, and every other fenced line of the section is read as written."""
    text = text.replace("\r", "")
    tags, ends = {n: tag for n, tag, _title in read_spec_headings(text)}, scan_section_ends(text)
    out, in3, edges, cur = [], False, False, None
    for n, line in enumerate(text.split("\n"), 1):
        if cur is not None and line.startswith("  "):
            cur[1] += "\n" + line
            continue
        cur = None
        if n in ends:
            in3, edges = tags.get(n) == "section.non-goals", False
        elif line.startswith("### "):
            edges = in3 and bool(re.match(r"### Edges[ \t]*$", line))
        elif edges and (m := EDGE_BULLET.match(line)) and m[1] == verb:
            t = re.match(r"`([^`]*)`|([A-Za-z0-9_-]*)", m[2])
            cur = [t[1] if t[1] is not None else t[2], line]
            out.append(cur)
    return [tuple(x) for x in out]


# TOOL-dIndexedDesign-4 — §10's outcome line and the bullets of §4's `### Alternatives rejected`, one reader and one join.
#: The outcome a spec records where its probe found no seam, on its outcome line or, with none, as §10's prose.
SEAM_FINDING = "no existing seam fits"
OUTCOME_LINE = re.compile(r"\*\*Outcome:\*\*[ \t]*(.*?)[ \t]*")
OUTCOME = re.compile(rf"(seam|{SEAM_FINDING}|reuse-first)(?:[ \t]+(.*))?")
ALTERNATIVES_HEAD = re.compile(r"### Alternatives rejected\b")
ALTERNATIVE = re.compile(r"[-*][ \t]+(\S.*?) — lost to (\S.*) · (\S.*)")
#: The line suffix an alternative's path may carry, stripped before the path is looked up (TOOL-dIndexedDesign-38 S28)
EVIDENCE_LINES = re.compile(r":[0-9]+(?:-[0-9]+)?$")
EVIDENCE_FORMS = "a tracked path, optionally suffixed `:<line>` or `:<a>-<b>`, or a backticked command"
#: What marks the recall terms: a phrase after the first of them is a query's word and records no outcome.
TERMS_MARKERS = ("recall terms", "--terms")
#: The one absence `no existing seam fits` admits in place of a rejected candidate.
ONLY_MECHANISM = "only one mechanism exists"


def scan_bullets(lines):
    """Each `-` or `*` bullet among `lines`, joined with the lines indented two spaces under it, the continuation rule
    `read_spec_edges` holds."""
    out, held = [], False
    for line in lines:
        if re.match(r"[-*][ \t]", line):
            out.append(line)
            held = True
        elif held and line.startswith("  "):
            out[-1] += "\n" + line
        else:
            held = False
    return out


def read_spec_reuse(text):
    """THE ONE READER of what a spec's reuse audit records (TOOL-dIndexedDesign-4 S1), found by section tag: `outcome`,
    `seam`, `no existing seam fits`, `reuse-first` or None; `record`, the one path it cites, or None; `detail`, the outcome
    line after its key; `legacy`, True with no `**Outcome:**` line, whose outcome is then the phrase before the first
    recall-terms marker, line breaks folded; `alternatives`, `[(candidate, test, evidence)]` of the
    `- <candidate> — lost to <test> · <evidence>` bullets; and `malformed`, each other bullet there and each outcome line
    after the first. A fenced line is none of these. WHAT IT DOES NOT CHECK: any of it against the tree, `check_spec_reuse`'s."""
    text = text.replace("\r", "")
    audit = [line for _n, line in unfenced_lines(read_spec_section(text, "section.reuse-audit") or "") if line is not None]
    said = [(line, m[1]) for line in audit if (m := OUTCOME_LINE.fullmatch(line))]
    out = {"outcome": None, "record": None, "detail": said[0][1] if said else "", "legacy": not said, "alternatives": [],
           "malformed": [line for line, _rest in said[1:]]}
    if said:
        if m := OUTCOME.fullmatch(out["detail"]):
            record = (m[2] or "").strip("`")
            out["outcome"], out["record"] = m[1], record if re.fullmatch(r"[^\s`]+", record) else None
    else:
        prose = " ".join(" ".join(audit).lower().split())
        cut = min((at for at in map(prose.find, TERMS_MARKERS) if at >= 0), default=len(prose))
        out["outcome"] = SEAM_FINDING if SEAM_FINDING in prose[:cut] else None
    held, inside = [], False
    for _n, line in unfenced_lines(read_spec_section(text, "section.design") or ""):
        if line is not None and line.startswith("### "):
            inside = bool(ALTERNATIVES_HEAD.match(line))
        elif line is not None and inside:
            held.append(line)
    for bullet in scan_bullets(held):
        bullet = " ".join(bullet.split())
        if m := ALTERNATIVE.fullmatch(bullet):
            out["alternatives"].append(m.groups())
        else:
            out["malformed"].append(bullet)
    return out


def derive_evidence_path(evidence):
    """The path an alternative's evidence names, less a line suffix: the evidence itself, or in a backticked command the
    first token ending `.py`, `.sh` or `.js` or holding a `/`; None where a command holds no such token."""
    if not (m := re.fullmatch(r"`([^`]+)`", evidence)):
        return EVIDENCE_LINES.sub("", evidence)
    words = (EVIDENCE_LINES.sub("", w.strip("\"'")) for w in m[1].split())
    return next((w for w in words if w.endswith((".py", ".sh", ".js")) or "/" in w), None)


def check_spec_reuse(root, path, text, tracked=None, scouts=None):
    """THE PROBE JOIN of one spec (TOOL-dIndexedDesign-4 S2, S3), `path` repo-relative: `["<spec> (§10 <fact>)", ...]`, one
    per broken fact, [] for a spec whose outcome its record backs. The record of a `seam` or a `no existing seam fits` is a
    `seams` record `read_reuse_scouts` returns for the spec's build, serving the spec's unit, and does not contradict the
    outcome; `reuse-first` cites a tracked file spelling it; and each rejected candidate names the test it lost to and
    evidence that resolves. `tracked` and the memo `scouts` let one run read each once. A path that is no spec of a build is
    a DesignRefusal, a git call that failed an OSError.

    WHAT IT DOES NOT CHECK: that the scout searched well, that an alternative's evidence shows what its bullet says, that a
    command still runs, which unit of a record serving several a match belongs to, or the code the unit goes on to write."""
    conf = read_design_conf(root)
    memory_root = (conf.get("MEMORY_ROOT") or "memory").replace("\\", "/").strip("/")
    place = build_spec_path_re(memory_root).match(path)
    if not place:
        raise DesignRefusal(f"{path} is no spec under {memory_root}/builds/<slug>/spec/, so no scout record can back it")
    slug = place[0].split("/")[-3]
    if tracked is None:
        tracked = read_tracked_files(root)
    scouts = {} if scouts is None else scouts
    said, facts = read_spec_reuse(text), []
    outcome, record = said["outcome"], said["record"]
    doubled = [x for x in said["malformed"] if OUTCOME_LINE.fullmatch(x)]
    if said["legacy"]:
        facts.append(f"carries no `**Outcome:**` line, so its reuse audit cites no recorded probe; write `**Outcome:** seam|"
                     f"{SEAM_FINDING}|reuse-first <record path>`")
    elif outcome is None:
        facts.append(f"outcome `{said['detail']}` is none of seam, {SEAM_FINDING} and reuse-first")
    elif record is None:
        facts.append(f"outcome `{said['detail']}` cites no one record path after `{outcome}`")
    elif outcome == "reuse-first":
        if record not in tracked:
            facts.append(f"outcome reuse-first cites {record}, which git does not track")
        elif "reuse-first" not in pathlib.Path(root, record).read_bytes().decode("utf-8", "replace"):
            facts.append(f"outcome reuse-first cites {record}, which does not spell reuse-first")
    else:
        if slug not in scouts:
            scouts[slug] = {row[0]: row for row in read_reuse_scouts(root, slug)}
        row = scouts[slug].get(record)
        families = [pair.split(":", 1)[1] for pair in (conf.get("FAMILIES") or "").split() if ":" in pair]
        unit = parse_spec_h1(path, text, memory_root, families)
        if row is None or row[3] is None:
            facts.append(f"outcome {outcome} cites {record}, which is no tracked reuse scout record of {slug} bound `seams`")
        elif unit is None or unit[1] not in row[1]:
            facts.append(f"outcome {outcome} cites {record}, which serves {', '.join(row[1])} and not "
                         f"{unit[1] if unit else 'a unit id the H1 of this spec defines'}")
        else:
            facts += check_outcome_matches(root, outcome, record, row[3]["matches"], said["alternatives"])
    if doubled:
        facts.append(f"carries {len(doubled) + 1} `**Outcome:**` lines, and a spec records one")
    facts += [f"rejects a candidate with no test it lost to: `{x.replace('`', '')}` is not "
              "`- <candidate> — lost to <test> · <evidence>`" for x in said["malformed"] if x not in doubled]
    for candidate, test, evidence in said["alternatives"]:
        named = derive_evidence_path(evidence)
        if named not in tracked:
            facts.append(f"rejects `{candidate.replace('`', '')}` on evidence that " + (
                f"does not resolve: the command {evidence} names no script" if named is None
                else f"does not resolve: {named} is no tracked path" if check_meet_path(named)
                else f"is prose, `{evidence.replace('`', '')}`: evidence is {EVIDENCE_FORMS}"))
        if outcome == SEAM_FINDING and candidate == "none" and test != ONLY_MECHANISM:
            facts.append(f"rejects no candidate for `{test}`, and the one admitted absence is `{ONLY_MECHANISM}`")
    if outcome == SEAM_FINDING and not (said["alternatives"] or set(said["malformed"]) - set(doubled)):
        facts.append(f"outcome {SEAM_FINDING} rejects no candidate: `### Alternatives rejected` holds no bullet, not even "
                     f"`- none — lost to {ONLY_MECHANISM} · <evidence>`")
    return [f"{path} (§10 {fact})" for fact in facts]


def check_outcome_matches(root, outcome, record, matches, alternatives):
    """The facts of one outcome against its record's `## Matches` (TOOL-dIndexedDesign-4 S2), `matches` its parsed lines: a
    section that did not parse whole; a `seam` over none; and under `no existing seam fits` each MUST, and each SHOULD whose
    path no `alternatives` candidate names."""
    text = pathlib.Path(root, record).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
    lines = next((held for heading, _at, held in scan_scout_sections(text) if heading == "Matches"), None)
    if not lines or len(matches) != sum(1 for _n, line in lines if line != "none"):
        return [f"outcome {outcome} cites {record}, whose `## Matches` section does not parse"]
    if outcome == "seam":
        return [] if matches else [f"outcome seam cites {record}, whose `## Matches` reads none"]
    out = [f"outcome {outcome} is contradicted by {record}, whose MUST {m['path']} :: {m['symbol']} is an implementation "
           "to reuse" for m in matches if m["binding"] == "MUST"]
    for seam in dict.fromkeys(m["path"] for m in matches if m["binding"] == "SHOULD"):
        named = re.compile(rf"(?<![\w./-]){re.escape(seam)}(?![\w/-]|\.\w)")
        if not any(named.search(candidate) for candidate, _test, _evidence in alternatives):
            out.append(f"outcome {outcome} leaves {seam}, a SHOULD of {record}, unanswered: no rejected candidate names it")
    return out


def read_tracked_files(root):
    """The set of every tracked path at `root`, repo-relative POSIX; OSError naming the call git failed."""
    return {p for p in read_git_output(root, ("ls-files", "-z")).decode("utf-8", "replace").split("\0") if p}


def resolve_playbook_file(anchor):
    """The path of the playbook kit's file `anchor`, found by the kit's inline `resolve_kit_dir` at call
    time, or a DesignRefusal naming that kit, so this module loads where the kit is absent."""
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    try:
        return pathlib.Path(resolve_kit_dir("playbook", anchor, KIT)) / anchor
    except LookupError as e:
        raise DesignRefusal(f"{e}; install the playbook kit beside this one") from None


#: the targets a spec's `implements=` takes (TOOL-dIndexedDesign-12 S2), as its refusal names them
IMPLEMENTS_FORMS = "a unit id, a feature tag `feature.<seg>` or a pinned clause id `cl-d<Build>-NNNN@<hash8>`"


def check_implements_target(target, form, ns):
    """Whether a spec's `implements=` takes `target`, `form` and `ns` its `parse_edge_target` answer: one of
    `IMPLEMENTS_FORMS`, a unit id read by the id grammar of the tree this file lives in."""
    if form == "tag":
        return ns == "feature" and target.count(".") == 1
    if form == "pinned-id":
        return bool(re.fullmatch(_CL, target.partition("@")[0]))
    if form != "id":
        return False
    from backlog import load_id_grammar   # noqa: E402  the sibling that reaches the id grammar
    grammar = load_id_grammar()
    try:
        grammar.parse_id_parts(target, None)
    except grammar.ConfError as e:
        raise DesignRefusal(str(e)) from None
    except ValueError:
        return False
    return True


def read_spec_edge_lines(text, path="<spec>"):
    """Every typed edge a spec's `**Edges:**` lines declare, one dict per target in line order
    (TOOL-dIndexedDesign-12 S1): `line`, `type`, `target`, `form` (the class `parse_edge_target` gives it)
    and `section`, the tag of the section heading above the line, `header` where none is.

    The playbook kit's `edge_grammar.parse_edge_lines` is the one parser of the line and the target; this
    holds no grammar of its own, and its refusal is raised here as a DesignRefusal with its text. After
    the parse, an `implements=` target outside `IMPLEMENTS_FORMS` is collected and one DesignRefusal names
    each `path:line`. An edge type's registry row and whether a target resolves are the site-wide
    `edge_grammar.py --check`'s, not read here."""
    kit = resolve_playbook_file("edge_grammar.py").parent
    from gen_build_index import load_edge_grammar   # noqa: E402  the kit's one route to that module
    grammar = load_edge_grammar(kit)
    try:
        edges = grammar.parse_edge_lines(text, path)
    except ValueError as e:
        raise DesignRefusal(str(e)) from None
    heads = read_spec_headings(text)
    out, bad = [], []
    for edge in edges:
        section = next((tag for n, tag, _title in reversed(heads) if n < edge["line"]), "header")
        for target in edge["targets"]:
            form, ns = grammar.parse_edge_target(target)
            if edge["type"] == "implements" and not check_implements_target(target, form, ns):
                bad.append(f"{path}:{edge['line']}: implements={target} is a target a spec's `implements=` does "
                           f"not take; it takes {IMPLEMENTS_FORMS}")
            out.append({"line": edge["line"], "type": edge["type"], "target": target, "form": form,
                        "section": section})
    if bad:
        raise DesignRefusal(f"{path}: {len(bad)} edge target(s) refused:\n" + "\n".join(f"  {b}" for b in bad))
    return out


def derive_tag_bundles(tags, root):
    """`{tag: [manifest line, ...]}`, in the order given, each the lines the playbook kit's
    `gov_tag.py bundle <tag>` prints when run at `root` (TOOL-dIndexedDesign-12 S5). The fold, the row
    budget and the mode are that verb's own. Any exit but 0 is a DesignRefusal naming the tag, the exit and the
    last line the verb wrote to stderr, and so is a call that outlives `BUNDLE_TIMEOUT_SECONDS` and is killed with
    what it started."""
    tool = resolve_playbook_file("gov_tag.py")
    out = {}
    for tag in tags:
        status, said, err = run_bounded([sys.executable, str(tool), "bundle", tag], str(root), BUNDLE_TIMEOUT_SECONDS,
                                        env=dict(os.environ, PYTHONIOENCODING="utf-8"))   # a child takes the locale codec else
        if status == "TIMEOUT":
            raise DesignRefusal(f"the bundle of {tag} was killed at the {BUNDLE_TIMEOUT_SECONDS}s bound, so nothing of it "
                                "was read")
        if status:
            why = [line.strip() for line in err.splitlines() if line.strip()] or ["nothing on stderr"]
            raise DesignRefusal(f"the bundle of {tag} was refused, exit {status}: {why[-1]}")
        out[tag] = said.splitlines()
    return out


# The Gates walk, canonical here: the spec-token checker binds `extract_gates` from this kit, so its
# covers join and the build-order write set read one slice (TOOL-dWellOiledMachine-97 S15).
# >>> arm_walk -- canonical copy: design_lib.py in the memory-tree kit (byte-identical; gated)
# The Gates section by its heading text and its `New arm:` lines: `seen_red.py` in the memory-tree kit
# carries this block inline, and `resolve-python.test.sh`'s parity table reds a copy that drifts. The heading
# is `## <n>. Gates` or its tagged form, `head` empty where the match is a fenced block stepped over.
GATES_HEAD = re.compile(r"^[ \t]*(```|~~~).*?(?:^[ \t]*\1|\Z)"
                        r"|^## (?P<head>[0-9]+[.]|\[section[.]gates\]) Gates[ \t]*\r?$", re.M | re.S)
# Where the section ends, `end` empty where the match is a fenced block stepped over.
GATES_END = re.compile(r"^[ \t]*(```|~~~).*?(?:^[ \t]*\1|\Z)|^(?P<end>## )", re.M | re.S)


def extract_gates(text):
    """Section 7 by its HEADING TEXT, never by its ordinal.

    TOOL-aJoinedCanon-7. A Tier-1 spec under the light profile may legally drop
    `## 5. Production-readiness checklist`, which slides every later section up one — so the ordinal
    read grades whatever happens to sit seventh, and once the S7 arm below turns a silent read into a
    VERDICT that becomes a red on a spec the format permits. Both heading forms are read
    (TOOL-dIndexedDesign-9 S8), and a heading inside a fence is none and ends no section.

    Returns None when the spec carries NO Gates heading at all. That is a different fact from an
    empty section and the report keeps the two apart, because they have different remedies.
    """
    m = next((m for m in GATES_HEAD.finditer(text) if m["head"]), None)
    if not m:
        return None
    rest = text[m.end():]
    nxt = next((x for x in GATES_END.finditer(rest) if x["end"]), None)
    return rest[:nxt.start()] if nxt else rest


def scan_arm_lines(gates):
    """`gates`' `New arm:` lines, `gates` a Gates section `extract_gates` returned, each joined with its
    indented continuation lines into one string: a line opening `New arm:` starts an arm, an indented
    non-blank line continues the open one, and any other line closes it (TOOL-dWitnessedBar-51 S20)."""
    arms, cur = [], None
    for line in gates.splitlines():
        if line.startswith("New arm:"):
            cur = [line.strip()]
            arms.append(cur)
        elif cur is not None and line[:1] in (" ", "\t") and line.strip():
            cur.append(line.strip())
        else:
            cur = None
    return [" ".join(arm) for arm in arms]
# <<< arm_walk


def read_spec_arm_lines(text):
    """Every `New arm:` line of a spec's Gates section, each joined with its indented continuation lines,
    in order; `[]` with no Gates heading or no arm line (TOOL-dWellOiledMachine-93 S1). The spec-token
    checker's covers join and the build-order write set both read arm lines here."""
    return scan_arm_lines(extract_gates(text.replace("\r", "")) or "")


def read_arm_fields(line):
    """The fields of one `New arm:` line: its text after `New arm:`, split on ` · `, each field stripped
    (TOOL-dWellOiledMachine-96 S1). The spec-token checker's covers join and the build-order write set
    split an arm line here, one way."""
    return [f.strip() for f in line.removeprefix("New arm:").split(" · ")]


#: the interpreter words `derive_arm_suite_path` skips before an arm's suite path
ARM_INTERPRETERS = ("python", "python3", "bash", "sh", "node")


def derive_arm_suite_path(line):
    """The suite path of one `New arm:` line, or None (TOOL-dWellOiledMachine-96 S2): the first
    whitespace-delimited token of the line's first field, backticks removed and after one leading
    interpreter word, one trailing comma stripped, returned without a trailing `/` when it is a path of
    two or more segments by `check_dir_shaped`. A line with fewer than two fields, `none`, a bare filename
    and a prose phrase that names its path only later join nothing to the build-order write set."""
    fields = read_arm_fields(line)
    if len(fields) < 2:
        return None
    words = fields[0].replace("`", "").split()
    if words[:1] and words[0] in ARM_INTERPRETERS:
        words = words[1:]
    if not words:
        return None
    tok = words[0].removesuffix(",").rstrip("/")
    return tok if check_dir_shaped(tok + "/") else None


def extract_spec_head(text, _arg=None):
    """The `spec-head` leg reader (TOOL-dTotalRecall-23 S2), beside the readers it calls: a spec's first
    five unfenced lines, its build-order write set and its `read_spec_edges` consumes targets, the
    path-independent half of the index generator's `parse_spec_text`; `{"undecodable": true}` for a blob
    that is not UTF-8. The write set is `read_spec_writes`' words followed by each `New arm:` line's suite
    path, without repeats, and None stays None (TOOL-dWellOiledMachine-93 S3): the first path-shaped token
    of two or more segments in a `New arm:` line's first field, after one interpreter word, joins the
    build-order write set, and a bare filename joins nothing (`derive_arm_suite_path`,
    TOOL-dWellOiledMachine-96 S3). The arm paths join here, never in `read_spec_writes`, the token read
    the spec-token checker's guard-legs join shares, which keeps an arm path out of the leg join."""
    if text is None:
        return {"undecodable": True}
    head = []
    for line in unfenced(text):
        if len(head) == 5:
            break
        head.append(line)
    writes = read_spec_writes(text)
    if writes is not None:
        for arm in read_spec_arm_lines(text):
            suite = derive_arm_suite_path(arm)
            if suite and suite not in writes:
                writes.append(suite)
    return {"head": head, "writes": writes,
            "consumes": [t for t, _b in read_spec_edges(text, "consumes-from")]}


def read_rev_log(text):
    """`{N: entry}` from the section tagged `section.revision-log`, in either heading form. An entry is a
    `- rev-<N>` line plus every non-blank line after it, REV_SCOPE_CUTOFF's own definition, so a citation
    wrapped onto a continuation line is the entry's. A spec with no such section reads `{}`, and a
    revision logged twice holds both entries. A `## ` line inside a fence ends no section."""
    text = text.replace("\r", "")
    tags, ends = {n: tag for n, tag, _title in read_spec_headings(text)}, scan_section_ends(text)
    out, inside, cur = {}, False, None
    for n, line in enumerate(text.split("\n"), 1):
        if n in ends:
            inside, cur = tags.get(n) == "section.revision-log", None
        elif inside and (m := REV_ENTRY.match(line)):
            cur = int(m[1])
            out[cur] = f"{out[cur]}\n{line}" if cur in out else line
        elif cur is not None and line.strip():
            out[cur] += "\n" + line
    return out


def check_audit_fold(spec_text, unit, revs, audits, read):
    """True when `revs` is non-empty and every N in it has an entry citing a record of `audits`
    (TOOL-dFoldedAudit-6 S1): the entry holds the record's file stem as a whole token, and the record's
    text holds `unit` as a whole token. An empty `revs` is False, so a material edit that moved no header
    is never a fold, whatever an older entry cites.

    `audits` holds the repo-relative paths of one build's `spec-audit` records and `read(path)` returns a
    record's text. Each stem is tested against the entry first and `read` asked only for a record an
    entry cites, so an id with no citing entry costs no record read. "Names" reads the record's whole
    text, not its `**Serves:**` line, because a scoped round pins no sibling its repair moves; what it
    does not read is whether the cited finding caused the edit, which the closing review judges.
    """
    if not revs:
        return False
    entries = read_rev_log(spec_text)
    named = re.compile(WHOLE_TOKEN % re.escape(unit))
    cites = [(re.compile(WHOLE_TOKEN % re.escape(pathlib.PurePosixPath(p).stem)), p) for p in audits]
    return all(any(cited.search(entries.get(n, "")) and named.search(read(p)) for cited, p in cites) for n in revs)


def derive_dir_segments(tok):
    """The REAL segments of a `/`-terminated token this join could read, or `[]` for anything else:
    a token that is not `/`-terminated, opens like a deploy-time token, carries a glob or a space, or
    has a segment that is empty, `.` or `..` — so `./`, `../` and `tools/./` are nothing, not a path
    (round 2, R8). `src/` -> `['src']`; `src/app/` -> `['src', 'app']`. Moved here from the spec-token
    checker so the build-order render reads the same trip rule (TOOL-dGroundRules-32 S9)."""
    if NOT_A_TOKEN.match(tok) or " " in tok or "*" in tok or "?" in tok or not tok.endswith("/"):
        return []
    parts = tok.rstrip("/").split("/")
    return [] if any(x in ("", ".", "..") for x in parts) else parts


def check_dir_shaped(tok):
    """A declared PREFIX: a directory token of TWO OR MORE real segments. A one-segment token is a
    ROOT (`tools/`), which is how prose names a tree and declares nothing (round 2, R1); round 1's
    fold kept it and owed every non-broad leg under it. The residual, both directions (round 3,
    R4): a two-segment directory named in prose is still read as declared, and a one-segment
    directory that is itself a joined guard (`.githooks/`) declared wholesale declares nothing -
    its files, or a two-segment child, must be named."""
    return len(derive_dir_segments(tok)) >= 2


def check_guard_trips(path, guard):
    """Git-pathspec semantics for a manifest guard: the exact path, or anything under it as a
    directory. Never a bare prefix, so `src/x.sh` does not trip on `src/x.sh.bak`. A declared
    DIRECTORY (its trailing `/` kept by `extract_files_touched`, two or more segments — a root never
    reaches here) trips symmetrically: it also trips a guard that sits under it, an exact-file guard
    included, because `tools/x/` declares `tools/x/y.sh` (R3)."""
    p, g = path.rstrip("/"), guard.rstrip("/")
    if p == g or p.startswith(g + "/"):
        return True
    return path.endswith("/") and g.startswith(p + "/")


def check_writes_intersect(a, b):
    """True when some path of write set `a` and some path of write set `b` meet: `check_guard_trips`
    holds in either direction, the containment the dispatcher's `overlaps` tests, so the build-order
    render and `--dispatch` hold one overlap rule (TOOL-dGroundRules-32 S9)."""
    return any(check_guard_trips(p, q) or check_guard_trips(q, p) for p in a for q in b)


def check_path_shaped(tok, files):
    """A path a join over the tracked `files` can resolve. The pre-wiring run over the live corpus produced every one of
    these exclusions as a near-miss, and each would otherwise red an innocent spec.

    A GLOB is a population, not a path — `tools/*/kit.toml` names a set and `git ls-files` will never
    hold it. A `path:line` token belongs to the citation join, which grades the line number too;
    grading it here reports the whole token as an untracked path, which is both wrong and confusing.
    A trailing `/` or `.` is prose about path normalisation, not a path.
    """
    if NOT_A_TOKEN.match(tok) or " " in tok:
        return False
    if "*" in tok or "?" in tok:
        return False
    if CITE_TAIL.search(tok):
        return False
    if tok.rstrip("/.") != tok:
        return False
    return ("/" in tok and "." in tok.rsplit("/", 1)[1]) or tok in files


def check_meet_path(tok, files=None):
    """THE ONE WRITE-SET PATH PREDICATE (TOOL-dIndexedDesign-46 S10): whether a write-set word names a path. Given
    `files`, the tracked paths, it answers as `check_path_shaped` or `check_dir_shaped` does, for a join that resolves
    each word against the tree. Given none, it answers whether two write sets can meet on the word
    (TOOL-dIndexedDesign-37 S1): a directory of two or more real segments by `check_dir_shaped`, a file path with no
    empty, `.` or `..` segment, or a root file, which is a word with no `/` and a `.` in it. A word with a space or a
    glob, or one `NOT_A_TOKEN` matches, is none.
    WHAT THE SECOND DOES NOT CHECK: that the file exists, so a policy key such as `design.forks` or a bare basename reads
    as a root file, and a root file with no `.` in its name, `Makefile` say, reads as none."""
    if files is not None:
        return check_path_shaped(tok, files) or check_dir_shaped(tok)
    if NOT_A_TOKEN.match(tok) or " " in tok or "*" in tok or "?" in tok:
        return False
    if tok.endswith("/"):
        return check_dir_shaped(tok)
    if "/" in tok:
        return not any(part in ("", ".", "..") for part in tok.split("/"))
    return "." in tok and tok not in (".", "..")


def derive_write_meet(a, b):
    """The first pair `(p, q)`, `p` a word of write set `a` and `q` one of `b`, that meet by `check_writes_intersect`,
    else None: the one overlap rule of two units of a build (TOOL-dIndexedDesign-15 S1), which the build-order region
    and the stream planner both ask, over the words `check_meet_path` reads as paths."""
    one, two = ([w for w in words or () if check_meet_path(w)] for words in (a, b))
    return next(((p, q) for p in one for q in two if check_writes_intersect([p], [q])), None)


class LiveDesign(NamedTuple):
    """One spec whose status is not terminal, as the design index reads it (TOOL-dIndexedDesign-2 S1): its unit
    id, its build's slug, its path, its status, the paths it declares, None with no Files touched sub-head, the
    payload of each `**overlaps**` bullet that acknowledges, and each one `check_overlap_payload` refuses."""
    unit: str
    build: str
    path: str
    status: str
    writes: list | None
    acks: list
    refused: list


def check_overlap_payload(tok):
    """Whether an `**overlaps**` bullet's payload acknowledges anything (TOOL-dIndexedDesign-38 S21): one holding a `/` or
    a `.` is a path, admitted where `check_meet_path` holds, so a root, `.`, `..` and a glob acknowledge nothing; any
    other is a unit id. The hygiene engine's check 12 holds the same rule in awk and reds the bullet."""
    return bool(tok) and (check_meet_path(tok) or not re.search(r"[/.]", tok))


def check_overlap_path(tok):
    """Whether a word of one spec is a path the agreement axes read (TOOL-dIndexedDesign-6 S1): one carrying a `/`, a glob
    under a kit included, or an extension. A directory needs two real segments, so a root declares nothing. The joins of
    two write sets read a word through `check_meet_path` instead."""
    if tok.endswith("/"):
        return check_dir_shaped(tok)
    return not NOT_A_TOKEN.match(tok) and ("/" in tok or bool(re.search(r"\.[A-Za-z0-9]+$", tok)))


def read_spec_uid(path, text):
    """The unit id a spec's first unfenced H1 opens with, else its file stem."""
    return next((m[1] for line in unfenced(text) if (m := re.match(r"# ([A-Za-z][A-Za-z0-9-]*) ", line))),
                pathlib.PurePosixPath(path).stem)


def parse_live_design(path, text, build):
    """The `LiveDesign` of one spec's text, or None where its status is CLOSED, WONTDO or none. The status is the first
    unfenced `**Status:**` line's word. A `New arm:` suite path is not a declared path here."""
    status = next((m[1] for line in unfenced(text) if (m := re.match(r"\*\*Status:\*\*\s*([A-Z]+)", line))), "")
    if status not in STATUS_TOKENS or status in TERMINAL:
        return None
    writes = read_spec_writes(text)
    said = [t for t, _bullet in read_spec_edges(text, "overlaps")] if "**overlaps**" in text else []
    return LiveDesign(read_spec_uid(path, text), build, path, status,
                      None if writes is None else [w for w in writes if check_meet_path(w)],
                      [t for t in said if check_overlap_payload(t)], [t for t in said if not check_overlap_payload(t)])


def read_live_designs(root, files, memory_root="memory"):
    """Every spec among `files` whose status is neither CLOSED nor WONTDO, DEFERRED included, as `parse_live_design`
    reads it, in path order, read from the working tree (TOOL-dIndexedDesign-2 S1)."""
    spec = build_spec_path_re(str(memory_root).replace("\\", "/").rstrip("/"))
    out = []
    for path in sorted(set(files)):
        if not (spec.match(path) and path.endswith(".md")):
            continue
        try:
            text = pathlib.Path(root, path).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
        except OSError:
            continue   # tracked and deleted in the working tree: no design to join
        design = parse_live_design(path, text, spec.match(path)[0].split("/")[-3])
        if design:
            out.append(design)
    return out


def derive_design_overlaps(root, files, subjects=None, memory_root="memory", designs=None):
    """THE DESIGN INDEX'S ONE JOIN (TOOL-dIndexedDesign-2 S1): `[(unit a, unit b, path, acknowledged)]`, one row per
    pair of units of different builds and shared path, the deeper of the two declared paths, in build then unit
    order. `subjects`, spec paths, keeps the pairs with a side among them; `designs` is a `read_live_designs`
    answer already read. Two paths meet by `check_writes_intersect`, asked only of a path and those above it. A
    pair is acknowledged by either side's `**overlaps**` bullet naming the other unit, or a path the shared one
    trips. WHAT THIS DOES NOT CHECK: two units of one build, a spec not merged here, and an edit no spec declares."""
    designs = read_live_designs(root, files, memory_root) if designs is None else designs
    held, rows = {}, {}
    for d in designs:
        for tok in d.writes or ():
            held.setdefault(tok.rstrip("/"), []).append((d, tok))
    for bare, holders in held.items():
        parts = bare.split("/")
        above = [x for n in range(1, len(parts) + 1) for x in held.get("/".join(parts[:n]), ())]
        for d, tok in holders:
            for e, other in above:
                if (d.build == e.build or not (subjects is None or d.path in subjects or e.path in subjects)
                        or not check_writes_intersect([tok], [other])):
                    continue
                shared = max(tok, other, key=len)
                a, b = sorted((d, e), key=derive_design_order)
                said = any(t == far.unit or check_guard_trips(shared, t) for near, far in ((a, b), (b, a)) for t in near.acks)
                key = (derive_design_order(a), derive_design_order(b), shared)
                rows[key] = (a.unit, b.unit, shared, said or (key in rows and rows[key][3]))
    return [rows[k] for k in sorted(rows)]


def derive_design_order(design):
    """The sort key of one `LiveDesign`: its build, then its unit id with each run of digits read as a number."""
    return design.build, tuple((1, int(x), "") if x.isdigit() else (0, 0, x) for x in re.split(r"([0-9]+)", design.unit))


def derive_open_overlaps(rows, designs, by="unit"):
    """`{key: (pairs, builds, paths)}` over the unacknowledged `rows` of `derive_design_overlaps`, `key` each side's
    unit id, or its build under `by="build"`: how many unit pairs, and the other builds and the shared paths, sorted."""
    home, out = {d.unit: d.build for d in designs}, {}
    for a, b, path, said in rows:
        if said:
            continue
        for near, far in ((a, b), (b, a)):
            pairs, builds, paths = out.setdefault(home[near] if by == "build" else near, (set(), set(), set()))
            pairs.add((a, b))
            builds.add(home[far])
            paths.add(path)
    return {k: (len(pairs), sorted(builds), sorted(paths)) for k, (pairs, builds, paths) in out.items()}


def render_overlap_names(names, shown=3):
    """The first `shown` of `names`, comma-joined, and `, +<k>` for the rest."""
    return ", ".join(names[:shown]) + (f", +{len(names) - shown}" if len(names) > shown else "")


def render_overlap_row(row):
    """One row of `derive_design_overlaps` in the overlap record's row grammar, less the record's `- `."""
    a, b, path, said = row
    return f"{a} · {b} · {path} · {'' if said else 'un'}acknowledged"


def write_typed_record(root, build, units, kind, title, fields, **given):
    """THE ONE CALL of the record factory's writer (TOOL-dIndexedDesign-46 S2, S4): the next `kind` record of `build`, its
    repo-relative path returned. The factory names it by the first of `units` and numbers it within the build; its Serves
    line is widened here to every one. A write the factory refuses is a DesignRefusal."""
    from build_records import write_record   # noqa: E402  the factory reads this module, so here and not at the top
    head = f"**Serves:** {kind} {units[0]}\n"
    wide = f"**Serves:** {kind} {' '.join(units)}\n**Caused-by:** {units[0]}\n"
    try:
        return write_record(root, build, units[0], kind, title, fields, place=lambda text: text.replace(head, wide, 1), **given)
    except ValueError as e:
        raise DesignRefusal(f"the {kind} record of {build} was not written: {e}") from None


def write_overlap_record(root, build, designs, rows, today=None, memory_root="memory"):
    """The next overlap record of `build` (TOOL-dIndexedDesign-2 S6), its repo-relative path returned: `Policy`, the
    value of `design.overlap`, and `Read at`, the commit read (TOOL-dIndexedDesign-38 S10), then one row per pair. It
    serves each unit of the build holding a row, or every live unit where none does, whose one row is then `none`. A
    build with no live unit or no folder is a DesignRefusal."""
    own = sorted((d for d in designs if d.build == build), key=derive_design_order)
    folder = pathlib.Path(root, memory_root, "builds", build)
    if not own or not folder.is_dir():
        raise DesignRefusal(f"{build} holds no spec outside {' and '.join(TERMINAL)}, so there is no write set to record")
    value = read_design_policy("design.overlap", root)
    at = run_git(root, "rev-parse", "HEAD")
    if at.returncode:
        raise DesignRefusal("git names no HEAD commit, so the record could not say what it read")
    paired = {u for row in rows for u in row[:2]}
    units = list(dict.fromkeys(d.unit for d in own if d.unit in paired or not rows))
    return write_typed_record(root, build, units, "overlap", f"the write sets of {build} that meet another build's",
                              [("Policy", value), ("Read at", at.stdout.decode("ascii").strip())], today=today,
                              lines=[f"- {render_overlap_row(row)}" for row in rows] or ["- none"])


#: A unit id as a spec spells one, with its optional pin; group 1 is the slug.
UNIT_ID = re.compile(r"[A-Z][A-Z0-9]*-([A-Za-z0-9-]+)-[0-9]+(?:@[A-Za-z0-9-]+)?")


def scan_non_goal_bullets(text):
    """Each bullet of a spec's Non-goals section above its `### Edges`, joined with the lines indented two spaces under
    it, `scan_bullets`' continuation rule; a fenced line is none."""
    lines = (line for _n, line in unfenced_lines(read_spec_section(text, "section.non-goals") or ""))
    return scan_bullets(itertools.takewhile(
        lambda line: line is not None and not re.match(r"### Edges[ \t]*$", line), lines))


def derive_tier_classes(writes, root, conf):
    """The change classes a write set falls in, `{class: [path, ...]}` (TOOL-dIndexedDesign-6 S4), `writes` a
    `read_spec_writes` answer: `cross-kit`, one path for each of two or more directories holding a `kit.toml` in `root`;
    `kit-contract`, each path that is a `kit.toml`; `declared`, each path equal to or under a `TIER2_PATHS` value of
    `conf`. A Tier-1 spec in any class owes Tier-2. WHAT THIS DOES NOT CHECK: a changed contract inside one kit's file."""
    paths = [w for w in writes or () if check_overlap_path(w)]
    kits = {}
    for p in paths:
        parts = p.rstrip("/").split("/")
        above = ("/".join(parts[:n]) for n in range(len(parts), 0, -1))
        kit = next((d for d in above if d and pathlib.Path(root, d, "kit.toml").is_file()), None)
        if kit:
            kits.setdefault(kit, p)
    named = str(conf.get("TIER2_PATHS") or "").split()
    out = {"cross-kit": list(kits.values()) if len(kits) > 1 else [],
           "kit-contract": [p for p in paths if p.split("/")[-1] == "kit.toml"],
           "declared": [p for p in paths if any(check_guard_trips(p.rstrip("/"), t) for t in named)]}
    return {name: held for name, held in out.items() if held}


def check_spec_agreement(specs, root=".", conf=None):
    """THE CROSS-READ'S DETERMINISTIC HALF over one build's `specs` (TOOL-dIndexedDesign-6 S1), each `{path, uid, tier,
    order, text}`: `[(axis, path, detail)]`, by axis then path. `interface`: a Tier-2 spec's `**hands-off**` bullet to a
    sibling here whose text backticks NONE of the names the bullet hands it. `scope`: a Tier-2 non-goal naming one
    sibling and a path another sibling writes and that one does not. `tier`: a Tier-1 spec `derive_tier_classes` finds a
    class for, `root` and `conf` its two inputs. What it does not check is the CLI's population line."""
    conf = read_design_conf(root) if conf is None else conf
    specs = sorted(specs, key=lambda s: s["path"])
    texts = {s["uid"]: s["text"] for s in specs}
    writes = {s["uid"]: read_spec_writes(s["text"]) or [] for s in specs}
    paths = {uid: [w for w in held if check_overlap_path(w)] for uid, held in writes.items()}
    interface, scope, tier = [], [], []
    for s in specs:
        path, uid = s["path"], s["uid"]
        if str(s["tier"]) != "2":
            classes = derive_tier_classes(writes[uid], root, conf)
            if classes:
                tier.append(("tier", path, f"{uid} is Tier-1 and its write set is " + " · ".join(
                    f"{name} by {', '.join(f'`{p}`' for p in held)}" for name, held in classes.items())))
            continue
        for target, bullet in read_spec_edges(s["text"], "hands-off"):
            if target == uid or target not in texts:
                continue
            handed = [t for t in dict.fromkeys(TICKED.findall(bullet)) if not UNIT_ID.fullmatch(t)]
            if handed and not set(handed) & set(TICKED.findall(texts[target])):
                interface.append(("interface", path, f"{uid} hands {target} "
                                  f"{', '.join(f'`{t}`' for t in handed)}, and {target} backticks none of them"))
        slug = UNIT_ID.fullmatch(uid)
        if not slug:
            continue
        sibling = re.compile(WHOLE_TOKEN % (r"[A-Z][A-Z0-9]*-" + re.escape(slug[1]) + r"-[0-9]+"))
        for bullet in scan_non_goal_bullets(s["text"]):
            named = set(sibling.findall(bullet)) - {uid}
            if len(named) != 1 or not named <= set(paths):
                continue
            to = named.pop()
            for p in dict.fromkeys(TICKED.findall(bullet)):
                if "/" not in p or not check_overlap_path(p) or check_writes_intersect([p], paths[to]):
                    continue
                writers = [u for u in paths if u not in (uid, to) and check_writes_intersect([p], paths[u])]
                if writers:
                    scope.append(("scope", path, f"{uid} leaves `{p}` to {to}, whose write set does not hold it; "
                                  f"written by {render_overlap_names(writers)}"))
    return interface + scope + tier


def read_agreement_specs(root, conf, memory_root, cutoff, slug=None, refs=()):
    """`({build: [spec, ...]}, [LiveDesign of a unit only a ref holds, ...])`, the populations of `--agreement`
    (TOOL-dIndexedDesign-6 S5, S6): each tracked spec dated on or after `cutoff` and not CLOSED or WONTDO, as
    `check_spec_agreement` takes it, and with `refs` the specs of `slug` at each commit, a unit id the tree already holds
    keeping the tree's text and its path else printed `<sha8>:<path>`. A spec or a ref that cannot be read is a
    DesignRefusal naming it."""
    from gen_build_index import Problem, parse_spec_head   # noqa: E402  the one status-header reader
    place, alt, graded, held, designs = build_spec_path_re(memory_root), _id_alternation(conf), {}, set(), []

    def add_spec(build, path, text, shown):
        date = SPEC_FILE_DATE.search(path)
        if not date or date[1] < cutoff:
            return
        try:
            unit = parse_spec_head(list(unfenced(text))[:5], shown, alt)
        except Problem as e:
            raise DesignRefusal(str(e)) from None
        if unit and unit["status"] not in TERMINAL:
            graded.setdefault(build, []).append({"path": shown, "uid": unit["id"], "tier": unit["tier"],
                                                 "order": unit["order"], "text": text})

    for path in read_tracked_builds(root, memory_root):
        m = place.match(path)
        build = m[0].split("/")[-3] if m and path.endswith(".md") else None
        date = SPEC_FILE_DATE.search(path)
        if build is None or slug not in (None, build) or not (refs or (date and date[1] >= cutoff)):
            continue
        try:
            text = pathlib.Path(root, path).read_bytes().decode("utf-8").replace("\r\n", "\n")
        except FileNotFoundError:
            continue   # tracked and deleted in the working tree: no spec to grade
        except (OSError, UnicodeDecodeError) as e:
            raise DesignRefusal(f"{path} cannot be read: {e}") from None
        held.add(read_spec_uid(path, text))
        add_spec(build, path, text, path)
    for sha in refs:
        try:
            listed = read_git_output(root, ("ls-tree", "-r", "-z", "--name-only", sha, "--", f"{memory_root}/builds/{slug}/spec"))
            names = [n for n in listed.decode("utf-8", "replace").split("\0") if n.endswith(".md")]
            blobs = read_blobs_at(root, [(sha, n) for n in names])
        except OSError as e:
            raise DesignRefusal(f"the ref {sha} cannot be read: {e}") from None
        for name in names:
            text, shown = blobs[(sha, name)], f"{sha[:8]}:{name}"
            if text is None:
                raise DesignRefusal(f"{shown} cannot be read as UTF-8 text")
            uid = read_spec_uid(name, text)
            if uid in held:
                continue
            held.add(uid)
            add_spec(slug, name, text, shown)
            design = parse_live_design(shown, text, slug)
            if design:
                designs.append(design)
    return graded, designs


AGREEMENT_PLANTS = ("interface", "scope", "tier", "ref", "clean")
#: the filename date of every spec and record a scratch build of this module holds
FIXTURE_DAY = "2026-11-02"


def run_scratch_git(root, *args):
    """One git call of a scratch repository, its output; a DesignRefusal naming the call git failed."""
    r = run_git(root, "-c", "user.name=t", "-c", "user.email=t@t.test", "-c", "commit.gpgsign=false", *args)
    if r.returncode:
        raise DesignRefusal(f"the fixture's git {args[0]} failed: {r.stderr.decode('utf-8', 'replace').strip()}")
    return r.stdout.decode("ascii", "replace").strip()


def write_scratch_commit(root, files, subject):
    """Write `files`, `{path: text}`, in the scratch repository `root` and commit them."""
    for rel, text in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_bytes(text.encode("utf-8"))
    run_scratch_git(root, "add", "-A")
    run_scratch_git(root, "commit", "-q", "--no-verify", "-m", subject)


def write_scratch_repo(top):
    """An empty repository at `top` on `main`, its path returned; a `top` holding anything is refused."""
    root = pathlib.Path(top)
    if root.exists() and (not root.is_dir() or any(root.iterdir())):
        raise DesignRefusal(f"{top} is not an empty directory, so no fixture is written there")
    root.mkdir(parents=True, exist_ok=True)
    run_scratch_git(root, "init", "-q", "--template=")
    run_scratch_git(root, "symbolic-ref", "HEAD", "refs/heads/main")
    run_scratch_git(root, "config", "core.autocrlf", "false")
    return root


def build_agreement_spec(uid, tier, writes, non_goal="Nothing else.", edges=("none",), design="", forks="none", head="",
                         status="SPECCED", goal="Text."):
    """One spec of the agreement fixture or the decompose fixture, `(path, text)`, conforming to check 12's numbered
    canon: `design` opens its Design section, `forks` is its Open questions and `head` one line under its status header."""
    day = FIXTURE_DAY
    body = {"Goal": goal, "Scope (IN)": "- **S1** — the unit. Observed by AC1.",
            "Non-goals (OUT)": f"- {non_goal}\n\n### Edges\n\n" + "\n".join(edges),
            "Design": design + "### Files touched (estimate)\n\n" + "\n".join(f"- `{w}`: S1" for w in writes),
            "Acceptance criteria": "- **AC1** — When `true` runs, it exits 0.\n  Red when: it exits 1.",
            "Open questions": forks, "Revision log": f"- rev-1 · {day} · initial draft."}
    head = (f"# {uid} — a unit of the fixture\n\n**Status:** {status} · rev-1 · {day} · node t · Tier-{tier} · "
            "base 0123abcd · streams tooling\n" + (f"\n{head}\n" if head else ""))
    parts = [f"\n## {n}. {title}\n\n{body.get(title, 'Text.')}\n" for n, title in enumerate(SPEC_SECTION_TAGS, 1)]
    return f"memory/builds/{uid.split('-')[1]}/spec/{day}-spec-{uid}.md", head + "".join(parts)


FX_REMOTE = "fx"   # the agreement fixture's scratch remote: a name no real remote is likely to carry


def write_agreement_fixture(top, plant):
    """`--agreement-fixture`: a scratch repository at `top` holding the build `tAgree` with one planted case of
    `AGREEMENT_PLANTS`, its conf setting the cutoffs check 12 needs, committed on `main`; the ref case's producer spec is
    only on `FX_REMOTE`'s tracking ref `other`, whose commit is returned, else HEAD. A `top` holding anything is refused."""
    root = write_scratch_repo(top)
    used = "`fixtureToken`" if plant in ("interface", "ref") else "`fixture_token`"
    producer = dict([build_agreement_spec(
        "TOOL-tAgree-1", 2, ["kits/kit-a/shared.py"],
        f"`kits/kit-a/a.py`: {'TOOL-tAgree-2' if plant == 'scope' else 'TOOL-tAgree-3'} writes it.",
        ["- **hands-off** `TOOL-tAgree-2` — `fixture_token`, the name it reads"])])
    specs = [("TOOL-tAgree-2", 2, ["kits/kit-a/use.py"], "Nothing else.",
              [f"- **consumes-from** `TOOL-tAgree-1` — {used}, the name it reads"]),
             ("TOOL-tAgree-3", 2, ["kits/kit-a/a.py"]),
             ("TOOL-tAgree-4", 1, ["kits/kit-a/one.py", "kits/kit-a/two.py"]),
             ("TOOL-tAgree-5", 2, ["kits/kit-a/five.py", "kits/kit-b/five.py"])]
    if plant == "tier":
        specs += [("TOOL-tAgree-6", 1, ["kits/kit-a/six.py", "kits/kit-b/six.py"]),
                  ("TOOL-tAgree-7", 1, ["kits/kit-a/kit.toml"]), ("TOOL-tAgree-8", 1, ["kits/declared.sh"])]
    if plant == "ref":
        specs.append(("TOOL-tOther-1", 2, ["kits/kit-a/shared.py"]))
    conf = ('MEMORY_ROOT=memory\nDISCIPLINES="tooling"\nFAMILIES="tooling:TOOL"\nSPEC_FORMAT_CUTOFF="2026-11-01"\n'
            'SPEC_EDGES_CUTOFF="2026-11-01"\nSPEC_AGREEMENT_CUTOFF="2026-11-01"\nTIER2_PATHS="kits/declared.sh"\n')
    files = {".memory-tree.conf": conf, "memory/HYGIENE.md": "# rules\n",
             "kits/kit-a/kit.toml": 'name = "kit-a"\n', "kits/kit-b/kit.toml": 'name = "kit-b"\n'}
    files.update(build_agreement_spec(*spec) for spec in specs)
    write_scratch_commit(root, files if plant == "ref" else {**files, **producer}, f"the {plant} plant")
    if plant == "ref":
        write_scratch_commit(root, producer, "the producer, on the ref alone")
        run_scratch_git(root, "update-ref", f"refs/remotes/{FX_REMOTE}/other", "HEAD")
        run_scratch_git(root, "reset", "-q", "--hard", "HEAD~1")
        return run_scratch_git(root, "rev-parse", f"refs/remotes/{FX_REMOTE}/other")
    return run_scratch_git(root, "rev-parse", "HEAD")


# TOOL-dIndexedDesign-8 — THE FEATURE LEVEL between a build and its units: a build's `feature-design` records, the
# interface check over them, and each resolved fork of a spec joined to its `fork` record as `design.forks` says.
FEATURE_TAG = re.compile(r"feature\.[a-z0-9][a-z0-9-]*")
INTERFACE_FIELD = re.compile(r"(\S.*?) · producer (\S+) · consumers (\S.*?) · contract (\S.*)")
#: An F-item's opener and its mark, the twins of check 12's and `plan_state`'s, held to one table by the
#: marker-contract harness and never imported (S7)
FORK_ITEM_OPEN = re.compile(r"(?:- \*\*(?=(?:FACT-QUESTION[^A-Za-z0-9]+)?F[0-9]+(?:\*\*| ))|### (?=(?:FACT-QUESTION[^A-Za-z0-9]+)?"
                            r"F[0-9]+(?:[^A-Za-z0-9]|$)))(?P<fact>FACT-QUESTION[^A-Za-z0-9]+)?(?P<id>F[0-9]+)")
FORK_MARK = re.compile(r"RESOLVED \((owner|agent), ([0-9]{4}-[0-9]{2}-[0-9]{2})(?:, delegated)?\)")
FORK_FIELDS = ("Fork", "Level", "Class", "Resolver", "Options", "Pick")
#: `design.forks`: each value's admitted fork classes per resolver, None for every class the kind's closed set holds in
#: `build_records.KINDS`, the one home of that set (TOOL-dIndexedDesign-46 S19)
FORK_ADMITS = {"agents-feature-rich-expandable": {"agent": None, "owner": None},
               "preference-forks-park": {"agent": ("fact", "goal"), "owner": None},
               "owner-decides-all": {"agent": (), "owner": None}}


def read_served_kind(text):
    """The kind word of a record's first `**Serves:**` line in its head, by `tree_lib`'s own pattern and head, as
    `read_bindings` picks that line; None where no line names a word."""
    for line in itertools.islice(unfenced(text), BIND_HEAD_LINES):
        m = BIND_RE.match(line)
        words = m["rest"].split("<!--", 1)[0].split() if m and m["key"] == "Serves" else []
        if words:
            return words[0]
    return None


def read_kind_records(root, kinds, slug=None):
    """`{build: {kind: [(path, unit ids, text), ...]}}` of every tracked record, of one build with `slug`, that
    `tree_lib.read_bindings` binds to one of `kinds`. One `git grep` names the candidates, so the whole tree costs the
    binding read of those alone. A candidate naming one of `kinds` and reading malformed is a DesignRefusal, a kind the
    reader does not admit yet included, so a record nobody can bind never reads as none (TOOL-dIndexedDesign-20 S8)."""
    from tree_lib import read_bindings   # noqa: E402  beside its one caller here
    conf = read_design_conf(root)
    memory_root = (conf.get("MEMORY_ROOT") or "memory").replace("\\", "/").strip("/")
    folder = f"{memory_root}/builds" + (f"/{slug}" if slug else "")
    hits = run_git(root, "grep", "-l", "-z", "-I", "-E", "-e", rf"\*\*Serves:\*\*[[:space:]]+({'|'.join(kinds)})", "--", folder)
    if hits.returncode not in (0, 1):
        raise DesignRefusal(f"git grep over {folder} failed: {hits.stderr.decode('utf-8', 'replace').strip()}")
    held = [p for p in hits.stdout.decode("utf-8", "replace").split("\0") if p]
    out = {}
    try:
        bound = read_bindings(str(root), held, dict(conf, MEMORY_ROOT=memory_root)) if held else {}
    except (OSError, ValueError, KeyError) as e:
        raise DesignRefusal(f"the records' Serves lines cannot be read: {type(e).__name__}: {e}") from None
    for path, rec in sorted(bound.items()):
        if rec["kind"] not in kinds and rec["state"] != "malformed":
            continue
        text = pathlib.Path(root, path).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
        kind = rec["kind"] or read_served_kind(text)
        if kind not in kinds:
            continue
        if rec["state"] != "bound":
            raise DesignRefusal(f"{path} is bound to no unit as a record of kind {kind}: {rec['why']}")
        out.setdefault(path.split("/builds/", 1)[1].split("/")[0], {}).setdefault(rec["kind"], []).append(
            (path, rec["ids"], text))
    return out


def read_record_lines(path, text, required, many=()):
    """`{field: [value, ...]}` of a record's unfenced `- **<Key>:** <value>` lines, the record factory's one field
    grammar; a DesignRefusal naming each of `required` that is absent, or is there twice and not among `many`."""
    from build_records import FIELD   # noqa: E402  the factory reads this module, so here and not at the top
    out = {}
    for line in unfenced(text):
        if m := FIELD.match(line):
            out.setdefault(m[1], []).append(m[2].strip())
    bad = [f"no **{f}:** line" for f in required if f not in out]
    bad += [f"{len(out[f])} **{f}:** lines, {' and '.join(out[f])}" for f in required if len(out.get(f, ())) > 1 and f not in many]
    if bad:
        raise DesignRefusal(f"{path} carries {'; '.join(bad)}")
    return out


#: A feature design's home in its build's record folders, `build/<date>-build-<unit id>-feature-<seg>.md`
FEATURE_HOME = re.compile(r"/build/[0-9]{4}-[0-9]{2}-[0-9]{2}-build-[^/]+-feature-[a-z0-9][a-z0-9-]*\.md$")


def parse_feature_design(text, path):
    """`(feature, {"path", "units", "interfaces": [(name, producer, consumers, contract)], "boundaries"})` of one feature
    design's text, the parser both bindings of `read_feature_designs` share (TOOL-dIndexedDesign-20 S1). The word `none`
    is an empty field. A field off its grammar, a field given twice and two interfaces of one name are each a
    DesignRefusal naming the record and the token."""
    fields = read_record_lines(path, text, ("Feature", "Units"))
    feature, units = fields["Feature"][0].strip("`"), re.split(r"[\s,]+", fields["Units"][0].replace("`", ""))
    if not FEATURE_TAG.fullmatch(feature):
        raise DesignRefusal(f"{path} names the feature {feature}, which is no `feature.<seg>` tag")
    strays, interfaces = [u for u in units if not UNIT_ID.fullmatch(u)], []
    for said in fields.get("Interface", []):
        if said == "none":
            continue
        m = INTERFACE_FIELD.fullmatch(said)
        if not m:
            raise DesignRefusal(f"{path}: the interface `{said}` is not `<name> · producer <unit id> · consumers "
                                "<unit id>[, <unit id>] · contract <token>`")
        consumers = [c.strip(" `") for c in m[3].split(",")]
        if m[1].strip("`") in [name for name, *_rest in interfaces]:
            raise DesignRefusal(f"{path} declares the interface `{m[1].strip('`')}` twice")
        interfaces.append((m[1].strip("`"), m[2].strip("`"), consumers, m[4].strip("`")))
        strays += [u for u in (m[2].strip("`"), *consumers) if not UNIT_ID.fullmatch(u)]
    if strays:
        raise DesignRefusal(f"{path} names {', '.join(strays)}, which is no unit id")
    return feature, {"path": path, "units": units, "interfaces": interfaces,
                     "boundaries": [b.strip("`") for b in fields.get("Boundary", []) if b != "none"]}


def read_kind_records_at(root, kind, slug, rev):
    """`[(path, None, text), ...]` of the records of build `slug` at `rev` whose first Serves line names `kind`: one
    `git ls-tree` of the build and one batch of blobs, over every record `tree_lib.record_paths` selects, so a misnamed
    one is among them. A failed git call is a DesignRefusal naming it."""
    memory_root = (read_design_conf(root).get("MEMORY_ROOT") or "memory").replace("\\", "/").strip("/")
    try:
        listed = read_git_output(root, ("ls-tree", "-r", "-z", "--name-only", rev, "--", f"{memory_root}/builds/{slug}/"))
        paths = record_paths([p for p in listed.decode("utf-8", "replace").split("\0") if p], memory_root)
        blobs = read_blobs_at(root, [(rev, p) for p in paths])
    except OSError as e:
        raise DesignRefusal(f"the records of {slug} at {rev[:8]} cannot be read: {e}") from None
    return [(path, None, text) for (_rev, path), text in sorted(blobs.items()) if text and read_served_kind(text) == kind]


def read_feature_designs(root, slug, rev=None, held=None):
    """THE ONE READER of a build's feature designs (S2): `{feature: parse_feature_design's dict}` over the records
    `read_bindings` binds `feature-design` in the working tree, `held` those records already read, or, with `rev`, over
    those `read_kind_records_at` selects at that commit (TOOL-dIndexedDesign-20 S1). A record off its home name and two
    records naming one feature are each a DesignRefusal at either binding, so the two hold one population."""
    out = {}
    if rev is not None:
        held = read_kind_records_at(root, "feature-design", slug, rev)
    elif held is None:
        held = read_kind_records(root, ("feature-design",), slug).get(slug, {}).get("feature-design", [])
    for path, _ids, text in held:
        if not FEATURE_HOME.search(path):
            raise DesignRefusal(f"{path}{f' at {rev[:8]}' if rev else ''} is a feature-design record not named "
                                "build/<date>-build-<unit id>-feature-<seg>.md")
        feature, design = parse_feature_design(text, path)
        if feature in out:
            raise DesignRefusal(f"{feature} is designed twice, by {out[feature]['path']} and by {path}")
        out[feature] = design
    return out


def read_unit_specs(root, slug, memory_root="memory", since=""):
    """`[(path, unit id, text), ...]` of a build's tracked specs, those whose filename date is on or after `since`
    where it is given, whatever their status; one that cannot be read is a DesignRefusal naming it."""
    place, out = build_spec_path_re(memory_root), []
    for path in read_tracked_builds(root, memory_root):
        date = SPEC_FILE_DATE.search(path)
        if not (path.startswith(f"{memory_root}/builds/{slug}/") and place.match(path) and path.endswith(".md")) or (
                since and not (date and date[1] >= since)):
            continue
        try:
            text = pathlib.Path(root, path).read_bytes().decode("utf-8").replace("\r\n", "\n")
        except FileNotFoundError:
            continue   # tracked and deleted in the working tree: no spec to grade
        except (OSError, UnicodeDecodeError) as e:
            raise DesignRefusal(f"{path} cannot be read: {e}") from None
        out.append((path, read_spec_uid(path, text), text))
    return out


def read_roster_units(root, slug, specs, memory_root="memory"):
    """The build's planned units: the ids of its README's authored `roster:units` region, or, where that region is
    absent or names none, the units of its `specs`, the roster doc.build-method#m2-the-spec-set-decompose-detect-classify-act
    detects."""
    from gen_build_index import PLAN_CLOSE, PLAN_OPEN   # noqa: E402  the region's one spelling
    from tree_lib import RegionError, derive_roster_params, extract_roster_ids, read_region   # noqa: E402
    try:
        body = read_region(pathlib.Path(root, memory_root, "builds", slug, "README.md").read_bytes().decode("utf-8"),
                           PLAN_OPEN, PLAN_CLOSE)
        ids = {uid for uid, _slug in extract_roster_ids("\n".join(body), derive_roster_params(root)[1])}
    except (OSError, ValueError, RegionError):
        ids = set()
    return ids or {uid for _path, uid, _text in specs}


def read_interface_rows(text):
    """`[(row, counterpart), ...]` of the `### Interfaces` table of a spec's Design section, the header and
    its rule line left out; a row off its four cells is none here, the spec-token checker's finding."""
    out, inside = [], False
    for _n, line in unfenced_lines(read_spec_section(text, "section.design") or ""):
        if line is None or line.startswith("### "):
            inside = line is not None and line.split() == ["###", "Interfaces"]
        elif inside and line.startswith("|"):
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().removeprefix("|").removesuffix("|"))]
            if len(cells) == 4 and cells[1] in ("takes", "produces"):
                out.append((line.strip(), cells[3].strip("`")))
    return out


def scan_boundary_words(root, writes, bounds):
    """`(outside, ungraded)` of one unit's write words `writes` against its features' boundaries `bounds`, each a path
    with no trailing slash. A word is graded where `check_meet_path` reads a path in it and it holds a `/`, names a file
    of the tree, or ends in an extension of `ROOT_FILE_EXTENSIONS`, so a root file nobody has written yet is graded and a
    policy key such as `design.forks` is not. `ungraded` holds each other dotted word with no `/`, which no reading of
    the word alone can tell from a key: a planned root file of another extension, `.gitattributes` say, is one."""
    outside, ungraded = [], []
    for w in filter(check_meet_path, writes):
        if "/" not in w and os.path.splitext(w)[1] not in ROOT_FILE_EXTENSIONS and not pathlib.Path(root, w).is_file():
            ungraded.append(w)
        elif not any(w.rstrip("/") == b or w.startswith(b + "/") for b in bounds):   # inside one, never merely meeting it
            outside.append(w)
    return outside, ungraded


def check_feature_designs(root, slug, held=None, ungraded=None):
    """THE INTERFACE SCHEMA CHECK of one build (S5): `[(check, path, detail)]`, [] for a build with no `feature-design`
    record. `unit`: a design's unit off the roster. `undesigned`: a spec's `implements=feature.<seg>` no record designs.
    `membership`: a design's unit whose spec does not implement the feature. `party`: an interface's producer or consumer
    that is no unit of the feature. `edge`: a `**hands-off**` bullet or an Interfaces row between two units of one feature
    that backticks no name or contract their feature declares. `boundary`: a declared write path no boundary of the unit's
    features holds, where one declares any, a directory wider than the boundary included and a root file nobody has
    written yet, where its extension says it is a file (`scan_boundary_words`). `held` is `read_feature_designs`' own,
    and `ungraded`, a list, takes `(unit, word)` of each word the boundary could not grade, which the CLI's population
    line prints beside what else this does not check."""
    designs = read_feature_designs(root, slug, held=held)
    if not designs:
        return []
    memory_root = (read_design_conf(root).get("MEMORY_ROOT") or "memory").replace("\\", "/").strip("/")
    specs = read_unit_specs(root, slug, memory_root)
    roster, out = read_roster_units(root, slug, specs, memory_root), []
    said = {uid: {e["target"] for e in read_spec_edge_lines(text, path) if e["type"] == "implements" and e["form"] == "tag"}
            if "**Edges:**" in text else set() for path, uid, text in specs}
    for feature, d in designs.items():
        out += [("unit", d["path"], f"{feature} names {uid}, which is not on the roster of {slug}")
                for uid in d["units"] if uid not in roster]
        out += [("party", d["path"], f"{feature}'s interface `{name}` names {uid}, which is none of its units")
                for name, producer, consumers, _contract in d["interfaces"]
                for uid in (producer, *consumers) if uid not in d["units"]]
    for path, uid, text in specs:
        mine = [f for f, d in designs.items() if uid in d["units"]]
        out += [("undesigned", path, f"{uid} implements={f}, which no feature-design record of {slug} designs")
                for f in sorted(said[uid]) if f not in designs]
        out += [("membership", path, f"{designs[f]['path']} lists {uid}, whose spec declares no `implements={f}`")
                for f in mine if f not in said[uid]]
        handed = [(target, "the bullet", " ".join(bullet.split())) for target, bullet in read_spec_edges(text, "hands-off")]
        handed += [(other, "the Interfaces row", row) for row, other in read_interface_rows(text)]
        for target, what, line in handed:
            shared = [f for f in mine if target != uid and target in designs[f]["units"]]
            named = [t for t in TICKED.findall(line) if t != target]
            if shared and not {t for f in shared for name, _p, _c, contract in designs[f]["interfaces"]
                               for t in (name, contract)} & set(named):
                out.append(("edge", path, f"{what} `{line.replace('`', '')[:160]}` between {uid} and {target} names "
                            f"{', '.join(f'`{t}`' for t in named) or 'nothing in backticks'}, no interface of {', '.join(shared)}"))
        bounds = [b.rstrip("/") for f in mine for b in designs[f]["boundaries"]]
        outside, unread = scan_boundary_words(root, read_spec_writes(text) or () if bounds else (), bounds)
        out += [("boundary", path, f"{uid} writes `{w}`, outside every boundary of {', '.join(mine)}") for w in outside]
        if ungraded is not None:
            ungraded += [(uid, w) for w in unread]
    return out


def read_unquoted(said):
    """`said` with its code spans and double-quoted spans taken out and each whitespace run folded to one space, as the
    two awk readers of a fork read its span, so a mark or a record quoted as an example is none."""
    return re.sub(r"\s+", " ", re.sub(r'"[^"]*"', "", re.sub(r"`[^`]*`", "", said)))


def read_span_record(said):
    """The fork record an F-item's unquoted span carries, `{"options", "pick", "admitted-by", "fault"}`, or None: the
    last `options: ` before the first ` · pick: ` opens it. `fault` is `out` for a pick off its options, `first` for one
    that is not the first ranked, `tag` for a principle tag of another shape, else empty."""
    head, _pick, rest = said.partition(" · pick: ")
    _prose, opened, options = head.rpartition("options: ")
    pick, closed, tail = rest.partition(" · admitted-by: ")
    ranked, tag = options.split(" > "), tail.split(" ")[0]
    if not (opened and closed and pick and tag) or " · " in options or " > " in pick or "" in ranked:
        return None
    fault = ("out" if pick not in ranked else "first" if pick != ranked[0]
             else "" if re.fullmatch(r"principle\.[a-z0-9][a-z0-9-]*", tag) else "tag")
    return {"options": ranked, "pick": pick, "admitted-by": tag, "fault": fault}


def read_fork_items(text):
    """THE F-ITEM READER (S7), over the body of `section.open-questions`: one dict per F-item, `id` its `F<n>`, `fact`
    whether it is a FACT-QUESTION, `marks` each `(resolver, date)` of the documented mark in its span, the first one
    deciding, and `record` its span's `read_span_record`. An F-item spans every line to the next opener. A bullet or a
    sub-head no F-item holds, and a section with neither an item nor a `none` form, is one more dict whose `id` is None
    and whose `marks` is empty, so a section that is not F-item shaped never reads as resolved; [] is a `none` form.

    WHAT THIS DOES NOT CHECK: a fork written as a plain bullet inside another F-item's span, or whether the principle tag
    is one the registry holds. A fenced line is none, as check 12 reads it."""
    spans, loose = [], []
    for _n, line in unfenced_lines(read_spec_section(text.replace("\r", ""), "section.open-questions") or ""):
        if line is None or not line.strip():
            continue
        if m := FORK_ITEM_OPEN.match(line):
            spans.append((m["id"], bool(m["fact"]), [line]))
        elif spans:
            spans[-1][2].append(line)
        else:
            loose.append(line)
    listed = [line for line in loose if re.match(r"(?:[-*]|###)\s", line if spans else line.strip())]
    said_none = bool(loose) and loose[0].strip().lower().startswith(("none", "n/a"))
    out = [{"id": None, "fact": False, "marks": [], "record": None}] if listed or not (spans or said_none) else []
    for fid, fact, lines in spans:
        said = read_unquoted(" ".join(lines))
        out.append({"id": fid, "fact": fact, "marks": FORK_MARK.findall(said), "record": read_span_record(said)})
    return out


def read_fork_cutoff(root):
    """`SPEC_FORK_RECORD_CUTOFF`, blank for off; a DesignRefusal for a value that is no ISO date."""
    cutoff = str(read_design_conf(root).get("SPEC_FORK_RECORD_CUTOFF") or "").strip()
    if cutoff and not check_iso_date(cutoff):
        raise DesignRefusal(f"SPEC_FORK_RECORD_CUTOFF is {cutoff}, no ISO date")
    return cutoff


def check_fork_records(root, slug, forks, held=None):
    """THE FORK JOIN of one build (S8): `[("fork", path, detail)]` over its specs dated on or after
    `SPEC_FORK_RECORD_CUTOFF`, [] while that key is blank, `held` the build's `fork` records already read. A resolved
    F-item owes a record of its unit and `F<n>` whose `Resolver` is its mark's, whose `Options` and `Pick` equal those of
    the record in its span, whose `Pick` is one of its `Options`, and whose `Class` the value `forks` of `design.forks`
    admits for that mark; a record owes a resolved F-item. `Level`, `Class` and `Resolver` each hold a value of the kind's
    closed set, and `Class` reads `fact` exactly where the F-item carries `FACT-QUESTION` (TOOL-dIndexedDesign-38 S29). A record is keyed by its Serves unit and its `Fork` field, never by its file's `<n>`, which is unique
    within the build (TOOL-dIndexedDesign-42): each absent record is named at the next number free on disk, tracked or not,
    counted on from finding to finding, and none is written. A record of a spec before the key is passed over. What it does
    not check is the CLI's population line."""
    cutoff = read_fork_cutoff(root)
    if not cutoff:
        return []
    if forks not in FORK_ADMITS:
        raise DesignRefusal(f"design.forks reads {forks}, which is none of {', '.join(FORK_ADMITS)}")
    memory_root = (read_design_conf(root).get("MEMORY_ROOT") or "memory").replace("\\", "/").strip("/")
    if held is None:
        held = read_kind_records(root, ("fork",), slug).get(slug, {}).get("fork", [])
    from build_records import KINDS, derive_next_record_number, render_record_name   # noqa: E402  read here, since it imports this
    numbers = itertools.count(derive_next_record_number(root, slug, "fork"))
    records, out = {}, []
    for path, ids, text in held:
        said = {f: v[0] for f, v in read_record_lines(path, text, FORK_FIELDS).items()}
        if len(ids) != 1:
            raise DesignRefusal(f"{path} serves {', '.join(ids)}, and a fork record serves the one unit whose fork it is")
        if (ids[0], said["Fork"]) in records:
            out.append(("fork", path, f"{ids[0]} {said['Fork']} has two records, this one and {records[ids[0], said['Fork']][0]}"))
            continue
        records[ids[0], said["Fork"]] = path, said
    known = {uid for _path, uid, _text in read_unit_specs(root, slug, memory_root)}
    for spec, uid, text in read_unit_specs(root, slug, memory_root, cutoff):
        items = {i["id"]: i for i in read_fork_items(text) if i["id"]}
        for fid, item in items.items():
            path, said = records.pop((uid, fid), (None, None))
            resolver, date = item["marks"][0] if item["marks"] else (None, None)
            if path is None:
                if resolver:
                    out.append(("fork", spec, f"{uid} {fid} carries an {resolver} mark of {date} and no fork record: write "
                                f"{memory_root}/builds/{slug}/build/{render_record_name(date, uid, 'fork', next(numbers))}, bound "
                                f"`fork {uid}`, with `Fork: {fid}`"))
                continue
            if resolver is None:
                out.append(("fork", path, f"{uid} {fid} is recorded as resolved, and {spec} carries no mark in its span"))
                continue
            strays = {field: allowed for field, allowed in KINDS["fork"]["closed"] if said[field] not in allowed}
            out += [("fork", path, f"{uid} {fid} reads {field} {said[field]}, which is none of {', '.join(allowed)}")
                    for field, allowed in strays.items()]
            if "Resolver" not in strays and said["Resolver"] != resolver:
                out.append(("fork", path, f"{uid} {fid} reads Resolver {said['Resolver']}, and its mark in {spec} is an "
                            f"{resolver} mark"))
            if said["Pick"] not in said["Options"].split(" > "):
                out.append(("fork", path, f"{uid} {fid} reads Pick {said['Pick']}, which is none of its Options, {said['Options']}"))
            for field, own, theirs in (("Options", [read_unquoted(o).strip() for o in said["Options"].split(" > ")], "options"),
                                       ("Pick", read_unquoted(said["Pick"]).strip(), "pick")):
                if item["record"] and own != item["record"][theirs]:
                    shown = " > ".join(item["record"][theirs]) if theirs == "options" else item["record"][theirs]
                    out.append(("fork", path, f"{uid} {fid} reads {field} {said[field]}, and its span in {spec} reads "
                                f"{theirs}: {shown}"))
            if "Class" in strays:
                continue
            if item["fact"] != (said["Class"] == "fact"):
                out.append(("fork", path, f"{uid} {fid} is recorded as a {said['Class']} fork, and its item in {spec} "
                            f"carries {'the' if item['fact'] else 'no'} FACT-QUESTION prefix: a fork a probe decides is a fact, "
                            "and no other is"))
            admitted = FORK_ADMITS[forks][resolver]
            if admitted is not None and said["Class"] not in admitted:
                out.append(("fork", path, f"{uid} {fid} is a {said['Class']} fork under an {resolver} mark, which design.forks "
                            f"{forks} does not admit: the owner marks it, or it is parked and stays open"))
        for key in [k for k in records if k[0] == uid]:
            out.append(("fork", records.pop(key)[0], f"{uid} {key[1]} has a record, and {spec} holds no such F-item"))
    out += [("fork", path, f"{uid} {fid} has a record, and no spec of {slug} defines {uid}")
            for (uid, fid), (path, _said) in records.items() if uid not in known]
    return out


# TOOL-dIndexedDesign-20 — RE-ENTRY: the interfaces of a build's feature designs compared between two commits, the level
# each feature re-enters at under `design.reentry`, and a design input pinned at a commit with its route.
#: A change's class by the interface field it touches and its operation, THE ONE DIRECTION TABLE (S2)
INTERFACE_CLASSES = {("interface", "added"): "additive", ("interface", "removed"): "breaking",
                     ("producer", "changed"): "breaking", ("contract", "changed"): "breaking",
                     ("consumers", "added"): "additive", ("consumers", "removed"): "breaking"}
#: The two values of `design.reentry` a caller judges and passes as `--flag`; the diff derives the other two (S3)
REENTRY_FLAGS = ("review-cross-unit-flaw", "planner-or-owner-flag")
#: Each re-entry level's route, the outcomes and routes of the loop's `item.design.reentry` row
REENTRY_ROUTES = {"unit": "item.design.unit-spec", "feature": "item.design.decompose"}


class InterfaceChange(NamedTuple):
    """One change of a declared interface: its name, the field and the operation, the class `INTERFACE_CLASSES` gives,
    the units it touches by that table, and those it affects, a breaking change's base units among them."""
    element: str
    field: str
    op: str
    kind: str
    touches: tuple
    affects: tuple


def derive_interface_changes(base, head):
    """THE INTERFACE DIFF (S2): `{feature: [InterfaceChange, ...]}` over two answers of `read_feature_designs`, a feature
    of either side named once and an unchanged one holding []. Interfaces are joined by name, so a rename reads as one
    removed and one added. `Units` and `Boundary` are never classified."""
    out = {}
    for feature in sorted({*base, *head}):
        old, new = ({name: (producer, consumers, contract) for name, producer, consumers, contract in
                     side.get(feature, {}).get("interfaces", ())} for side in (base, head))
        changes = out[feature] = []
        for name in sorted({*old, *new}):
            was, now = old.get(name), new.get(name)
            found = []
            if was is None or now is None:
                held = was or now
                found.append(("interface", "added" if was is None else "removed", [held[0], *held[1]]))
            else:
                if was[0] != now[0]:
                    found.append(("producer", "changed", [was[0], now[0]]))
                if was[2] != now[2]:
                    found.append(("contract", "changed", [*(was[0], *was[1]), *(now[0], *now[1])]))
                found += [("consumers", op, units) for op, units in (("added", [u for u in now[1] if u not in was[1]]),
                                                                    ("removed", [u for u in was[1] if u not in now[1]])) if units]
            for field, op, units in found:
                kind = INTERFACE_CLASSES[field, op]
                named = [was[0], *was[1]] if kind == "breaking" else []
                changes.append(InterfaceChange(name, field, op, kind, tuple(dict.fromkeys(units)),
                                               tuple(dict.fromkeys([*units, *named]))))
    return out


def derive_reentry_level(changes, values, flags=()):
    """THE TRIGGER TABLE (S3): `(level, triggers)` of one feature, `triggers` the members of `values`, `design.reentry`'s
    set, that hold over its `changes` and the caller's `flags`, and `level` `feature` where any does, else `unit`. A value
    the table lacks is a DesignRefusal, never one that does not hold."""
    holds = {"interface-change": any(c.kind == "breaking" for c in changes),
             "two-plus-units": len({u for c in changes for u in c.touches}) > 1, **{f: f in flags for f in REENTRY_FLAGS}}
    if unknown := [v for v in values if v not in holds]:
        raise DesignRefusal(f"design.reentry reads {', '.join(unknown)}, which is none of {', '.join(holds)}")
    triggers = [v for v in values if holds[v]]
    return "feature" if triggers else "unit", triggers


def resolve_commit(root, rev):
    """The 40-hex commit `rev` names in the repository at `root`; a DesignRefusal where it names none."""
    r = run_git(root, "rev-parse", "--verify", "--quiet", f"{rev}^{{commit}}") if not rev.startswith("-") else None
    if r is None or r.returncode:
        raise DesignRefusal(f"{rev or 'an empty revision'} names no commit of this repository")
    return r.stdout.decode("ascii", "replace").strip()


def write_reentry_record(root, slug, feature, sides, shas, changes, said):
    """The diff record of one changed feature (S4), its repo-relative path returned, serving every unit the feature
    declares in `sides`, its answers at base and at head. `said` is `(affected, level, triggers)` as printed."""
    units = list(dict.fromkeys(u for side in reversed(sides) for u in side.get(feature, {}).get("units", ())))
    affected, level, triggers = said
    fields = [("Feature", feature), ("Base", shas[0][:8]), ("Head", shas[1][:8]),
              *(("Change", f"{c.element} · {c.field} {c.op} · {c.kind}") for c in changes),
              ("Affected", " ".join(affected)), ("Triggers", " ".join(triggers) or "none"), ("Level", level),
              ("Route", REENTRY_ROUTES[level])]
    return write_typed_record(root, slug, units, "diff", feature, fields)


#: The loop item whose row holds the design input's kinds and their routes, the one list of them (S6)
INPUT_ITEM = "item.design.input"


def read_input_kinds(root):
    """`{kind: route}` of a design input (S6), the outcomes and routes of the `INPUT_ITEM` row of the loop kit's
    definition as `root` holds it, found beside this kit's own place there. No loop kit, a definition that does not parse
    and no such row are each a DesignRefusal."""
    import tomllib   # noqa: E402  its one reader here
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    try:
        path = resolve_kit_dir("loop", "loop.toml", pathlib.Path(root, kit_rel())) / "loop.toml"
        rows = [r for r in tomllib.loads(path.read_text(encoding="utf-8")).get("item") or () if r.get("tag") == INPUT_ITEM]
        return {kind: rows[0]["routes"][kind] for kind in rows[0]["outcomes"]}
    except (LookupError, OSError, ValueError, AttributeError, TypeError) as e:
        raise DesignRefusal(f"the loop kit's {INPUT_ITEM} row, which names the input kinds, was not read: "
                            f"{type(e).__name__}: {e}") from None


DECOMPOSE_PLANTS = ("feature", "unknown-unit", "undesigned", "unclaimed-unit", "foreign-party", "undeclared-interface",
                    "undeclared-interface-row", "boundary", "boundary-wide", "boundary-root", "boundary-key", "fork-unrecorded",
                    "fork-recorded", "fork-resolver", "fork-pick", "fork-pick-foreign", "fork-stray", "fork-two-units", "fork-class-unlisted",
                    "fork-fact-unmarked", "fork-question-unfact", "fork-classes", "fork-classes-park", "fork-classes-held",
                    "fork-classes-owner", "reentry-additive", "reentry-consumer", "reentry-breaking", "reentry-held", "input",
                    "inventory", "inventory-missing", "inventory-unbuilt", "inventory-amender", "inventory-of")
#: The `design.forks` value a plant's own policy file sets; every other plant holds none, so the catalogue default answers
DECOMPOSE_FORKS = {"fork-classes-park": "preference-forks-park", "fork-classes-held": "owner-decides-all",
                   "fork-classes-owner": "owner-decides-all"}


def build_feature_record(units, *interfaces, bound="tools/fix/"):
    """`{path: text}` of the fixture build's `feature.record-door` design: its `units`, one string, its `interfaces`,
    `(name, producer, consumers, contract)` each, and its `bound`."""
    rows = "".join(f"- **Interface:** {name} · producer {producer} · consumers {consumers} · contract `{contract}`\n"
                   for name, producer, consumers, contract in interfaces)
    return {f"memory/builds/tFix/build/{FIXTURE_DAY}-build-TOOL-tFix-1-feature-record-door.md":
            f"# Feature design — feature.record-door\n\n**Serves:** feature-design {units}\n**Caused-by:** TOOL-tFix-1\n\n"
            f"- **Feature:** feature.record-door\n- **Units:** {units}\n{rows}- **Boundary:** {bound}\n"}


def write_reentry_fixture(root, files, plant):
    """The two commits of a re-entry, input or inventory plant (TOOL-dIndexedDesign-20 S11), HEAD's returned: `files`, the
    clean decompose build, with the plant's base state, then its head state over it. `tFix`'s first three units read CLOSED
    at the base of an inventory plant, save the third in `inventory-unbuilt`; the head adds a fourth, the amender, and the
    record; `inventory-of` also holds the build `tOld`, whose one unit goes from CLOSED to WONTDO."""
    one, two, three, four = (f"TOOL-tFix-{n}" for n in (1, 2, 3, 4))
    head = {}
    door, close = ("record door", one, two, "open_record"), ("close record", one, two, "close_record")
    if plant in ("reentry-additive", "reentry-held"):
        files, head = files | build_feature_record(f"{one} {two}", door), build_feature_record(f"{one} {two}", door, close)
    elif plant == "reentry-consumer":
        units = f"{one} {two} {three}"
        files, head = files | build_feature_record(units, door), build_feature_record(units, (*door[:2], f"{two}, {three}", door[3]))
    elif plant == "reentry-breaking":
        files |= build_feature_record(f"{one} {two}", door, close, ("record list", one, f"{one}, {two}", "list_records"))
        head = build_feature_record(f"{one} {two}", (*door[:3], "open_record_at"), ("record list", one, two, "list_records"))
    if plant == "reentry-held":
        files[".governance/policy.toml"] = '[design]\nreentry = ["two-plus-units"]\n'
    if plant == "input":
        home, anchor = "loop", "loop.toml"   # in parts: the install-prefix ban reads a kit path
        files[f"{kit_rel().rpartition('/')[0]}/{home}/{anchor}".strip("/")] = (
            f'[[item]]\ntag = "{INPUT_ITEM}"\noutcomes = ["amendment", "plan-revision"]\n'
            'routes = { amendment = "item.design.reentry", plan-revision = "item.design.inventory" }\n')
        head = {"memory/builds/tFix/prompts/amendment.md": "# An amendment\n\nThe door also closes a record.\n"}
    old = "TOOL-tOld-1"
    if plant.startswith("inventory"):
        files.update(build_agreement_spec(uid, 2, [f"docs/{uid}.md"], status="OPEN" if uid == three and plant == "inventory-unbuilt"
                                          else "CLOSED") for uid in (one, two, three))
        head = dict([build_agreement_spec(four, 2, ["docs/four.md"], goal="Changes a built unit." if plant == "inventory-amender"
                                          else f"Changes what `{two}` built.")])
        if plant == "inventory-of":
            files.update([build_agreement_spec(old, 2, ["docs/old.md"], status="CLOSED")])
            head.update([build_agreement_spec(old, 2, ["docs/old.md"], status="WONTDO")])
    write_scratch_commit(root, files, f"the {plant} plant, its base")
    if plant.startswith("inventory"):
        base = run_scratch_git(root, "rev-parse", "HEAD")[:8]
        ruled = [(one, "kept", "its door stands"), (two, f"amended {four}", "its call takes the new door"),
                 (three, "retired", "nothing reads it")][:2 if plant == "inventory-missing" else 3]
        of = "".join(f"- **Of:** {slug} @ {base}\n" for slug in ("tFix", "tOld")[:2 if plant == "inventory-of" else 1])
        head[f"memory/builds/tFix/build/{FIXTURE_DAY}-build-{one}-inventory-1.md"] = (
            f"# {one} inventory 1 — the built units under the revised plan\n\n**Serves:** inventory {one} {two} {three}\n"
            f"**Caused-by:** {one}\n\n- **Input:** memory/builds/tFix/README.md@{base}\n{of}"
            + "".join(f"- **Verdict:** {uid} · {verdict} · {reason}\n" for uid, verdict, reason in ruled))
    write_scratch_commit(root, head, f"the {plant} plant, its head")
    return run_scratch_git(root, "rev-parse", "HEAD")


def write_decompose_fixture(top, plant):
    """`--decompose-fixture`: a scratch repository at `top` holding the build `tFix`, its feature `feature.record-door`
    and one planted case of `DECOMPOSE_PLANTS`, committed on `main`, HEAD's commit returned. `feature` is the clean case,
    `boundary-root` a unit writing a root file no commit holds, `boundary-key` one whose write word is a policy key,
    `fork-recorded` the clean twin of the three fork faults, and each `fork-classes` case one preference and one fact fork,
    both recorded, under agent marks, or the owner's in `fork-classes-owner`, and the value `DECOMPOSE_FORKS` plants.
    `fork-two-units` records an F1 of two units, each ranking its options its own way, and `fork-unrecorded` records the
    third unit's F1 alone, leaving three forks of the first two without a record; every fork file is numbered within the
    build. An item whose record's class is `fact` carries the FACT-QUESTION prefix, but in `fork-fact-unmarked`, and in
    `fork-question-unfact` beside a `preference` record; `fork-class-unlisted` records a class outside the three, and
    `fork-pick-foreign` a pick that is none of its own options. A re-entry, input or inventory case takes its two commits from `write_reentry_fixture`."""
    from build_records import render_record_name   # noqa: E402  the factory reads this module, so here and not at the top
    root, resolver = write_scratch_repo(top), "owner" if plant == "fork-classes-owner" else "agent"
    one, two, three = (f"TOOL-tFix-{n}" for n in (1, 2, 3))
    mark = f"RESOLVED ({resolver}, {FIXTURE_DAY}" + (", delegated)" if resolver == "agent" else ")")
    fact = {"F1": "fact"}
    held = {one: {"F1": "preference", "F2": "fact"} if plant.startswith("fork-classes") else fact} if plant.startswith("fork-") else {}
    held = {"fork-two-units": {one: fact, two: fact}, "fork-unrecorded": {three: fact},
            "fork-class-unlisted": {one: {"F1": "preferences"}}, "fork-question-unfact": {one: {"F1": "preference"}}}.get(plant, held)
    asks = {(uid, fid) for uid, own in held.items() for fid, kind in own.items() if (kind == "fact" or plant ==
            "fork-question-unfact") and plant != "fork-fact-unmarked"}   # the items a probe decides
    asked = {one: ("F1", "F2"), two: ("F1",), three: ("F1",)} if plant == "fork-unrecorded" else held
    ranked = {one: "(a) > (b)", two: "(b) > (a)", three: "(a) > (b)"}
    forks = {uid: "\n".join(f"- **{'FACT-QUESTION · ' if (uid, fid) in asks else ''}{fid} — which door does {fid} open?** Options: (a) one door; (b) two. {mark}: "
                            f"{ranked[uid][:3]}.\n  options: {ranked[uid]} · pick: {ranked[uid][:3]} · admitted-by: principle.p18"
                            for fid in asked.get(uid, ())) or "none" for uid in ranked}
    door, use = "**Edges:** implements=feature.record-door", {"boundary": "tools/other/use.py",
                                                               "boundary-root": "NEWFILE.md", "boundary-key": "design.forks",
                                                               "boundary-wide": "tools/fix/"}.get(plant, "tools/fix/use.py")
    taken = "close_record" if plant == "undeclared-interface-row" else "open_record"
    handed = "close_record" if plant == "undeclared-interface" else "open_record"
    specs = [build_agreement_spec(one, 2, ["tools/fix/door.py"], edges=[f"- **hands-off** `{two}` — `{handed}`, the door it calls"],
                                  forks=forks[one], head=door),
             build_agreement_spec(two, 2, [use], edges=[f"- **consumes-from** `{one}` — `{taken}`, the door it calls"], head=door,
                                  design="### Interfaces\n\n| Interface | Direction | Spelling | Counterpart |\n|---|---|---|---|\n"
                                         f"| the door | takes | `{taken}` | `{one}` |\n\n", forks=forks[two]),
             build_agreement_spec(three, 2, ["docs/three.md"], forks=forks[three],
                                  head="**Edges:** implements=feature.ghost" if plant == "undesigned" else "")]
    units = f"{one} {two}" + {"unknown-unit": " TOOL-tFix-9", "unclaimed-unit": f" {three}"}.get(plant, "")
    consumers = f"{two}, {three}" if plant == "foreign-party" else two
    bound = "tools/fix/door.py\n- **Boundary:** tools/fix/use.py" if plant == "boundary-wide" else "tools/fix/"
    files = {".memory-tree.conf": 'MEMORY_ROOT=memory\nDISCIPLINES="tooling"\nFAMILIES="tooling:TOOL"\n'
             'SPEC_FORMAT_CUTOFF="2026-11-01"\nSPEC_EDGES_CUTOFF="2026-11-01"\nFORK_ITEM_CUTOFF="2026-11-01"\n'
             'SPEC_FORK_RECORD_CUTOFF="2026-11-01"\n',
             "memory/HYGIENE.md": "# rules\n",
             "memory/builds/tFix/README.md": "---\nslug: tFix\n---\n\n# tFix\n\n<!-- roster:units -->\n\n| # | Unit |\n|---|---|\n"
             + "".join(f"| {n} | `{u}` |\n" for n, u in enumerate((one, two, three), 1)) + "\n<!-- /roster:units -->\n",
             **build_feature_record(units, ("record door", one, consumers, "open_record"), bound=bound), **dict(specs)}
    for n, (uid, fid, kind) in enumerate(((u, f, k) for u, own in held.items() for f, k in own.items()), 1):
        files["memory/builds/tFix/build/" + render_record_name(FIXTURE_DAY, uid, "fork", n)] = (
            f"# {uid} fork {n} — which door {fid} opens\n\n**Serves:** fork {uid}\n**Caused-by:** {uid}\n\n"
            f"- **Fork:** {'F7' if plant == 'fork-stray' else fid}\n"
            f"- **Level:** unit\n- **Class:** {kind}\n- **Resolver:** {'owner' if plant == 'fork-resolver' else resolver}\n"
            f"- **Options:** {ranked[uid]}\n- **Pick:** { {'fork-pick': '(b)', 'fork-pick-foreign': '(c)'}.get(plant, ranked[uid][:3])}\n")
    if plant in DECOMPOSE_FORKS:
        files[".governance/policy.toml"] = f'[design]\nforks = "{DECOMPOSE_FORKS[plant]}"\n'
    if plant.startswith(("reentry-", "input", "inventory")):
        return write_reentry_fixture(root, files, plant)
    write_scratch_commit(root, files, f"the {plant} plant")
    return run_scratch_git(root, "rev-parse", "HEAD")


#: Each fixture flag of the CLI: what it is called, its writer and the plants it takes
FIXTURE_WRITERS = {"--agreement-fixture": ("agreement", write_agreement_fixture, AGREEMENT_PLANTS),
                   "--decompose-fixture": ("decompose", write_decompose_fixture, DECOMPOSE_PLANTS)}


def resolve_revision_paths(paths, memory_root="memory"):
    """`(paths, pathspec)`: `paths` de-duplicated as POSIX strings, and the ONE glob pathspec both revision
    readers log over, `:(glob)<memory_root>/builds/*/spec/**/*-spec-*.md` (TOOL-dLightToll-1). A path the
    pathspec cannot match is a `DesignRefusal` naming it, since it would read as no revisions."""
    paths = list(dict.fromkeys(str(p).replace("\\", "/") for p in paths))
    memory_root = str(memory_root).replace("\\", "/").rstrip("/")
    pathspec = f":(glob){memory_root}/builds/*/spec/**/*-spec-*.md"
    inside = build_spec_file_re(memory_root)    # the predicate `scan_chain_specs` selects by (TOOL-dTrueNorth-26 S5)
    outside = [p for p in paths if not inside.fullmatch(p)]
    if outside:
        raise DesignRefusal(f"{outside[0]} is outside the revision log's pathspec {pathspec}, so its revisions "
                            "would read as none" + (f", and {len(outside) - 1} more" if len(outside) > 1 else ""))
    return paths, pathspec


def read_spec_revisions(root, paths, memory_root="memory"):
    """`{path: [(sha, before, after)]}`, oldest first, for every path of `paths` (S10, S12): one entry per
    non-merge commit that changed it, `before` its text at that commit's first parent, None at its
    creation, and `after` its text at the commit, None at its deletion.

    TWO GIT SPAWNS whatever the revision count AND whatever the path count: ONE `git log --full-history
    --no-merges --no-renames --date-order --reverse` at HEAD over ONE glob pathspec,
    `:(glob)<memory_root>/builds/*/spec/**/*-spec-*.md`, filtered to `paths` here, never the paths on
    argv (TOOL-dTrueNorth-20 S18), since a few hundred chain specs on one command line raise
    [WinError 206]; and one `git cat-file --batch` for every blob it names, through
    `tree_lib.read_blobs_at`, the kit's one bytes reader (S33). Read without following a rename. A path
    `resolve_revision_paths` refuses is a refusal naming it; so is a log or a batch that fails or cannot
    start, which the callers exit 2 on.
    """
    paths, pathspec = resolve_revision_paths(paths, memory_root)
    out = {p: [] for p in paths}
    if not paths:
        return out
    try:
        log = read_git_output(root, ("--no-replace-objects", "log", "-z", "--full-history", "--no-merges",
                                     "--no-renames", "--date-order", "--reverse", "--name-only",
                                     "--format=%x1e%H%x1f%P%x1f", "HEAD", "--", pathspec))
    except OSError as exc:
        raise DesignRefusal(f"the spec revision log failed, so no revision was read: {exc}") from None
    revs = []
    for rec in log.decode("utf-8", "surrogateescape").split("\x1e")[1:]:
        sha, parents, rest = rec.split("\x1f", 2)
        parent = (parents.split() or [None])[0]
        revs += [(p, sha, parent) for p in dict.fromkeys(x for x in re.split(r"[\0\n]", rest) if x) if p in out]
    asks = list(dict.fromkeys(a for p, sha, parent in revs for a in ([(parent, p)] if parent else []) + [(sha, p)]))
    try:
        blobs = read_blobs_at(root, asks)
    except OSError as exc:
        raise DesignRefusal(f"the spec revisions' blobs could not be read, so no revision was read: {exc}") from None
    for p, sha, parent in revs:
        out[p].append((sha, blobs.get((parent, p)) if parent else None, blobs.get((sha, p))))
    return out


#: Revisions past the stored item that served which make a run store a new one, so a tip many worktrees
#: share is extended by a short log and an item is not written at every commit (TOOL-dLightToll-1 S2).
TALLY_STEP = 256


def derive_whole_tallies(root, paths, memory_root="memory"):
    """`read_carried_tallies`' answer counted from the texts `read_spec_revisions` reads, and its refusals:
    the read where the store is off or a cold read fails, and the independent answer the arms compare
    with, so it shares no counting with `add_revision_tallies`."""
    carried, out = {}, {}
    for path, revisions in read_spec_revisions(root, paths, memory_root).items():
        texts = [after for _sha, _before, after in revisions if after is not None]
        ids = {}
        for text in texts:
            if text not in carried:
                carried[text] = {b["clause"] for b in read_clause_bindings(text, path, strict=False)
                                 if b["kind"] == "carries" and b["clause"]}
            for cid in carried[text]:
                ids[cid] = ids.get(cid, 0) + 1
        out[path] = {"n": len(texts), "ids": ids} if texts else {}
    return out


def derive_history_state(common):
    """The SHA-256 of what cuts or grafts the history git walks: the bytes of `shallow` and `info/grafts`
    under the git common dir `common`, `absent` standing for a file that is not there. A count made in a
    shallow clone is short, so it must miss once the history arrives."""
    marks = []
    for name in ("shallow", "info/grafts"):
        try:
            marks.append(hashlib.sha256((pathlib.Path(common) / name).read_bytes()).hexdigest())
        except OSError as exc:
            marks.append("absent" if isinstance(exc, FileNotFoundError) else "unread")
    return hashlib.sha256("\n".join(marks).encode("ascii")).hexdigest()


def parse_tallies(body):
    """`{path: {"n": <revisions read>, "ids": {<clause id>: <revisions carrying it>}}}` from an item's body,
    or None where it is no such object or holds a count no history gives: an `n` below one, or an id
    counted below one or more often than its path."""
    try:
        tallies = json.loads(body)
    except (ValueError, RecursionError):
        return None
    if not isinstance(tallies, dict):
        return None
    for row in tallies.values():
        if not isinstance(row, dict) or set(row) != {"n", "ids"} or not isinstance(row["ids"], dict):
            return None
        if any(type(count) is not int for count in (row["n"], *row["ids"].values())):
            return None
        if row["n"] < 1 or any(not 1 <= count <= row["n"] for count in row["ids"].values()):
            return None
    return tallies


def read_stored_tallies(store, fields):
    """The tallies `store` holds under `fields`, or None: a miss, or a body `parse_tallies` refuses."""
    body = store.read(fields)
    return None if body is None else parse_tallies(body)


def add_revision_tallies(root, tallies, span, pathspec, carried):
    """Fold the revisions `git log --left-right <span>` lists under `pathspec` into `tallies`, in place: one
    the right side alone reaches adds, one the left side alone reaches subtracts. Returns how many it
    folded, or None, `tallies` then spent, where git lacks a blob the log names or a count comes out that
    no history gives. A git call that fails is `OSError`.

    A deletion, an object that is no blob and a text that is not UTF-8 are no revision read, as
    `derive_whole_tallies` counts them. `carried` holds each blob's clause ids across the calls of one
    read, None for one that is no revision, so each blob is read and parsed once."""
    log = read_git_output(root, ("--no-replace-objects", "log", "-z", "--full-history", "--no-merges",
                                 "--no-renames", "--raw", "--no-abbrev", "--left-right",
                                 "--format=%x1e%m%x1f", span, "--", pathspec))
    revs = []
    for rec in log.decode("utf-8", "surrogateescape").split("\x1e")[1:]:
        mark, _, rest = rec.partition("\x1f")
        cells = [c for c in rest.split("\0") if c]
        if mark not in ("<", ">") or len(cells) % 2:
            raise OSError(f"`git log --raw {span}` printed a record of no known shape")
        for meta, path in zip(cells[::2], cells[1::2]):
            fields = meta.lstrip("\n").split(" ")
            if len(fields) != 5 or not fields[0].startswith(":"):
                raise OSError(f"`git log --raw {span}` answered `{meta}` for {path}, which is no raw entry")
            if fields[3].strip("0"):
                revs.append((path, fields[3], 1 if mark == ">" else -1))
    for blob, kind, body in read_batch_objects(root, dict.fromkeys(b for _p, b, _s in revs if b not in carried)):
        if kind is None:
            return None
        carried[blob] = None
        if kind != "blob":
            continue
        try:
            text = body.decode("utf-8").replace("\r\n", "\n")
        except UnicodeDecodeError:
            continue
        carried[blob] = {b["clause"] for b in read_clause_bindings(text, blob, strict=False)
                         if b["kind"] == "carries" and b["clause"]} \
            if "**Carries:**" in text or "**Edges:**" in text else set()
    moved = set()
    for path, blob, sign in revs:
        if carried[blob] is None:
            continue
        moved.add(path)
        row = tallies.setdefault(path, {"n": 0, "ids": {}})
        row["n"] += sign
        for cid in carried[blob]:
            row["ids"][cid] = row["ids"].get(cid, 0) + sign
    for path in moved:
        row = tallies[path]
        row["ids"] = {cid: count for cid, count in row["ids"].items() if count}
        if row["n"] < 0 or any(not 0 < count <= row["n"] for count in row["ids"].values()):
            return None
        if not row["n"]:
            del tallies[path]
    return len(revs)


def derive_tally_code():
    """`(paths, mark)`: every module that decides which clauses a spec text binds, the key of the `carried-clauses`
    store, which the read below and its arms both take from here. This kit's four are always there; the playbook kit's
    edge parser and the tag forms it reads are there where that kit resolves, and `mark` says whether it did, because a
    text's `implements=` edges are read as none without it. WHAT IT LEAVES OUT: the tree's conf, whose families decide
    only whether a line naming a unit id is refused, and `extract_code.py`, `gen_build_index.py` and the like, which
    route to the parsers and decide no binding."""
    paths = [os.path.join(KIT, name) for name in ("design_lib.py", "tree_lib.py", "id_grammar.py", "backlog.py")]
    try:
        return paths + [str(resolve_playbook_file(name)) for name in ("edge_grammar.py", "tag_index.py")], "edges read"
    except DesignRefusal:
        return paths, "no playbook kit, no edge read"


def read_carried_tallies(root, paths, memory_root="memory"):
    """`{path: {"n": <revisions read>, "ids": {<clause id>: <revisions carrying it>}}}` for every path of
    `paths`, `{}` for one with no revision (TOOL-dLightToll-1): THE CARRIES JOIN'S HISTORY READ, what
    `derive_whole_tallies` counts, taken from the stored tally this file's docstring describes.

    The item at this worktree's tip serves, else the one at the tip every worktree shares, each extended by
    the revisions since. Past TALLY_STEP of them, or with neither, the tally is made at HEAD's sha and
    stored under it. The sha is resolved BEFORE that log, since HEAD can move between the two calls, and
    on no warm read, since the spec-token checker's input record would then key every dispatch on HEAD. A
    store that is off and a cold read that fails answer from `derive_whole_tallies`, whose refusals are
    then this read's. No path starts no process."""
    import history_store    # imported here: a fixture's kit copy may hold this module and not the store
    paths, pathspec = resolve_revision_paths(paths, memory_root)
    if not paths:
        return {}
    code, mark = derive_tally_code()
    store = history_store.resolve_store(root, "carried-clauses", code)
    if not store.stored:
        return derive_whole_tallies(root, paths, memory_root)
    state = derive_history_state(store.root.parents[2])
    shared = history_store.HistoryStore(store.root, store.leg, store.code, "shared", True)
    carried, tried, served = {}, set(), None
    for scope in (store, shared):
        tip = scope.read_tip()
        if tip is None or tip in tried:
            continue
        tried.add(tip)
        tallies = read_stored_tallies(store, [tip, pathspec, state, mark])
        if tallies is None:
            continue
        try:
            count = add_revision_tallies(root, tallies, f"{tip}...HEAD", pathspec, carried)
        except OSError:
            continue
        if count is None:
            continue
        if count <= TALLY_STEP:
            return {p: tallies.get(p) or {} for p in paths}
        served = tip
        break
    try:
        head = read_git_output(root, ("rev-parse", "--verify", "HEAD^{commit}")).decode("ascii").strip()
        tallies = read_stored_tallies(store, [served, pathspec, state, mark]) if served else None
        span = head if tallies is None else f"{served}...{head}"
        tallies = {} if tallies is None else tallies
        count = add_revision_tallies(root, tallies, span, pathspec, carried)
    except OSError:
        count = None
    if count is None:
        return derive_whole_tallies(root, paths, memory_root)
    if store.write([head, pathspec, state, mark], json.dumps(tallies, sort_keys=True, separators=(",", ":"))):
        store.write_tip(head)
        shared.write_tip(head)
    store.remove_aged()
    return {p: tallies.get(p) or {} for p in paths}


def write_design_fixture(repo):
    """A fixture's own design, written as one commit through `repo.write_commit`, whose sha it returns:
    the builder TOOL-dTrueNorth-12 S3 gave the deviation fixture, moved here at its second instance, the
    as-built view's fixture (TOOL-dTrueNorth-16 S19).

    `repo` is a fixture repository holding `record` and `view`, the two paths, `clause_ids`, the
    clause ids in order, and `builds`, the two chain builds, with `write_commit(files, subject)`
    returning a mark and `read_sha(mark)`. The record's `[chain]` holds one clause per id, the ids
    split across the builds, the first taking the larger half; its `[clause-ids]` section reads
    `No baseline.`, and `repo.v2` holds the record as written. The view is one `baseline` row per
    clause in the grammar `VIEW_ROW` reads. Nothing reads the tree's own DESIGN_RECORD or DESIGN_VIEW.
    """
    ids, (first, second) = list(repo.clause_ids), repo.builds
    half = (len(ids) + 1) // 2
    clauses = [(first if n < half else second, cid, f"the fixture's clause {n + 1} holds `fixture-name-{n + 1}`")
               for n, cid in enumerate(ids)]
    rows = [f"| {b} | Fixture | {'none' if b == first else first} | "
            + "; ".join(f"{text} `{cid}`" for at, cid, text in clauses if at == b) + " | none |" for b in (first, second)]
    repo.v2 = "\n".join(["# The fixture's design record, its own two builds", "",
                         "## [chain] The chain: the fixture's builds and their clauses", "",
                         "| Build | Stage | Parents | Planned units | Gaps owned |", "|---|---|---|---|---|", *rows, "",
                         "## [clause-ids] Clause ids", "", "No baseline.", ""])
    view = "\n".join(["# The fixture's as-built view", "", "| Build | Clause | Text | Since |", "|---|---|---|---|",
                      *(f"| {b} | `{cid}` | {text} | baseline |" for b, cid, text in clauses), ""])
    return repo.read_sha(repo.write_commit({repo.record: repo.v2, repo.view: view},
                                           "fixture: the design's [chain] and its view, the fixture's own"))


def read_design(root, conf):
    """The design, read once from the four `DESIGN_KEYS` values of the caller's conf.

    Returns `{"baseline", "view", "rows", "builds", "retired", "nodes"}`: the pin, the view's path, its
    rows in view order, `{build: {cid: (text, hash8, since)}}`, the withdrawn ids at the baseline, and
    `{build: {"<ns>.<key>"}}`. Its states are `read_design_keys`', the off state among its refusals:
    every key blank is a refusal naming them all, raised before anything is read.
    """
    values = read_design_keys(root, conf)
    if values is None:
        raise DesignRefusal("every DESIGN_* key is blank (" + ", ".join(DESIGN_KEYS) + "), so nothing was "
                            "read", blank=DESIGN_KEYS)
    baseline = values["DESIGN_BASELINE"]
    rows = read_design_view(values["DESIGN_VIEW"], root)
    builds = {}
    for build, cid, text, h, since in rows:
        builds.setdefault(build, {})[cid] = (text, h, since)
    return {"baseline": baseline, "view": values["DESIGN_VIEW"], "rows": rows, "builds": builds,
            "retired": read_retired_ids(root, values["DESIGN_RECORD"], baseline),
            "nodes": read_owned_nodes(root, values["DESIGN_NODES"], list(builds))}


def read_repo_root():
    """The repository root from git, else the working directory."""
    r = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True)
    top = r.stdout.decode("utf-8", "replace").strip()
    return pathlib.Path(top) if r.returncode == 0 and top else pathlib.Path.cwd()


def print_binding(path, b):
    part = f"{b['part'][0]}/{b['part'][1]}" if b["part"] else ("whole" if b["clause"] and b["hash"] else "-")
    fields = " ".join(f"{k}={b[k] or '-'}" for k in ("clause", "hash"))
    rest = " ".join(f"{k}={b[k] or '-'}" for k in ("node", "decision", "to"))
    print(f"  {path}:{b['line']} kind={b['kind']} line={b['line']} {fields} part={part} {rest}")


def run_edges_verb(paths):
    """`--edges`: each file's edges as `read_spec_edge_lines` reads them, then the counts; 1 where any file
    was refused, 2 where the playbook kit does not resolve."""
    try:
        resolve_playbook_file("edge_grammar.py")
    except DesignRefusal as e:
        print(f"design-lib: REFUSING — {e}")
        return 2
    refused = count = 0
    for path in paths:
        try:
            edges = read_spec_edge_lines(pathlib.Path(path).read_bytes().decode("utf-8").replace("\r\n", "\n"), path)
        except (OSError, UnicodeDecodeError) as e:
            print(f"design-lib: REFUSING — {path} cannot be read: {e}")
            refused += 1
            continue
        except DesignRefusal as e:
            print(f"design-lib: REFUSING — {e}")
            refused += 1
            continue
        for e in edges:
            print(f"{path}:{e['line']} · {e['type']} · {e['target']} · {e['form']} · {e['section']}")
        count += len(edges)
    print(f"design-lib: {len(paths)} file(s) · {count} edge(s) · {refused} refused")
    return 1 if refused else 0


def run_bundle_verb(tags):
    """`--bundle`: each tag's manifest lines as `derive_tag_bundles` returns them, nothing added; 1 where a tag
    was refused, 2 where the playbook kit does not resolve."""
    try:
        resolve_playbook_file("gov_tag.py")
    except DesignRefusal as e:
        print(f"design-lib: REFUSING — {e}")
        return 2
    try:
        bundles = derive_tag_bundles(tags, read_repo_root())
    except DesignRefusal as e:
        print(f"design-lib: REFUSING — {e}")
        return 1
    for lines in bundles.values():
        print("\n".join(lines))
    return 0


def check_build_readme(root, slug, memory_root="memory"):
    """A DesignRefusal unless `slug` is whole a build slug, by `backlog.check_build_slug`, and names a build holding a
    README: the guard of a write into a build's folder (TOOL-dIndexedDesign-38 S42)."""
    from backlog import check_build_slug   # noqa: E402  the kit's one slug guard
    if not check_build_slug(slug) or not pathlib.Path(root, memory_root, "builds", slug, "README.md").is_file():
        raise DesignRefusal(f"{slug!r} names no build of this tree: {memory_root}/builds/<slug>/README.md is absent")


def run_overlaps_verb(argv):
    """`--overlaps [<spec>...]`: one line per row of `derive_design_overlaps`, over every live design or the pairs of
    the named specs, one per `**overlaps**` payload refused, then the counts line the unattended driver reads.
    `--overlaps --record <slug>` writes that build's record and prints its path. 1 on a refusal, 2 on a slug naming no
    build, nothing written, 0 else, an unacknowledged row included."""
    root = read_repo_root()
    memory_root = (read_design_conf(root).get("MEMORY_ROOT") or "memory").replace("\\", "/").strip("/")
    record = argv[1] if argv[:1] == ["--record"] and len(argv) == 2 else None
    if record is None and any(a.startswith("-") for a in argv):
        print("design-lib: REFUSING — usage: design_lib.py --overlaps [<spec>...] | --overlaps --record <slug>")
        return 1
    try:
        if record is not None:
            check_build_readme(root, record, memory_root)
    except DesignRefusal as e:
        print(f"design-lib: REFUSING — {e}")
        return 2
    try:
        designs = read_live_designs(root, read_tracked_builds(root, memory_root), memory_root)
        subjects = {d.path for d in designs if (d.build == record if record else not argv or d.path in
                                                {a.replace("\\", "/").removeprefix("./") for a in argv})}
        rows = derive_design_overlaps(root, (), subjects, memory_root, designs)
        if record:
            print(write_overlap_record(root, record, designs, rows, memory_root=memory_root))
            return 0
    except (DesignRefusal, OSError) as e:
        print(f"design-lib: REFUSING — {e}")
        return 1
    parked = {d.unit for d in designs if d.status == "DEFERRED"}
    pairs, bare = {(a, b) for a, b, _path, _said in rows}, {(a, b) for a, b, _path, said in rows if not said}
    for row in rows:
        print(render_overlap_row(row))
    for d in designs:
        for tok in d.refused if d.path in subjects else ():
            print(f"design-lib: overlap payload refused — {d.path}: `{tok}` is no path of two segments or a root file and no "
                  "unit id, so it acknowledges nothing")
    print(f"design-lib: overlaps · {len(subjects)} subject spec(s) of {len(designs)} live design(s) · "
          f"{sum(1 for d in designs if d.writes is None)} with no Files touched · {len(pairs)} unit pair(s) · "
          f"{len(bare)} unacknowledged · {sum(1 for p in bare if not parked.issuperset(p))} with a LIVE side")
    return 0


def check_iso_date(value):
    """Whether `value` is one real date written YYYY-MM-DD."""
    try:
        return bool(re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value) and datetime.date.fromisoformat(value))
    except ValueError:
        return False


def run_agreement_verb(argv):
    """`--agreement [<slug>] [--ref <sha>]...`: `check_spec_agreement` over each build, or the one named, then the
    population line, last. With a ref, one overlap row per pair between a spec only that ref holds and a live spec of the
    tree, announced and never a finding. 1 on a finding, 0 on none or with the key blank, 2 where nothing was graded."""
    rest, slug, refs, bad = list(argv), None, [], ""
    while rest and not bad:
        word = rest.pop(0)
        if word == "--ref":
            refs.append(rest.pop(0) if rest else "")
            bad = "" if re.fullmatch(r"[0-9a-f]{40}", refs[-1]) else f"--ref takes a 40-hex commit, not [{refs[-1]}]"
        elif slug is None and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*", word):
            slug = word
        else:
            bad = f"[{word}] is no build slug"
    if refs and slug is None and not bad:
        bad = "--ref reads one build's specs, so it takes a slug"
    root = read_repo_root()
    conf = read_design_conf(root)
    cutoff = str(conf.get("SPEC_AGREEMENT_CUTOFF") or "").strip()
    if not bad and not cutoff:
        print("design-lib: agreement off — SPEC_AGREEMENT_CUTOFF is blank, so no spec is graded")
        return 0
    if not bad and not check_iso_date(cutoff):
        bad = f"SPEC_AGREEMENT_CUTOFF is {cutoff}, no ISO date"
    if bad:
        print(f"design-lib: REFUSING — {bad}; usage: design_lib.py --agreement [<slug>] [--ref <sha>]...")
        return 2
    memory_root = (conf.get("MEMORY_ROOT") or "memory").replace("\\", "/").strip("/")
    try:
        graded, extra = read_agreement_specs(root, conf, memory_root, cutoff, slug, refs)
        findings = [f for build in sorted(graded) for f in check_spec_agreement(graded[build], root, conf)]
        rows = []
        if extra:
            designs = read_live_designs(root, read_tracked_builds(root, memory_root), memory_root) + extra
            rows = derive_design_overlaps(root, (), {d.path for d in extra}, memory_root, designs)
    except (DesignRefusal, OSError) as e:
        print(f"design-lib: REFUSING — {e}")
        return 2
    for axis, path, detail in findings:
        print(f"design-lib: agreement {axis} {path} — {detail}")
    for row in rows:
        print(f"- {render_overlap_row(row)}")
    names = [s["uid"] for build in sorted(graded) for s in graded[build]]
    print(f"design-lib: agreement graded {len(names)} spec(s) dated on or after {cutoff}"
          + (f" ({render_overlap_names(names)})" if names else "") + f" · {len(refs)} ref(s) read"
          + (f" ({', '.join(r[:8] for r in refs)})" if refs else "") + f" · {len(findings)} finding(s) · does not check "
          "that a handed name means one thing in both specs, any section but Non-goals for scope, the acceptance axis, a "
          "tier class the write set cannot show, or a spec on a ref not passed here or never pushed")
    return 1 if findings else 0


def run_reuse_verb(argv):
    """`--reuse <cutoff> (<spec>... | -)`: each finding of `check_spec_reuse` over the Tier-2 specs named, dated on or after
    `<cutoff>` by filename, then the count line, last; `-` reads the paths from standard input, one per line, so a caller's
    selection meets no command-line bound (TOOL-dIndexedDesign-4 S4). 1 on a finding, 0 on none, 2 where nothing was graded."""
    if len(argv) < 2 or not check_iso_date(argv[0]) or ("-" in argv[1:] and len(argv) > 2):
        print("design-lib: REFUSING — usage: design_lib.py --reuse <cutoff, an ISO date> (<spec>... | -)")
        return 2
    cutoff, named = argv[0], argv[1:]
    if named == ["-"]:
        named = [line for line in sys.stdin.buffer.read().decode("utf-8", "replace").splitlines() if line.strip()]
    root = read_repo_root()
    named = list(dict.fromkeys(a.strip().replace("\\", "/").removeprefix("./") for a in named))
    findings, graded, scouts = [], 0, {}
    try:
        tracked = read_tracked_files(root)
        for path in named:
            text = pathlib.Path(root, path).read_bytes().decode("utf-8").replace("\r\n", "\n")
            date = SPEC_FILE_DATE.search(path)
            status = next((line for line in list(unfenced(text))[:5] if line.startswith("**Status:** ")), "")
            if date and date[1] >= cutoff and "· Tier-2 ·" in status:
                graded += 1
                findings += check_spec_reuse(root, path, text, tracked, scouts)
    except (DesignRefusal, OSError, UnicodeDecodeError) as e:
        print(f"design-lib: REFUSING — {e}")
        return 2
    for finding in findings:
        print(finding)
    print(f"design-lib: reuse graded {graded} spec(s) dated on or after {cutoff} · {len(named) - graded} passed over, dated "
          f"before it or not Tier-2 · {len(findings)} finding(s) · does not check that a scout searched well or that an "
          "alternative's evidence shows what its bullet says")
    return 1 if findings else 0


def run_plant_fixture(flag, argv):
    """`<flag> <dir> --plant <case>`: the writer `FIXTURE_WRITERS` names for `flag`, its commit printed; 2 on a refusal."""
    what, write, plants = FIXTURE_WRITERS[flag]
    if len(argv) != 3 or argv[1] != "--plant" or argv[2] not in plants:
        print(f"design-lib: REFUSING — usage: design_lib.py {flag} <dir> --plant " + "|".join(plants))
        return 2
    try:
        print(f"design-lib: {what} fixture {argv[2]} at {write(argv[0], argv[2])}")
    except (DesignRefusal, OSError) as e:
        print(f"design-lib: REFUSING — {e}")
        return 2
    return 0


def run_decompose_verb(argv):
    """`--decompose [<slug>]`: `check_feature_designs` and `check_fork_records` over the build named, or over every build,
    one line per finding, then the population line, last. `design.forks` is read once, where the fork join is on. 1 on a
    finding, 0 on none, 2 on a usage error, a record that cannot be read or a key that does not resolve."""
    if len(argv) > 1 or not all(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*", a) for a in argv):
        print("design-lib: REFUSING — usage: design_lib.py --decompose [<slug>]")
        return 2
    root = read_repo_root()
    try:
        conf = read_design_conf(root)
        memory_root = (conf.get("MEMORY_ROOT") or "memory").replace("\\", "/").strip("/")
        tracked = read_tracked_builds(root, memory_root)
        builds = sorted({p[len(memory_root) + 8:].split("/")[0] for p in tracked if p.count("/") > memory_root.count("/") + 2})
        if argv and argv[0] not in builds:
            raise DesignRefusal(f"{argv[0]} names no build of this tree, {memory_root}/builds/{argv[0]}/")
        cutoff = read_fork_cutoff(root)
        forks = read_design_policy("design.forks", root) if cutoff else ""
        held = read_kind_records(root, ("feature-design", "fork"), argv[0] if argv else None)
        place, dated = build_spec_path_re(memory_root), set()
        for path in tracked if cutoff else ():
            date = SPEC_FILE_DATE.search(path)
            if place.match(path) and date and date[1] >= cutoff:
                dated.add(path[len(memory_root) + 8:].split("/")[0])
        designed, findings, ungraded, specs, resolved = [], [], [], 0, 0
        for build in argv or builds:
            mine = held.get(build, {})
            if mine.get("feature-design"):
                designed.append(build)
                findings += check_feature_designs(root, build, mine["feature-design"], ungraded)
            if cutoff and (build in dated or mine.get("fork")):
                findings += check_fork_records(root, build, forks, mine.get("fork", []))
                texts = [text for _path, _uid, text in read_unit_specs(root, build, memory_root, cutoff)]
                specs += len(texts)
                resolved += sum(1 for text in texts for item in read_fork_items(text) if item["id"] and item["marks"])
    except (DesignRefusal, OSError) as e:
        print(f"design-lib: REFUSING — {e}")
        return 2
    for check, path, detail in findings:
        print(f"design-lib: decompose {check} {path} — {detail}")
    print(f"design-lib: decompose graded {len(designed)} of {len(argv or builds)} build(s) for features"
          + (f" ({render_overlap_names(designed)})" if designed else ", none holding a feature-design record") + " · "
          + (f"{resolved} resolved fork(s) of {specs} spec(s) dated on or after {cutoff}, design.forks {forks}" if cutoff
             else "the fork join off, SPEC_FORK_RECORD_CUTOFF being blank") + f" · {len(findings)} finding(s) · "
          + (f"{len(ungraded)} write word(s) with no `/`, no file and no known extension graded by no boundary: "
             + ", ".join(f"{uid} `{w}`" for uid, w in ungraded) + " · " if ungraded else "") + "does not check "
          "what an interface's contract means, whether a fork's options are the real ones or ranked well, a fork nobody "
          "declared, or a build that writes no feature-design record; a goal class is self-declared")
    return 1 if findings else 0


def read_verb_flags(argv, valued, bare=()):
    """`(words, {flag: [values]})` of a verb's arguments, a `valued` flag taking the next word, a `bare` one none; None
    for a flag of neither or one whose value is missing or a flag itself."""
    words, flags, rest = [], {}, list(argv)
    while rest:
        word = rest.pop(0)
        if word in bare:
            flags.setdefault(word, []).append("")
        elif word in valued and rest and not rest[0].startswith("-"):
            flags.setdefault(word, []).append(rest.pop(0))
        elif word.startswith("-"):
            return None
        else:
            words.append(word)
    return words, flags


def run_reentry_verb(argv):
    """`--reentry <slug> --base <rev> [--head <rev>] [--flag <value>]... [--write]` (TOOL-dIndexedDesign-20 S5): one line
    per interface change, two per feature, its affected units and its level, triggers and route, then the population line,
    last. `--write` writes each changed feature's diff record. 0 when every feature is classified, 1 on a usage error, a
    slug naming no build at either commit or a flag the diff derives, 2 on what the readers refuse."""
    said = read_verb_flags(argv, ("--base", "--head", "--flag"), ("--write",))
    words, flags = said or ([], {})
    raised = flags.get("--flag", [])
    bad = "" if (len(words) == 1 and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*", words[0]) and len(flags.get("--base", ())) == 1
                 and len(flags.get("--head", ())) < 2) else "it takes one slug, one --base and at most one --head"
    if strays := [f for f in raised if f not in REENTRY_FLAGS]:
        bad = bad or f"--flag {strays[0]} is none of {', '.join(REENTRY_FLAGS)}, the two values a caller judges"
    root = read_repo_root()
    try:
        if not bad:
            slug, memory_root = words[0], (read_design_conf(root).get("MEMORY_ROOT") or "memory").replace("\\", "/").strip("/")
            shas = [resolve_commit(root, rev) for rev in (flags["--base"][0], flags.get("--head", ["HEAD"])[0])]
            if all(run_git(root, "cat-file", "-e", f"{sha}:{memory_root}/builds/{slug}").returncode for sha in shas):
                bad = f"{slug} names no build at {shas[0][:8]} or at {shas[1][:8]}"
        if bad:
            print(f"design-lib: REFUSING — {bad}; usage: design_lib.py --reentry <slug> --base <rev> [--head <rev>] "
                  "[--flag <value>]... [--write]")
            return 1
        values = read_design_policy("design.reentry", root)
        sides, written = [read_feature_designs(root, slug, sha) for sha in shas], []
        found = derive_interface_changes(*sides)
        for feature, changes in found.items():
            level, triggers = derive_reentry_level(changes, values, raised)
            affected = list(dict.fromkeys(u for c in changes for u in c.affects))
            for c in changes:
                print(f"design-lib: reentry {feature} · {c.element} · {c.field} {c.op} · {c.kind}")
            print(f"design-lib: reentry {feature} · affected {' '.join(affected) or 'none'}")
            print(f"design-lib: reentry {feature} · level {level} · triggers {' '.join(triggers) or 'none'} · route "
                  f"{REENTRY_ROUTES[level]}")
            if changes and "--write" in flags:
                written.append(write_reentry_record(root, slug, feature, sides, shas, changes, (affected, level, triggers)))
                print(f"design-lib: reentry {feature} · wrote {written[-1]}")
    except (DesignRefusal, OSError) as e:
        print(f"design-lib: REFUSING — {e}")
        return 2
    print(f"design-lib: reentry {slug} · "
          + " · ".join(f"{len(side)} feature(s) at {name} {sha[:8]}" + (f" ({render_overlap_names(sorted(side))})" if side else "")
                       for name, side, sha in zip(("base", "head"), sides, shas))
          + ("" if found else " · classified nothing, neither commit holding a feature-design record")
          + f" · design.reentry {' '.join(values)} · {sum(map(len, found.values()))} change(s) · {len(written)} record(s) written · "
          "does not check whether a contract change breaks its meaning, an interface nobody declared, a change of Units or "
          "Boundary, whether a --flag was warranted, which holds for every feature read, or a diff record edited by hand")
    return 0


def run_input_verb(argv):
    """`--input <slug> --kind <kind> <path> [--at <rev>]` (TOOL-dIndexedDesign-20 S6): the design input pinned as
    `<path>@<sha8>` and the route of its kind. 1 on a usage error, a kind the loop's row does not declare or a path the
    commit does not hold as a file, 2 on a revision naming no commit or a row that cannot be read."""
    said = read_verb_flags(argv, ("--kind", "--at"))
    words, flags = said or ([], {})
    if len(words) != 2 or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*", words[0]) or len(flags.get("--kind", ())) != 1 \
            or len(flags.get("--at", ())) > 1:
        print("design-lib: REFUSING — usage: design_lib.py --input <slug> --kind <kind> <path> [--at <rev>]")
        return 1
    root, path, kind = read_repo_root(), words[1].replace("\\", "/").removeprefix("./"), flags["--kind"][0]
    try:
        kinds, sha = read_input_kinds(root), resolve_commit(root, flags.get("--at", ["HEAD"])[0])
    except DesignRefusal as e:
        print(f"design-lib: REFUSING — {e}")
        return 2
    held = run_git(root, "cat-file", "-t", f"{sha}:{path}")
    if kind not in kinds or held.stdout.strip() != b"blob":
        print("design-lib: REFUSING — " + (f"{kind} is no design input kind; the kinds are {', '.join(kinds)}" if kind not in kinds
                                           else f"{path} is no file of {sha[:8]}"))
        return 1
    print(f"design-lib: input {words[0]} · {kind} · {path}@{sha[:8]} · route {kinds[kind]}")
    return 0


def main(argv):
    usage = ("usage: design_lib.py --parse <path>... | --design [--build <slug>] | --chain-specs <cutoff> | "
             "--section <tag> <path>... | --section-table | --edges <path>... | --bundle <tag>... | "
             "--overlaps [<spec>...] | --overlaps --record <slug> | --agreement [<slug>] [--ref <sha>]... | "
             "--agreement-fixture <dir> --plant " + "|".join(AGREEMENT_PLANTS) + " | --decompose [<slug>] | "
             "--decompose-fixture <dir> --plant " + "|".join(DECOMPOSE_PLANTS) + " | --reuse <cutoff> (<spec>... | -) | "
             "--reentry <slug> --base <rev> [--head <rev>] [--flag <value>]... [--write] | "
             "--input <slug> --kind <kind> <path> [--at <rev>]")
    if argv[:1] == ["--reuse"]:
        return run_reuse_verb(argv[1:])
    if argv[:1] == ["--overlaps"]:
        return run_overlaps_verb(argv[1:])
    if argv[:1] == ["--agreement"]:
        return run_agreement_verb(argv[1:])
    if argv[:1] == ["--decompose"]:
        return run_decompose_verb(argv[1:])
    if argv[:1] == ["--reentry"]:
        return run_reentry_verb(argv[1:])
    if argv[:1] == ["--input"]:
        return run_input_verb(argv[1:])
    if argv and argv[0] in FIXTURE_WRITERS:
        return run_plant_fixture(argv[0], argv[1:])
    if not argv or argv[0] not in ("--parse", "--design", "--chain-specs", "--section", "--section-table",
                                   "--edges", "--bundle"):
        print(f"design-lib: REFUSING — {usage}")
        return 1
    verb = argv[0]
    if verb == "--section-table":
        if len(argv) > 1:
            print(f"design-lib: REFUSING — --section-table takes no argument; {usage}")
            return 1
        for title, tag in SPEC_SECTION_TAGS.items():
            print(f"{tag} {title}")
        return 0
    if verb in ("--edges", "--bundle"):
        if len(argv) < 2:
            print(f"design-lib: REFUSING — {verb} names no {'file' if verb == '--edges' else 'tag'}; {usage}")
            return 1
        return run_edges_verb(argv[1:]) if verb == "--edges" else run_bundle_verb(argv[1:])
    if verb == "--section":
        if len(argv) < 3 or argv[1] not in SPEC_SECTION_TAGS.values():
            print(f"design-lib: REFUSING — --section takes one tag of --section-table and a file; {usage}")
            return 1
        missing = 0
        for path in argv[2:]:
            try:
                body = read_spec_section(pathlib.Path(path).read_bytes().decode("utf-8"), argv[1])
            except (OSError, UnicodeDecodeError) as e:
                print(f"design-lib: REFUSING — {path} cannot be read: {e}")
                missing += 1
                continue
            if body is None:
                print(f"design-lib: {path} has no {argv[1]} section")
                missing += 1
            else:
                print(body.replace("\r\n", "\n").rstrip("\n"))
        return 1 if missing else 0
    if verb == "--parse":
        if len(argv) < 2:
            print(f"design-lib: REFUSING — --parse names no file; {usage}")
            return 1
        refused = count = 0
        for path in argv[1:]:
            try:
                text = pathlib.Path(path).read_text(encoding="utf-8")
                bindings = parse_binding_lines(text, path)
            except (OSError, UnicodeDecodeError) as e:
                print(f"design-lib: REFUSING — {path} cannot be read: {e}")
                refused += 1
                continue
            except DesignRefusal as e:
                print(f"design-lib: REFUSING — {e}")
                refused += 1
                continue
            for b in bindings:
                print_binding(path, b)
            count += len(bindings)
        print(f"design-lib: parsed {len(argv) - 1} file(s) · {count} binding(s) · {refused} refused")
        return 1 if refused else 0
    build = cutoff = None
    if verb == "--design":
        rest = argv[1:]
        if rest and (rest[0] != "--build" or len(rest) != 2):
            print(f"design-lib: REFUSING — {usage}")
            return 1
        build = rest[1] if rest else None
    else:
        cutoff = argv[1] if len(argv) == 2 else ""
        if not check_iso_date(cutoff):
            print(f"design-lib: REFUSING — --chain-specs takes one ISO date (YYYY-MM-DD), not [{cutoff}]")
            return 1
    root = read_repo_root()
    conf = read_design_conf(root)
    try:
        design = read_design(root, conf)
    except DesignRefusal as e:
        print(f"design-lib: REFUSING — {e}")
        return 2 if e.blank else 1
    if verb == "--chain-specs":
        memory_root = (conf.get("MEMORY_ROOT") or "memory").replace("\\", "/").rstrip("/")
        try:
            tracked = read_tracked_builds(root, memory_root)
        except DesignRefusal as e:
            print(f"design-lib: REFUSING — {e}")
            return 1
        kept, skipped = scan_chain_specs(tracked, design["builds"], cutoff, memory_root)
        for b, p in kept:
            print(f"  {b} {p}")
        print(f"design-lib: chain specs {len(kept)} in {len({b for b, _ in kept})} build(s) dated on or after "
              f"{cutoff} · passed over: other-build {skipped['other-build']}, pre-cutoff "
              f"{skipped['pre-cutoff']}, undated {skipped['undated']}, unnamed {skipped['unnamed']}")
        return 0
    nodes = design["nodes"]
    print(f"design-lib: design at {design['baseline'][:9]} · view {design['view']} · {len(design['rows'])} "
          f"clause(s) across {len(design['builds'])} build(s) · {len(design['retired'])} withdrawn · "
          f"{sum(len(v) for v in nodes.values())} owned node(s)")
    if build is None:
        return 0
    if build not in design["builds"]:
        print(f"design-lib: REFUSING — {build} is no chain build of the view {design['view']}")
        return 1
    clauses = design["builds"][build]
    print(f"design-lib: {build} · {len(clauses)} clause(s) · {len(nodes.get(build, ()))} owned node(s)")
    for cid, (_, h, since) in clauses.items():
        print(f"  {cid} {h} {since}")
    for n in sorted(nodes.get(build, ())):
        print(f"  node {n}")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")   # a section prints the spec's own characters
    sys.exit(main(sys.argv[1:]))
