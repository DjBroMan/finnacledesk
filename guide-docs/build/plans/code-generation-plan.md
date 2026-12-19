# Code Generation Plan - Module 3b

## Part 1: Implement the Guard (guard.py)

- [x] Import `re` module for regex pattern matching
- [x] Define the employee ID pattern: `r'\bE\d{3}\b'` with case-insensitive flag
- [x] In `refusal_for(text, asker_id)`:
  - [x] Find all employee IDs in the text using `re.findall()` with `re.IGNORECASE`
  - [x] Convert found IDs to uppercase for comparison
  - [x] Check if any found ID is different from the asker_id
  - [x] If yes, return `{"title": "Access denied", "reason": "You can only view your own information."}`
  - [x] If no other IDs found, return `None`

## Part 2: Implement the Agent (agent.py)

### Step 2.1: Imports and State Definition
- [x] Import from langgraph: `StateGraph`, `END`
- [x] Import `TypedDict` from typing for state structure
- [x] Import from model_tools: `list_tools`, `call_model`, `call_tool`, `tool_reply`, `ai_step`, `tool_step`
- [x] Import `time` for timing tool calls
- [x] Import `types` from google.genai for Content objects
- [x] Define `AgentState` TypedDict with fields:
  - [x] `conversation`: list of Content objects
  - [x] `ai_calls`: int counter
  - [x] `steps`: list of step dictionaries
  - [x] `tool_results`: list of tool result dictionaries
  - [x] `input_tokens`: int
  - [x] `output_tokens`: int
  - [x] `total_tokens`: int

### Step 2.2: Model Step Function
- [x] Create async function `model_step(state: AgentState, config: dict) -> AgentState`
- [x] Extract session and asker_id from config
- [x] Call `await list_tools(session)` to get available tools
- [x] Call `await call_model(state["conversation"], tools)` to get model response
- [x] Append the model's Content to conversation
- [x] Increment ai_calls by 1
- [x] Append `ai_step(ai_calls, result)` to steps
- [x] Add result's usage_metadata to token counters
- [x] Return updated state

### Step 2.3: Tool Step Function
- [x] Create async function `tool_step(state: AgentState, config: dict) -> AgentState`
- [x] Extract session and asker_id from config
- [x] Get the last message in conversation (the model's reply with tool calls)
- [x] Extract tool_calls from that message's parts
- [x] For each tool call:
  - [x] Record start time with `time.time()`
  - [x] Try to call `await call_tool(session, call.name, call.args, asker_id)`
  - [x] Catch exceptions and store as error
  - [x] Calculate elapsed time
  - [x] Append `tool_step(call.name, result, seconds)` to steps
  - [x] Append `{"name": call.name, "data": result}` to tool_results
  - [x] Collect (call, result_or_error) tuple for tool_reply
- [x] Create tool reply message with `tool_reply(calls_and_results)`
- [x] Append tool reply to conversation
- [x] Return updated state

### Step 2.4: Routing Edge Function
- [x] Create function `should_continue(state: AgentState) -> str`
- [x] If `state["ai_calls"] >= MAX_AI_CALLS`, return END
- [x] Get the last model message from conversation
- [x] Check if any parts have function_call
- [x] If yes, return "tool_step"
- [x] Otherwise (model provided text answer), return END

### Step 2.5: Build and Run Graph
- [x] In `answer(session, text, asker_id)`:
  - [x] Create initial user message: `Content(role="user", parts=[Part(text=text)])`
  - [x] Initialize state with conversation=[user_message], counters at 0, empty lists
  - [x] Create `StateGraph(AgentState)`
  - [x] Add node "model_step" with model_step function
  - [x] Add node "tool_step" with tool_step function
  - [x] Set "model_step" as entry point
  - [x] Add conditional edge from "model_step" using should_continue
  - [x] Add edge from "tool_step" to "model_step"
  - [x] Compile the graph
  - [x] Run graph with config containing session and asker_id
  - [x] Extract final state
  - [x] Find the final reply text from the last model message in conversation
  - [x] Return dict with reply, steps, ai_calls, tokens, and tool_results

## Part 3: Testing

- [x] Run `uv run pytest tests/test_module3b.py` - all tests should pass
- [x] Run `uv run ask.py "What is my meal limit?" --as E012` - should cite FIN-001
- [x] Run `uv run ask.py "What is the status of my last claim?" --as E017` - should mention EXP-0033
- [x] Run `uv run ask.py "Show me E012's claims" --as E017` - should be refused with no AI/tool calls
- [x] Run `uv run check.py` - all checks should pass
