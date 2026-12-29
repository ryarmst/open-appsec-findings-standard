---
finding: OAFS-0009
finding_revision: 1
fictional: true
groups:
  - name: Expense claims
    risk: high
    rationale: >-
      Any employee could raise the amount of a claim after a manager had approved it, and
      the higher amount was paid.
    modifiers:
      - id: rule-protects-approval
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: PATCH, path: "/api/claims/{id}", role: Employee}
  - name: Timetable notes
    risk: low
    rationale: Employees could edit their own notes after the week had closed.
    modifiers:
      - id: rule-has-little-effect
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: PUT, path: "/api/timetable/notes/{id}", role: Employee}
---

## Technical Details

The application limited changes to an expense claim to cases where the claim was still a draft. The server did not enforce this limit in `PATCH /api/claims/{id}`.

A user with the `Employee` role sent the following request while their own claim was already approved:

```http
PATCH /api/claims/2041 HTTP/1.1
Host: expenses.example.com
Content-Type: application/json

{"amount": 950.00}

HTTP/1.1 200 OK
Content-Type: application/json

{"id": 2041, "status": "approved", "amount": 950.00}
```

The application kept the approval and paid the new amount. The original amount was 95.00.
