---
finding: OAFS-0025
finding_revision: 1
fictional: true
groups:
  - name: Account changes
    risk: high
    rationale: >-
      A malicious page could change the email address of a signed-in customer, which then
      allowed a password reset.
    modifiers:
      - id: grants-account-control
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /account/email, role: Customer}
  - name: Newsletter settings
    risk: low
    rationale: A malicious page could only subscribe a customer to the newsletter.
    modifiers:
      - id: forged-action-has-little-effect
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /account/newsletter, role: Customer}
---

## Technical Details

The request to `POST /account/email` performed the following action: change of the account's email address. It contained no value that a page from another origin could not know or send, and the application did not check where it came from.

The following request was sent by a page on `https://attacker.example` while a user was signed in:

```http
POST /account/email HTTP/1.1
Host: shop.example.com
Origin: https://attacker.example
Content-Type: application/x-www-form-urlencoded
Cookie: session=[redacted]

email=changed%40attacker.example
```

The application stored the new address without asking for the password.

The `SameSite` attribute of the session cookie was `None`.
