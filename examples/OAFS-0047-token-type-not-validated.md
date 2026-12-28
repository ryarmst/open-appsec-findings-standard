---
finding: OAFS-0047
finding_revision: 1
fictional: true
groups:
  - name: Sign-in with second factor
    risk: high
    rationale: >-
      Anyone who knew a password could skip the second factor and use the whole API.
    modifiers:
      - id: skips-authentication-factor
    arrangement: single
    items:
      - type: security-token
        values: {token: Token for an unfinished sign-in, format: JWT, issued_by: POST /auth/password, accepted_by: All API endpoints}
---

## Technical Details

The `GET /api/account` endpoint is meant to accept only access tokens. It also accepted the token for an unfinished sign-in, which is issued for the request that submits the second factor:

```json
{"sub": "test.user", "purpose": "mfa-pending", "exp": 1770650400}
```

```http
GET /api/account HTTP/1.1
Host: bank.example.com
Authorization: Bearer [mfa-pending token]

HTTP/1.1 200 OK
Content-Type: application/json

{"name": "Test User", "accounts": 2}
```

This allowed a user to use the API without providing the second factor.
