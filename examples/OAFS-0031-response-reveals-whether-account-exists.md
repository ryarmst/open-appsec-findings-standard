---
finding: OAFS-0031
finding_revision: 1
fictional: true
groups:
  - name: Password reset
    risk: low
    rationale: >-
      Anyone could test whether an email address had an account. Sign-in attempts were
      limited, and membership was not private.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /password/forgot, parameter: email}
---

## Technical Details

The response from `POST /password/forgot` differed between accounts that existed and accounts that did not:

| Account | Response |
| --- | --- |
| Exists | Status 200, `We sent you an email` |
| Does not exist | Status 404, `No account found` |

The difference was confirmed with 10 attempts for each case.
