---
finding: OAFS-0008
finding_revision: 1
fictional: true
groups:
  - name: Comment data
    risk: low
    rationale: >-
      The responses contained text written by users and shared an origin with the main
      application. The declared content type prevented the text from running as script.
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: GET, path: "/api/comments/{id}", role: Member}
      - type: http-endpoint
        values: {method: GET, path: /api/comments, role: Member}
---

## Technical Details

Responses from the API did not include a control that prevents display as a document. For example, `GET /api/comments/{id}` returned these headers when opened directly in a browser:

```http
HTTP/1.1 200 OK
Content-Type: application/json
Cache-Control: no-store
```

The response declared the `application/json` content type. It contained content supplied by users.
