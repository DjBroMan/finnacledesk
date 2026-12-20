# Execution Plan: Module 5

## Files to Change

### `links.py` (modify)
Implement the four functions that are currently raising `NotImplementedError`:

1. **`sign(payload, key)`** — Compute HMAC-SHA256 of payload with key, return as 64 lowercase hex characters
2. **`make_token(claim_id, decision, expires_at, key)`** — Build the token string in the form `claim_id.decision.expires_at.signature`
3. **`check_token(token, key, now)`** — Validate token form, verify signature, check expiry; return outcome tuple
4. **`record_decision(conn, claim_id, new_status)`** — Execute guarded UPDATE, return whether this was the first click

## Implementation Order

### Step 1: Implement `sign()`
This is the foundation. The other functions depend on it. Use `hmac.new()` with `hashlib.sha256` and call `hexdigest()` on the result. This gives us the 64 lowercase hex characters we need.

### Step 2: Implement `make_token()`
Once we can sign, we can build tokens. Join the first three parts with dots, sign that payload, and append the signature as the fourth part.

### Step 3: Implement `check_token()`
This is the most complex function. First validate the token's structure (split by dots, check there are exactly 4 parts). Then validate each part's form: claim ID must match `EXP-\d+`, decision must be "approve" or "reject", expiry must be digits, signature must be 64 hex characters. If form is bad, return `("invalid", "", "")`. Then rebuild the payload, sign it, and use `hmac.compare_digest` to compare signatures. If signature is wrong, return `("invalid", "", "")`. Finally check expiry: if `now >= expires_at`, return `("expired", claim_id, decision)`, otherwise return `("ok", claim_id, decision)`.

### Step 4: Implement `record_decision()`
Execute one UPDATE statement with WHERE clause checking both `claim_id = ?` and `status = 'manager_review'`. Check the cursor's `rowcount` attribute: return `True` if it's 1 (this click was first), `False` if it's 0 (already decided or claim doesn't exist).

## Tests to Run

1. **`uv run pytest tests/test_module5.py -v`** — Run the locked tests for this module to verify each function works correctly
2. **`uv run pytest`** — Verify all earlier module tests still pass
3. **`uv run approvals.py list`** — Verify a claim is waiting (file RC-10 as E013 if needed)
4. **`uv run approvals.py decide "<approve_link>"`** — Test the full flow twice to verify "first click wins"
5. **`uv run check.py`** — Verify code quality checks pass

## What We Will Not Do

- Change any file other than `links.py`
- Modify the locked test file `tests/test_module5.py`
- Add logging or print statements (the functions are pure logic)
- Handle the secret key (that's `approvals.py`'s responsibility)
- Manage transactions (the caller handles BEGIN/COMMIT/ROLLBACK)
- Create the approval_requests table or validate its schema (the given code handles that)
