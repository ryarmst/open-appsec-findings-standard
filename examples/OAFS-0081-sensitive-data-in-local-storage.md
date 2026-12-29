---
finding: OAFS-0081
finding_revision: 1
fictional: true
groups:
  - name: Customer profile
    risk: medium
    rationale: >-
      The profile stayed in the browser after sign-out, and a script injection issue was
      found in the same origin.
    modifiers:
      - id: script-injection-confirmed
    arrangement: single
    items:
      - type: storage-entry
        values: {storage: Local Storage, key: profile, data: "Name, address, and date of birth", origin: https://pharmacy.example.com}
---

## Technical Details

The application stored the following data in `Local Storage` of the origin `https://pharmacy.example.com`:

| Key | Data |
| --- | --- |
| `profile` | Name, address, and date of birth of the user |

The data was still present after sign-out and after the browser was closed.
