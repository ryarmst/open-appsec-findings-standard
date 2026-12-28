---
finding: OAFS-0032
finding_revision: 1
fictional: true
groups:
  - name: Customer portal
    risk: low
    rationale: >-
      A token had to be obtained first, and no way to do this was found. It remained valid
      for 14 days after sign-out.
    modifiers:
      - id: remaining-lifetime-is-long
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /api/logout, role: Customer}
---

## Technical Details

The server did not revoke the session token after sign-out through `POST /api/logout`.

A request to `GET /api/profile` was sent before and after sign-out with the same token. Both requests succeeded:

```http
GET /api/profile HTTP/1.1
Host: portal.example.com
Authorization: Bearer [redacted]

HTTP/1.1 200 OK
Content-Type: application/json

{"name": "Test Customer"}
```

The token remained valid for 14 days.
