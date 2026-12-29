---
id: OAFS-0108
title: Missing Rate Limiting
aliases: [Unrestricted Resource Consumption]
kind: missing-defense
type: resource-limits
targets: [interface, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0069
    reason: Both concern a missing limit on repeated requests. The difference is whether the function checks a password.
item_types: [http-endpoint, graphql-operation, soap-operation, ui-function, websocket-message]
baseline_risk:
  rating: low
  assumptions: >-
    An attacker needs an account. Repeated requests cause some load or unwanted records,
    but no direct cost and no failure.
modifiers:
  - id: each-request-has-a-cost
    condition: Each request causes a direct cost or sends a message to another person.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker can cause high costs or flood people with messages.
  - id: others-lose-access
    condition: A number of requests that one client can send makes the application slow or unavailable for others.
    direction: raises
    affects: [impact]
    strength: major
    reason: One client can stop others from using the application.
  - id: reachable-without-authentication
suggested_by:
  - all:
      repeated-requests: [no-limit-seen, limit-can-be-avoided]
    confirm: Repeated use of the function can cause harm or cost.
mappings:
  cre: ["630-573"]
  cwe:
    id: 799
    fit: broader
    note: Also covers limits against guessing a password or code.
  asvs_5_0: ["2.4.1"]
  owasp_top10_2025: [A06]
  owasp_api_top10_2023: [API4]
  wasms: rate-limiting
references:
  - title: OWASP Denial of Service Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Denial_of_Service_Cheat_Sheet.html
  - title: OWASP API4 2023, Unrestricted Resource Consumption
    url: https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/
---

## Scope

**Includes:** a function that one client can use any number of times in a short period, although this can cause harm or cost. Examples are functions that send messages, search or export data, create records, or call a paid service. This also covers a limit that is easy to avoid, for example by changing a header.

**Excludes:**

- attempts to guess a password; use Missing Protection Against Password Guessing
- attempts to guess a one-time code; use One-Time Code Attempts Not Limited
- a limit that belongs to a business rule, such as one voucher for each customer; use Business Limits Not Enforced
- a single request that causes unlimited work
- attacks from many sources that fill the network connection

## Summary

The application did not limit how often a client could use a function.

## Background

Each request uses resources, such as processing time, storage, or a service that charges for each use. People use a function only at a certain speed, but a script can send thousands of requests in a minute.

Without a limit, one client can slow down the application for everyone, cause high costs, or fill the database with useless records. A function that sends messages can be used to flood another person. Many requests also make other attacks practical, such as collecting a complete data set or trying a long list of identifiers.

A rate limit restricts the number of requests for each client in a period. It also gives the organization time to notice misuse.

## Technical Details

The function `{{affected_endpoint}}` accepted `{{number_of_requests}}` requests in `{{period}}` from one client. All of them were processed, and no response showed a limit:

```http
{{example_request_and_last_response}}
```

Repeated use had the following effect: `{{effect}}`. The test was stopped after this number, so a higher limit may exist.

## Recommendation

Limit how often a client can use each function. Choose the limit by what normal use needs and by what a request costs. Functions that send messages or call paid services need a much lower limit than ordinary pages.

Count by account for signed-in users, and also by source address for others. Do not take the source address from a header that the client can set. Add a total limit for expensive functions, so that many accounts together cannot exceed it.

Refuse further requests with status code 429, and state in the `Retry-After` header when the client may continue. Record when limits are reached.

## Reporting Guidance

Agree the number and speed of requests with the client before the test. Use your own address or number for functions that send messages.

State the number and the period, and not only that a limit is missing. Report the functions with the most important effect, and do not list every endpoint.
