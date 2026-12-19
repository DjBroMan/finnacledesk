# Execution Plan — Module 2

## Files to change

### 1. `build_index.py`
**What changes:** Fill the body of `split_into_rules(text)` (currently raises `NotImplementedError`).

**What stays unchanged:**
- The download logic (`download_handbook()`)
- The cleaning logic (`clean_markdown()`)
- The embedding logic (`embed_passages()`)
- The Chroma storage logic (`build_index()`)
- The `main()` function
- The given `RULE_ID_PATTERN` constant

**The new code will:**
1. Use `RULE_ID_PATTERN.finditer(text)` to find all rule headings
2. Extract each heading's rule ID (group 1) and title (group 2)
3. For each rule, extract the text from the end of its heading to the start of the next heading (or end of handbook)
4. Strip leading and trailing whitespace from the text
5. Build `full_content` as `f"{rule_id} {title}\n\n{text}"`
6. Return a list of dicts, each with `rule_id`, `title`, `text`, and `full_content`
7. If no rules are found, return an empty list (caller handles this)

### 2. `handbook_search.py`
**What changes:** Fill the bodies of `search(question)` and `found_rule_ids(reply, passages)` (currently raise `NotImplementedError`).

**What stays unchanged:**
- `open_collection()` — given helper that opens the Chroma collection
- `embed_question()` — given helper that turns a question into a vector
- The constants `TOP_K`, `RULE_ID`, `COLLECTION_NAME`, `CHROMA_DATA_DIR`

**The new code for `search()` will:**
1. Call `embed_question(question)` to get the question's vector
2. Call `open_collection()` to get the Chroma collection
3. Query the collection with `collection.query(query_embeddings=[embedding], n_results=TOP_K)`
4. Extract the results: for each passage, get its metadata and distance
5. Calculate score as `max(0.0, min(1.0, 1.0 - distance))`
6. Build a list of dicts with `rule_id`, `title`, `text`, `source` (from metadata) and `score`
7. Return the list, best score first
8. If the index is empty or embedding fails, raise an exception with a clear message

**The new code for `found_rule_ids()` will:**
1. Use `RULE_ID.findall(reply)` to extract all rule IDs from the reply text
2. Build a set of rule IDs from `passages` (normalized to uppercase)
3. For each ID in the reply (preserving order), check if it matches any passage ID (case-insensitive)
4. Return only matching IDs, in the order the reply first mentions them, with no duplicates
5. Use the uppercase version from the passages

## Tests I will run

1. **Unit tests:** `uv run pytest tests/test_module2.py` — all seven non-live tests must pass (the live test is skipped unless `RUN_LIVE=1`).
2. **Build index:** `uv run build_index.py` — must end with "Rules indexed: 12".
3. **CLI test 1:** `uv run ask.py "What is my meal limit?" --as E012` — must cite FIN-001, and citations list only rules the reply names.
4. **CLI test 2:** `uv run ask.py "What does rule FIN-099 say?" --as E012` — must show no citation for FIN-099 (since it's not in the handbook).
5. **Setup check:** `uv run check.py` — all checks must pass.

## What I will NOT do

- I will not change the download, cleaning, embedding, or Chroma storage logic in `build_index.py`.
- I will not change `open_collection()`, `embed_question()`, or the constants in `handbook_search.py`.
- I will not change `handler.py`, `main.py`, `ui/`, or the locked test file `tests/test_module2.py`.
- I will not change the pinned `chromadb==1.5.9` or add any new libraries.
- I will not add logging of the API key.
- I will not build any extra features beyond the three functions specified (I may suggest one at the Finish stage).
