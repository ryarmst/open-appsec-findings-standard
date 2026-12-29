---
finding: OAFS-0076
finding_revision: 1
fictional: true
groups:
  - name: Account settings
    risk: medium
    rationale: >-
      A script injection issue was found in the same origin. Together, the two would let an
      attacker take over accounts permanently.
    modifiers:
      - id: script-injection-confirmed
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: PUT, path: /api/account/email, parameter: email, role: Customer}
      - type: http-endpoint
        values: {method: DELETE, path: /api/account/second-factor, role: Customer}
---

## Technical Details

The following changes succeeded with an active session alone:

| Change | Endpoint |
| --- | --- |
| New email address | `PUT /api/account/email` |
| Removal of the second factor | `DELETE /api/account/second-factor` |

For example:

```http
PUT /api/account/email HTTP/1.1
Host: travel.example.com
Content-Type: application/json
Cookie: session=[test session]

{"email": "second-address@example.com"}

HTTP/1.1 204 No Content
```

After the change, a password reset could be completed through the new address. The change of the password itself required the current password.
