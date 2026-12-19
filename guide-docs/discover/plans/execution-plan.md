# Execution plan: Module 4

## File to change

**`claim_rules.py`** — Fill in the `decide_claim()` function (currently raises `NotImplementedError`).

## What will be implemented

### 1. Helper: Normalize vendor names
Create a helper function `_normalize_vendor(vendor: str) -> str` that converts to lowercase and collapses multiple spaces to one space. This keeps the duplicate-detection logic clean and testable.

Example: `"Cafe  Aroma "` → `"cafe aroma"`

### 2. Helper: Build duplicate set
Create a helper function `_build_duplicate_set(earlier_claims: list[dict]) -> set[tuple[str, str]]` that returns a set of `(normalized_vendor, expense_date)` tuples. This makes each duplicate check O(1) instead of O(n).

### 3. Main logic: decide_claim()
Implement the function in four steps:

**Step A:** Handle zero/negative amounts immediately (send to manager_review before checking the three rules).

**Step B:** Run the three checks in order, building the `checks` list:
- FIN-001: Compare amount to `rules["meal_limit"].get(claim["grade"])`. If the grade is not in the dict, mark as failed.
- FIN-003: Parse `claim["expense_date"]` to a date, calculate age in days, check if ≤ 30.
- FIN-008: Normalize the claim's vendor, check if `(normalized_vendor, expense_date)` is in the duplicate set built from `earlier_claims`.

**Step C:** Decide based on the checks:
- If FIN-008 failed (duplicate): return `"refused"` with `"FIN-008"`
- Else if FIN-003 failed (deadline): return `"refused"` with `"FIN-003"`
- Else if all three passed: return `"approved"` with `"AUTO-001"`
- Otherwise (e.g., over limit, unknown grade): return `"manager_review"` with `""`

**Step D:** Return the structured result with `decision`, `decided_by`, and the `checks` list.

## Tests to run

1. **`uv run pytest tests/test_module4.py -v`** — All 11 locked tests must pass.
2. **`uv run pytest -v`** — All earlier modules' tests must still pass.
3. **End-to-end test:** `uv run ask.py --receipt receipts/RC-14.png --as E012` then `uv run ask.py "Yes, file it" --as E012` should output "Approved automatically (AUTO-001)".
4. **`uv run check.py`** — All quality checks must pass.

## What will NOT be done

- No changes to `claim_decision.py`, `receipt_reader.py`, `receipt_flow.py`, `claims_store.py`, `handler.py`, or `tests/test_module4.py` (all given and working).
- No new database queries or file I/O inside `decide_claim()`.
- No additional guardrails beyond what `claim_decision.py` already applies (category check, instruction detection, AUTO-001 limit).
- No validation of date format (we assume the caller provides valid YYYY-MM-DD strings).
- No logging or tracing inside `decide_claim()` (keep it pure and testable).
