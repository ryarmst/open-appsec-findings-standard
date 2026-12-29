---
finding: OAFS-0071
finding_revision: 1
fictional: true
groups:
  - name: Monitoring console
    risk: critical
    rationale: >-
      Anyone on the internet could administer the console and run queries on the production
      database through it.
    modifiers:
      - id: account-is-administrative
      - id: exposes-sensitive-data
    arrangement: single
    items:
      - type: component
        values: {name: Monitoring console, version: "11.2", location: https://metrics.example.com}
---

## Technical Details

The monitoring console component on `https://metrics.example.com` accepted the default credentials of the `admin` account. The password is published in the installation guide of the product.

The account allowed full administration, including queries on every connected data source. One of these was the production database. The component could be reached from the internet. Testing was limited to signing in and viewing the list of data sources.
