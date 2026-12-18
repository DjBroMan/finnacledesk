# Requirement Verification Questions — Module 2

These questions cover the few places where the prompt leaves room for a decision.
Mark your answer on the `[Answer]:` line under each question.

---

## Q1 — What should `split_into_rules()` do if RULE_ID_PATTERN finds no rules?

The handbook should have 12 rules. But if someone runs the script on a different file, or the download fails, the pattern might match nothing.

- **A** Return an empty list `[]` and let `build_index.py`'s main() check and exit. *(The main() already has: "if not rules: ... sys.exit(1)" so this is covered.)*
- **B** Raise a `ValueError` with a message like "No rules found in handbook".
- **C** Log a warning and return an empty list.
- **D** Return a single dummy rule with a placeholder ID.
- **Other** Please describe.

**Recommended: A** — The main() function already checks `if not rules` and exits with an error message. Raising an exception would be redundant.

[Answer]: return a empty list, just make sure whoever calls it handles it accordingly

---

## Q2 — When extracting a rule's text, should leading/trailing whitespace be stripped?

The text runs from the end of the heading to the start of the next heading. That range might have blank lines at the start or end.

- **A** Yes, strip leading and trailing whitespace from each rule's text. *(Cleaner passages for embedding and display.)*
- **B** No, keep all whitespace exactly as it appears in the source.
- **C** Strip leading whitespace only.
- **D** Strip trailing whitespace only.
- **Other** Please describe.

**Recommended: A** — The docstring says "with spaces trimmed". Embedding models work better with clean text.

[Answer]: A

---

## Q3 — What should `search()` return if the index is empty or the question embedding fails?

This shouldn't happen in normal use, but the function might be called before the index is built, or if the API key is invalid.

- **A** Return an empty list `[]` — let the caller (handler.py) decide how to respond. *(handler.py already handles empty passages gracefully.)*
- **B** Raise an exception with a clear message.
- **C** Return a list with a single dummy passage explaining the problem.
- **D** Log the error and return an empty list.
- **Other** Please describe.

**Recommended: A** — The docstring doesn't mention exceptions, and handler.py already wraps the search in try-except and handles empty passages.

[Answer]: B, but make sure caller handles it accordingly

---

## Q4 — How should `found_rule_ids()` handle the same rule ID appearing multiple times in the reply?

For example: "Your limit is ₹2,500 (FIN-001). See FIN-001 for details."

- **A** Return each ID only once, in the order it first appears. *(The desk shows each source once, not duplicated.)*
- **B** Return the ID every time it appears.
- **C** Return each ID once, in the order of the passages' scores.
- **D** Return each ID once, alphabetically sorted.
- **Other** Please describe.

**Recommended: A** — The docstring says "in the order the reply first names them", which implies preserving order and removing duplicates.

[Answer]: A

---

## Q5 — Should `found_rule_ids()` match rule IDs case-insensitively?

The handbook uses uppercase (FIN-001), but Gemini might write "fin-001" or "Fin-001".

- **A** Yes, match case-insensitively but return the uppercase version from the passages. *(More robust; Gemini might vary case.)*
- **B** No, only exact uppercase matches count.
- **C** Match case-insensitively and return whatever case the reply used.
- **D** Accept any case but normalize to uppercase in the return value.
- **Other** Please describe.

**Recommended: A** — Practical and robust. The test doesn't specify, so I'll assume Gemini could vary case.

[Answer]: A

---

## Assumptions I am making

These do not need an answer; they are written here so you can correct me if I am wrong:

1. The handbook format is stable: headings match `### **FIN-001 Meals**` (or similar pattern with the given RULE_ID_PATTERN).
2. `chromadb==1.5.9` is pinned in `pyproject.toml` and I will not change it.
3. The given helpers (`open_collection()`, `embed_question()`, `embed_passages()`, `build_index()`) stay unchanged.
4. `handler.py`, `main.py`, `ui/`, `tests/test_module2.py` are locked — I won't touch them.
5. The score calculation is straightforward: `score = 1.0 - distance`, then clamp between 0 and 1 (though cosine distance should already be in [0, 2], so 1 - distance gives [−1, 1], but we clamp to [0, 1]).
6. The `RULE_ID` regex in `handbook_search.py` (`r"\b[A-Z]+-\d{3}\b"`) is what `found_rule_ids()` uses to find IDs in the reply.
