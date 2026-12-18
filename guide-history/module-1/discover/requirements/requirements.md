# Requirements — Module 1: The Gemini call

## Goal

Fill the body of `call_gemini(message_text, system_instruction)` in `gemini_client.py` so that FinnacleDesk can send every employee's question to Google's Gemini API and show the answer with accurate token counts. The call must handle temporary failures by retrying, and report how long it took.

## Functional Requirements

### FR1: Send question to Gemini and return the answer

`call_gemini()` creates a `genai.Client` with the API key from the `GEMINI_API_KEY` environment variable, calls `client.models.generate_content()` with the model name `gemini-3.5-flash-lite`, the user's message text, and a system instruction, and returns the answer text. If Gemini returns no text (for example, the safety filter blocked it), the function returns an empty string.

**How tested:** `test_it_returns_the_answer` checks that a successful call returns the text Gemini sent back.

### FR2: Return real token counts from Gemini's response

The function reads three counts from the response's `usage_metadata` field: `prompt_token_count` (the input), `candidates_token_count` (the output), and `total_token_count` (both together). It never estimates or invents them. The returned dict has an `input_tokens`, `output_tokens`, and `total_tokens` key under `usage_metadata`. LangSmith uses these numbers to calculate cost.

**How tested:** `test_it_returns_the_real_token_counts` checks that the returned dict contains the exact counts that Gemini reported, not made-up numbers.

### FR3: Return the duration of the call

The function measures the time from just before the first attempt to just after the final outcome (success or failure), including any retries and the waits between them. The returned dict has a `duration` key with the value in seconds as a number.

**How tested:** `test_it_reports_how_long_the_call_took` checks that `duration` is a number and is not negative.

### FR4: Retry a failed call, up to 3 attempts in all

If the call to Gemini raises any exception, the function waits a short time and tries again. It makes at most 3 attempts in all. The wait grows each time: 1 second after the first failure, 2 seconds after the second. After three failures, the function raises `GeminiAPIError` with a short message describing the problem.

**How tested:** `test_a_failure_is_retried` checks that one failure is followed by a second attempt that succeeds. `test_it_gives_up_after_three_attempts` checks that after three failures the function raises `GeminiAPIError` and stops trying.

### FR5: Send the correct model, message, and system instruction

The function passes `model=MODEL_NAME` (the given constant), `contents=message_text` (the user's question), and `config=types.GenerateContentConfig(system_instruction=system_instruction)` to `generate_content()`.

**How tested:** `test_it_sends_the_question_and_the_instruction` inspects the arguments sent to the fake Gemini client and checks that they match.

## Guardrails

### GR1: The API key never appears in code, logs, or output

The key is read from the environment variable only, inside the call to `genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`. It is never printed, logged, or written into any file or test output.

**How enforced:** The code uses `os.getenv("GEMINI_API_KEY")` and does not log or print the key. The finish checklist includes a grep check on staged files that will catch any leaked key pattern.

### GR2: The `@traceable` decorator stays unchanged

The given `@traceable` line above `call_gemini()` must remain exactly as written. It tells LangSmith to record each call, its model, tokens, and cost. Changing or removing it would break the tracing.

**How enforced:** The execution plan and code generation plan both say not to touch the decorator. The final code review checks that it matches the original.

### GR3: Library versions stay as given

The module uses only the libraries already in `pyproject.toml`: `google-genai`, `tenacity`, `langsmith`, `python-dotenv`. No new libraries are added. The pinned `pytest==9.2.0` stays unchanged.

**How enforced:** The code generation plan lists the exact libraries and functions to use. No `uv add` commands run.
