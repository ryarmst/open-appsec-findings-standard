---
finding: OAFS-0046
finding_revision: 1
fictional: true
groups:
  - name: Payroll API
    risk: high
    rationale: >-
      Any application registered with the sign-in service received tokens that also worked
      for the payroll records of the same user.
    modifiers:
      - id: exposes-sensitive-data
      - id: others-can-register-applications
    arrangement: single
    items:
      - type: security-token
        values: {token: Access token, format: JWT, issued_by: Company sign-in service, accepted_by: Payroll API}
---

## Technical Details

The payroll service accepted a token that was issued for the lunch ordering application:

```json
{"iss": "https://login.example.com", "aud": "lunch-orders", "sub": "test.user", "exp": 1770650400}
```

The token was obtained by signing in to the lunch ordering application with a test account.

```http
GET /payslips/latest HTTP/1.1
Host: payroll.example.com
Authorization: Bearer [token for lunch-orders]

HTTP/1.1 200 OK
Content-Type: application/json

{"employee": "Test User", "month": "2026-01"}
```
