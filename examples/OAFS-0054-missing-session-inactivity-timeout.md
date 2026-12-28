---
finding: OAFS-0054
finding_revision: 1
fictional: true
groups:
  - name: Patient records
    risk: medium
    rationale: >-
      Staff used shared computers on the wards, and an open session gave access to medical
      records.
    modifiers:
      - id: shared-devices-are-common
      - id: exposes-sensitive-data
    arrangement: single
    items:
      - type: security-token
        values: {token: Session token of the staff application, format: Random string, issued_by: POST /login, accepted_by: All staff pages}
---

## Technical Details

A session was left unused for 72 hours and was then used in a request to `GET /patients`. The server still accepted it.

The application's documented inactivity period was 15 minutes. The page did not send requests in the background. A script in the page showed the sign-in form after 15 minutes, but the server did not revoke the session.
