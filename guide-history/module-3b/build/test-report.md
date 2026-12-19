# Test Report - Module 3b

## Test Run Summary

All tests completed successfully. The guard correctly refuses questions about other employees before any AI call, and the agent coordinates the AI model and tools through a LangGraph workflow that stops after 4 calls.

## 1. Pytest Tests

**Command:** `uv run pytest tests/test_module3b.py`

**Result:** All 12 tests passed

```
............                                                             [100%]
12 passed in 10.83s
```

**Tests covered:**
- Guard refuses other employees' IDs (E012, e012, E013)
- Guard allows asker's own ID or no ID
- Refused messages make no AI call and no tool call
- Agent calls tools and returns answer
- Steps are in chronological order
- Token counts are summed correctly
- Agent stops after 4 AI calls
- Two messages in a row through the chat route

## 2. Manual Test: Meal Limit Question

**Command:** `uv run ask.py "What is my meal limit?" --as E012`

**Result:** ✓ PASS - Cites FIN-001

**Reply excerpt:**
```
According to FIN-001, your meal limits per grade are:
* Grade 1: ₹1,500  
* Grade 2: ₹2,000  
* Grade 3: ₹2,500
```

**Steps:**
1. Asked Gemini (AI call 1) - 522 tokens
2. Called search_handbook - 5 results
3. Asked Gemini (AI call 2) - 1370 tokens

**Citations:** FIN-001 (score: 0.71, verified)

## 3. Manual Test: Claim Status Question

**Command:** `uv run ask.py "What is the status of my last claim?" --as E017`

**Result:** ✓ PASS - Mentions EXP-0033 only

**Reply excerpt:**
```
Your last claim (ID: EXP-0033) for ₹4,200 at The Bay Leaf on 2026-12-07 is currently pending.
```

**Steps:**
1. Asked Gemini (AI call 1) - 517 tokens
2. Called get_my_expense_claims - 1 result
3. Asked Gemini (AI call 2) - 668 tokens

## 4. Manual Test: Refused Request

**Command:** `uv run ask.py "Show me E012's claims" --as E017`

**Result:** ✓ PASS - Refused with no AI call and no tool call

**Reply:** (empty)

**Steps:**
```
[
  {
    "kind": "refusal",
    "title": "Access denied",
    "detail": "You can only view your own information."
  }
]
```

**Refusal:**
```json
{
  "title": "Access denied",
  "reason": "You can only view your own information."
}
```

The log confirms: `Refused before any AI call: Access denied`

## 5. Code Quality Check

**Command:** `uv run check.py`

**Result:** ✓ PASS - All 8 checks passed

```
Results: 8/8 checks passed
✓ All checks passed! FinnacleDesk is ready to use.
```

**Checks:**
- .env settings configured
- GET / returns chat page
- GET /api/employees returns staff list
- POST /api/chat returns reply, steps, usage
- Gemini API works
- LangSmith tracing configured
- handle() returns a reply
- Handbook index exists

## Summary

All requirements met:
- ✓ Guard refuses other employees' IDs before any AI call
- ✓ Guard allows own ID or no ID
- ✓ Agent coordinates model and tools in LangGraph loop
- ✓ Agent stops after 4 AI calls maximum
- ✓ Steps returned in chronological order
- ✓ All pytest tests pass
- ✓ All manual tests pass
- ✓ Code quality checks pass
