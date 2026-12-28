---
finding: OAFS-0010
finding_revision: 1
fictional: true
groups:
  - name: User management
    risk: high
    rationale: A cashier could create accounts and disable those of managers.
    modifiers:
      - id: allows-modification
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: POST, path: /api/users, role: Cashier}
      - type: http-endpoint
        values: {method: POST, path: "/api/users/{id}/disable", role: Cashier}
  - name: Sales reports
    risk: medium
    rationale: A cashier could read sales totals for every branch.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/reports/sales, role: Cashier}
  - name: Receipt theme
    risk: low
    rationale: A cashier could view the available receipt designs.
    modifiers:
      - id: function-has-little-value
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /api/admin/receipt-themes, role: Cashier}
---

## Technical Details

A user with the `Cashier` role was able to use `POST /api/users/{id}/disable`, which is intended for the `Manager` role. The interface did not offer this function to the user.

The following request was sent with the session of the `Cashier` user:

```http
POST /api/users/204/disable HTTP/1.1
Host: till.example.com
```

The response showed that the action succeeded:

```http
HTTP/1.1 200 OK
Content-Type: application/json

{"id": 204, "status": "disabled"}
```

The disabled test account could no longer sign in. It was enabled again after testing.
