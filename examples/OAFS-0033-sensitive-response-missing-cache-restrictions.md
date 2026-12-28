---
finding: OAFS-0033
finding_revision: 1
fictional: true
groups:
  - name: Payslips
    risk: low
    rationale: >-
      The responses could remain in the browser of a shared office computer. No shared cache
      was in use.
    modifiers:
      - id: shared-devices-are-common
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: GET, path: "/api/payslips/{id}", role: Employee}
      - type: http-endpoint
        values: {method: GET, path: /api/payslips, role: Employee}
---

## Technical Details

The response from `GET /api/payslips/{id}` contained the employee's salary and bank account number. It had the following caching headers:

```http
Cache-Control: no-cache
ETag: "5f1c"
```

This allowed the response to be stored by the user's browser and by any shared cache, although each had to check with the server before reusing it.
