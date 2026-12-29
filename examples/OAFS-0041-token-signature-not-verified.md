---
finding: OAFS-0041
finding_revision: 1
fictional: true
groups:
  - name: Orders service
    risk: critical
    rationale: >-
      Anyone on the internet could act as any user, including administrators, by editing a
      token.
    modifiers:
      - id: token-grants-admin-access
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: GET, path: /orders-api/admin/orders, parameter: Authorization}
      - type: http-endpoint
        values: {method: POST, path: /orders-api/admin/refunds, parameter: Authorization}
---

## Technical Details

The application accepted a token whose signature was not valid. The following contents were changed: the `role` claim, from `customer` to `admin`. The signature was left as it was and therefore no longer matched.

```http
GET /orders-api/admin/orders?limit=1 HTTP/1.1
Host: shop.example.com
Authorization: Bearer [altered token]
```

The application treated the request as coming from an administrator:

```http
HTTP/1.1 200 OK
Content-Type: application/json

[{"id": 5531, "customer": "Test Customer"}]
```

Other services of the shop refused the same token.
