---
finding: OAFS-0070
finding_revision: 1
fictional: true
groups:
  - name: Customer registration
    risk: medium
    rationale: >-
      Customers could set very common passwords, and no second factor was offered.
    modifiers:
      - id: common-passwords-are-in-use
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: POST, path: /register, parameter: password, role: Unauthenticated}
      - type: http-endpoint
        values: {method: POST, path: /account/password, parameter: new_password, role: Customer}
---

## Technical Details

The registration function accepted the following passwords for a test account:

| Password | Why it is weak |
| --- | --- |
| `123456` | Among the most common passwords in known breaches |
| `riverbank1` | Name of the fictional organization with one digit |

The shortest password that was accepted had 6 characters. The application did not compare passwords with a list of common or breached passwords. The function that changes a password accepted the same values.

The client compared the stored hashes with a public list and found that 3% of customers used one of the 1,000 most common passwords.
