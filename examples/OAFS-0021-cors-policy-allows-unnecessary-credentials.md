---
finding: OAFS-0021
finding_revision: 1
fictional: true
groups:
  - name: Product catalog
    risk: low
    rationale: >-
      A partner website read only public product data, but the policy also let it read
      the signed-in customer's price list.
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/products}
      - type: http-endpoint
        values: {method: GET, path: /api/price-list}
---

## Technical Details

The `GET /api/price-list` endpoint returned `Access-Control-Allow-Credentials: true`:

```http
GET /api/price-list HTTP/1.1
Host: wholesale.example.com
Origin: https://partner.example
Cookie: session=[removed]

HTTP/1.1 200 OK
Access-Control-Allow-Origin: https://partner.example
Access-Control-Allow-Credentials: true
Content-Type: application/json

[{"product": "Sample item", "customerPrice": 12.50}]
```

The trusted origins were `https://partner.example` only. It did not need credentials because it displayed only public product data.
