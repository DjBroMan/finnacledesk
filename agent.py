"""Module 3b: the agent. The AI model decides which tool to call; the desk calls it; the model answers.

Use the helpers in model_tools.py: list_tools(), call_model(), call_tool(), tool_reply(),
ai_step() and tool_step().
"""

import time
from typing import TypedDict

from google.genai import types
from langgraph.graph import END, StateGraph
from mcp import ClientSession

from model_tools import ai_step, call_model, call_tool, list_tools, tool_reply, tool_step as format_tool_step

MAX_AI_CALLS = 4  # a confused model must not loop and spend money


class AgentState(TypedDict):
    """State that flows through the LangGraph nodes."""
    conversation: list[types.Content]
    ai_calls: int
    steps: list[dict]
    tool_results: list[dict]
    input_tokens: int
    output_tokens: int
    total_tokens: int


async def model_step(state: AgentState, *, config) -> AgentState:
    """Call the AI model with the current conversation and available tools."""
    session: ClientSession = config["configurable"]["session"]
    
    # Get available tools from the MCP server
    tools = await list_tools(session)
    
    # Call the model with the conversation
    result = await call_model(state["conversation"], tools)
    
    # Append the model's reply to the conversation
    state["conversation"].append(result["content"])
    
    # Update counters and steps
    state["ai_calls"] += 1
    state["steps"].append(ai_step(state["ai_calls"], result))
    state["input_tokens"] += result["usage_metadata"]["input_tokens"]
    state["output_tokens"] += result["usage_metadata"]["output_tokens"]
    state["total_tokens"] += result["usage_metadata"]["total_tokens"]
    
    return state


async def tool_step(state: AgentState, *, config) -> AgentState:
    """Execute the tools the model requested and add results to conversation."""
    session: ClientSession = config["configurable"]["session"]
    asker_id: str = config["configurable"]["asker_id"]
    
    # Get the last message (the model's reply with tool calls)
    last_message = state["conversation"][-1]
    tool_calls = [part.function_call for part in last_message.parts if part.function_call]
    
    # Execute each tool call
    calls_and_results = []
    for call in tool_calls:
        start = time.time()
        try:
            result = await call_tool(session, call.name, dict(call.args), asker_id)
        except Exception as e:
            result = e
        
        seconds = round(time.time() - start, 2)
        
        # Add step and tool result
        state["steps"].append(format_tool_step(call.name, result, seconds))
        state["tool_results"].append({"name": call.name, "data": result})
        calls_and_results.append((call, result))
    
    # Add tool results to conversation
    state["conversation"].append(tool_reply(calls_and_results))
    
    return state


def should_continue(state: AgentState) -> str:
    """Decide whether to continue calling tools or end."""
    # Stop if we've reached the limit
    if state["ai_calls"] >= MAX_AI_CALLS:
        return END
    
    # Get the last model message
    last_message = state["conversation"][-1]
    
    # Check if the model asked for tools
    has_tool_calls = any(part.function_call for part in last_message.parts if hasattr(part, 'function_call'))
    
    if has_tool_calls:
        return "tool_step"
    else:
        return END


async def answer(session: ClientSession, text: str, asker_id: str) -> dict:
    """Answer one message with a LangGraph StateGraph: a model step, a tool step, and a routing edge.

    Start the conversation with the employee's message:
        [types.Content(role="user", parts=[types.Part(text=text)])]
    After the model step, the edge goes to the tool step if the model asked for tools (and fewer
    than MAX_AI_CALLS calls have been made), otherwise it ends. After the tool step, go back to the
    model. Change state only inside the steps; LangGraph ignores state changed in an edge.

    Return a dict with:
    - reply: the model's final text ("" if it stopped at the limit without one);
    - steps: the "What I did" lines in the order they happened (use ai_step() and tool_step());
    - ai_calls, input_tokens, output_tokens, total_tokens: summed over the AI calls;
    - tool_results: a list of {"name": tool name, "data": what the tool returned}.
    """
    # Create initial user message
    user_message = types.Content(role="user", parts=[types.Part(text=text)])
    
    # Initialize state
    initial_state: AgentState = {
        "conversation": [user_message],
        "ai_calls": 0,
        "steps": [],
        "tool_results": [],
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,
    }
    
    # Build the graph
    graph = StateGraph(AgentState)
    
    # Add nodes
    graph.add_node("model_step", model_step)
    graph.add_node("tool_step", tool_step)
    
    # Set entry point
    graph.set_entry_point("model_step")
    
    # Add edges
    graph.add_conditional_edges("model_step", should_continue)
    graph.add_edge("tool_step", "model_step")
    
    # Compile and run
    app = graph.compile()
    final_state = await app.ainvoke(
        initial_state,
        config={"configurable": {"session": session, "asker_id": asker_id}}
    )
    
    # Extract the final reply text
    reply = ""
    for message in reversed(final_state["conversation"]):
        if message.role == "model":
            # Get text from parts, excluding thoughts
            for part in message.parts:
                if hasattr(part, 'text') and part.text:
                    # Check if this part has thought attribute (Gemini thinking)
                    if not hasattr(part, 'thought') or not part.thought:
                        reply = part.text.strip()
                        break
            if reply:
                break
    
    # Return the result
    return {
        "reply": reply,
        "steps": final_state["steps"],
        "ai_calls": final_state["ai_calls"],
        "input_tokens": final_state["input_tokens"],
        "output_tokens": final_state["output_tokens"],
        "total_tokens": final_state["total_tokens"],
        "tool_results": final_state["tool_results"],
    }
