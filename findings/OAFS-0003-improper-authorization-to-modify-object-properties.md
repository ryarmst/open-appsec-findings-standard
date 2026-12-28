---
id: OAFS-0003
title: Improper Authorization to Modify Object Properties
kind: vulnerability
type: authorization
targets: [interaction, observation, shape]
status: draft
revision: 1
parent: OAFS-0001
concepts: [access-control-levels]
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message]
baseline_risk:
  rating: medium
  assumptions: >-
    An authenticated, non-administrative user can change properties that affect
    business data, but not privileges, ownership, or payments.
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
  owasp_top10_2025: [A01]
  owasp_api_top10_2023: [API3]
  wasms: bopla
references:
  - title: OWASP Mass Assignment Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html
  - title: "OWASP API3:2023 Broken Object Property Level Authorization"
    url: https://owasp.org/API-Security/editions/2023/en/0xa3-broken-object-property-level-authorization/
---

## Scope

**Includes:** changes to properties that the user may not control, on a record that the user may otherwise change. Mass assignment is a common cause.

**Excludes:**

- changes to records that belong to someone else; use Broken Object Level Authorization
- permitted properties that accept invalid values, such as a negative quantity
- unauthorized reading of properties; use Improper Authorization to Read Object Properties

## Summary

The application accepted changes to record properties that the user was not authorized to modify.

## Background

Many frameworks can copy the fields of a request directly into an object. This is convenient, but it lets the client decide which properties change. If the application does not restrict them, a user can add a property that the interface never offers. This cause is commonly called mass assignment.

The same result can occur without mass assignment when an operation is written to change a specific property but does not check whether the user may change it. Users may be able to bypass approval steps, alter values that the business relies on, or gain additional privileges.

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

Confirm that the change was stored and had an effect. A response that repeats a submitted value does not prove that the application saved it.

Restore the original value after testing where possible, and record any change that could not be reversed.
