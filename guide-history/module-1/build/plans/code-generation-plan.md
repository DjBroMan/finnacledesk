# Code Generation Plan — Module 1

## File: `gemini_client.py`

### Steps

- [x] **Step 1:** Define an inner function `_make_call()` that creates a Gemini client using `genai.Client(api_key=os.getenv("GEMINI_API_KEY"))` and calls `client.models.generate_content(model=MODEL_NAME, contents=message_text, config=types.GenerateContentConfig(system_instruction=system_instruction))`, returning the response.

- [x] **Step 2:** Decorate `_make_call()` with `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4), reraise=True)` so that any exception triggers a retry with exponential backoff: 1 second after the first failure, 2 seconds after the second, up to 3 attempts total.

- [x] **Step 3:** At the start of `call_gemini()`, record the start time using `time.time()`.

- [x] **Step 4:** Wrap the call to `_make_call()` in a try-except block. In the try block, call `_make_call()` and store the result in `response`.

- [x] **Step 5:** Extract the reply text from `response.text`, or use `""` if `response.text` is `None` or empty.

- [x] **Step 6:** Extract the token counts from `response.usage_metadata`: read `prompt_token_count`, `candidates_token_count`, and `total_token_count`.

- [x] **Step 7:** Calculate `duration = time.time() - start_time`.

- [x] **Step 8:** Build and return a dict with three keys: `"reply"` (the text or empty string), `"usage_metadata"` (a dict with `"input_tokens"`, `"output_tokens"`, `"total_tokens"`), and `"duration"` (the calculated time in seconds).

- [x] **Step 9:** In the except block, catch any `Exception`, calculate the duration, and raise `GeminiAPIError` with a short message like `"Gemini API failed after 3 attempts"`.

---

## Verification before stopping

Before I mark this stage complete, I will check:

1. The `@traceable` line above `call_gemini()` is unchanged.
2. The function uses `genai.Client(...).models.generate_content(model=MODEL_NAME, contents=..., config=types.GenerateContentConfig(system_instruction=...))`.
3. The retry decorator specifies `stop_after_attempt(3)` and `wait_exponential(multiplier=1, min=1, max=4)`.
