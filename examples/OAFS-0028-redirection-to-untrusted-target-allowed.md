---
finding: OAFS-0028
finding_revision: 1
fictional: true
groups:
  - name: Sign-in page
    risk: medium
    rationale: >-
      Users were sent to the untrusted address directly after a genuine sign-in, where they
      would expect the application.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /login, parameter: next}
---

## Technical Details

The `next` parameter of `/login` controlled the destination of a redirect. The application did not restrict its value.

The following request and response show a redirect to an unrelated host:

```http
POST /login?next=https://attacker.example/ HTTP/1.1
Host: portal.example.com
Content-Type: application/x-www-form-urlencoded

username=test.user&password=[redacted]
```

```http
HTTP/1.1 302 Found
Location: https://attacker.example/
Set-Cookie: session=[redacted]; Path=/; Secure; HttpOnly; SameSite=Lax
```

The redirect happened directly after a successful sign-in.
