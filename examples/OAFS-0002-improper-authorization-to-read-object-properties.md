---
finding: OAFS-0002
finding_revision: 1
fictional: true
groups:
  - name: Borrower identity data
    risk: high
    rationale: >-
      Any library member could read the date of birth and government identity number of
      another member who had borrowed the same item.
    modifiers:
      - id: exposes-sensitive-data
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: GET, path: "/api/items/{id}/history", parameter: "borrower.birthDate, borrower.nationalId", role: Member}
      - type: graphql-operation
        values: {operation: query itemHistory, field: "borrower { birthDate nationalId }", role: Member}
  - name: Staff notes
    risk: medium
    rationale: Members could read notes that staff wrote about the condition and value of items.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: "/api/items/{id}", parameter: staffNotes, role: Member}
---

## Technical Details

A user with the `Member` role was able to read the `birthDate` and `nationalId` properties of the `Borrower` object through `GET /api/items/{id}/history`. According to the role description in the administration guide, this role should not have access to them.

The interface did not display these properties. The following request and response show the behavior:

```http
GET /api/items/5120/history HTTP/1.1
Host: library.example.com

HTTP/1.1 200 OK
Content-Type: application/json

[{"returned": "2026-03-02", "borrower": {"name": "R. Sample", "birthDate": "1990-01-01", "nationalId": "000-00-0000"}}]
```

The `itemHistory` GraphQL query returned the same properties. Members could also read the `staffNotes` property of any item.
