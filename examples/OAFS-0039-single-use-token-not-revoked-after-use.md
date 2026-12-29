---
finding: OAFS-0039
finding_revision: 1
fictional: true
groups:
  - name: Password reset link
    risk: medium
    rationale: >-
      Anyone with access to the user's old email could set a new password during the
      following hour.
    modifiers:
      - id: token-gives-full-account-access
    arrangement: single
    items:
      - type: security-token
        values: {token: Password reset link, format: Random string, issued_by: POST /password/forgot, accepted_by: POST /password/reset}
---

## Technical Details

The password reset token was used successfully at `POST /password/reset`. The same token was then sent again after 20 minutes, and the server accepted it:

```http
POST /password/reset HTTP/1.1
Host: library.example.com
Content-Type: application/x-www-form-urlencoded

token=[same token]&password=[second new password]

HTTP/1.1 302 Found
Location: /login?reset=done
```

The token remained valid for 60 minutes after its first use. Signing in with the second password succeeded.
