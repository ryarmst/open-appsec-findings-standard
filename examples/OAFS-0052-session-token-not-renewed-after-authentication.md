---
finding: OAFS-0052
finding_revision: 1
fictional: true
groups:
  - name: Member sign-in
    risk: medium
    rationale: >-
      A script on any subdomain could set the cookie in advance, and customers could
      publish pages on one of them.
    modifiers:
      - id: token-can-be-set-or-obtained
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /members/login, parameter: Cookie MEMBERSESSION}
---

## Technical Details

The `MEMBERSESSION` session token did not change when the user authenticated through `POST /members/login`:

| Moment | Token |
| --- | --- |
| Before | `7f3a...c21e` |
| After | `7f3a...c21e` |

A second browser that held only the token from before authentication then had access to the member's profile page.

An attacker could obtain or set the token in advance by publishing a page on `pages.example.com`, which can set cookies for `example.com`.
