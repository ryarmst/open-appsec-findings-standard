---
finding: OAFS-0019
finding_revision: 1
fictional: true
groups:
  - name: Patient messages
    risk: high
    rationale: >-
      A website on a newly registered domain could read the messages of a signed-in
      patient who visited it.
    modifiers:
      - id: exposes-sensitive-data
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/messages}
      - type: http-endpoint
        values: {method: GET, path: "/api/messages/{id}", parameter: id}
---

## Technical Details

The `GET /api/messages` endpoint was meant to trust `https://portal.example.com`. It also accepted `https://portal-example.com`, which an attacker could register:

```http
GET /api/messages HTTP/1.1
Host: api.example.com
Origin: https://portal-example.com
Cookie: session=[removed]
```

```http
HTTP/1.1 200 OK
Access-Control-Allow-Origin: https://portal-example.com
Access-Control-Allow-Credentials: true
Content-Type: application/json

[{"id": 5, "subject": "Test message"}]
```

Unrelated origins were refused. The likely cause was an unescaped dot in a regular expression. The response did allow credentials. The session cookie had the `SameSite` value `None`.
