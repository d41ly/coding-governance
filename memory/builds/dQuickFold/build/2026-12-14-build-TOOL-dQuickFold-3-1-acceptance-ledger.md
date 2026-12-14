# TOOL-dQuickFold-3 — acceptance ledger

**Serves:** log TOOL-dQuickFold-3
**Made-by:** lease-dQuickFold
**Caused-by:** TOOL-dQuickFold-3

No merge bar, self-test suite or gate leg ran in this pass but the naming lexicon: the role-gate arm
refused this pass's direct run of `python tools/roles/render_agents.py --selftest` as the leg `roles render
selftest`. Every observation below is a pass-time probe of this unit's own code on 2026-12-14, from base
`afc634f2c`, its probe and fixtures kept in the run's scratch directory outside the repository: a scratch
session holding agent transcripts shaped as arm 24 writes them, read through `handoff.load_agent_transcript`
and `handoff.main(["agent-return", ...])` in process. One suite arm is owed a RED-first observation at the
close, named by the spec's `New arm:` line: arm 24 of the render self-test's `framed-handback`,
`framed-handback-later`, `framed-handback-nonstring` and `agent-return-handback` cases (AC1 to AC4), red on main
where the walk reads text alone, and green on this commit.

**Evidences:** TOOL-dQuickFold-3
- AC1 — `left no return text` — the walk's `last` over a `pw6` transcript whose last assistant record is one `SubagentHandback` tool use with no text block equalled the hand-back's fenced json message; the base blob of `handoff.py`, loaded from a scratch copy, read `last` None over the same file, the value `read_framing` refuses with `left no return text`. The render under `--framed-by pw6` itself is the owed arm 24 case `framed-handback`.
- AC2 — `lacks nostop` — over a `pw7` transcript holding a text return without `nostop` then the hand-back, the walk's `last` was the hand-back's message; the base blob read the earlier text, the return `read_framing` refuses as lacking `nostop`. A converse probe, a hand-back then a later text, read the later text, and a blank hand-back after a text kept the text.
- AC3 — `left no return text` — over a `pw8` transcript whose hand-back `message` is a json object and no text, the walk's `last` was None, so `--framed-by pw8` takes the `left no return text` refusal; the message was not coerced.
- AC4 — `agent-return --agent pw6` — `handoff.main(["agent-return", "--agent", "pw6", "--session", <scratch session>])` in process exited 0 and its printed JSON's `text` equalled the hand-back's message byte for byte, with stdout and stderr each redirected to a `TextIOWrapper` over `BytesIO`; the same call under a `StringIO` stderr raised `AttributeError` on `reconfigure`, the failure the self-test's case carried before its redirect was fixed.
- AC5 — `grep` — `SubagentHandback` matched `tools/roles/README.md` in the `--framed-by` paragraph (with the new `agent-return --agent <id>` sentence beside it, deviation 2) and in the `check-return` passage, and `tools/roles/handoff.py`'s module docstring in its `--framed-by` and `agent-return` passages and its `check-return` passage.
- seen-red — `roles render selftest` — red `cbfe5ed87` — green `34c33c0f0` — arm 24 over main's `handoff.py`, with only `HANDBACK_TOOL` added, fails `framed-handback`, `framed-handback-later` and `agent-return-handback`, and passes 154 assertions at green
