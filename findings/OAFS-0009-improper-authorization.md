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
  rating: medium
  assumptions: >-
    An authenticated, non-administrative user can use a permitted function outside its
    intended conditions and affect business data, but not privileges or payments.
modifiers:
  - id: reachable-without-authentication
  - id: exposes-sensitive-data
  - id: allows-modification
  - id: crosses-tenant-boundary
  - id: rule-protects-approval
    condition: The rule protects an approval, a separation of duties, or a payment.
    direction: raises
    affects: [impact]
    strength: major
    reason: One person can complete an action that the organization meant to control.
  - id: rule-has-little-effect
    condition: Acting outside the rule gives users nothing beyond what they may already do.
    direction: lowers
    affects: [impact]
    strength: major
    reason: The rule serves convenience and not protection.
mappings:
  cre: ["724-770"]
  cwe:
    none: >-
      The matching entry, CWE-285, is one that MITRE discourages for mapping. Its more
      specific entries separate missing checks (CWE-862) from incorrect ones (CWE-863),
      and this finding covers both.
  asvs_5_0: ["8.2.1", "8.2.2"]
  owasp_top10_2025: [A01]
references:
  - title: OWASP Authorization Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html
---

## Scope

**Includes:** an access rule that is missing or wrong in a way that no finding below this one describes. Examples are a rule that depends on the time, the user's location, the state of a record, or a relationship such as line manager.

**Excludes:**

- a function that the user's role should not reach; use Broken Function Level Authorization
- a record that the user should not reach; use Broken Object Level Authorization
- individual properties of a record; use Improper Authorization to Read Object Properties or Improper Authorization to Modify Object Properties
- failure to establish who the user is (authentication)
- excess privileges held by software; use Overprivileged Database Account for databases

## Summary

The application did not enforce a rule that limited when or how authorized users could act.

## Background

Authorization determines what a user may do, including a user who has not signed in. Most rules depend on the user's role, the record involved, or a property of that record. Some depend on circumstances instead. A payment may be changed only until it is approved, or staff records may be open only to the employee's current manager.

These rules are easy to miss because the user is otherwise allowed to use the function and reach the record. If the server does not enforce them, a user can act outside the permitted conditions. The effect depends on what the rule protected, such as approvals, separation of duties, or confidential information.

## Technical Details

The application limited `{{action}}` to cases where `{{condition}}`. The server did not enforce this limit in `{{affected_endpoint}}`.

A user with the `{{role}}` role sent the following request while the condition was not met:

```http
{{request_and_response}}
```

The application `{{observed_result}}`.

## Recommendation

Enforce every condition of an access rule on the server, at the moment the action is performed. Hiding or disabling the action in the interface is not enough.

Write down the conditions together with the roles they apply to, and check them in one shared place. Add automated tests that attempt each action when its condition is not met.

## Reporting Guidance

Use this finding only for a case that no specific finding describes. If several levels of authorization failed, report the specific finding for each, because their fixes differ.

Confirm the intended rule with the client, because it is often not visible in the application.
