---
finding: OAFS-0049
finding_revision: 1
fictional: true
groups:
  - name: Session cookie
    risk: low
    rationale: The application also validated a request forgery token on every change.
    arrangement: single
    items:
      - type: cookie-or-header
        values: {name: PORTALSESSION, where_set: POST /signin response, current_value: Path=/; Secure; HttpOnly}
---

## Technical Details

The application set the `PORTALSESSION` cookie without a valid `SameSite` attribute in the response from `POST /signin`:

```http
Set-Cookie: PORTALSESSION=[redacted]; Path=/; Secure; HttpOnly
```

The cookie identified the user's session. This was confirmed by removing the cookie, after which the application redirected to the sign-in page.
