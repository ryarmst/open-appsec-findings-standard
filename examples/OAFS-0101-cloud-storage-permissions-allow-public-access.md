---
finding: OAFS-0101
finding_revision: 1
fictional: true
groups:
  - name: Order exports
    risk: high
    rationale: Anyone could list and read exports with the names and addresses of customers.
    modifiers:
      - id: exposes-sensitive-data
    arrangement: single
    items:
      - type: cloud-storage
        values: {name: garden-orders-export, provider: Example Cloud, access: List and read}
---

## Technical Details

The storage location `garden-orders-export` at Example Cloud allowed the following without permission from its owner:

| Action | Result |
| --- | --- |
| List files | Allowed, 412 files listed |
| Read files | Allowed |
| Add, change, or delete files | Refused for a new test file |

For example:

```http
GET /garden-orders-export/2026-02-03.csv HTTP/1.1
Host: storage.cloud.example

HTTP/1.1 200 OK
Content-Type: text/csv

order,name,address
[customer data removed]
```

The storage contained daily exports of orders with the names and addresses of customers, and is used for the exchange with a delivery service. One file was opened.
