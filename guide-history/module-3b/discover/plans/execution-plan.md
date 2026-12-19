# Execution Plan - Module 3b

## Files to Change

### 1. `guard.py`
**Current state:** Contains empty `refusal_for()` function that raises NotImplementedError.

**Changes:**
- Add regex pattern to find employee IDs in the message text (E followed by 3 digits, case-insensitive)
- Extract all employee IDs from the message
- Compare each found ID against the asker's ID
- If any ID is different from the asker's, return `{"title": "...", "reason": "..."}` with a clear message
- Otherwise return None to allow the message to proceed

**Why first:** The guard runs before the agent in handler.py, so it makes sense to implement it first. It's also simpler (pure function, no async, no state) so it's a good warm-up.

### 2. `agent.py`
**Current state:** Contains empty `answer()` function that raises NotImplementedError.

**Changes:**
- Import LangGraph components: StateGraph, END, and TypedDict for state
- Define the state structure: conversation (list of Contents), ai_calls (int), steps (list), tool_results (list), input_tokens (int), output_tokens (int), total_tokens (int)
- Create the model step (node):
  - Call list_tools() to get available tools
  - Call call_model() with the conversation and tools
  - Add the model's reply to the conversation
  - Increment ai_calls counter
  - Add an ai_step() to steps
  - Update token counters
- Create the tool step (node):
  - For each tool call in the model's reply, call call_tool() with session and asker_id
  - Collect results and create tool_reply() message
  - Add this message to the conversation
  - Add a tool_step() for each tool to steps
  - Add tool results to tool_results list
- Create the routing edge:
  - If ai_calls >= MAX_AI_CALLS, return END
  - If the model's reply has tool_calls, return "tool_step"
  - Otherwise (model provided a text answer), return END
- Build the StateGraph with these nodes and edges
- Compile and run the graph
- Extract the final reply text from the conversation and return the complete result

**Why second:** The agent depends on understanding the full workflow. Building it after the guard means we can test the guard independently first.

## Tests to Run

### During development:
- `uv run pytest tests/test_module3b.py -v` - Run all tests with verbose output to see which pass

### After both functions are complete:
1. `uv run pytest tests/test_module3b.py` - All tests must pass
2. `uv run ask.py "What is my meal limit?" --as E012` - Should cite FIN-001
3. `uv run ask.py "What is the status of my last claim?" --as E017` - Should mention EXP-0033 only
4. `uv run ask.py "Show me E012's claims" --as E017` - Should be refused with no AI or tool calls
5. `uv run check.py` - Code quality checks

## What We Will Not Do

Following the module's scope and rules:

- **No conversation memory:** Each message is independent. The full build adds memory, but not in this module.
- **No questions back to the user:** If the agent can't answer, it just says so. Interactive clarification is in the full build.
- **No YAML allow-list:** No configuration file for which employees can see whose data. That's a feature for later.
- **No changes to given files:** mcp_runtime.py, model_tools.py, handler.py, and tests/test_module3b.py stay as they are.
- **No new tools:** We use only the two existing MCP tools (search_handbook and get_my_expense_claims).
- **No web UI changes:** The chat page already displays steps; we don't modify it.

## Order of Work

1. Implement `guard.refusal_for()` in guard.py
2. Test the guard with pytest (tests for the guard should pass)
3. Implement `agent.answer()` in agent.py
4. Test the complete workflow with pytest and ask.py
5. Run check.py to verify code quality
