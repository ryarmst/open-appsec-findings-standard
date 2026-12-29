---
finding: OAFS-0111
finding_revision: 1
fictional: true
groups:
  - name: Administration and sign-in
    risk: medium
    rationale: >-
      Changes to permissions left no record, so misuse of an administrator account could
      not be investigated.
    modifiers:
      - id: critical-actions-leave-no-record
    arrangement: set
    items:
      - type: security-event
        values: {event: Change of a user's role, recorded: Nothing}
      - type: security-event
        values: {event: Failed sign-in, recorded: Time only}
---

## Technical Details

The following events were caused during the test and compared with the logs:

| Event | Time | Record |
| --- | --- | --- |
| Role of a test user changed to administrator | 2026-05-11 09:14 UTC | None |
| Failed sign-in with a test account | 2026-05-11 09:20 UTC | "Login error" with the time, without account or source |
| Successful sign-in with a test account | 2026-05-11 09:21 UTC | Complete |

The logs were checked in the central log system together with a member of the operations team.
