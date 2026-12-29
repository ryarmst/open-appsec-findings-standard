---
finding: OAFS-0109
finding_revision: 1
fictional: true
groups:
  - name: Refund limit
    risk: high
    rationale: >-
      A cashier could refund any total without approval, and the refund was paid out at
      once.
    modifiers:
      - id: direct-financial-loss
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /api/refunds, parameter: amount, role: Cashier}
---

## Technical Details

The application did not enforce the following limit: a cashier may refund at most 200 euros for each order without approval. The limit is defined in the process description of the client.

The limit was exceeded through `POST /api/refunds` in the following way:

```http
POST /api/refunds HTTP/1.1
Host: pos.bakery.example.com
Content-Type: application/json
Cookie: session=[test session]

{"order": "T-1007", "amount": 150.00}

HTTP/1.1 201 Created
```

A request for 250 euros was refused. The request above was accepted three times for the same order. As a result, 450 euros were refunded for one test order without approval. The refunds were reversed after the test.
