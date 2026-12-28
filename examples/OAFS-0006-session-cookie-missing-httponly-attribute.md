---
finding: OAFS-0006
finding_revision: 1
fictional: true
groups:
  - name: Session cookie
    risk: low
    rationale: >-
      The cookie identified the session of an ordinary user. No script injection issue was
      found during testing.
    arrangement: single
    items:
      - type: cookie-or-header
        values: {name: sid, where_set: POST /login response, current_value: Path=/; Secure; SameSite=Lax}
---

## Technical Details

The application set the `sid` cookie without the `HttpOnly` attribute in the response from `POST /login`:

```http
Set-Cookie: sid=[redacted]; Path=/; Secure; SameSite=Lax
```

The cookie identified the user's session. This was confirmed by removing the cookie, after which the application required the user to sign in again.
