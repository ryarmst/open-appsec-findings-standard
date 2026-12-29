---
finding: OAFS-0074
finding_revision: 1
fictional: true
groups:
  - name: Password reset by code
    risk: critical
    rationale: >-
      Anyone could take over an account within hours, with only the email address of the
      customer.
    modifiers:
      - id: code-is-only-factor
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /api/password/verify-code, parameter: code, role: Unauthenticated}
---

## Technical Details

The `POST /api/password/verify-code` function checked a code of 6 digits, which was valid for 10 minutes. It accepted 3,000 wrong attempts within 1 minute. The correct code was then still accepted:

```http
POST /api/password/verify-code HTTP/1.1
Host: rides.example.com
Content-Type: application/json

{"email": "tester@example.com", "code": "[correct code]"}

HTTP/1.1 200 OK
Content-Type: application/json

{"reset_token": "[removed]"}
```

A new code could be requested without a limit. At the measured rate, the chance to guess a code was about 3% for each code. After 23 codes, or about 4 hours, the chance would be about 50%.
