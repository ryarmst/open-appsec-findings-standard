---
finding: OAFS-0056
finding_revision: 1
fictional: true
groups:
  - name: Account settings
    risk: low
    rationale: Users could still end other sessions by changing their password.
    modifiers:
      - id: password-change-revokes-sessions
    arrangement: single
    items:
      - type: ui-function
        values: {page: Account settings, action: View and revoke sessions}
---

## Technical Details

Two sessions were established for the same account from different browsers. The account pages were reviewed for a way to manage them:

| Function | Available |
| --- | --- |
| View active sessions | No |
| Revoke one other session | No |
| Revoke all other sessions | No |
