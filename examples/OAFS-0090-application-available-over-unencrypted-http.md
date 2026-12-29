---
finding: OAFS-0090
finding_revision: 1
fictional: true
groups:
  - name: Booking site
    risk: high
    rationale: >-
      The sign-in page was linked with an http URL from the organization's own emails, so
      customers sent their passwords without encryption.
    modifiers:
      - id: credentials-are-sent-unencrypted
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /login, parameter: password, role: Unauthenticated}
---

## Technical Details

The application answered requests over unencrypted HTTP at `http://ferry.example.com/login`:

```http
POST /login HTTP/1.1
Host: ferry.example.com
Content-Type: application/x-www-form-urlencoded

email=tester%40example.com&password=[removed]

HTTP/1.1 302 Found
Location: /bookings
Set-Cookie: session=[removed]; HttpOnly
```

The following data was sent without encryption: the password, the session token, and all booking details. The application was also available over HTTPS.
