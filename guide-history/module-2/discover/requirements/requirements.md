# Requirements — Module 2: RAG over the handbook

## Goal

Add retrieval-augmented generation (RAG) to FinnacleDesk so it answers finance questions from the company's handbook instead of from Gemini's training data. The desk must split the handbook into passages, build a searchable index, find the most relevant passages for each question, give them to Gemini, and show only real rule IDs as sources — never a made-up ID like FIN-099.

## Functional Requirements

### FR1: Split the handbook into one passage per rule

`split_into_rules(text)` in `build_index.py` uses the given `RULE_ID_PATTERN` to find each rule's heading (for example `### **FIN-001 Meals**`, where group 1 is the rule ID and group 2 is the title). A rule's text runs from the end of its heading line to the start of the next rule's heading (or to the end of the handbook if it's the last rule). Leading and trailing whitespace is stripped from the text. Each rule is returned as a dict with four keys: `rule_id`, `title`, `text`, and `full_content` (formatted as `"{rule_id} {title}\n\n{text}"` for embedding). If no rules are found, the function returns an empty list; the caller (`main()` in `build_index.py`) checks this and exits with an error.

**How tested:** `test_the_handbook_splits_into_its_12_rules` checks that the saved handbook splits into exactly 12 rules with valid IDs. `test_each_rule_has_its_id_title_and_text` checks that FIN-001's text contains "2,500" (from its own paragraph) but not "FIN-003" (which starts the next rule), proving that a rule's text stops at the next heading.

### FR2: Search for the closest passages by meaning

`search(question)` in `handbook_search.py` turns the question into a vector using the given `embed_question()`, opens the Chroma collection using the given `open_collection()`, queries it for the `TOP_K` (5) closest passages, and returns them as a list of dicts, best match first. Each dict has the passage's metadata (`rule_id`, `title`, `text`, `source`) plus a `score` from 0 to 1 showing how close the passage is to the question. The score is calculated as `1.0 - distance` (where `distance` is the cosine distance Chroma returns), clamped to the range [0, 1]. If the index is empty or the embedding fails, the function raises an exception with a clear message; the caller (`handler.py`) already wraps this in try-except.

**How tested:** `test_the_closest_rule_comes_first` uses a fake embedder that points the question at FIN-003, and checks that FIN-003 is the first result with a score above 0.99. `test_passages_are_best_first_with_all_their_fields` checks that scores are sorted high to low, all in [0, 1], and each passage has all required keys.

### FR3: Return only rule IDs the search actually found

`found_rule_ids(reply, passages)` in `handbook_search.py` extracts all rule IDs from the reply text using the `RULE_ID` regex (`r"\b[A-Z]+-\d{3}\b"`), matches them case-insensitively against the `rule_id` field of each passage in `passages`, and returns only the IDs that appear in both, in the order the reply first mentions them. If the same ID appears multiple times in the reply, it's returned only once. IDs are returned in the uppercase form from the passages (even if the reply used lowercase). An ID the search didn't find (for example FIN-099 if the search only found FIN-001 and FIN-003) is never in the returned list.

**How tested:** `test_only_rule_ids_the_search_found_are_kept` gives a reply mentioning FIN-099 and FIN-001, with passages for FIN-001 and FIN-003, and checks that only FIN-001 is returned. `test_a_made_up_rule_is_never_shown_as_a_source` runs the full handler with a fake search that found FIN-001 and FIN-011, and a fake Gemini reply mentioning FIN-001 and FIN-099, and checks that only FIN-001 appears in the citations.

## Guardrails

### GR1: A rule's text never swallows the next rule

When extracting a rule's text, the function stops at the next rule's heading. This ensures each rule is a separate passage in the index. The test for FR1 checks that FIN-001's text contains its own content but not "FIN-003", which starts the next rule.

**How enforced:** `split_into_rules()` uses the positions of consecutive heading matches to define each rule's text boundaries.

### GR2: Made-up rule IDs never appear as sources

The desk shows citations only for rule IDs that the search actually found. If Gemini invents a rule ID (for example FIN-099 when the handbook only has FIN-001 through FIN-014), that ID is filtered out by `found_rule_ids()` and never shown to the employee.

**How enforced:** `found_rule_ids()` checks each ID in the reply against the `passages` list. Only IDs present in `passages` are returned. The handler uses this list to build the citations.

### GR3: The given code stays unchanged

The download, cleaning, embedding, and Chroma storage in `build_index.py` are given and unchanged. The helpers `open_collection()` and `embed_question()` in `handbook_search.py` are given and unchanged. `handler.py`, `main.py`, `ui/`, and the locked test file `tests/test_module2.py` are not modified. The pinned `chromadb==1.5.9` stays as is.

**How enforced:** The execution plan and code generation plan specify exactly which functions are filled in, and which are off-limits.

### GR4: Keys stay in `.env`

The API key is read from the environment only, inside the given `embed_question()` and `embed_passages()` functions. It is never printed, logged, or written into any file or test output.

**How enforced:** The code uses `os.getenv("GEMINI_API_KEY")` only in the given functions. The finish checklist includes a grep check on staged files that will catch any leaked key pattern.
