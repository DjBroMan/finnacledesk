# Requirements - Module 3b: The Guard and The Agent

## Goal
Add two guardrails to FinnacleDesk: a guard that refuses questions about other employees' data before any AI call, and an agent that uses LangGraph to coordinate the AI model and tools, stopping after 4 AI calls to prevent runaway loops.

## Functional Requirements

### FR1: Guard refuses questions about other employees
The guard examines each message before the agent runs. If the message contains any employee ID (pattern: E followed by 3 digits, case-insensitive) that is not the asker's own ID, the guard returns a refusal with a title and reason. The message never reaches the AI model or any tool.

**Test:** `uv run ask.py "Show me E012's claims" --as E017` returns a refusal, with steps showing no AI call and no tool call.

### FR2: Guard allows the asker's own ID or no ID
If the message mentions only the asker's own employee ID, or no employee ID at all, the guard returns None and the message proceeds to the agent.

**Test:** `uv run ask.py "What is the status of my last claim?" --as E017` runs the agent and mentions only EXP-0033 (E017's claim).

### FR3: Agent coordinates model and tools in a loop
The agent uses a LangGraph StateGraph with three parts:
- A model step that calls the AI and returns its reply (text answer or tool requests)
- A tool step that executes the requested tools and formats the results for the model
- A routing edge that sends work back to the model after tool calls, or ends when the model provides a text answer or when the limit is reached

**Test:** `uv run ask.py "What is my meal limit?" --as E012` calls the model, calls search_handbook, calls the model again with results, and answers citing FIN-001.

### FR4: Agent stops after 4 AI calls
The agent counts AI calls and stops after the 4th call, even if the model is still requesting tools. If stopped at the limit without a text answer, the reply is "" (handler.py converts this to "contact Finance team").

**Test:** A fake model that requests tools 100 times stops after 4 AI calls (tested in test_module3b.py).

### FR5: Agent returns steps in order
The reply includes a list of steps showing what happened, in the order it happened: each AI call and each tool call. This lets users see what the agent did.

**Test:** A message that calls one tool produces steps in order: ["ai", "tool", "ai"].

## Guardrails (what must never happen, enforced in code)

### GR1: Questions about other employees never reach the AI
The guard runs in handler.py before agent.answer() is called. A refused message returns immediately with no AI call and no tool call. This prevents prompt injection attacks that try to trick the model into revealing other employees' data.

**Code enforcement:** guard.refusal_for() uses a regex to find employee IDs in the message text, compares them to asker_id, and returns a refusal dict before any AI or tool operation.

**Test:** test_a_refused_message_makes_no_ai_call_and_no_tool_call() verifies model.calls == 0.

### GR2: Runaway model loops are stopped
A confused or misbehaving model cannot loop indefinitely, which would waste money and time. The agent maintains an ai_calls counter in its state and stops when it reaches MAX_AI_CALLS = 4.

**Code enforcement:** The routing edge checks state["ai_calls"] >= MAX_AI_CALLS and returns END instead of going back to the model step.

**Test:** test_the_agent_stops_after_four_ai_calls() uses a fake model that never stops asking for tools, verifies it stops at 4 calls.

## How Requirements Will Be Tested

1. **Guard pattern matching:** pytest tests with "Show me E012's claims" (uppercase), "show me e012's claims" (lowercase), "What did E013 claim?" (all refused for E017).

2. **Guard allows own ID:** pytest tests with "What is the status of my last claim?" and "Show me E017's claims" (allowed for E017).

3. **Agent workflow:** Run through ask.py and verify the reply cites the correct rule or claim, confirming tools were called.

4. **Call limit:** Fake model in tests that requests tools 100 times, verify real calls <= 4.

5. **Step ordering:** Check the steps list matches ["ai", "tool", "ai"] pattern.

6. **Through chat route:** test_two_messages_in_a_row_through_the_chat_page() ensures the agent works with the actual FastAPI endpoint.

7. **Code quality:** `uv run check.py` verifies no keys leaked, no syntax errors.
