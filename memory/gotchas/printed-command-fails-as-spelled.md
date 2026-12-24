---
name: printed-command-fails-as-spelled
description: a line that tells its reader which command to run is tested by comparing its text, never by running it, so a bare script name or an elision mark in it passes and the command exits on a usage error
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1#M9
---

# A printed command that fails as spelled

## Symptom

A tool cuts a long answer and ends it with the command that lists the rest. The arm asserts that the line holds the
command's words. The reader pastes it and gets no such file, because the script is named without its path, or a usage
error, because an elision mark sits among the arguments. An agent that meets the error stops looking, so what was cut
is lost to it without a word.

## Where it bit

The closing review of dFurnishedOrders (`memory/builds/dFurnishedOrders/reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md`,
M9). The cut line of the code slot, `render_code_slot` in `tools/roles/roles_lib.py`, printed `code_record.py`
alone and closed a long list of files with a mark the reader took for a path. Arm 70 of
`tools/roles/adopt-roles.test.sh` compared the text and was green. The legacy slot's line named its script bare too.

## The fix

- Render the script's path in one place, `render_script_path` there, relative to the directory the reader runs from,
  and quote each argument.
- Say what was left out after the command, as text, never inside it.
- The arm cuts the command out of the line, runs it from the stated directory and expects exit 0.

## Its gate

No machine gate. A reviewer of a diff that prints a command runs it as printed, once with an input long enough to be
cut.
