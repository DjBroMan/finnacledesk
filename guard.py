"""Module 3b: the guard. It runs before the agent, so a refused message never reaches the AI model."""

import re

# Pattern: E followed by exactly 3 digits (e.g., E012, e012)
EMPLOYEE_ID_PATTERN = re.compile(r'\bE\d{3}\b', re.IGNORECASE)


def refusal_for(text: str, asker_id: str) -> dict | None:
    """Refuse a message that names another employee's staff ID.

    Staff IDs look like E012; people may type them in lower case too (e012).
    Return None if the message may go on: it names no staff ID, or only the asker's own.
    Otherwise return {"title": "...", "reason": "..."}, in plain words for the employee.
    """
    # Find all employee IDs in the message
    found_ids = EMPLOYEE_ID_PATTERN.findall(text)
    
    # Convert to uppercase for comparison
    found_ids = [id.upper() for id in found_ids]
    
    # Check if any found ID is different from the asker's
    for found_id in found_ids:
        if found_id != asker_id.upper():
            return {
                "title": "Access denied",
                "reason": "You can only view your own information."
            }
    
    # No other employee IDs found, allow the message
    return None
