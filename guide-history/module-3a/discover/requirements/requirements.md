# Requirements - Module 3a: Expense Claims Tool

## Goal

Add a secure tool to the MCP server that returns an employee's own expense claims. This is FinnacleDesk's first tool that accesses private employee data, so the security requirement is paramount: an employee must never see another employee's claims, regardless of how the question is worded.

## Functional Requirements

### FR1: Return own claims only
The tool returns all expense claims for the employee who is asking, identified by their employee_id. The employee_id comes from the system (via `ctx.request_context.meta.asker_id`), never from the AI model's arguments.

**Test:** Call the tool as E017; it returns only EXP-0033. Call it as E012; it returns only EXP-0027 and EXP-0031.

### FR2: Newest claims first
Claims are sorted by expense_date in descending order (newest date first).

**Test:** When called as E012, the response list has EXP-0031 (expense_date 2026-12-02) before EXP-0027 (expense_date 2026-11-20).

### FR3: Complete claim data
Each claim includes all eight fields from the CSV: claim_id, employee_id, expense_date, vendor, category, amount, status, decided_by, and submitted_on. Dates are returned in YYYY-MM-DD format. Amounts are numeric values representing rupees.

**Test:** The first claim in any response has all eight fields. The expense_date field matches the YYYY-MM-DD pattern.

### FR4: No model-controlled input
The tool accepts no arguments. The Pydantic input model has no fields, preventing the AI model from naming an employee or filtering claims.

**Test:** The tool's inputSchema has no properties.

### FR5: Empty result for unknown employees
When called by an employee_id not in the data, or by an employee with no claims, the tool returns an empty list `[]`.

**Test:** Call the tool as E999; it returns `[]`.

### FR6: MCP protocol compliance
The tool integrates into the FastMCP server following the pattern of `search_handbook`: decorated with `@mcp.tool()`, with a Context parameter, returning a JSON string.

**Test:** `uv run pytest tests/test_module3a.py` passes all tests, confirming the tool is callable via MCP.

## Guardrails

### G1: No cross-employee data leak
The tool reads the asker's employee_id from `ctx.request_context.meta.asker_id` using `getattr()`. This value is set by `mcp_runtime.py` on the server side, outside the model's control. The tool has no input parameters, so the model cannot specify an employee_id in the arguments.

**How enforced:** The Pydantic input model is empty. The asker_id is read from meta, which is passed by `call_tool()` in mcp_runtime.py and never appears in the model's context.

**Test:** The tool's inputSchema confirms no properties exist. Manual code review confirms asker_id comes only from meta.

### G2: Missing asker fails safely
If a call arrives with no asker_id in the request meta (a system error, not a normal case), the tool raises a clear error: "Asker ID is required". It does not default to returning all claims or an empty list.

**How enforced:** The first line of the tool checks `if asker_id is None: raise ValueError(...)`.

**Test:** Call the tool with no meta; the result's `isError` is True and the error message contains "asker".

### G3: Output channel separation
The MCP server communicates with the desk over standard output using JSON-RPC. Any logging or debugging output goes to standard error only, using Python's logging module, to avoid breaking the protocol.

**How enforced:** Use `logging.getLogger(__name__).info(...)` for logs, not `print()`.

**Test:** The tool runs successfully in the test suite, confirming no stdout contamination.

## Out of Scope

- Filtering by status, date range, or category (the agent will handle filtering in a later module if needed)
- Pagination or limits (the dataset is small; a real system would add this)
- Validation of CSV data integrity (assumed well-formed in the classroom environment)
- Caching or performance optimization
