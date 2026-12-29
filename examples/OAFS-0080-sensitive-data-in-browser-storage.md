---
finding: OAFS-0080
finding_revision: 1
fictional: true
groups:
  - name: Offline copy of patient list
    risk: medium
    rationale: >-
      The complete list stayed on tablets that several members of staff shared.
    modifiers:
      - id: shared-devices-are-common
      - id: data-is-regulated
    arrangement: single
    items:
      - type: storage-entry
        values: {storage: IndexedDB, key: clinic-db / patients, data: Names and appointment reasons of all patients of the day, origin: https://clinic.example.com}
---

## Technical Details

The application stored the following data in `IndexedDB` of the origin `https://clinic.example.com`:

| Key | Data |
| --- | --- |
| `clinic-db` / `patients` | Names, dates of birth, and appointment reasons |

The data was still present after sign-out and after the browser was closed.
