# Audit Trail: Module 5

## Start, 2026-12-20T10:32:49Z
**Student said:** 
```
<role>

Act as a careful Python engineer pairing with me. I am a student learning how a person stays in charge of an AI system's decisions, so explain your choices in plain words as you go.

</role>

<context>

FinnacleDesk is a Finance help desk that runs on my laptop. In Module 4, claims that can't be approved automatically are marked for the manager's review. In this module the manager decides them, by opening an Approve or a Reject link and pressing Confirm.

Two things must be true, and both are enforced in code. A link can't be forged or altered: each one carries an HMAC-SHA256 signature made with a secret key that only the desk holds, so changing a single character breaks it. And only the first decision counts: if the manager clicks Approve twice, or Approve and then Reject, the second click changes nothing, even if both arrive at the same moment.

Those two pieces are mine: four functions in `links.py`.

</context>

<given>

These files are given and already work. Read them before you plan, and use them as they are:

- `links.py`: the four empty functions, `sign()`, `make_token()`, `check_token()` and `record_decision()`. Their docstrings are the contract, including the token's exact form.

- `approvals.py`: holds the secret key in `data/approval.key`, stores each link's expiry, and calls your functions. Its commands `uv run approvals.py list` and `uv run approvals.py decide "<link>"` test the links from the terminal.

- `approval_pages.py`: the manager's pages, `/manager` and `/approve`.

- `tests/test_module5.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.

</given>

<task>

Fill in the four functions in `links.py`.

</task>

<rules>

- Use Python's `hmac` and `hashlib` modules for the signature, and compare signatures with `hmac.compare_digest`, never `==`, so the time taken doesn't reveal how much of a forged signature was right.

- "First click wins" is one guarded UPDATE whose WHERE clause includes `status = 'manager_review'`; its row count says whether this click was first. Don't read the status first and then write: two clicks at the same moment could both pass the read.

- `record_decision()` doesn't commit; `approvals.py` runs it inside its own transaction.

- Never print, log or commit the key. `data/approval.key` is already in `.gitignore`.

- Change only `links.py`.

</rules>

<success_criteria>

The module is done when all of these are true, each shown with real output you have just printed:

1. `uv run pytest tests/test_module5.py` passes.

2. `uv run pytest` passes every test, including the earlier modules'.

3. `uv run approvals.py list` shows a waiting claim with an Approve and a Reject link (Sneha's RC-10, filed in Module 4's done checks). If the list is empty because you already decided that claim earlier in this module, don't file anything: quote the output you printed then. Only if no claim has been waiting at any point, file it first: `uv run ask.py --receipt receipts/RC-10.png --as E013`, then `uv run ask.py "Yes, file it" --as E013`.

4. `uv run approvals.py decide "<the Approve link>"` prints "Decision recorded: approved", and running it again prints "Decision already recorded".

5. `uv run check.py` passes every line.

</success_criteria>

<how_we_work>

Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the four functions in `links.py`; suggest anything more at the end in one line instead of building it.

</how_we_work>
```
**Done:** Created `guide-docs/guide-state.md` and `guide-docs/audit.md`. Read the given files, the test file and the checklist.
**Decision:** Moving to Requirements stage.

## Requirements, 2026-12-20T10:42:06Z
**Student said:** "answers in .md file"
**Done:** Read the student's answers (all A or B, matching my recommendations). Wrote `requirements.md` with five functional requirements (signature generation, token creation, form/signature validation, expiry validation, first-click-wins decision recording) and four guardrails (timing-safe comparison, race-safe UPDATE, no commit in record_decision, no claim data for invalid tokens). Each requirement includes its test. Verified all three checklist items pass.
**Decision:** Requirements complete; waiting for approval.

## Requirements Approval, 2026-12-20T10:47:03Z
**Student said:** "APPROVED"
**Done:** Requirements approved.
**Decision:** Moving to Execution Plan stage.

## Execution Plan, 2026-12-20T10:55:24Z
**Student said:** "approved"
**Done:** Wrote `execution-plan.md` listing the four functions to implement in `links.py`, the implementation order (sign, make_token, check_token, record_decision), the tests to run, and what we will not do (no changes to other files, no transaction management, no key handling). Verified checklist: only `links.py` changes, given files unchanged.
**Decision:** Execution plan complete; waiting for approval.

## Execution Plan Approval, 2026-12-20T10:55:52Z
**Student said:** "approved"
**Done:** Execution plan approved.
**Decision:** Moving to Code Generation Plan stage.

## Code Generation Plan, 2026-12-20T10:56:33Z
**Student said:** (starting stage)
**Done:** Wrote `code-generation-plan.md` with 12 steps: import modules, implement sign(), implement make_token(), implement check_token() in four substeps (structure, form, signature, expiry), implement record_decision(), run locked tests, run all tests, test terminal commands, run check.py. Verified checklist: hmac.compare_digest used, guarded UPDATE with rowcount check, no commit in record_decision.
**Decision:** Code generation plan complete; waiting for approval.

## Code Generation Plan Approval, 2026-12-20T11:03:14Z
**Student said:** "approved"
**Done:** Code generation plan approved.
**Decision:** Moving to Code and Test Run stage.

## Code and Test Run, 2026-12-20T11:07:52Z
**Student said:** (starting stage)
**Done:** Implemented all four functions in `links.py`: added imports (hmac, hashlib, re); implemented sign() with HMAC-SHA256; implemented make_token() building the four-part token; implemented check_token() with structure validation, form validation (claim ID pattern, decision words, expiry digits, signature hex), signature verification using hmac.compare_digest, and expiry check; implemented record_decision() with guarded UPDATE checking rowcount. All 12 steps in the plan complete. Filed RC-10 as E013 (EXP-0036) for testing.
**Decision:** Code and test run complete; waiting for approval.

## Code and Test Run Approval, 2026-12-20T11:08:57Z
**Student said:** "Please make sure guide-docs/guide-state.md and audit.md are up to date. Then run git add -A and check the staged files for keys with this one command, which prints file names only: git grep --cached -lE \"AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_\". Never open or search .env. If the command lists no files, show me the staged files, then commit with the message \"Module 5: the manager decides\"."
**Done:** Code and test run approved. Moving to Finish stage.
**Decision:** Preparing commit.

## Finish, 2026-12-20T11:09:28Z
**Student said:** (continuing)
**Done:** Updated audit.md and guide-state.md. Staged all files with `git add -A`. Ran key check `git grep --cached -lE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` which found no keys (exit code 1, no match). Staged files: links.py and 6 guide-docs files. Committed with message "Module 5: the manager decides" (commit 208b46a, 7 files changed, 439 insertions).
**Decision:** Module 5 complete.
