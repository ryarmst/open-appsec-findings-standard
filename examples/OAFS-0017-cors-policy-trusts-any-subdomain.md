---
finding: OAFS-0017
finding_revision: 1
fictional: true
groups:
  - name: Payslips
    risk: high
    rationale: >-
      Script injection was confirmed on the events subdomain, so an attacker could read the
      payslips of a signed-in employee who opened a link.
    modifiers:
      - id: subdomain-can-be-controlled
      - id: exposes-sensitive-data
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/payslips}
      - type: http-endpoint
        values: {method: GET, path: "/api/payslips/{id}", parameter: id}
  - name: Holiday calendar
    risk: low
    rationale: The response did not allow credentials and listed only planned office closures.
    modifiers:
      - id: cors-credentials-not-allowed
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/holidays}
---

## Technical Details

The `GET /api/payslips` endpoint accepted any subdomain of `example.com`. The following request used the made-up name `does-not-exist-4821.example.com`:

```http
GET /api/payslips HTTP/1.1
Host: hr.example.com
Origin: https://does-not-exist-4821.example.com
Cookie: session=[removed]
```

```http
HTTP/1.1 200 OK
Access-Control-Allow-Origin: https://does-not-exist-4821.example.com
Access-Control-Allow-Credentials: true
Content-Type: application/json

[{"id": 77, "month": "2026-01", "employee": "test-employee"}]
```

Origins outside that domain were refused. The response did allow credentials.

Script injection was also found on `events.example.com` and is reported separately. The session cookie used `SameSite=Strict`, which did not prevent the attack because both hosts belong to the same site.
