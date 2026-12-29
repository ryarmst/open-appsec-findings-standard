---
finding: OAFS-0094
finding_revision: 1
fictional: true
groups:
  - name: Appointment service
    risk: medium
    rationale: >-
      The certificate had expired two months earlier, and staff told patients to ignore
      the warning.
    arrangement: single
    items:
      - type: tls-setting
        values: {host: appointments.example.org, port: "443", setting: Certificate expired}
---

## Technical Details

The service `appointments.example.org:443` presented a certificate that could not be verified:

| Property | Value |
| --- | --- |
| Names | `appointments.example.org` |
| Issuer | Example Public CA |
| Valid | 2025-10-14 to 2026-01-12 |
| Problem | Expired on the day of the test, 2026-03-16 |
