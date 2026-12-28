---
finding: OAFS-0016
finding_revision: 1
fictional: true
groups:
  - name: Internal build server
    risk: medium
    rationale: >-
      The server had no sign-in. A page from any origin, if visited by an employee, could read project names
      and build logs through the employee's browser.
    modifiers:
      - id: access-limited-only-by-network
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/projects}
      - type: http-endpoint
        values: {method: GET, path: "/api/builds/{id}/log", parameter: id}
  - name: Service status
    risk: info
    rationale: The response showed only internal host names.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/status}
---

## Technical Details

The `GET /api/projects` endpoint returned `Access-Control-Allow-Origin: *` with information that was not meant to be public: the names and owners of internal projects.

```http
GET /api/projects HTTP/1.1
Host: builds.internal.example
Origin: https://unrelated.example
```

```http
HTTP/1.1 200 OK
Access-Control-Allow-Origin: *
Content-Type: application/json

[{"name": "sample-project", "owner": "test-team"}]
```

Access to the endpoint was limited by the office network only. The server did not support sign-in.
