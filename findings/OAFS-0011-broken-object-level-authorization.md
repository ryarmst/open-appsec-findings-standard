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

**Includes:** reading, changing, deleting, or otherwise acting on a record, file, or other object that the user has no right to access. The object is usually selected by an identifier in the request.

**Excludes:**

- actions that the user's role does not permit at all; use Broken Function Level Authorization
- restricted properties of an object that the user may access; use Improper Authorization to Read Object Properties or Improper Authorization to Modify Object Properties
- objects that are intentionally public or shared

## Summary

The application allowed users to access records or other objects that they were not authorized to access.

## Background

Applications commonly identify an object, such as a record or a file, by a value in the request. Broken object level authorization occurs when the application uses that value to find the object and does not check whether the user has a right to it. The flaw is traditionally known as insecure direct object reference (IDOR).

An attacker may be able to replace the identifier with that of another object. Sequential identifiers make this easy to repeat across a whole collection. Random identifiers make guessing harder, but they often appear in links, logs, and other responses, so they do not replace an authorization check. Users may be able to read, change, or delete information that belongs to others or is restricted for another reason.

## Recommendation

For each record or other object, the application must validate that the requesting user has sufficient authorization before performing any operation on it. The check must use the identity that the server has established and the stored relationship to the object, not values supplied in the request.

Implement the check in one central authorization mechanism, with the features of the framework where they exist. Tie each object to the identifier of the user or tenant that owns it, and include that identifier in the database query, so that other users' objects are never retrieved. Apply the same check to nested objects, bulk operations, exports, and files.

Log every refused request with the user and the object. Create an alert when one user is refused many times, because this can show an attempt to find other users' objects.

## Reporting Guidance

**Evidence:** the account used, the account that owned the object, the request and response, and the format of the identifiers.

Use two accounts that you control, so that testing does not expose real users' data.

A read and a change to the same kind of object usually share a fix. Report them together, and place them in separate risk groups if their impact differs.
