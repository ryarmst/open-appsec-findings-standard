---
id: OAFS-0003
title: Improper Authorization to Modify Object Properties
aliases: ["BOPLA: Modify"]
kind: vulnerability
type: authorization
targets: [interaction, observation, shape]
status: draft
revision: 1
concepts: [access-control-levels]
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message]
baseline_risk:
  rating: medium
  assumptions: >-
    An authenticated, non-administrative user can change properties that affect business
    data, but not privileges, ownership, or payments.
modifiers:
  - id: reachable-without-authentication
  - id: crosses-tenant-boundary
  - id: requires-admin-privileges
    note: Matters less when an administrator of one tenant can change data in other tenants.
  - id: grants-privileges-or-money
    condition: The property controls a role, permission, record owner, price, or balance.
    direction: raises
    affects: [impact]
    strength: major
    reason: The user can gain access or cause direct financial loss.
  - id: change-is-reviewed
    condition: A person reviews the change before it takes effect.
    direction: lowers
    affects: [likelihood]
    strength: minor
    reason: The reviewer may notice and reject the change.
mappings:
  cre: ["042-550", "801-310"]
  cwe:
    id: 915
    fit: narrower
    note: Covers requests that set several properties at once. This finding also covers operations that set a single property.
  asvs_5_0: ["8.2.3", "15.3.3"]
  wstg_4_2: [WSTG-ATHZ-03]
  owasp_top10_2025: [A01]
  owasp_api_top10_2023: [API3]
  wasms: bopla
references:
  - title: OWASP Mass Assignment Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html
  - title: "OWASP API3:2023 Broken Object Property Level Authorization"
    url: https://api-security.owasp.org/editions/2023/en/0xa3-broken-object-property-level-authorization/
---

## Scope

**Includes:** changes to properties that the user may not control, on a record that the user may otherwise change. Mass assignment is one possible mechanism.

**Excludes:**

- changes to records that belong to someone else; use Broken Object Level Authorization
- permitted properties that accept invalid values, such as a negative quantity; use Business Limits Not Enforced
- values that the server should determine itself and no user should send, such as a price; use Client-Supplied Value Trusted for Business Decision
- unauthorized reading of properties; use Improper Authorization to Read Object Properties

## Summary

The application accepted changes to record properties that the user was not authorized to modify.

## Background

This is the modifying half of Broken Object Property Level Authorization (BOPLA). The user may change the record, but the application does not check whether they may change each property of it.

The missing check can take several forms. An operation may be written to change one specific property without checking who may use it. A framework may also copy every field of a request into an object, so that a user can add a property that the interface never offers. Users may be able to bypass approval steps, change controlled values such as prices, or gain additional privileges.

## Technical Details

A user with the `{{role}}` role was able to change the `{{properties}}` properties of the `{{object_name}}` object through `{{affected_endpoint}}`. The interface did not offer this change to the role.

The following request added or altered the property:

```http
{{modification_request}}
```

A later request confirmed that the application stored the new value:

```http
{{confirmation_request_and_response}}
```

## Recommendation

Accept changes only to the properties that the user is authorized to modify. Define an explicit list of permitted properties for each role and operation, and reject or ignore all others.

Where a framework copies request fields into objects, bind the request to a dedicated input type that contains only the permitted properties. Set values such as owner, role, status, and price in server code.

## Reporting Guidance

This issue is often reported as mass assignment. Use that term only when a framework copies request fields into an object automatically, a mechanism best known from Ruby on Rails and similar frameworks. The root cause is the missing authorization check, whichever way the property is set.

Confirm that the change was stored and had an effect. A response that repeats a submitted value does not prove that the application saved it.

Restore the original value after testing where possible, and record any change that could not be reversed.
