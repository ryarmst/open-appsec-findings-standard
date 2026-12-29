---
finding: OAFS-0040
finding_revision: 1
fictional: true
groups:
  - name: Authenticator application codes
    risk: low
    rationale: >-
      An attacker needed the password and had to use the code within 90 seconds.
    arrangement: single
    items:
      - type: security-token
        values: {token: Second factor at sign-in, format: 6 digits, issued_by: Authenticator application, accepted_by: POST /login/verify}
---

## Technical Details

A code from an authenticator application was used to sign in through `POST /login/verify`. The same code was then used in a second, separate sign-in after 25 seconds, and the server accepted it:

```http
POST /login/verify HTTP/1.1
Host: portal.example.com
Content-Type: application/json
Cookie: pending=[token of the second sign-in]

{"code": "[same code]"}

HTTP/1.1 200 OK
Content-Type: application/json

{"status": "signed-in"}
```

The code could be used again for about 90 seconds.
