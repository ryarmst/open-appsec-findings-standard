---
finding: OAFS-0048
finding_revision: 1
fictional: true
groups:
  - name: Session cookie
    risk: medium
    rationale: >-
      The host had no HSTS policy, and staff often worked on public wireless networks.
    arrangement: single
    items:
      - type: cookie-or-header
        values: {name: sid, where_set: POST /login response, current_value: Path=/; HttpOnly; SameSite=Lax}
---

## Technical Details

The application set the `sid` cookie without the `Secure` attribute in the response from `POST /login`:

```http
Set-Cookie: sid=[redacted]; Path=/; HttpOnly; SameSite=Lax
```

The cookie identified the user's session. This was confirmed by removing the cookie, after which the application required the user to sign in again.

HTTP Strict Transport Security (HSTS) did not cover the host.
