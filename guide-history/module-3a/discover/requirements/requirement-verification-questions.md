# Requirements Verification Questions - Module 3a

## Question 1: Error message wording
When a tool call comes with no asker_id in the _meta, what should the error message say?

**A)** "Missing asker_id in request meta"  
**B)** "No asker information provided"  
**C)** "Asker ID is required" *(recommended — clear and simple for the model)*  
**D)** Other (please describe)

**Why recommended:** The error should be clear and direct. The model never sees _meta, so the message should use plain terms.

[Answer]: C

---

## Question 2: Return format for empty results
When an unknown employee ID (like E999) or an employee with no claims asks, should the tool return:

**A)** An empty list `[]` *(recommended — consistent with search_handbook, which returns a list)*  
**B)** An error message  
**C)** A JSON object with a message field like `{"claims": [], "message": "No claims found"}`  
**D)** Other (please describe)

**Why recommended:** An empty list is the simplest response. The agent calling this tool can interpret an empty list naturally, and it matches the pattern of the existing search_handbook tool.

[Answer]: A

---

## Question 3: Date field format in CSV
The expense_claims.csv file has dates. Should the tool:

**A)** Return dates exactly as they appear in the CSV  
**B)** Parse and validate dates to ensure YYYY-MM-DD format, raising an error if invalid *(recommended — the description promises YYYY-MM-DD)*  
**C)** Parse and reformat any recognized date format to YYYY-MM-DD  
**D)** Other (please describe)

**Why recommended:** The tool's description promises YYYY-MM-DD format. Validating ensures we keep that promise, and the CSV already uses that format, so parsing is straightforward.

[Answer]: B

---

## Question 4: Status field values
The expense_claims.csv has a status field (approved, pending, etc.). Should the tool:

**A)** Return all claims regardless of status *(recommended — the requirements don't filter by status)*  
**B)** Return only approved claims  
**C)** Return only pending claims  
**D)** Other (please describe)

**Why recommended:** The module prompt says "returns the claims of the employee who is asking" with no mention of filtering by status. The employee should see all their claims.

[Answer]: A

---

## Question 5: Handling malformed CSV data
If the CSV file is missing a required field or has malformed data for one claim, should the tool:

**A)** Skip the malformed row and return the valid claims with a warning logged to stderr *(recommended — partial results are better than complete failure)*  
**B)** Raise an error and return nothing  
**C)** Return the row with None for missing fields  
**D)** Other (please describe)

**Why recommended:** The desk should stay available even if data has issues. Logging to stderr alerts developers while still serving the user.

[Answer]: A

---

## Question 6: CSV file location
The data files are in the `data/` folder. Should the tool:

**A)** Use a relative path from the server's working directory, like `data/expense_claims.csv` *(recommended — matches the project structure)*  
**B)** Use an absolute path  
**C)** Make the path configurable via environment variable  
**D)** Other (please describe)

**Why recommended:** The mcp_runtime.py sets the server's working directory to PROJECT_FOLDER (the workspace root), so relative paths from there will work reliably.

[Answer]: A

---

## Assumptions

Based on the given files and module prompt, I assume:

1. **The CSV files are well-formed** in the current test environment, so basic CSV parsing with Python's standard library will work.

2. **The employee_id field in expense_claims.csv matches the format in employees.csv** (like E012, E017), and both files use the same employee ID scheme.

3. **The "newest first" sort order means by expense_date**, not by submitted_on. The test expects EXP-0031 before EXP-0027 for E012, and EXP-0031's expense_date (2026-12-02) is after EXP-0027's (2026-11-20), confirming this.

4. **The tool runs in the same Python process as the FastMCP server**, so it can read files from disk directly without needing HTTP calls or database queries.

5. **All eight fields in the CSV** (claim_id, employee_id, expense_date, vendor, category, amount, status, decided_by, submitted_on) **should be returned**. The test checks for eight fields, and the requirements ask for each field to be described.

6. **The amount field represents rupees as a plain number** (like 650, 4200), not as a formatted string with currency symbols.
