# Code Generation Plan - Module 3a: Expense Claims Tool

## Steps

### Step 1: Create the empty input model
- [x] Add a Pydantic `BaseModel` class named `GetMyExpenseClaimsInput` with no fields
- [x] This enforces that the tool accepts no arguments from the AI model

### Step 2: Write the tool function signature
- [x] Add the `@mcp.tool()` decorator
- [x] Define function `get_my_expense_claims` with only a `ctx: Context` parameter
- [x] Add the return type annotation: `-> str`

### Step 3: Write the tool's docstring
- [x] Describe what the tool returns: a JSON list of the asker's expense claims
- [x] List all eight fields: claim_id, employee_id, expense_date (YYYY-MM-DD), vendor, category, amount (rupees), status, decided_by, submitted_on (YYYY-MM-DD)
- [x] State explicitly that it takes no input
- [x] State that claims are newest first (sorted by expense_date descending)

### Step 4: Read and validate the asker_id
- [x] Use `getattr(ctx.request_context.meta, "asker_id", None)` to read who is asking
- [x] Check if `asker_id is None` and raise `ValueError("Asker ID is required")` if so
- [x] Log to stderr with `logger.info()` that the tool was called by this asker_id

### Step 5: Read and parse the CSV file
- [x] Open `data/expense_claims.csv` using Python's `csv.DictReader`
- [x] Read all rows into a list of dictionaries

### Step 6: Filter claims for the asker
- [x] Filter the list to include only rows where `employee_id == asker_id`
- [x] If the filtered list is empty, return `json.dumps([])` immediately

### Step 7: Sort claims newest first
- [x] Parse the `expense_date` field of each claim as a date string
- [x] Sort the filtered list by `expense_date` in descending order (newest first)

### Step 8: Return the JSON result
- [x] Use `json.dumps(claims, ensure_ascii=False)` to convert the list to a JSON string
- [x] Return the JSON string

### Step 9: Verify the code matches the requirements
- [x] Check that no input parameters exist beyond `ctx`
- [x] Check that asker_id comes from meta, not from arguments
- [x] Check that the tool logs to stderr only (using `logger`, not `print`)
- [x] Check that dates remain in YYYY-MM-DD format
- [x] Check that all eight CSV fields are included in the output

### Step 10: Run the tests
- [x] Run `uv run pytest tests/test_module3a.py` and verify all tests pass
- [x] Run `uv run tools_check.py --as E017` and verify only EXP-0033 is returned
- [x] Run `uv run tools_check.py --as E012` and verify EXP-0031 comes before EXP-0027
- [x] Run `uv run check.py` and verify all checks pass
