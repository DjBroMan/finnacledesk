# Execution Plan — Module 1

## Files to change

### 1. `gemini_client.py`
**What changes:** Fill the body of the `call_gemini(message_text, system_instruction)` function (currently raises `NotImplementedError`).

**What stays unchanged:**
- All imports at the top
- `MODEL_NAME = "gemini-3.5-flash-lite"`
- The `GeminiAPIError` class definition
- The `@traceable` decorator line above `call_gemini()`
- The function signature and docstring

**The new code will:**
1. Record the start time
2. Create a Gemini client with the API key from the environment
3. Call `client.models.generate_content()` with the model name, message text, and system instruction wrapped in a `GenerateContentConfig`
4. Retry the call on any exception, using tenacity's `@retry` decorator with `stop_after_attempt(3)` and `wait_exponential(multiplier=1, min=1, max=4)`
5. Extract the reply text from the response (or `""` if none)
6. Extract `prompt_token_count`, `candidates_token_count`, and `total_token_count` from `response.usage_metadata`
7. Calculate the duration from start time to now
8. Return a dict with `reply`, `usage_metadata` (renamed keys), and `duration`
9. If all three attempts fail, raise `GeminiAPIError`

## Tests I will run

1. **Unit tests:** `uv run pytest tests/test_module1.py` — all six non-live tests must pass (the live test is skipped unless `RUN_LIVE=1`).
2. **CLI test:** `uv run ask.py "What is FinnacleDesk?" --as E012` — must print a reply with token counts above zero.
3. **Setup check:** `uv run check.py` — all checks must pass.

## What I will NOT do

- I will not change `main.py`, `handler.py`, `ask.py`, `check.py`, the `ui/` folder, or the locked test file `tests/test_module1.py`.
- I will not add any new libraries to `pyproject.toml`.
- I will not change the `@traceable` decorator or `MODEL_NAME`.
- I will not add logging of the API key.
- I will not build any extra features beyond what the requirements specify (I may suggest one at the Finish stage).
