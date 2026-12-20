# Requirements: Module 5 — Signed Links and First Click Wins

## Goal
Implement four functions in `links.py` that create and validate signed approval links, ensuring links cannot be forged or altered, and that only the first decision for a claim is recorded even if multiple clicks arrive simultaneously.

## Functional Requirements

### FR1: HMAC-SHA256 signature generation
`sign(payload, key)` computes an HMAC-SHA256 signature of the payload string using the secret key and returns it as 64 lowercase hexadecimal characters.

**Test:** `test_the_signature_is_hmac_sha256_in_hex()` verifies that `sign("EXP-0035.approve.1800172800", KEY)` produces the expected 64-character hex string, that different payloads and keys produce different signatures, and that the output contains only hex characters.

### FR2: Token creation
`make_token(claim_id, decision, expires_at, key)` builds a token in the exact form `claim_id.decision.expires_at.signature`, where the signature is the HMAC-SHA256 (from `sign()`) of the first three parts joined by dots.

**Test:** `test_a_good_link_works()` verifies that `make_token("EXP-0035", "approve", LATER, KEY)` produces a token starting with `"EXP-0035.approve."` with exactly three dots, and that `check_token` accepts it.

### FR3: Token validation — form and signature
`check_token(token, key, now)` validates a token's structure and signature. The claim ID must match the pattern `EXP-` followed by digits. The decision must be `"approve"` or `"reject"`. The expiry must be digits only. The signature must be exactly 64 hexadecimal characters. The function reconstructs the payload (first three parts joined by dots), signs it, and compares the result to the token's signature using `hmac.compare_digest`. If any part is malformed or the signature doesn't match, return `("invalid", "", "")`.

**Test:** `test_a_changed_letter_is_refused()` verifies that altering any character in the signature, decision, claim ID, or expiry makes the token invalid. `test_a_link_signed_with_another_key_is_refused()` verifies that a token signed with a different key is invalid. `test_a_badly_formed_token_is_refused()` verifies that tokens with wrong structure (missing parts, wrong decision word, nonsense) return `("invalid", "", "")`.

### FR4: Token validation — expiry
After passing form and signature checks, `check_token` compares `now` against the token's expiry timestamp. If `now >= expires_at`, return `("expired", claim_id, decision)`. Otherwise return `("ok", claim_id, decision)`.

**Test:** `test_an_expired_link_is_refused()` verifies that a token with expiry `NOW - 1` checked at `NOW` returns `("expired", "EXP-0035", "reject")`, and that a token expiring exactly at `NOW` checked at `NOW` returns `"expired"` as the outcome.

### FR5: First click wins
`record_decision(conn, claim_id, new_status)` updates the claim's status to `new_status` and sets `decided_by` to `"manager"`, but only if the claim's current status is `"manager_review"`. The function uses a single guarded UPDATE with a WHERE clause `claim_id = ? AND status = 'manager_review'`. If the UPDATE changes a row (row count is 1), return `True`. If it changes nothing (row count is 0, meaning the claim was already decided or never existed), return `False`. The function does not commit; the caller manages the transaction.

**Test:** `test_the_first_click_records_the_decision()` verifies that calling `record_decision(conn, "EXP-0035", "approved")` returns `True` and sets the status to `"approved"` and `decided_by` to `"manager"`. `test_a_second_click_changes_nothing()` verifies that a second call returns `False` and leaves the status unchanged. `test_a_claim_that_is_not_waiting_is_never_changed()` verifies that a claim with status `"refused"` is never altered, and the function returns `False`.

## Guardrails

### G1: Timing-safe signature comparison
Signatures are compared using `hmac.compare_digest`, never with `==`. This prevents timing attacks where an attacker measures how long comparison takes to guess the signature byte by byte. The comparison happens after all structural checks pass, so only well-formed tokens reach the cryptographic step.

**Enforcement:** The code uses `hmac.compare_digest(computed_sig, provided_sig)` to compare the signature strings. No `==` comparison is used on the signature.

### G2: Race-safe decision recording
Two clicks on different links for the same claim, arriving at the same moment, cannot both record a decision. The database UPDATE includes `status = 'manager_review'` in the WHERE clause, so only one UPDATE can match. The row count tells the caller whether this operation was first.

**Enforcement:** `record_decision` runs `UPDATE claims SET status = ?, decided_by = ? WHERE claim_id = ? AND status = 'manager_review'`, then checks `cursor.rowcount`. No separate read-then-write logic is used.

### G3: No transaction commitment in record_decision
`record_decision` does not call `conn.commit()`. The caller (in `approvals.py`) manages the transaction boundaries, beginning with `BEGIN IMMEDIATE`, committing on success, and rolling back on failure. This lets the caller coordinate the claims table update with the approval_requests table update in one atomic operation.

**Enforcement:** `record_decision` contains no call to `commit()` or `rollback()`. It runs the UPDATE and returns the result.

### G4: Invalid tokens yield no claim data
When `check_token` returns `"invalid"`, it also returns empty strings for `claim_id` and `decision`, preventing any caller from accidentally using unverified values.

**Enforcement:** The code returns `("invalid", "", "")` for any malformed token or signature mismatch. Only `"ok"` and `"expired"` outcomes return the actual claim_id and decision.
