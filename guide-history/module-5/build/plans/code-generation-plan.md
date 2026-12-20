# Code Generation Plan: Module 5

## Step 1: Import the required modules
- [x] Add `import hmac` at the top of `links.py`
- [x] Add `import hashlib` at the top of `links.py`
- [x] Add `import re` at the top of `links.py` for the claim ID pattern validation

## Step 2: Implement `sign(payload, key)`
- [x] Encode the payload string as UTF-8 bytes: `payload.encode("utf-8")`
- [x] Create an HMAC object with the key and SHA256: `hmac.new(key, payload_bytes, hashlib.sha256)`
- [x] Return the hexadecimal digest: `h.hexdigest()`
- [x] Verify this returns 64 lowercase hex characters

## Step 3: Implement `make_token(claim_id, decision, expires_at, key)`
- [x] Build the payload by joining the first three parts with dots: `f"{claim_id}.{decision}.{expires_at}"`
- [x] Call `sign(payload, key)` to get the signature
- [x] Return the token with the signature appended: `f"{payload}.{signature}"`

## Step 4: Implement `check_token(token, key, now)` - structure validation
- [x] Handle empty or whitespace-only tokens: strip and check if empty, return `("invalid", "", "")`
- [x] Split the token by dots: `parts = token.strip().split(".")`
- [x] Check there are exactly 4 parts; if not, return `("invalid", "", "")`
- [x] Extract the four parts: `claim_id, decision, expiry_str, provided_sig = parts`

## Step 5: Implement `check_token(token, key, now)` - form validation
- [x] Validate claim_id matches pattern `EXP-\d+` using regex; if not, return `("invalid", "", "")`
- [x] Validate decision is "approve" or "reject"; if not, return `("invalid", "", "")`
- [x] Validate expiry_str is all digits using `str.isdigit()`; if not, return `("invalid", "", "")`
- [x] Validate provided_sig is exactly 64 hex characters using regex `^[0-9a-f]{64}$`; if not, return `("invalid", "", "")`
- [x] Convert expiry_str to int: `expires_at = int(expiry_str)`

## Step 6: Implement `check_token(token, key, now)` - signature verification
- [x] Rebuild the payload from the first three parts: `payload = f"{claim_id}.{decision}.{expiry_str}"`
- [x] Compute the expected signature: `expected_sig = sign(payload, key)`
- [x] Compare signatures using `hmac.compare_digest(expected_sig, provided_sig)`
- [x] If signatures don't match, return `("invalid", "", "")`

## Step 7: Implement `check_token(token, key, now)` - expiry check
- [x] Check if `now >= expires_at`
- [x] If expired, return `("expired", claim_id, decision)`
- [x] Otherwise return `("ok", claim_id, decision)`

## Step 8: Implement `record_decision(conn, claim_id, new_status)`
- [x] Execute the guarded UPDATE: `UPDATE claims SET status = ?, decided_by = ? WHERE claim_id = ? AND status = 'manager_review'`
- [x] Use parameters: `(new_status, "manager", claim_id)`
- [x] Get the cursor from the execute result
- [x] Check `cursor.rowcount`
- [x] Return `True` if rowcount is 1 (first click), `False` otherwise (already decided or doesn't exist)

## Step 9: Run the locked tests
- [x] Run `uv run pytest tests/test_module5.py -v` to verify all functions work correctly
- [x] Fix any failures before proceeding

## Step 10: Run all tests
- [x] Run `uv run pytest` to verify earlier modules still pass
- [x] Fix any regressions

## Step 11: Test with the terminal commands
- [x] Run `uv run approvals.py list` to check for waiting claims (file RC-10 as E013 if needed)
- [x] Run `uv run approvals.py decide "<approve_link>"` and verify "Decision recorded: approved"
- [x] Run the same command again and verify "Decision already recorded"

## Step 12: Run code quality checks
- [x] Run `uv run check.py` and verify all checks pass
- [x] Fix any issues
