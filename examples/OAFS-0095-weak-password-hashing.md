---
finding: OAFS-0095
finding_revision: 1
fictional: true
groups:
  - name: Customer accounts
    risk: high
    rationale: >-
      Passwords had no salt and used a fast function. A backup with all hashes could be
      downloaded from the server.
    modifiers:
      - id: hashes-can-be-obtained
      - id: password-without-salt
    arrangement: single
    items:
      - type: code-location
        values: {repository: seeds-shop, file: src/Account/PasswordEncoder.php, line: 22-25}
---

## Technical Details

Passwords were stored with a single round of SHA-1. This was determined from the source code and from the stored value of a test account:

```text
tester@example.com : [40 hexadecimal characters, equal to the SHA-1 hash of the test password]
```

A salt was not used. The storage contained about 18,000 accounts.

A backup of the database could be downloaded from the server. This is reported separately as Backup Files Publicly Accessible.
