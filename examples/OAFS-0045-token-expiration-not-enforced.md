---
finding: OAFS-0045
finding_revision: 1
fictional: true
groups:
  - name: Document service
    risk: medium
    rationale: >-
      Tokens were also written to a log that many employees could read, and stayed usable
      without a limit.
    modifiers:
      - id: token-is-easily-disclosed
    arrangement: single
    items:
      - type: security-token
        values: {token: Access token, format: JWT, issued_by: Sign-in service, accepted_by: Document service}
---

## Technical Details

The token stated that it expired at 2026-02-03 09:15 UTC. It was sent to `GET /documents` at 2026-02-09 14:40 UTC, and the application accepted it:

```http
GET /documents HTTP/1.1
Host: files.example.com
Authorization: Bearer [expired token]

HTTP/1.1 200 OK
Date: Mon, 09 Feb 2026 14:40:07 GMT
Content-Type: application/json

[{"id": 12, "name": "Test document"}]
```

The oldest token that was accepted had expired 6 days earlier.
