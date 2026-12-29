---
finding: OAFS-0042
finding_revision: 1
fictional: true
groups:
  - name: Account API
    risk: critical
    rationale: >-
      The public key was published for other services, so anyone could create a valid token
      for any user.
    modifiers:
      - id: token-grants-admin-access
    arrangement: single
    items:
      - type: security-token
        values: {token: Access token, format: JWT, issued_by: Sign-in service, accepted_by: Account API}
---

## Technical Details

The application expected tokens signed with RS256. It also accepted a token whose header named HS256:

```text
{"alg": "HS256", "typ": "JWT"}
```

The token was signed with the public key of the sign-in service, used as a shared secret. The following contents were changed: the `sub` claim, to the identifier of a second test account.

```http
GET /account HTTP/1.1
Host: api.example.com
Authorization: Bearer [created token]

HTTP/1.1 200 OK
Content-Type: application/json

{"name": "Second Test User", "role": "administrator"}
```
