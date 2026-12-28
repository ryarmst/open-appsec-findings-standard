---
finding: OAFS-0012
finding_revision: 1
fictional: true
groups:
  - name: Payment skipped for parking permits
    risk: high
    rationale: A resident could obtain a valid parking permit without paying for it.
    modifiers:
      - id: skipped-step-protects-money-or-access
    arrangement: workflow
    items:
      - type: http-endpoint
        values: {method: POST, path: /permits, role: Resident}
        notes: Creates a permit application.
      - type: http-endpoint
        values: {method: POST, path: "/permits/{id}/payment", role: Resident}
        notes: Takes payment. This step was skipped.
      - type: http-endpoint
        values: {method: POST, path: "/permits/{id}/issue", role: Resident}
        notes: Issues the permit without checking for a payment.
        control_fails: true
---

## Technical Details

The parking permit process requires these steps in order: apply, pay, and issue. The application allowed a user with the `Resident` role to skip the payment step.

After completing the application, the user sent the following request directly:

```http
POST /permits/6120/issue HTTP/1.1
Host: permits.example.com
```

The application accepted it, and the process reached the `issued` state:

```http
HTTP/1.1 200 OK
Content-Type: application/json

{"id": 6120, "status": "issued", "amountPaid": 0}
```

The client cancelled the test permit after testing.
