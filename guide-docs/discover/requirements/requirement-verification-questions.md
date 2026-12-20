# Requirements Verification Questions: Module 5

## Q1: Signature algorithm and format
When we sign a payload with HMAC-SHA256, should the output be:
- A. 64 lowercase hexadecimal characters (what `hexdigest()` returns)
- B. 64 uppercase hexadecimal characters
- C. The raw bytes (32 bytes)
- D. Base64-encoded string
- Other (please describe):

**Recommended:** A. The test file expects lowercase hex, and that matches how `hashlib` methods present digests by default.

[Answer]: A

---

## Q2: Token validation order
When checking a token, what order should we validate the parts?
- A. Check the signature first, then the form, then the expiry
- B. Check the form first (claim ID pattern, decision word, expiry digits, signature length), then the signature, then the expiry
- C. Check the expiry first (fastest to fail), then the form, then the signature
- D. Check all parts at once
- Other (please describe):

**Recommended:** B. Checking form first avoids expensive HMAC computation on garbage input. Checking expiry last means we can distinguish "expired" from "invalid" and return the claim_id and decision even when expired.

[Answer]: B

---

## Q3: Claim ID pattern
The docstring says claim IDs "look like EXP-0035". Should we enforce:
- A. The exact pattern `EXP-` followed by digits only
- B. Any uppercase letters, hyphen, then digits
- C. Any non-empty string (the database enforces the real constraint)
- D. The pattern plus a minimum number of digits (e.g., at least 4)
- Other (please describe):

**Recommended:** A. The test file uses "EXP-0035" and "EXP-0036", and the docstring says they "look like" that pattern. Enforcing the pattern prevents tokens for badly-formed IDs from being accepted.
 
[Answer]: A

---

## Q4: Signature comparison timing
The rule says to use `hmac.compare_digest` instead of `==`. Should we:
- A. Compare the full token strings directly with `compare_digest`
- B. Split the token, verify the form, rebuild the payload, sign it, then compare only the signature part with `compare_digest`
- C. Compare both the full token and the signature separately
- D. Use `compare_digest` for signature but `==` for other parts
- Other (please describe):

**Recommended:** B. We only need timing-safe comparison for the signature itself (the secret-dependent part). The claim ID, decision, and expiry are not secret, so normal comparison is fine for validating their form.

[Answer]: B

---

## Q5: Transaction handling in record_decision
The rule says `record_decision()` doesn't commit. Should we:
- A. Run the UPDATE and return the result; let the caller manage the transaction entirely
- B. Start a transaction, run the UPDATE, but leave it open for the caller to commit or rollback
- C. Use a savepoint so the caller can rollback just this operation
- D. Run the UPDATE and explicitly call `conn.rollback()` if it didn't change a row
- Other (please describe):

**Recommended:** A. The function receives a connection that's already in a transaction (the caller does `BEGIN IMMEDIATE`). We just run the UPDATE and return whether it changed a row. The caller commits or rolls back based on our return value and any other logic they need.

[Answer]: A

---

## Q6: Handling edge cases in check_token
If the token has the right form but the signature is wrong, should we:
- A. Return `("invalid", "", "")` as the docstring says
- B. Return `("invalid", claim_id, decision)` so the caller can log which claim was attempted
- C. Raise an exception to flag a potential attack
- D. Return a fourth outcome like "tampered"
- Other (please describe):

**Recommended:** A. The docstring is explicit: for "invalid", return empty strings for claim_id and decision. This prevents any code from accidentally using unverified values.

[Answer]: A

---

## Assumptions

1. **Payload encoding:** The payload (the first three parts joined by dots) will be encoded as UTF-8 when signing, which is Python's default for `str.encode()`.

2. **Expiry boundary:** "at or after the expiry" means `now >= expires_at` (the expiry second itself counts as expired), matching the test `assert check_token(make_token("EXP-0035", "reject", NOW, KEY), KEY, NOW)[0] == "expired"`.

3. **Decision values:** Only "approve" and "reject" are valid decision values. Any other word makes the token invalid.

4. **Empty or whitespace-only tokens:** Tokens that are empty or only whitespace should return `("invalid", "", "")` immediately without attempting to parse.

5. **Database state:** `record_decision` assumes the claims table exists with columns `claim_id`, `status`, and `decided_by`, and that the connection has foreign keys enabled, but it doesn't verify this itself—any database error will propagate to the caller.

6. **Signature length:** The signature must be exactly 64 hexadecimal characters. 63 or 65 characters, even if otherwise well-formed hex, make the token invalid.
