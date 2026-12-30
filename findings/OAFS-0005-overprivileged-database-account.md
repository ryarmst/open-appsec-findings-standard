---
id: OAFS-0005
title: Overprivileged Database Account
kind: exposure
type: isolation
targets: [technology, application]
status: draft
revision: 1
item_types: [system-identity]
baseline_risk:
  rating: medium
  assumptions: >-
    An application account can change or delete any object in its own database, and
    no way to misuse the account has been confirmed.
modifiers:
  - id: exposes-sensitive-data
  - id: internal-network-only
    note: Applies to direct use of the credentials. It does not reduce misuse through the application.
  - id: injection-reaches-account
    condition: A confirmed injection issue allows queries to run as this account.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: An attacker can use the excess privileges now.
  - id: controls-database-server
    condition: The account can administer the server, run operating system commands, or reach other applications' databases.
    direction: raises
    affects: [impact]
    strength: major
    reason: Misuse affects more than the application's own data.
  - id: excess-is-minor
    condition: The excess privileges only allow reading data that is not sensitive.
    direction: lowers
    affects: [impact]
    strength: major
    reason: The extra access adds little to what an attacker could already do.
mappings:
  cre: ["368-633"]
  cwe:
    id: 250
    fit: broader
    note: Covers any operation that runs with unnecessary privileges, not only database access.
  asvs_5_0: ["13.2.2"]
  wstg_4_2: {none: No test covers the privileges of a database account.}
  owasp_top10_2025: [A01]
references:
  - title: OWASP Database Security Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html
---

## Scope

**Includes:** a database user, role, or service identity that holds more privileges than its purpose requires.

**Excludes:**

- application users who can perform actions they should not; use Broken Function Level Authorization
- shared, default, or weak database credentials
- excess privileges in the operating system or cloud platform

## Summary

A database account held more privileges than its purpose required, which increased the harm that could result from its misuse.

## Background

An application connects to its database through an account, which may be a login, a role, or a service identity, and which has a set of privileges. Most applications need only to read and change rows in their own tables. Accounts often hold more than this because broad privileges make setup easier or because the same account also performs maintenance.

Excess privileges are not exploitable by themselves. They determine how much harm follows when something else fails, such as an injection flaw, a leaked credential, or a compromised server. A limited account can contain such an incident. An overprivileged one may allow an attacker to alter the database structure, reach other databases, or take control of the server.

## Technical Details

The `{{account_name}}` account is used by `{{component}}` to `{{purpose}}`. Review of `{{evidence_source}}` showed that it held the following privileges:

```text
{{privileges_held}}
```

Based on its purpose, the account needed only `{{privileges_needed}}`.

## Recommendation

Grant the account only the privileges that its purpose requires. Remove administrative roles, ownership of database objects, and access to unrelated databases.

Use a separate account for schema changes and maintenance, and make its credentials available only while that work runs. Where components have different needs, such as reporting and order processing, give each its own account.

Test the reduced privileges outside production before applying them.

## Reporting Guidance

Establish the purpose of the account before stating what it needs. Mark any assumption for the client to confirm.

When an injection finding affects the same account, reference it in both findings. Avoid counting the same impact fully in both ratings.
