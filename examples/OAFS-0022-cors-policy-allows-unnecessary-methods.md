---
finding: OAFS-0022
finding_revision: 1
fictional: true
groups:
  - name: Document API
    risk: low
    rationale: >-
      No untrusted origin passed the check. A compromised partner website could delete
      documents, although it only needed to list them.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: OPTIONS, path: "/api/documents/{id}"}
---

## Technical Details

The preflight response of `/api/documents/{id}` allowed the methods `GET, POST, PUT, PATCH, DELETE`:

```http
OPTIONS /api/documents/12 HTTP/1.1
Host: files.example.com
Origin: https://partner.example
Access-Control-Request-Method: DELETE
```

```http
HTTP/1.1 204 No Content
Access-Control-Allow-Origin: https://partner.example
Access-Control-Allow-Methods: GET, POST, PUT, PATCH, DELETE
```

Trusted origins used only `GET`.
