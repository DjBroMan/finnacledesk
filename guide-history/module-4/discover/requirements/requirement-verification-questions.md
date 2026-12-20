# Requirement verification questions: Module 4

## Questions

### 1. What should decide_claim return when the amount is exactly zero or negative?
- A. Treat it like any other amount (apply the three rules normally)
- B. Send to manager_review immediately
- C. Refuse with a specific rule
- D. Other (please describe)

**Recommended:** A — Apply the three rules normally. Zero or negative amounts are unusual but would fail other checks (like being under the meal limit if the grade has no limit, or if it's negative). The function should stay simple and consistent.

[Answer]: B

---

### 2. When comparing dates for the 30-day rule, should "today" count as day 0 or day 1?
Example: If today is Dec 9 and the expense is Nov 9, is that 30 days (passes) or 31 days (fails)?

- A. Nov 9 to Dec 9 is 30 days and passes (count elapsed days)
- B. Nov 9 to Dec 9 is 31 days and fails (count inclusive days)
- C. Other (please describe)

**Recommended:** A — Count elapsed days. The test `test_thirty_days_old_passes` expects `expense_date="2026-11-09"` to pass when today is `2026-12-09`, which is 30 elapsed days.

[Answer]: A

---

### 3. When normalizing vendor names for duplicate detection, should we also remove all punctuation or just handle spaces and capitals?
Example: "Cafe-Aroma" vs "Cafe Aroma" vs "Café Aroma"

- A. Only handle capitals and spaces (lowercase and collapse multiple spaces)
- B. Also remove all punctuation and special characters
- C. Keep accented characters but normalize basic punctuation
- D. Other (please describe)

**Recommended:** A — Only lowercase and collapse spaces. The task says "ignoring capitals and extra spaces" and the test shows `"Cafe  Aroma "` matching `"CAFE AROMA"`. Adding more normalization could cause false positives.

[Answer]: A

---

### 4. What should the "checked" field contain for the duplicate check (FIN-008)?
- A. The normalized vendor and date that was checked (e.g., "cafe aroma on 2026-12-07")
- B. How many earlier claims exist for this employee
- C. Whether a matching pair was found in the set
- D. Other (please describe)

**Recommended:** A — Show what was checked (vendor and date). This matches the pattern in the other checks and helps anyone reviewing understand what comparison was made.

[Answer]: A

---

### 5. If the grade field is not in the meal_limit dictionary (e.g., grade "4" or grade "unknown"), what should happen?
- A. Send to manager_review with FIN-001 check marked as failed
- B. Send to manager_review with FIN-001 check marked as passed (can't verify)
- C. Other (please describe)

**Recommended:** A — Mark the check as failed. The docstring says "no limit known for the grade" goes to manager_review, and the test `test_no_known_limit_for_the_grade_goes_to_the_manager` expects this. A failed check clearly signals "we couldn't verify this rule."

[Answer]: A

---

### 6. Should decide_claim validate that expense_date is a string in YYYY-MM-DD format, or assume it's always valid?
- A. Assume it's always valid (the caller ensures this)
- B. Add validation and handle invalid dates
- C. Other (please describe)

**Recommended:** A — Assume it's valid. The docstring specifies the format, and all test claims use valid dates. The function is called by claim_decision.py which controls the data shape. Adding validation would complicate a function meant to stay simple and testable.

[Answer]: A

---

## Assumptions

1. **The three rules run in order every time.** Even if FIN-001 (meal limit) fails, we still check FIN-003 (deadline) and FIN-008 (duplicate), so the checks list always has all three entries. The decision is made after all three have run.

2. **"At or under the limit" means less than or equal (≤).** The test `test_exactly_at_the_meal_limit_passes` confirms that amount == limit should pass.

3. **Vendor comparison is case-insensitive and ignores multiple spaces, but preserves word order and spelling.** "Cafe Aroma" matches "CAFE AROMA" and "Cafe  Aroma ", but not "Aroma Cafe".

4. **The "decided_by" field is empty ("") for manager_review,** as stated in the docstring: "otherwise 'manager_review' with decided_by ''".

5. **Refusals have priority over approvals:** If a claim is both a duplicate and over the meal limit, it gets refused (FIN-008), not sent to manager review. The decision order is: refused (FIN-008 or FIN-003), approved (all pass), otherwise manager_review.

6. **All three checks appear in the result regardless of the decision.** The test `test_a_claim_that_passes_all_three_rules_is_approved` expects exactly three checks with rule_ids FIN-001, FIN-003, FIN-008.

Please review and provide your answers for each question.
