---
finding: OAFS-0019
finding_revision: 1
fictional: true
groups:
  - name: Patient messages
    risk: high
    rationale: >-
      An origin on a newly registered domain could read the messages of a signed-in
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

The `GET /api/messages` endpoint was meant to trust `https://clinic.example`. The check could be bypassed by adding the trusted domain to the end of another name. For example, it accepted `https://attackerclinic.example`, which an attacker could control by registering the domain:

```http
GET /api/messages HTTP/1.1
Host: api.clinic.example
Origin: https://attackerclinic.example
Cookie: session=[removed]
```

```http
HTTP/1.1 200 OK
Access-Control-Allow-Origin: https://attackerclinic.example
Access-Control-Allow-Credentials: true
Content-Type: application/json

[{"id": 5, "subject": "Test message"}]
```

Unrelated origins were refused. The response did allow credentials. The session cookie had the `SameSite` value `None`.
