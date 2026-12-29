---
id: OAFS-0004
title: SQL Injection
aliases: [SQLi]
kind: vulnerability
type: injection
targets: [interaction]
status: draft
revision: 1
related:
  - id: OAFS-0005
    reason: Database privileges decide how much harm injection can cause.
item_types: [http-endpoint, graphql-operation, code-location]
baseline_risk:
  rating: high
  assumptions: >-
    An authenticated, non-administrative user can read data from the application's
    database that they should not see.
modifiers:
  - id: reachable-without-authentication
  - id: exposes-sensitive-data
  - id: crosses-tenant-boundary
  - id: requires-admin-privileges
  - id: database-runs-commands
    condition: The database account can run operating system commands or write files on the host.
    direction: raises
    affects: [impact]
    strength: major
    reason: Injection can lead to control of the database host.
  - id: database-access-is-narrow
    condition: The database account can read only data that the user may already see.
    direction: lowers
    affects: [impact]
    strength: major
    reason: Injection gives the user little that they do not already have.
mappings:
  cre: ["732-873"]
  cwe: {id: 89, fit: exact}
  asvs_5_0: ["1.2.4"]
  owasp_top10_2025: [A05]
  wasms: injection
references:
  - title: OWASP SQL Injection Prevention Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
  - title: OWASP Query Parameterization Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html
---

## Scope

**Includes:** untrusted input that changes the structure of a SQL query, including through an object-relational mapper, a stored procedure, or a value stored earlier.

**Excludes:**

- databases that do not use SQL, such as document databases; use NoSQL Injection
- database error messages shown to users when no injection is possible
- excess database privileges; use Overprivileged Database Account

## Summary

The application included untrusted input in a database query in a way that allowed the input to change the query.

## Background

Applications use Structured Query Language (SQL) to read and change data in relational databases. SQL injection occurs when an application builds a query by combining SQL text with untrusted input. The database cannot tell which parts the developer wrote, so input that contains SQL syntax becomes part of the command.

An attacker can use this to change the meaning of the query. The effect depends on the query, the database, and the privileges of the account that runs it. Possible results include reading or changing data, bypassing sign-in or authorization checks, and disrupting the application. Some database configurations also allow commands to run on the host.

## Technical Details

The `{{parameter}}` parameter of `{{affected_endpoint}}` was included in a SQL query without parameterization. The following request changed the structure of the query:

```http
{{request}}
```

The response showed that the database processed the injected syntax:

```http
{{response}}
```

The query ran as the `{{database_account}}` database account. Testing was limited to `{{extent_of_testing}}`.

## Recommendation

Use parameterized queries for all database access that involves variable data. The query text must be fixed, with values passed separately so that the database never treats them as SQL.

Parameters cannot represent table names, column names, or sort direction. Where these must vary, choose them from a fixed list in server code. Review raw query features in object-relational mappers and dynamic SQL in stored procedures, because both can reintroduce the problem.

Input validation and restricted database privileges are useful additional layers, but they do not replace parameterization.

## Reporting Guidance

Demonstrate the issue with the least intrusive evidence that proves it, such as a database version or a conditional response. Do not extract more data than the engagement requires.

If a boolean or time-based test is the only evidence, repeat it to rule out normal variation.

Report the privileges of the database account separately if they exceed what the application needs.
