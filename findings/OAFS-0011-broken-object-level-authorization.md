---
id: OAFS-0011
title: Broken Object Level Authorization
aliases: [BOLA, IDOR, Insecure Direct Object Reference]
kind: vulnerability
type: authorization
targets: [interaction, observation]
status: draft
revision: 1
related:
  - id: OAFS-0010
    reason: Both are missing or incorrect access checks. One concerns the function and the other the record.
concepts: [access-control-levels]
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message]
baseline_risk:
  rating: high
  assumptions: >-
    An authenticated, non-administrative user can read other users' personal or business
    records and can obtain or guess the identifiers needed.
modifiers:
  - id: reachable-without-authentication
  - id: exposes-sensitive-data
  - id: allows-modification
  - id: crosses-tenant-boundary
  - id: identifiers-are-hard-to-obtain
    condition: The identifiers are long random values and the application does not reveal those of other users.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: An attacker must first obtain an identifier from another source.
suggested_by:
  - all: {other-users-object-response: [access-allowed]}
    confirm: The record is not meant to be public or shared with the user who sent the request.
mappings:
  cre: ["304-667"]
  cwe: {id: 639, fit: exact}
  asvs_5_0: ["8.2.2"]
  owasp_top10_2025: [A01]
  owasp_api_top10_2023: [API1]
  wasms: idor
references:
  - title: OWASP Insecure Direct Object Reference Prevention Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html
  - title: "OWASP API1:2023 Broken Object Level Authorization"
    url: https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization/
---

## Scope

**Includes:** reading, changing, deleting, or otherwise acting on a record that the user has no right to access. The record is usually selected by an identifier in the request.

**Excludes:**

- actions that the user's role does not permit at all; use Broken Function Level Authorization
- restricted properties of a record that the user may access; use Improper Authorization to Read Object Properties or Improper Authorization to Modify Object Properties
- records that are intentionally public or shared

## Summary

The application allowed users to access records that they were not authorized to access.

## Background

Applications commonly identify a record by a value in the request, such as an order number. Broken object level authorization occurs when the application uses that value to find the record and does not check whether the user has a right to it. The flaw is also known as insecure direct object reference.

An attacker can replace the identifier with that of another record. Sequential identifiers make this easy to repeat across a whole collection. Random identifiers make guessing harder, but they often appear in links, logs, and other responses, so they do not replace an authorization check. Users may be able to read, change, or delete information that belongs to others or is restricted for another reason.

## Technical Details

The application did not check whether the user was authorized to access the `{{object_name}}` object identified by the `{{parameter}}` parameter of `{{affected_endpoint}}`.

Two accounts were used. `{{first_account}}` requested a record that belonged to `{{second_account}}`:

```http
{{request}}
```

The application returned or changed the other account's record:

```http
{{response}}
```

Identifiers were `{{identifier_format}}`.

## Recommendation

Check on the server that the user has a right to the specific record before performing any operation on it. Base the check on the identity that the server has established and the stored relationship to the record, not on values supplied in the request.

Where possible, include the user or tenant in the database query so that other users' records are never retrieved. Apply the same check to nested records, bulk operations, exports, and files.

## Reporting Guidance

Use two accounts that you control, so that testing does not expose real users' data. State which account owned the record.

A read and a change to the same kind of record usually share a fix. Report them together, and place them in separate risk groups if their impact differs.
