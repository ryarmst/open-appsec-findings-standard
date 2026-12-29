---
finding: OAFS-0072
finding_revision: 1
fictional: true
groups:
  - name: Administrators
    risk: high
    rationale: >-
      One disclosed password was enough to manage every account, and sign-in was possible
      from the internet.
    modifiers:
      - id: affects-admin-users
    arrangement: single
    items:
      - type: ui-function
        values: {page: Staff sign-in, action: Sign in, role: Administrator}
  - name: Members
    risk: low
    rationale: Members could see only their own bookings.
    modifiers:
      - id: second-factor-is-optional
    arrangement: single
    items:
      - type: ui-function
        values: {page: Member sign-in, action: Sign in, role: Member}
---

## Technical Details

Accounts with the `Administrator` role could sign in to the staff area with a password alone. The application did not offer a second factor to staff.

The accounts gave access to the profiles and bookings of all members, and to the management of accounts. Sign-in was possible from any network.

Accounts with the `Member` role could also sign in with a password alone. Members could add an authenticator application in their settings, but did not have to.
