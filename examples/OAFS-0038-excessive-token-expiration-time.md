---
finding: OAFS-0038
finding_revision: 1
fictional: true
groups:
  - name: Password reset link
    risk: medium
    rationale: >-
      Anyone who gained access to an old email could take over the account for up to 30
      days after an unused request.
    modifiers:
      - id: token-gives-full-account-access
    arrangement: single
    items:
      - type: security-token
        values: {token: Password reset link, format: Random string, issued_by: POST /password/forgot, accepted_by: POST /password/reset}
---

## Technical Details

The password reset token issued by `POST /password/forgot` was valid for 30 days. This was established by the token settings in the source code and by using a token that was 8 days old.

Its purpose required only about one hour, because users normally open the link shortly after they request it.
