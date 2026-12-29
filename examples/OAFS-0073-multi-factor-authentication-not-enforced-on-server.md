---
finding: OAFS-0073
finding_revision: 1
fictional: true
groups:
  - name: Client portal
    risk: high
    rationale: >-
      Anyone with the password of a client could read their legal documents without the
      second factor.
    modifiers:
      - id: exposes-sensitive-data
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /documents, role: Client}
        notes: Every other page that was tested behaved in the same way.
---

## Technical Details

Accounts with the `Client` role are required to provide a code from an authenticator application. After the password was accepted, the second step was avoided by opening another page instead of entering the code.

The following request succeeded although no second factor had been provided:

```http
GET /documents HTTP/1.1
Host: legal.example.com
Cookie: session=[session token set after the password]
```

```http
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8

<h1>Documents of Test Client</h1>
```

The access was the same as after a complete sign-in, without exceptions.
