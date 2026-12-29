---
finding: OAFS-0044
finding_revision: 1
fictional: true
groups:
  - name: Session tokens
    risk: critical
    rationale: >-
      Anyone with an account could find the key within seconds and create a token for an
      administrator.
    modifiers:
      - id: token-grants-admin-access
    arrangement: single
    items:
      - type: security-token
        values: {token: Session token, format: JWT, issued_by: POST /api/login, accepted_by: All API endpoints}
---

## Technical Details

Tokens issued by `POST /api/login` were signed with HS256. The signing key was found by comparison with a public list of common values within 4 seconds. It was a single word that appears in the sample code of a framework.

To confirm this, a token with the identifier of a second test account was signed with the key, and the application accepted it:

```http
GET /api/me HTTP/1.1
Host: tasks.example.com
Authorization: Bearer [created token]

HTTP/1.1 200 OK
Content-Type: application/json

{"name": "Second Test User", "role": "admin"}
```
