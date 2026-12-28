---
finding: OAFS-0018
finding_revision: 1
fictional: true
groups:
  - name: Library account
    risk: medium
    rationale: >-
      A malicious website could read the loans of a signed-in reader. The loan history was
      personal but not highly sensitive.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/loans}
---

## Technical Details

The `GET /api/loans` endpoint accepted `null` as a trusted origin:

```http
GET /api/loans HTTP/1.1
Host: library.example.com
Origin: null
Cookie: session=[removed]
```

```http
HTTP/1.1 200 OK
Access-Control-Allow-Origin: null
Access-Control-Allow-Credentials: true
Content-Type: application/json

[{"title": "Sample Book", "due": "2026-03-01"}]
```

Unrelated origins were refused. The response did allow credentials. The session cookie had the `SameSite` value `None`.
