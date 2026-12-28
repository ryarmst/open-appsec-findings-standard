---
finding: OAFS-0050
finding_revision: 1
fictional: true
groups:
  - name: Session cookie
    risk: low
    rationale: >-
      The application was not embedded anywhere. All changes required a request forgery
      token that was bound to the session.
    arrangement: single
    items:
      - type: cookie-or-header
        values: {name: auth, where_set: POST /api/session response, current_value: Path=/; Secure; HttpOnly; SameSite=None}
---

## Technical Details

The application set the `auth` cookie with `SameSite=None` in the response from `POST /api/session`:

```http
Set-Cookie: auth=[redacted]; Path=/; Secure; HttpOnly; SameSite=None
```

The cookie identified the user's session. The application did not need it in cross-site requests because all of its pages and APIs were on `https://desk.example.com`, and no other site embedded them.
