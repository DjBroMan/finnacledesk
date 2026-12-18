# Requirement Verification Questions — Module 1

These questions cover the few places where the prompt leaves room for a decision.
Mark your answer on the `[Answer]:` line under each question.

---

## Q1 — What should `call_gemini()` do when Gemini returns an empty text?

The docstring says: return `""` as the reply. This can happen if the model's safety filter blocks the
response. The options below decide how the desk behaves in that case.

- **A** Return `{"reply": "", ...}` as normal — let `handler.py` show an empty bubble. *(Simplest; scope stays minimal.)*
- **B** Raise `GeminiAPIError` so the desk shows the friendly "having trouble" message.
- **C** Return a fixed fallback string such as `"I'm sorry, I could not generate a reply."`.
- **D** Retry up to the same 3-attempt limit and raise `GeminiAPIError` if still empty.
- **Other** Please describe.

**Recommended: A** — The docstring already says `""` is the right value, and `handler.py` handles it gracefully. Any other behaviour goes beyond the module's scope.

[Answer]: Return the empty string as it is

---

## Q2 — Should the duration clock start before the first attempt or only on the last successful one?

`duration` is meant to show "how long the whole call took, including any retries".

- **A** Start the clock before the first attempt and stop it after success or final failure. *(Covers total wall time including waits between retries.)*
- **B** Start just before each attempt and report only the last attempt's time.
- **C** Report the sum of all individual attempt times, excluding wait time.
- **D** Report only the time of the successful attempt (or last if all fail).
- **Other** Please describe.

**Recommended: A** — The docstring says "including any retries", so total wall time from first try to final outcome is the most useful and honest number.

[Answer]: Yes: the total time, including the retries and waits, as the docstring says.

---

## Q3 — Which exceptions should trigger a retry?

The rules say "if a call fails, try again". The question is whether to retry on *every* exception or only on network/server errors (e.g. 503). Retrying on a 400 Bad Request would waste time since the same input will always fail.

- **A** Retry on *any* exception — simple, matches the test's use of `RuntimeError`. *(The tests only raise `RuntimeError`, so this is what the tests actually check.)*
- **B** Retry only on `google.genai` API exceptions (not `ValueError`, `TypeError`, etc.).
- **C** Retry only on HTTP 429/500/503 status codes.
- **D** Retry on any exception that is not a subclass of `ValueError`.
- **Other** Please describe.

**Recommended: A** — The locked test raises plain `RuntimeError`; restricting retries to a specific exception type would cause `test_a_failure_is_retried` and `test_it_gives_up_after_three_attempts` to fail.

[Answer]: Any error from the call. Make at most 3 attempts in all, waiting 1 second and then 2 seconds between them.

---

## Assumptions I am making

These do not need an answer; they are written here so you can correct me if I am wrong:

1. `MODEL_NAME = "gemini-3.5-flash-lite"` stays as given; I will not change it.
2. The `@traceable` decorator line stays exactly as it is; I will not touch it.
3. No new library is needed — `google-genai`, `tenacity`, and `langsmith` are already in `pyproject.toml`.
4. The `.env` file already has a valid `GEMINI_API_KEY`; I will never open or print that file.
5. The only file that changes in this module is `gemini_client.py` (plus a possible extra test file I might add, which the prompt allows).
