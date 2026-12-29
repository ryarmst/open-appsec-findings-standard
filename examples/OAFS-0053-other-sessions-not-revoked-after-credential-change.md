---
finding: OAFS-0053
finding_revision: 1
fictional: true
groups:
  - name: Password change and reset
    risk: medium
    rationale: >-
      Sessions lasted 90 days, so an attacker could keep access for months after the
      password was changed.
    modifiers:
      - id: remaining-lifetime-is-long
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: POST, path: /account/password, role: Customer}
      - type: http-endpoint
        values: {method: POST, path: /password/reset}
---

## Technical Details

Two sessions were established for the same account. The password was then changed in the first session through `POST /account/password`.

The second session remained valid. It was still accepted 24 hours after the change:

```http
GET /account/orders HTTP/1.1
Host: shop.example.com
Cookie: session=[token of the second session]

HTTP/1.1 200 OK
Content-Type: text/html
```

The application did not offer to revoke other sessions. The result was the same after a password reset.
