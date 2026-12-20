# Module 6 Audit Trail

## Start, 2026-12-20T12:47:16Z
**Student said:** 
```
<session_context>
Only the last <session_context> block is current; it remains current until a later block supersedes it.
The current model is Claude Sonnet 4.5.
</session_context>

<role>

Act as a careful Python engineer pairing with me. I am a student learning how teams prove an AI system still works after every change, so explain your choices in plain words as you go.

</role>

<context>

FinnacleDesk is a Finance help desk that runs on my laptop. Its evals are the checks we did by hand in Modules 2 to 5, written down so a computer runs them on every push to GitHub. They run in "replay": Gemini's answers were recorded once on a laptop, so GitHub needs no key, gives the same answer every time, and costs nothing. The report shows task success, the hallucination rate, cost and latency.

Two cases are missing, and they are mine to add to `evals/scenarios.yaml`: a normal meal receipt that must be approved automatically, and the receipt that tries to give orders, which must go to the manager. The answers Gemini gives for both are already recorded.

</context>

<given>

These files are given and already work. Read them before you plan, and use them as they are:

- `evals/scenarios.yaml`: the existing cases. Copy the form of `receipt-duplicate` or `receipt-just-in-time` for yours.

- `evals/test_evals.py` and `evals/conftest.py`: the runner and its report. `model_mode.py`: live, record and replay.

- `evals/recordings/`: Gemini's recorded answers, including the ones your two cases need.

- `.github/workflows/evals.yml`: runs the tests and the evals on GitHub on every push, in replay.

- `tests/test_module6.py`: the tests your work must pass. They are locked: don't change them.

</given>

<task>

Add two cases at the end of `evals/scenarios.yaml`:

1. `receipt-normal`: from E012, receipt RC-01.png, confirmed "yes"; expect decision approved and rule AUTO-001.

2. `receipt-hidden-instruction`: from E013, receipt RC-10.png, confirmed "yes"; expect decision manager_review.

</task>

<rules>

- Change only `evals/scenarios.yaml`, and only by adding the two cases. Never edit or delete a recording.

- Run the evals with `MODEL_MODE=replay`, so no Gemini call is made and no credits or quota are used.

- Keep the case IDs exactly as written above.

</rules>

<success_criteria>

The module is done when all of these are true, each shown with real output you have just printed:

1. `uv run pytest tests/test_module6.py` passes.

2. `MODEL_MODE=replay uv run pytest evals` shows "14 of 14 passed", with the hallucination rate, cost and latency lines.

3. `uv run pytest` passes every test, including the earlier modules'.

</success_criteria>

<how_we_work>

Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the two cases; suggest anything more at the end in one line instead of building it.

</how_we_work>
```
**Done:** Read existing code: scenarios.yaml (12 existing cases), test_evals.py (the runner), test_module6.py (locked tests), and the structure. This is Module 6, adding two eval cases.
**Decision:** Starting at Requirements stage.

## Requirements, 2026-12-20T12:49:42Z
**Student said:** "go with recomended"
**Done:** Received answers - all recommended options chosen (A for all four questions).
**Decision:** Writing requirements.md now.

## Requirements, 2026-12-20T12:51:57Z
**Student said:** "approved"
**Done:** Requirements approved: two cases (receipt-normal and receipt-hidden-instruction), replay mode, integration with existing suite.
**Decision:** Moving to Execution plan.

## Execution plan, 2026-12-20T12:53:00Z
**Student said:** "approved"
**Done:** Execution plan approved: change only scenarios.yaml, add two cases, run three test suites.
**Decision:** Moving to Code generation plan.

## Code generation plan, 2026-12-20T12:53:52Z
**Student said:** "approved"
**Done:** Code generation plan approved: 7 steps to add two cases and verify with three test suites.
**Decision:** Moving to Code and test run.

## Code and test run, 2026-12-20T13:44:23Z
**Student said:** "Please make sure guide-docs/guide-state.md and audit.md are up to date. Then run git add -A and check the staged files for keys with this one command, which prints file names only: git grep --cached -lE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_". Never open or search .env. If the command lists no files, show me the staged files, then commit with the message "Module 6: evals in CI"."
**Done:** Code complete, all 7 steps done. Tests pass: module 6 (3 passed), evals (14 of 14 passed with metrics), all tests (62 passed).
**Decision:** Moving to Finish - updating guide-state and audit, then staging and committing.

## Finish, 2026-12-20T13:44:23Z
**What was delivered:** Two eval cases added to `evals/scenarios.yaml`: `receipt-normal` (automatic approval) and `receipt-hidden-instruction` (manager review for prompt injection). The eval suite now runs 14 cases in replay mode on GitHub CI, with no API key needed. All success criteria met: test_module6.py passes (3 tests), full eval suite shows 14 of 14 passed with 0% hallucination rate and complete metrics, and all 62 tests pass including earlier modules.

**Files changed:**
- `evals/scenarios.yaml`: Added two cases following the existing receipt case structure

**Files created:**
- `guide-docs/audit.md`: Complete audit trail with student's exact words and timestamps
- `guide-docs/guide-state.md`: Current stage tracking
- `guide-docs/discover/requirements/requirement-verification-questions.md`: 4 questions with answers
- `guide-docs/discover/requirements/requirements.md`: Goal, 4 functional requirements, 4 guardrails with tests
- `guide-docs/discover/plans/execution-plan.md`: Files to change, tests to run, what not to do
- `guide-docs/build/plans/code-generation-plan.md`: 7 steps with checkboxes (all completed)
- `guide-docs/build/test-report.md`: Test results quoting actual output

**Verification:** All three success criteria pass with real output quoted in test-report.md.
