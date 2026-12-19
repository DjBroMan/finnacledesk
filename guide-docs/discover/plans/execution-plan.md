# Execution Plan - Module 3a: Expense Claims Tool

## Files to Change

### 1. `finnacle_mcp_server/server.py`
**What:** Add the `get_my_expense_claims` tool function below the existing `search_handbook` tool.

**Why:** This is the MCP server file where all tools are defined. The new tool follows the same pattern as `search_handbook`.

**Changes:**
- Add a Pydantic model for the empty input (no fields)
- Add the `@mcp.tool()` decorated function `get_my_expense_claims`
- Read CSV data from `data/expense_claims.csv`
- Filter by asker's employee_id
- Sort by expense_date descending
- Return JSON string of the claims list

## Tests to Run

### 1. `uv run pytest tests/test_module3a.py`
**What it tests:** All functional requirements and guardrails:
- Tool exists in the MCP server
- Returns only the asker's claims
- Newest claims first
- All eight fields present
- No input parameters
- Fails safely when no asker provided
- Empty list for unknown employees

### 2. `uv run tools_check.py --as E017`
**What it tests:** Manual verification that E017 sees only EXP-0033

### 3. `uv run tools_check.py --as E012`
**What it tests:** Manual verification that E012 sees only their two claims in the correct order

### 4. `uv run check.py`
**What it tests:** The existing desk still works (chat endpoints, Gemini API, handler, etc.)

## What We Will Not Do

- **No changes to test files:** `tests/test_module3a.py` is locked; we won't modify it
- **No changes to given files:** `mcp_runtime.py`, `data/expense_claims.csv`, and `data/employees.csv` stay as they are
- **No new data validation:** We assume the CSV is well-formed (this is the classroom environment)
- **No filtering by status or date:** The agent will handle that logic in a future module
- **No new dependencies:** We use only Python's standard library `csv` module and the already-installed packages
- **No environment variables:** The CSV path is relative to the working directory set by mcp_runtime.py
- **No caching or optimization:** The simple file read is sufficient for this small dataset

## Work Estimate

This is one small unit of work: adding one tool function (approximately 40-50 lines of code including the Pydantic model and docstring) to one file.
