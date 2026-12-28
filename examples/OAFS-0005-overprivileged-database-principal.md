---
finding: OAFS-0005
finding_revision: 1
fictional: true
groups:
  - name: Web application account
    risk: high
    rationale: >-
      The account could administer the whole database server, which also held the payroll
      database. No way to misuse the account was confirmed.
    modifiers:
      - id: controls-database-server
    arrangement: single
    items:
      - type: system-identity
        values:
          name: booking_web
          system: PostgreSQL server db-01.example.com
          privileges_held: SUPERUSER
          privileges_needed: SELECT, INSERT, UPDATE, and DELETE on the booking tables
  - name: Reporting account
    risk: low
    rationale: The unneeded access covered only public timetable data.
    modifiers:
      - id: excess-is-minor
    arrangement: single
    items:
      - type: system-identity
        values:
          name: booking_reports
          system: PostgreSQL server db-01.example.com
          privileges_held: SELECT on all booking and timetable tables
          privileges_needed: SELECT on the booking tables
---

## Technical Details

The `booking_web` principal is used by the booking website to read and update reservations. Review of the `pg_roles` catalog view showed that it held the following privileges:

```text
 rolname     | rolsuper | rolcreaterole | rolcreatedb
-------------+----------+---------------+-------------
 booking_web | t        | t             | t
```

Based on its purpose, the principal needed only `SELECT`, `INSERT`, `UPDATE`, and `DELETE` on the booking tables.

The `booking_reports` principal could also read timetable tables that its reports did not use.
