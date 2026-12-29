---
finding: OAFS-0104
finding_revision: 1
fictional: true
groups:
  - name: Database console
    risk: medium
    rationale: The console controlled the database of the live system.
    modifiers:
      - id: interface-controls-critical-system
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /dbconsole/, role: Unauthenticated}
  - name: Content management
    risk: low
    rationale: The interface controlled only the public pages of one event.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /cms/admin, role: Unauthenticated}
---

## Technical Details

The following administrative interfaces could be reached from the internet:

| Interface | Purpose | Sign-in |
| --- | --- | --- |
| `https://tickets.example.org/dbconsole/` | Administration of the database | Password |
| `https://tickets.example.org/cms/admin` | Content of the event pages | Password and one-time code |

No other control had to be passed before the sign-in page appeared. No sign-in was attempted.

The missing second factor of the database console is reported separately as Multi-Factor Authentication Not Required.
