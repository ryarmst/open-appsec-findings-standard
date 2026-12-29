---
id: OAFS-0057
title: NoSQL Injection
kind: vulnerability
type: injection
targets: [interaction]
status: draft
revision: 1
related:
  - id: OAFS-0004
    reason: Both let input change a database query. The difference is the kind of database and its query language.
item_types: [http-endpoint, graphql-operation, websocket-message, code-location]
baseline_risk:
  rating: high
  assumptions: >-
    An authenticated, non-administrative user can read data that they should not see.
modifiers:
  - id: reachable-without-authentication
  - id: exposes-sensitive-data
  - id: allows-modification
  - id: crosses-tenant-boundary
  - id: requires-admin-privileges
  - id: query-effect-is-narrow
    condition: The changed query can return only data that the user may already see.
    direction: lowers
    affects: [impact]
    strength: major
    reason: Injection gives the user little that they do not already have.
mappings:
  cre: ["732-873"]
  cwe:
    id: 943
    fit: broader
    note: Covers injection into every query language, including SQL.
  asvs_5_0: ["1.2.4"]
  owasp_top10_2025: [A05]
  wasms: injection
references:
  - title: OWASP NoSQL Security Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/NoSQL_Security_Cheat_Sheet.html
  - title: OWASP Injection Prevention Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html
---

## Scope

**Includes:** untrusted input that changes the structure or operators of a query to a database that does not use SQL, such as a document, key-value, graph, or search database. The input can add an operator, change the text of a query, or run in a script that the database evaluates.

**Excludes:**

- relational databases; use SQL Injection
- a query that the user cannot change, but that returns records of others; use Broken Object Level Authorization

## Summary

The application included untrusted input in a database query in a way that allowed the input to change the query.

## Background

Many databases use query formats other than SQL. A query may be a structured object, a text in the database's own language, or a script. In each case, the application must keep values separate from the parts that give the query its meaning.

Injection occurs when untrusted input can supply those other parts. For example, an application expects a text value but passes on whatever the request contains. If the request contains an object with a comparison operator, the database may compare instead of looking for the exact value. Input that is added to the text of a query can change it in the same way as with SQL.

An attacker may be able to read or change data, avoid a check that depends on the query, or slow down the database. Some databases can also run script as part of a query, which may allow more.

## Technical Details

The `{{parameter}}` parameter of `{{affected_endpoint}}` was included in a `{{database_product}}` query. The following request changed the `{{operator_or_structure}}` of the query:

```http
{{request}}
```

The response showed that the database processed the changed query:

```http
{{response}}
```

Testing was limited to `{{extent_of_testing}}`.

## Recommendation

Pass untrusted input to the database only as values. Use the query functions of the database driver, and use parameters where the query language supports them. Do not build queries by joining text.

Check the type of each value before using it. If a text value is expected, refuse objects and lists. Validate request bodies against a schema that does not allow unknown properties.

Choose operators and field names from a fixed list in server code. Disable script execution in the database if the application does not need it, and restrict the privileges of the database account.

## Reporting Guidance

Show that the result changed because of the injected operator or syntax, for example by comparing two requests that differ only in that part. An error message alone does not prove injection.

Take care with operators that match many records. In a request that changes data, they can affect records of other users.
