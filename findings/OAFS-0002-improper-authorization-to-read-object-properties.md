---
id: OAFS-0002
title: Improper Authorization to Read Object Properties
aliases: [Excessive Data Exposure, "BOPLA: Read"]
kind: vulnerability
type: authorization
targets: [interaction, observation, shape]
status: draft
revision: 1
related:
  - id: OAFS-0003
    reason: Both concern properties of a record that the user may otherwise access. One covers reading and the other changing them.
  - id: OAFS-0011
    reason: Both concern access to stored data. The difference is whether the user may reach the record at all.
concepts: [access-control-levels]
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message]
baseline_risk:
  rating: medium
  assumptions: >-
    An authenticated, non-administrative user can read internal or personal data, but not
    credentials or regulated data.
modifiers:
  - id: exposes-sensitive-data
  - id: reachable-without-authentication
  - id: crosses-tenant-boundary
  - id: requires-admin-privileges
    note: Matters less when an administrator of one tenant can read data from other tenants.
  - id: properties-have-little-value
    condition: The exposed properties contain no personal, confidential, or security-related data, such as display settings.
    direction: lowers
    affects: [impact]
    strength: major
    reason: Reading the properties gives the user no additional capability.
mappings:
  cre: ["801-310"]
  cwe:
    id: 201
    fit: broader
    note: Covers any sensitive data sent to the wrong recipient, whether or not it is a property of a record.
  asvs_5_0: ["8.2.3", "15.3.1"]
  owasp_top10_2025: [A01]
  owasp_api_top10_2023: [API3]
  wasms: bopla
references:
  - title: "OWASP API3:2023 Broken Object Property Level Authorization"
    url: https://api-security.owasp.org/editions/2023/en/0xa3-broken-object-property-level-authorization/
---

## Scope

**Includes:** responses that contain properties the user is not authorized to read, even if the interface does not display them.

**Excludes:**

- access to whole records that belong to someone else; use Broken Object Level Authorization
- technical details in errors or headers, such as stack traces and version numbers
- unauthorized changes to properties; use Improper Authorization to Modify Object Properties

## Summary

The application returned record properties that the user was not authorized to read.

## Background

This is the reading half of Broken Object Property Level Authorization (BOPLA). The user may read the record, but not every property of it.

Applications often retrieve a complete record and send all of it to the client, leaving the interface to display only the relevant parts. The complete response is still sent to the user, whatever the interface displays.

Properties intended for staff or for internal processing can therefore reach users who should not have them. These may include personal information about other people, internal notes, or values used in business decisions. New properties added to the record later can be exposed in the same way .

## Technical Details

A user with the `{{role}}` role was able to read the `{{properties}}` properties of the `{{object_name}}` object through `{{affected_endpoint}}`. According to `{{source_of_access_rule}}`, this role should not have access to them.

The interface `{{did_or_did_not}}` display these properties. The following request and response show the behavior:

```http
{{request_and_response}}
```

## Recommendation

Return only the properties that the user is authorized to read. Build each response from an explicit list of permitted properties for the role and operation, and do not serialize the stored object directly.

Apply the same rules to every route that returns the object, including lists, searches, exports, and nested objects. Automated tests that compare each response with an approved schema help to detect properties added later.

## Reporting Guidance

Confirm the access rule before reporting. Useful evidence includes documentation, a role that sees fewer properties elsewhere in the application, or confirmation from the client.

If the same record is returned by many endpoints, list them all as affected items and group them by the sensitivity of the exposed properties.
