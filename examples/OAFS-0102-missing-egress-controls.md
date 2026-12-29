---
finding: OAFS-0102
finding_revision: 1
fictional: true
groups:
  - name: Report server
    risk: medium
    rationale: >-
      The server processed documents from customers, and command injection was confirmed on
      the same server.
    modifiers:
      - id: server-side-flaw-confirmed
    arrangement: single
    items:
      - type: host-or-service
        values: {host: report-02.internal.example, protocol: All outgoing traffic}
---

## Technical Details

The following systems could open connections that the application does not need:

| Source | Destination and port | Result |
| --- | --- | --- |
| `report-02.internal.example` | `tester.example:443` | Connected |
| `report-02.internal.example` | `tester.example:8080` | Connected |
| `report-02.internal.example` | `hr-01.internal.example:443` | Connected |

This was determined by connections that the administrator opened from the server during the test. According to the operations team, the application needs connections only to its database and to the internal mail server.

The confirmed flaw is reported separately as Operating System Command Injection.
