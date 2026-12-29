---
finding: OAFS-0051
finding_revision: 1
fictional: true
groups:
  - name: Customer portal session
    risk: medium
    rationale: >-
      The cookie was also sent to a support forum that an outside supplier operated.
    modifiers:
      - id: receiving-host-is-less-trusted
    arrangement: single
    items:
      - type: cookie-or-header
        values: {name: portal_session, where_set: POST /login response, current_value: Domain=example.com; Path=/; Secure; HttpOnly; SameSite=Lax}
---

## Technical Details

The application at `portal.example.com` set the `portal_session` cookie with a scope that included other hosts:

```http
Set-Cookie: portal_session=[redacted]; Domain=example.com; Path=/; Secure; HttpOnly; SameSite=Lax
```

Browsers therefore sent the session token to other hosts, such as `forum.example.com` and `www.example.com`. These did not need it because they had their own sign-in or none.
