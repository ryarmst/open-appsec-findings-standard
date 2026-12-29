---
finding: OAFS-0068
finding_revision: 1
fictional: true
groups:
  - name: Order export
    risk: critical
    rationale: >-
      Anyone on the internet could download the names, addresses, and orders of all
      customers.
    modifiers:
      - id: exposes-sensitive-data
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/v1/orders/export, role: Unauthenticated}
  - name: Shop hours
    risk: medium
    rationale: Anyone could change the opening hours that the public page displays.
    modifiers:
      - id: allows-modification
      - id: function-has-little-value
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: PUT, path: /api/v1/shops/hours, role: Unauthenticated}
---

## Technical Details

The order export function is intended for shop staff. It worked for a request without credentials:

```http
GET /api/v1/orders/export?limit=1 HTTP/1.1
Host: bakery.example.com
```

The response showed that the function succeeded:

```http
HTTP/1.1 200 OK
Content-Type: text/csv

order,name,address
80112,Test Customer,1 Example Street
```

The function allowed all orders to be downloaded. It could be reached from the internet. The current version of the interface, `/api/v2/orders/export`, refused the same request.

The function that changes the opening hours had the same problem.
