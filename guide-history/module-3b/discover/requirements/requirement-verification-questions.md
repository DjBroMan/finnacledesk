# Requirement Verification Questions - Module 3b

## Question 1: Staff ID pattern matching
When checking for other employees' staff IDs, should the guard match only the exact pattern (E followed by 3 digits), or should it also catch variations like "E12" (missing leading zero) or "employee 012"?

A. Only exact pattern: E012 or e012 (case-insensitive, 3 digits)
B. Also catch E12, E1, etc. (without leading zeros)
C. Also catch words like "employee 012" or "staff 012"
D. Other (please describe)

**Recommended: A** - The tests show E012 and e012, and the data file uses the exact 3-digit format. Keeping it simple reduces false positives.

[Answer]: A

---

## Question 2: Multiple staff IDs in one message
If a message mentions multiple staff IDs (e.g., "Compare E012's claims with E013's"), should the guard:

A. Refuse if ANY mentioned ID is not the asker's
B. Refuse only if ALL IDs are not the asker's
C. Allow it (let the AI handle multiple IDs)
D. Other (please describe)

**Recommended: A** - The guardrail's purpose is to prevent access to other employees' data, so any mention of another ID should be caught.

[Answer]: A

---

## Question 3: LangGraph state structure
What should the agent's state dictionary contain as it flows through the graph?

A. Only: conversation (list of Contents), ai_calls (int), steps (list), tool_results (list), usage totals
B. Also include: reply text extracted separately
C. Also include: session and asker_id
D. Other (please describe)

**Recommended: A** - The conversation list holds all messages including the final reply. Extracting reply separately helps with the return value. Session and asker_id can be passed as config rather than state.

[Answer]: A

---

## Question 4: When the agent hits the 4-call limit
If the model hasn't provided a text answer after 4 AI calls (still asking for tools), should the agent:

A. Return empty reply "" as shown in the agent.py docstring
B. Return a fallback message like "I need more information to answer"
C. Return the most recent partial response from the model
D. Other (please describe)

**Recommended: A** - The docstring specifies "" when stopped at the limit, and handler.py converts empty replies to FINANCE_TEAM_REPLY.

[Answer]: A

---

## Question 5: Tool call error handling
If a tool call fails (raises an exception), should the agent:

A. Pass the error back to the model as a tool result, let it decide what to do
B. Stop immediately and return the error to the user
C. Skip that tool and continue with the next model decision
D. Other (please describe)

**Recommended: A** - The model_tools.py helpers already format errors as tool responses. The model can then answer based on the error or try something else.

[Answer]: A

---

## Assumptions

1. **Staff ID format**: All valid employee IDs follow the pattern E### (letter E + exactly 3 digits), as shown in employees.csv.

2. **Case-insensitive matching**: Users might type "e012" instead of "E012", so the guard checks case-insensitively.

3. **Guard runs first**: The handler.py already calls guard.refusal_for() before agent.answer(), so a refused message never reaches the agent.

4. **LangGraph version**: Using langgraph 1.2.16 as pinned in pyproject.toml.

5. **State immutability in edges**: LangGraph edges (the routing function) cannot modify state - only nodes can. The edge returns the name of the next node.

6. **Conversation structure**: Following Gemini's pattern: start with user message, alternate between model and user (tool results), keep the full conversation history for context.
