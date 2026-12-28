---
finding: OAFS-0035
finding_revision: 1
fictional: true
groups:
  - name: Partner API
    risk: low
    rationale: >-
      Anyone could read the schema, which named internal operations. Those operations
      checked authorization correctly.
    modifiers:
      - id: schema-reveals-internal-operations
    arrangement: single
    items:
      - type: host-or-service
        values: {host: partners.example.com, protocol: HTTPS}
---

## Technical Details

The GraphQL API at `/graphql` answered introspection queries sent by a client that was not signed in:

```http
POST /graphql HTTP/1.1
Host: partners.example.com
Content-Type: application/json

{"query": "{ __schema { queryType { name } mutationType { name } types { name fields { name } } } }"}
```

The schema described 74 operations. The interface did not use some of them, such as `recalculateCommission` and `impersonatePartner`.
