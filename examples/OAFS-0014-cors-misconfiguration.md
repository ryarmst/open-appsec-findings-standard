---
finding: OAFS-0014
finding_revision: 1
fictional: true
groups:
  - name: Customer API
    risk: high
    rationale: >-
      The policy trusted a former supplier's domain that anyone could register. Its owner
      could read the orders and addresses of signed-in customers.
    modifiers:
      - id: exposes-sensitive-data
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/account/addresses}
      - type: http-endpoint
        values: {method: GET, path: /api/account/orders}
  - name: Store locator
    risk: low
    rationale: >-
      The same origins were trusted, but credentials were not allowed and the response
      held only draft opening hours.
    modifiers:
      - id: cors-credentials-not-allowed
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/stores}
---

## Technical Details

The CORS policy of the shop API was broader than needed in the following ways:

| Setting | Value | Why it is too broad |
| --- | --- | --- |
| Allowed origin | `https://old-supplier.example` | The contract had ended, and the domain was no longer registered |
| Allowed origin | `http://localhost:3000` | Development address that any software on a user's computer could use |
| Allowed methods | `*` | Other websites only read data |

The following request and response show one case:

```http
GET /api/account/addresses HTTP/1.1
Host: shop.example.com
Origin: https://old-supplier.example
Cookie: session=[removed]

HTTP/1.1 200 OK
Access-Control-Allow-Origin: https://old-supplier.example
Access-Control-Allow-Credentials: true
Content-Type: application/json

[{"name": "Test Customer", "street": "1 Sample Street"}]
```

The response did allow credentials.
