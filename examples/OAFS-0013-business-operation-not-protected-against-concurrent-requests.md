---
finding: OAFS-0013
finding_revision: 1
fictional: true
groups:
  - name: Gift card redemption
    risk: high
    rationale: >-
      A customer could redeem one gift card several times and repeat this with every card
      they bought.
    modifiers:
      - id: gain-is-repeatable
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /api/gift-cards/redeem, parameter: code, role: Customer}
---

## Technical Details

The application did not protect gift card redemption against simultaneous requests. The operation is meant to enforce this rule: each card can be redeemed once.

20 copies of the following request were sent at the same time with one `Customer` account:

```http
POST /api/gift-cards/redeem HTTP/1.1
Host: books.example.com
Content-Type: application/json

{"code": "TEST-CARD-01"}
```

4 requests succeeded, although only 1 should have. The final state was a balance of 100.00 from a card worth 25.00. The result was reproduced in 7 of 10 attempts.

When the same requests were sent one after another, only the first succeeded.
