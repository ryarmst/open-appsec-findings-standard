---
id: OAFS-0009
title: Improper Authorization
kind: vulnerability
type: authorization
targets: [application, interface, interaction]
status: draft
revision: 1
concepts: [access-control-levels]
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message, ui-function]
baseline_risk:
  rating: high
  assumptions: >-
    An authenticated, non-administrative user can reach functions or data intended for
    other users across a substantial part of the application.
modifiers:
  - id: reachable-without-authentication
  - id: exposes-sensitive-data
  - id: allows-modification
  - id: crosses-tenant-boundary
  - id: failure-is-contained
    condition: The failure affects only a small, low-value part of the application.
    direction: lowers
    affects: [impact]
    strength: major
    reason: Little can be gained beyond what users may already do.
mappings:
  cre: ["724-770"]
  cwe:
    none: >-
      The matching entry, CWE-285, is one that MITRE discourages for mapping. Its more
      specific entries separate missing checks (CWE-862) from incorrect ones (CWE-863),
      and this finding covers both.
  asvs_5_0: ["8.2.1", "8.2.2", "8.2.3"]
  owasp_top10_2025: [A01]
references:
  - title: OWASP Authorization Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html
---

## Scope

**Includes:** authorization that is missing or incorrect in a systemic way. Examples are an interface that checks only whether a user is signed in, and one cause that affects functions, records, and properties together.

**Excludes:**

- a failure at one level only; use Broken Function Level Authorization, Broken Object Level Authorization, or Broken Object Property Level Authorization
- failure to establish who the user is (authentication)
- excess privileges held by software; use Overprivileged Database Principal for databases

## Summary

The application did not consistently check whether users were authorized to use the functions and data they requested.

## Background

Authorization determines what a user may do after signing in. An application needs to decide this for the function requested, for the record involved, and for the properties of that record. Improper authorization at several of these levels usually points to a shared cause, such as no central enforcement or reliance on the interface to hide restricted features.

Users who send requests directly can then act outside their role. Depending on what is exposed, they may read or change other users' information, perform administrative actions, or take control of the application. Correcting individual endpoints rarely resolves a systemic failure, because new endpoints inherit the same weakness.

## Technical Details

Authorization was not enforced consistently in `{{component}}`. A user with the `{{role}}` role was able to:

- use functions intended for other roles, such as `{{function_example}}`
- act on records that belonged to other users, such as `{{object_example}}`
- read or change restricted properties, such as `{{property_example}}`

Of `{{number_tested}}` operations tested, `{{number_affected}}` lacked correct authorization. The following request and response show one case:

```http
{{request_and_response}}
```

The shared cause appeared to be `{{suspected_cause}}`.

## Recommendation

Enforce authorization on the server for every request through a shared mechanism that denies access by default. The mechanism must check the function, the record, and the properties involved.

Define which roles and relationships permit each operation, and require new operations to declare their rule before they can be used. Add automated tests that repeat each operation as users who should be refused.

## Reporting Guidance

Use this finding only when the failure is systemic or spans several levels. Otherwise, use the specific finding, which gives the reader a more precise fix.

For the same evidence, report either this finding or a finding below it, never both.
