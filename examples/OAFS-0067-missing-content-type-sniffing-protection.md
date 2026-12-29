---
finding: OAFS-0067
finding_revision: 1
fictional: true
groups:
  - name: File downloads
    risk: medium
    rationale: >-
      Customers could upload text files that were served from the origin of the
      application. A browser would run such a file as a script.
    modifiers:
      - id: serves-user-content
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: "/files/{id}/raw", role: Customer}
  - name: Static files
    risk: low
    rationale: The files were part of the application and had correct types.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /static/app.css}
---

## Technical Details

Responses from the file service and the static file server did not contain the header. For example, `GET /files/{id}/raw` returned these headers:

```http
HTTP/1.1 200 OK
Content-Type: text/plain; charset=utf-8
Content-Length: 412
```

31 responses were reviewed, and 9 lacked the header. The application did serve content supplied by users from the same origin.
