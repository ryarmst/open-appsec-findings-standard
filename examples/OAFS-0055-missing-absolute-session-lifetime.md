---
finding: OAFS-0055
finding_revision: 1
fictional: true
groups:
  - name: Mobile and web sessions
    risk: low
    rationale: The application held order history, and sensitive actions required the password.
    arrangement: single
    items:
      - type: security-token
        values: {token: Refresh token, format: Random string, issued_by: POST /oauth/token, accepted_by: POST /oauth/token}
---

## Technical Details

A session was kept in use for 10 days. The server accepted it throughout and did not require the user to authenticate again.

The session was extended by the refresh token. Each renewal issued a new token that was valid for a further 30 days, and the authorization server's configuration contained no overall limit. The application's documented maximum lifetime was 90 days.
