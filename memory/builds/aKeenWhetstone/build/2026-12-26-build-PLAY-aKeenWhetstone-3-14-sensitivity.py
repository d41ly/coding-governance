# **Serves:** log PLAY-aKeenWhetstone-3
# **Caused-by:** PLAY-aKeenWhetstone-3
"""Work out what the comparison's conclusions become when an assumed input is replaced by a measured one.

    python <this file>    print one JSON object, each figure beside the inputs it came from

It reads the committed raw files beside it, and git at the replay's revision for `late_fix` alone. It writes nothing
and reads no clock, so two runs print the same bytes. The parts, for plans B and D unless they say otherwise:

    priced         yield and scores as `score` prints them; a difference from that file is refused
    no_gate        the same without the proven commits that edit a file the judge's gate pattern matches
    turn_tokens    the scores when each agent turn costs the tokens the plan's arm really used
    file_tokens    the scores when each file read costs the arm's tokens over the files the arm was shown
    no_gate_turn_tokens, no_gate_file_tokens    each of the two above without the commits that `no_gate` leaves out
    session_yield  the scores when each agent turn yields what the arm's one session yielded
    agent_time     the added share of L3 at the arm's session time, and the turn time at which L3 would be met
    reach          for each plan, the touches whose file is looked at in the end, with no limit of one day
    late_fix       the flights that hold a fix of the closing review at any place, and plan B's looks in them
    proof          the proven commits of all arms: edits to a gate, less work, never timed, a timing still owed

Exit 2 with a REFUSING line means nothing was worked out: an input is missing, or does not agree with another.

What it does NOT see: tokens read back from the cache, and a review fix whose commit subject does not name the closing
review, so `late_fix` is a minimum. Each measured cost and yield is one session of one arm, so every scaled figure is an
extrapolation.
"""
import csv
import importlib.util
import json
import pathlib
import re
import sys

sys.dont_write_bytecode = True  # loading the replay must leave no file in the records folder
HERE = pathlib.Path(__file__).resolve().parent
PREFIX = "2026-12-26-build-PLAY-aKeenWhetstone-"
NAMED = "closing review"


def load_script(name):
    """Return the module of a script that stands beside this one."""
    spec = importlib.util.spec_from_file_location(name.rpartition("-")[2], HERE / f"{PREFIX}{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


replay, checker = load_script("2-3-replay"), load_script("3-2-comparison-check")


def read_body(name):
    """Return the text of one raw file of unit 3 without its two binding lines."""
    try:
        return (HERE / f"{PREFIX}3-{name}").read_text(encoding="utf-8").split("\n", 2)[2]
    except (OSError, IndexError) as err:
        raise replay.Refused(f"cannot read {name}: {err}") from None


def derive_score(measures, rate, tokens):
    """Return both improvement figures for each million tokens, at `rate` improvements for each version looked at."""
    return {"million_tokens": round(tokens / 1e6, 4), "version": round(rate * measures["new_versions"] / tokens * 1e6, 4),
            "path": round(rate * measures["paths"] / tokens * 1e6, 4)}


def measure_late_fixes(replayed):
    """Return the flights with a pass, at any place, whose subject names the closing review, and plan B's looks in them."""
    params = replayed["params"]
    ask_git = replay.run_git
    # the function-context diff of every pass feeds plans A and D alone and takes minutes, so it is not asked for
    replay.run_git = lambda repo, *args, **more: b"" if "-W" in args else ask_git(repo, *args, **more)
    try:
        history = replay.read_history(HERE, params)
        passes, touches = replay.read_passes(HERE, params, history)
    finally:
        replay.run_git = ask_git
    since = replay.derive_epoch(params["since"])
    passes = [p for p in passes if p.time >= since]
    flights = replay.derive_flights(passes, [t for t in touches if t[0].time >= since], history)
    looks = {(flight["build"], flight["landing"]): sum(1 for item in flight["files"].values() if item["blob"])
             for flight in flights}
    known = (replayed["populations"]["flights"], replayed["plans"]["B"]["looks"])
    if (len(looks), sum(looks.values())) != known:
        raise replay.Refused(f"git gives {len(looks)} flights and {sum(looks.values())} looks, the replay holds {known}")
    subjects = replay.run_git(HERE, "log", "--no-walk=unsorted", "--stdin", "--format=%s",
                              stdin="\n".join(p.commit for p in passes).encode()).decode("utf-8").splitlines()
    hits = [(p, (p.build, history["landing"][p.commit]), subject)
            for p, subject in zip(passes, subjects, strict=True) if NAMED in subject]
    held = {flight for _, flight, _ in hits}  # a flight with two such passes counts once
    return {"named": NAMED, "flights": replay.derive_share(len(held), len(looks)),
            "looks": replay.derive_share(sum(looks[flight] for flight in held), sum(looks.values())),
            "passes": [{"build": p.build, "commit": p.commit[:10], "looks": looks[flight], "subject": subject}
                       for p, flight, subject in hits]}


def derive_sensitivity():
    """Return every part of the object this file prints."""
    raw = {tag: json.loads(read_body(checker.RAW[tag])) for tag in ("replay", "pick", "trial-T", "trial-W", "trial-M")}
    replayed, pick = raw["replay"], raw["pick"]
    arms = {row["arm"]: row for row in csv.DictReader(read_body("11-arms.tsv").splitlines(), delimiter="\t")}
    score, params, gate = read_body("12-score.txt"), replayed["params"], pick["params"]["gate"]
    names = ("priced", "no_gate", "turn_tokens", "file_tokens", "no_gate_turn_tokens", "no_gate_file_tokens",
             "session_yield", "agent_time")
    found = {name: {} for name in names}
    found["no_gate"] = {"pattern": gate, "files": [s["path"] for s in pick["subjects"] if re.search(gate, s["path"])]}
    for plan in "BD":
        arm, m = params["arm"][plan], replayed["plans"][plan]
        trial = raw[f"trial-{arm}"]
        shown, proven = len(trial["subjects"]), [c for c in trial["commits"] if c["proven"]]
        kept = [c for c in proven if not any(re.search(gate, path) for path in c["files"])]
        rate, tokens = len(proven) / shown, m["input_tokens"] + m["output_tokens"]
        used = int(arms[arm]["input_tokens"]) + int(arms[arm]["output_tokens"])

        priced = {"proven": len(proven), "files_shown": shown, **derive_score(m, rate, tokens)}
        if f"| {priced['version']:.2f} | {priced['path']:.2f} |" not in score:
            raise replay.Refused(f"plan {plan}'s scores {priced} are not those of the score file")
        found["priced"][plan] = priced
        found["no_gate"][plan] = {"proven": len(kept), "files_shown": shown, "left_out": [
            c["sha"][:10] for c in proven if c not in kept], **derive_score(m, len(kept) / shown, tokens)}
        for name, inputs, total in (
                ("turn_tokens", {"agent_turns": m["agent_turns"]}, used * m["agent_turns"]),
                ("file_tokens", {"files_shown": shown, "looks": m["looks"]}, used / shown * m["looks"])):
            inputs = {"arm": arm, "arm_tokens": used, **inputs}
            found[name][plan] = {**inputs, **derive_score(m, rate, total)}
            found[f"no_gate_{name}"][plan] = {"proven": len(kept), "files_shown": shown, **inputs,
                                              **derive_score(m, len(kept) / shown, total)}
        each_turn = len(proven) * m["agent_turns"] / m["new_versions"]  # the arm's session, spread over a turn's files
        found["session_yield"][plan] = {
            "proven_each_session": len(proven), "commits_each_session": len(trial["commits"]),
            "agent_turns": m["agent_turns"], "files_each_turn": round(m["looks"] / m["agent_turns"], 4),
            "priced_each_turn": round(rate * m["new_versions"] / m["agent_turns"], 4), **derive_score(m, each_turn, tokens)}
        price, share = replayed["medians"][params["role"][plan]]["seconds"], m["added_agent_time"]["median_share"]
        minutes, limit = float(arms[arm]["minutes"]), params["agent_time_max"]
        found["agent_time"][plan] = {
            "arm": arm, "arm_minutes": minutes, "priced_minutes": round(price / 60, 4), "priced_share": share,
            "share": round(share * minutes * 60 / price, 4), "limit": limit,
            "minutes_at_limit": round(price / 60 * limit / share, 4)}
    found["reach"] = {plan: replay.derive_share(m["delay_seconds"]["touches"], m["coverage"]["of"])
                      for plan, m in replayed["plans"].items()}
    return {**found, "late_fix": measure_late_fixes(replayed), "proof": checker.derive_proof(raw)}


def main():
    """Print the object and return the exit status."""
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    try:
        print(json.dumps(derive_sensitivity(), indent=1, ensure_ascii=False))
    except replay.Refused as err:
        print(f"sensitivity: REFUSING · {err}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
