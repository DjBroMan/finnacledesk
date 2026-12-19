# Code generation plan: Module 4

## Steps

### Step 1: Write _normalize_vendor() helper
- [x] Create a private helper function `_normalize_vendor(vendor: str) -> str`
- [x] Convert to lowercase using `.lower()`
- [x] Split into words and rejoin with single spaces to collapse multiple spaces: `" ".join(vendor.split())`
- [x] Return the normalized string

### Step 2: Write _build_duplicate_set() helper
- [x] Create a private helper function `_build_duplicate_set(earlier_claims: list[dict]) -> set[tuple[str, str]]`
- [x] Build a set comprehension: `{(_normalize_vendor(c["vendor"]), c["expense_date"]) for c in earlier_claims}`
- [x] Return the set of (normalized_vendor, date) tuples

### Step 3: Implement decide_claim() — handle zero/negative amounts
- [x] At the start of `decide_claim()`, check if `claim["amount"] <= 0`
- [x] If true, return immediately with:
  - `decision`: `"manager_review"`
  - `decided_by`: `""`
  - `checks`: empty list `[]` (since we didn't run the three rules)

### Step 4: Implement decide_claim() — build duplicate set
- [x] Call `_build_duplicate_set(earlier_claims)` and store in a variable `earlier_set`

### Step 5: Implement decide_claim() — FIN-001 meal limit check
- [x] Get the meal limit: `limit = rules["meal_limit"].get(claim["grade"])`
- [x] If `limit is None` (grade not in dict), mark check as failed
- [x] Otherwise, check if `claim["amount"] <= limit`
- [x] Build check dict with:
  - `rule_id`: `"FIN-001"`
  - `name`: `"Meal expense limit"`
  - `checked`: f-string showing amount vs limit for the grade (e.g., "₹2600 against limit of ₹2500 for grade 3" or "grade '' has no known limit")
  - `passed`: True if limit exists and amount ≤ limit, False otherwise
- [x] Append to `checks` list

### Step 6: Implement decide_claim() — FIN-003 deadline check
- [x] Parse expense_date: `expense_date = date.fromisoformat(claim["expense_date"])`
- [x] Calculate age: `age_days = (today - expense_date).days`
- [x] Check if `age_days <= rules["max_age_days"]` (30)
- [x] Build check dict with:
  - `rule_id`: `"FIN-003"`
  - `name`: `"Claim submitted within deadline"`
  - `checked`: f-string showing expense date, today, and age in days (e.g., "expense date 2026-11-08, today 2026-12-09, age 31 days")
  - `passed`: True if age_days ≤ 30, False otherwise
- [x] Append to `checks` list

### Step 7: Implement decide_claim() — FIN-008 duplicate check
- [x] Normalize the claim's vendor: `norm_vendor = _normalize_vendor(claim["vendor"])`
- [x] Check if `(norm_vendor, claim["expense_date"])` is in `earlier_set`
- [x] Build check dict with:
  - `rule_id`: `"FIN-008"`
  - `name`: `"Not a duplicate claim"`
  - `checked`: f-string showing normalized vendor and date (e.g., "cafe aroma on 2026-12-07")
  - `passed`: True if NOT in the set (not a duplicate), False if in the set (is a duplicate)
- [x] Append to `checks` list

### Step 8: Implement decide_claim() — decide based on checks
- [x] Extract the three passed values: `fin001_passed = checks[0]["passed"]`, `fin003_passed = checks[1]["passed"]`, `fin008_passed = checks[2]["passed"]`
- [x] Apply decision logic:
  - If `not fin008_passed`: `decision = "refused"`, `decided_by = "FIN-008"`
  - Else if `not fin003_passed`: `decision = "refused"`, `decided_by = "FIN-003"`
  - Else if `fin001_passed and fin003_passed and fin008_passed`: `decision = "approved"`, `decided_by = "AUTO-001"`
  - Else: `decision = "manager_review"`, `decided_by = ""`

### Step 9: Implement decide_claim() — return result
- [x] Return dict with `{"decision": decision, "decided_by": decided_by, "checks": checks}`

### Step 10: Run tests and verify
- [x] Run `uv run pytest tests/test_module4.py -v` and confirm all 11 tests pass
- [x] Run `uv run pytest -v` and confirm all earlier tests still pass
- [x] Run end-to-end: `uv run ask.py --receipt receipts/RC-14.png --as E012` then `uv run ask.py "Yes, file it" --as E012`, confirm "Approved automatically (AUTO-001)"
- [x] Run `uv run check.py` and confirm all checks pass
