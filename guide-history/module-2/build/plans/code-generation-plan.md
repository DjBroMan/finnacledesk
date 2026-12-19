# Code Generation Plan — Module 2

## File: `build_index.py`

### Function: `split_into_rules(text)`

- [x] **Step 1:** Use `RULE_ID_PATTERN.finditer(text)` to find all matches (each match has the rule's heading position, group 1 = rule ID, group 2 = title).

- [x] **Step 2:** Convert the matches to a list so we can iterate and look ahead to find where each rule's text ends.

- [x] **Step 3:** For each match, extract `rule_id` from group 1 and `title` from group 2.

- [x] **Step 4:** Calculate the start of the rule's text: the character position right after the heading line (find the newline after the match's end position).

- [x] **Step 5:** Calculate the end of the rule's text: the start of the next rule's heading (if there is a next rule), or the end of the handbook text (if this is the last rule).

- [x] **Step 6:** Extract the text slice from start to end, then strip leading and trailing whitespace.

- [x] **Step 7:** Build `full_content` as `f"{rule_id} {title}\n\n{text}"`.

- [x] **Step 8:** Append a dict with `{"rule_id": rule_id, "title": title, "text": text, "full_content": full_content}` to the results list.

- [x] **Step 9:** Return the results list (empty if no matches were found).

---

## File: `handbook_search.py`

### Function: `search(question)`

- [x] **Step 10:** Call `embed_question(question)` to get the question's embedding vector. Wrap in try-except to catch any embedding errors and raise a clear exception.

- [x] **Step 11:** Call `open_collection()` to get the Chroma collection. Wrap in try-except to catch any collection errors and raise a clear exception.

- [x] **Step 12:** Query the collection using `collection.query(query_embeddings=[embedding], n_results=TOP_K)`.

- [x] **Step 13:** Extract the query results: `ids`, `distances`, and `metadatas` from the returned dict.

- [x] **Step 14:** For each result (zip ids, distances, metadatas together), build a passage dict with the metadata fields plus `score = max(0.0, min(1.0, 1.0 - distance))`.

- [x] **Step 15:** Return the list of passage dicts (they're already in best-first order from Chroma).

### Function: `found_rule_ids(reply, passages)`

- [x] **Step 16:** Use `RULE_ID.findall(reply)` to extract all rule IDs mentioned in the reply.

- [x] **Step 17:** Build a dict mapping lowercase rule IDs to their uppercase versions from the passages: `{p["rule_id"].lower(): p["rule_id"] for p in passages}`.

- [x] **Step 18:** Iterate through the IDs from the reply, in order. For each one, check if `id.lower()` is in the passages dict (case-insensitive match).

- [x] **Step 19:** If it matches, append the uppercase version from the passages dict to the results list, but only if it's not already in the results (no duplicates).

- [x] **Step 20:** Return the results list.

---

## Verification before stopping

Before I mark this stage complete, I will check:

1. `split_into_rules()` uses the given `RULE_ID_PATTERN` and each rule's text stops at the next heading.
2. `search()` uses the given `embed_question()` and `open_collection()`, and the score is `1.0 - distance` clamped to [0, 1].
3. `found_rule_ids()` keeps only IDs that appear in the passages, in the order the reply first names them.
