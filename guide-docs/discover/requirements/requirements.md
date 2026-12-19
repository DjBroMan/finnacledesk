# Requirements: Module 4 — decide_claim()

## Goal
Implement `decide_claim()` in `claim_rules.py` to approve, refuse or escalate expense claims using three financial rules checked in plain Python code. The function must stay pure (no AI, no files, no database, no clock) so it's easy to test and impossible to manipulate with fake receipt text.

## Functional requirements

### FR1: Check meal limit by grade (FIN-001)
The claim amount must be at or under the meal limit for the employee's grade. Grades 1, 2, 3 have limits of ₹1500, ₹2000, ₹2500. If the grade has no known limit (empty string, or not in the rules), mark the check as failed and send to manager review.

**Test:** Compare `claim["amount"]` to `rules["meal_limit"][claim["grade"]]`. Record what was compared (amount vs limit for the grade) and whether it passed.

### FR2: Check 30-day deadline (FIN-003)
The expense date must be at most 30 elapsed days before today. Day 30 passes; day 31 fails. Parse the expense_date string (YYYY-MM-DD format) to a `datetime.date` and compare it to `today` as dates, never as strings.

**Test:** Calculate `(today - expense_date).days`. If ≤ 30, the check passes. Record what was compared (expense date, today, age in days) and whether it passed.

### FR3: Check for duplicates (FIN-008)
Refuse if an earlier claim has the same vendor and date. Build a set of `(normalized_vendor, date)` tuples from `earlier_claims` once at the start. Normalize vendors by converting to lowercase and collapsing multiple spaces to one (e.g., "Cafe  Aroma " becomes "cafe aroma"). Each duplicate check is then a single set lookup.

**Test:** Normalize the claim's vendor, check if `(normalized_vendor, expense_date)` exists in the set. Record what was checked (vendor and date) and whether it passed.

### FR4: Decide based on the three checks
- **Refused** if FIN-008 (duplicate) fails → `{"decision": "refused", "decided_by": "FIN-008"}`
- **Refused** if FIN-003 (deadline) fails → `{"decision": "refused", "decided_by": "FIN-003"}`
- **Approved** if all three pass → `{"decision": "approved", "decided_by": "AUTO-001"}`
- **Manager review** otherwise (e.g., over meal limit, unknown grade, zero/negative amount) → `{"decision": "manager_review", "decided_by": ""}`

Refusals take priority: a claim that is both a duplicate and late is refused for FIN-008 (duplicates are checked last in order, but refusals for FIN-008 override FIN-003).

### FR5: Return structured result
Return a dict with `decision`, `decided_by`, and `checks` (a list of three check dicts). Each check has:
- `rule_id`: "FIN-001", "FIN-003", or "FIN-008"
- `name`: human-readable rule name
- `checked`: what was compared (the actual values, e.g., "₹2600 against limit of ₹2500 for grade 3")
- `passed`: True or False

All three checks must appear in every result, regardless of the decision.

### FR6: Handle edge cases safely
- **Zero or negative amounts:** Send to manager_review immediately (before checking the three rules)
- **Unknown grade:** Treat as FIN-001 failure, send to manager_review
- **Empty vendor or date:** Assume valid input (caller ensures data quality)

## Guardrails

### GR1: No side effects
`decide_claim()` must not call any AI, read or write files, query a database, or check the system clock. All data arrives as arguments. This keeps the function testable, predictable, and safe from manipulation.

**How enforced:** The function signature accepts only `claim`, `rules`, `earlier_claims`, and `today`. No imports of `genai`, file I/O, or `datetime.now()`.

### GR2: Anything unclear goes to manager review, never approval
If we can't verify a rule (unknown grade, missing data), the claim goes to `"manager_review"`, never `"approved"`. This prevents false positives that could pay invalid claims.

**How enforced:** The decision logic checks all three rules first. Only if all three explicitly pass does it return `"approved"`. Any failed or unverifiable check results in `"manager_review"` or `"refused"`.

### GR3: Duplicates are detected efficiently
Build the duplicate-check set once from `earlier_claims`, not inside a loop. Each claim's duplicate check is then O(1) lookup, not O(n) iteration. This keeps the function fast even with hundreds of earlier claims.

**How enforced:** Create a set of `(normalized_vendor, date)` tuples before checking the current claim. Use `(normalized_vendor, claim_date) in earlier_set` for the duplicate test.

### GR4: Dates are compared as dates, never as strings
String comparison would give wrong results (e.g., "2026-12-01" < "2026-11-30" is False, which is incorrect). Parse `expense_date` to `datetime.date` and use date arithmetic.

**How enforced:** `datetime.datetime.strptime(claim["expense_date"], "%Y-%m-%d").date()` or `datetime.date.fromisoformat(claim["expense_date"])`.

## How each requirement will be tested

- **FR1 (meal limit):** `test_exactly_at_the_meal_limit_passes`, `test_one_rupee_over_the_meal_limit_goes_to_the_manager_not_approval`, `test_the_limit_depends_on_the_grade`, `test_no_known_limit_for_the_grade_goes_to_the_manager`
- **FR2 (deadline):** `test_thirty_days_old_passes`, `test_thirty_one_days_old_is_refused_by_fin_003`
- **FR3 (duplicates):** `test_a_duplicate_is_refused_by_fin_008`, `test_same_vendor_on_another_day_is_not_a_duplicate`
- **FR4 (decision priority):** `test_a_duplicate_wins_over_the_deadline` (duplicate refusal takes precedence)
- **FR5 (structured result):** `test_a_claim_that_passes_all_three_rules_is_approved` (checks all three checks exist), `test_each_check_says_what_was_compared` (checks the "checked" field)
- **End-to-end:** `uv run ask.py --receipt receipts/RC-14.png --as E012` then `uv run ask.py "Yes, file it" --as E012` → approved (AUTO-001)
- **Code quality:** `uv run check.py` passes (no keys, correct formatting)
