---
finding: OAFS-0025
finding_revision: 1
fictional: true
groups:
  - name: Account changes
    risk: high
    rationale: >-
      A page on a malicious origin could change the email address of a signed-in customer,
      which then allowed a password reset.
    modifiers:
      - id: grants-account-control
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /account/email, role: Customer}
  - name: Internal cache tool
    risk: low
    rationale: >-
      The tool had no sign-in and accepted requests only from the office network. A link
      opened by an employee cleared the cache, which slowed the shop for a few minutes.
    modifiers:
      - id: forged-action-has-little-effect
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /tools/cache/clear}
---

## Technical Details

The request to `POST /account/email` performed the following action: change of the account's email address. The server accepted it based on the session cookie and did not verify where it originated.

A browser sent the following request, which was caused by a form on `https://attacker.example` and not by the application's own workflow:

```http
POST /account/email HTTP/1.1
Host: shop.example.com
Origin: https://attacker.example
Content-Type: application/x-www-form-urlencoded
Cookie: session=[redacted]

email=changed%40attacker.example
```

The application stored the new address without asking for the password.

The relevant cookie had the `SameSite` value `None`.

The request to `GET /tools/cache/clear` performed the following action: removal of all cached pages. The server accepted it based on the IP address of the office network. A browser in that network sent the request when a link in an email was opened:

```http
GET /tools/cache/clear HTTP/1.1
Host: tools.shop.example.com
```

The application cleared the cache. It did not use a cookie.
