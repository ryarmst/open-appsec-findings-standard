---
id: OAFS-0001
title: Broken Object Property Level Authorization
aliases: [BOPLA]
kind: vulnerability
type: authorization
targets: [interaction, observation, shape]
status: draft
revision: 1
parent: OAFS-0009
concepts: [access-control-levels]
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message]
baseline_risk:
  rating: medium
  assumptions: >-
    An authenticated, non-administrative user can read or change properties that
    matter to the business, but cannot gain privileges or reach highly sensitive data.
modifiers:
  - id: exposes-sensitive-data
  - id: reachable-without-authentication
  - id: crosses-tenant-boundary
  - id: requires-admin-privileges
    note: Matters less when an administrator of one tenant can affect other tenants.
  - id: changes-privileges-or-ownership
    condition: A property that controls a role, permission, or record owner can be changed.
    direction: raises
    affects: [impact]
    strength: major
    reason: The user can gain access well beyond the affected record.
mappings:
  cre: ["801-310"]
  cwe:
    id: 863
    fit: broader
    note: Covers incorrect authorization at every level, not only for properties.
  asvs_5_0: ["8.2.3"]
  owasp_top10_2025: [A01]
  owasp_api_top10_2023: [API3]
  wasms: bopla
references:
  - title: "OWASP API3:2023 Broken Object Property Level Authorization"
    url: https://owasp.org/API-Security/editions/2023/en/0xa3-broken-object-property-level-authorization/
---

## Scope

**Includes:** a user who may access a record but can read or change properties of it that they should not. Use this finding when both problems share a cause or are best reported together.

**Excludes:**

- access to records that belong to someone else; use Broken Object Level Authorization
- access to an action the user should not have; use Broken Function Level Authorization
- cases where only reading or only modification is affected; use the matching child finding

## Summary

The application did not check whether users were authorized to read or change individual properties of the records they could access.

## Background

A record often contains properties with different access rules. A customer may be allowed to change a delivery address on an order, for example, but not its price. Broken object property level authorization occurs when the application checks access to the record and does not check access to each property.

The problem has two forms. An application can return properties that the user should not see, or accept changes to properties that the user should not control. Both often result from passing whole objects between the client and the data store. Depending on the properties involved, users can obtain confidential information, bypass business rules, or gain additional privileges.

## Technical Details

The application did not enforce authorization for individual properties of the `{{object_name}}` object. A user with the `{{role}}` role was able to:

- read the `{{readable_properties}}` properties through `{{read_endpoint}}`
- change the `{{writable_properties}}` properties through `{{write_endpoint}}`

The following request and response show the behavior:

```http
{{request_and_response}}
```

## Recommendation

Enforce authorization on the server for each property that a user can read or change. Define the permitted properties for each role and operation, and deny all others by default.

Return only the permitted properties, and copy only the permitted properties from a request into stored objects. Do not rely on the client to hide or omit properties.

## Reporting Guidance

Report this finding, its parent, or its child findings for the same evidence, never more than one. Prefer the child findings when different teams or fixes are involved.

Confirm with the client which properties are restricted. A property that looks internal may be intentionally visible.
