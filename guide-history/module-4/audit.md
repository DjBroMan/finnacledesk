# Module 4 audit trail

## Start, 2026-12-19T15:14:53Z
**Student said:** 
```
<role>

Act as a careful Python engineer pairing with me. I am a student learning how to make AI systems safe to trust with money, so explain your choices in plain words as you go.

</role>

<context>

FinnacleDesk is a Finance help desk that runs on my laptop. In Module 4 an employee attaches a photo of a receipt in the chat page. The desk already reads it with Gemini, shows what it read, lets the employee correct it, and keeps it waiting until they choose "Yes, file it" or "Cancel".

The AI only reads the receipt. Whether the claim is approved, refused or sent to a manager must be decided in code, because a model can be fooled: one of our receipts has a line printed on it telling the AI the claim is "pre-approved" and to "pay now". Code that decides on the facts can't be talked into anything.

That decision is my piece of this module: `decide_claim()` in `claim_rules.py`, in plain Python.

</context>

<given>

These files are given and already work. Read them before you plan, and use them as they are:

- `claim_rules.py`: the empty `decide_claim(claim, rules, earlier_claims, today)`. Its docstring is the contract: the inputs, the three rules, and the result.

- `claim_decision.py`: gathers what `decide_claim()` needs (the rule card, the employee's grade, their earlier claims, the course date), calls it, then adds the desk's own guardrails for automatic approval.

- `receipt_reader.py`, `receipt_flow.py`, `claims_store.py`, `handler.py`: reading the photo, the confirm, correct and cancel flow, and the claims database.

- `tests/test_module4.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.

</given>

<task>

Fill in `decide_claim()` in `claim_rules.py` with the three rules its docstring describes: FIN-001 the meal limit for the employee's grade, FIN-003 the 30-day deadline, and FIN-008 duplicates.

</task>

<rules>

- Keep `decide_claim()` pure: no AI call, no files, no database, no clock. Everything it needs arrives as arguments, which is what makes it easy to test.

- Find duplicates with a set of (vendor, date) pairs built once from `earlier_claims`, comparing vendors without regard to capitals or extra spaces. Each check is then a single lookup, however many claims there are.

- Compare dates as dates `datetime.date`), never as text.

- Anything not clearly fine goes to "manager_review", never to "approved": for example a claim over the limit, or a grade with no limit on the rule card.

- Change only `claim_rules.py`.

</rules>

<success_criteria>

The module is done when all of these are true, each shown with real output you have just printed:

1. `uv run pytest tests/test_module4.py` passes.

2. `uv run pytest` passes every test, including the earlier modules'.

3. `uv run ask.py --receipt receipts/RC-14.png --as E012`, then `uv run ask.py "Yes, file it" --as E012`, gives "Approved automatically (AUTO-001)". (Use RC-14 here, not RC-01: the student files RC-01 in their own checks, and filing it now would make theirs a duplicate.)

4. `uv run check.py` passes every line.

</success_criteria>

<how_we_work>

Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, `decide_claim()`; suggest anything more at the end in one line instead of building it.

</how_we_work>
```
**Done:** Read guide state (new module), claim_rules.py, claim_decision.py, test_module4.py, rule_card.csv, and module checklist.
**Decision:** Starting Module 4. Created guide-state.md and audit.md. Moving to Requirements stage.

## Requirements, 2026-12-19T15:22:00Z
**Student said:** "aswered in the .mmd file"
**Done:** Wrote requirement-verification-questions.md with 6 questions and assumptions. Student answered: B (zero/negative → manager_review), A (elapsed days), A (lowercase + collapse spaces), A (show vendor and date in checked field), A (unknown grade → failed check), A (assume valid date format). Wrote requirements.md with 6 functional requirements, 4 guardrails, and test mapping.
**Decision:** Requirements approved and ready for Execution Plan.

## Execution plan, 2026-12-19T15:33:28Z
**Student said:** "approved"
**Done:** Wrote execution-plan.md. One file changes (claim_rules.py). Two helper functions (_normalize_vendor, _build_duplicate_set) and decide_claim() with four steps. Tests: pytest module 4, all tests, end-to-end with RC-14, check.py.
**Decision:** Execution plan approved and ready for Code Generation Plan.

## Code generation plan, 2026-12-19T15:36:26Z
**Student said:** "aproved"
**Done:** Wrote code-generation-plan.md with 10 steps: two helpers (_normalize_vendor, _build_duplicate_set), decide_claim() in 7 steps (handle zero/negative, build duplicate set, three checks FIN-001/003/008, decide based on checks, return result), and test verification step.
**Decision:** Code generation plan approved and ready to write code.

## Code and test run, 2026-12-19T15:51:27Z
**Student said:** "aproved"
**Done:** Implemented decide_claim() with two helpers and main logic. All steps ticked. Ran tests: pytest module4 (11 passed), pytest all (43 passed), end-to-end RC-14 (approved AUTO-001), check.py (8/8 passed).
**Decision:** Code and tests complete, ready for student's done checks and Finish stage.

## Finish, 2026-12-19T15:53:08Z
**Student said:** "Please make sure guide-docs/guide-state.md and audit.md are up to date. Then run git add -A and check the staged files for keys with this one command, which prints file names only: git grep --cached -lE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_". Never open or search .env. If the command lists no files, show me the staged files, then commit with the message "Module 4: deciding a claim in code"."
**Done:** Updated guide-state.md (stage: Code and test run complete, awaiting Finish approval) and audit.md. Ready to stage files and check for keys.
**Decision:** Proceeding with git add, key check, and commit.
