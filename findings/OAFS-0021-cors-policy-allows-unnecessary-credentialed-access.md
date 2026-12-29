---
id: OAFS-0021
title: CORS Policy Allows Unnecessary Credentialed Access
kind: exposure
type: cross-application-attacks
tags: [cors]
protocols: [document, rest, graphql, soap]
targets: [targetScope, interface, interaction]
status: draft
revision: 1
parent: OAFS-0014
concepts: [cors]
item_types: [http-endpoint, graphql-operation, soap-operation, host-or-service]
baseline_risk:
  rating: low
  assumptions: >-
    The origin check appears sound, so no untrusted origin is known to benefit. The
    responses contain data that is specific to the signed-in user.
modifiers:
  - id: exposes-sensitive-data
  - id: affects-admin-users
  - id: public-data-only
suggested_by:
  - all:
      cors-credentials: [sent-without-effect]
    confirm: The header is sent together with a wildcard origin.
  - result: review
    all:
      cors-credentials: [allowed]
    confirm: No trusted origin needs to send credentials to the affected responses.
mappings:
  cre: ["316-272"]
  cwe:
    none: >-
      The closest entry, CWE-942, covers only policies that trust the wrong domains.
  owasp_top10_2025: [A02]
  owasp_api_top10_2023: [API8]
  wasms: cors
references:
  - title: OWASP CORS Security Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/CORS_Security_Cheat_Sheet.html
  - title: Cross-Origin Resource Sharing (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS
---

## Scope

**Includes:** responses with `Access-Control-Allow-Credentials: true` where no trusted origin needs to send cookies or other credentials. This includes the header sent together with a wildcard origin, where browsers ignore it.

**Excludes:**

- credentials that a trusted origin needs and that are limited to the endpoints it uses
- the origin check itself; use the CORS finding that describes its fault

## Summary

The application allowed trusted origins to read responses for signed-in users, although none of them needed this.

## Background

Cross-Origin Resource Sharing (CORS) lets an application choose which other origins may read its responses. A separate header, `Access-Control-Allow-Credentials`, decides whether this includes responses to requests that carry cookies or other credentials.

The header separates reading public responses from reading a signed-in user's data. If it is set without need, any fault in the origin check becomes much more serious, as does the compromise of a trusted origin. Such faults can exist without being known.

## Technical Details

The `{{affected_endpoint}}` endpoint returned `Access-Control-Allow-Credentials: true`:

```http
{{request_and_response}}
```

The trusted origins were `{{trusted_origins}}`. None of them needed credentials because `{{reason}}`.

## Recommendation

Remove `Access-Control-Allow-Credentials` from every response that a trusted origin does not need to read on behalf of a signed-in user.

Where credentials are needed, set the header only on those endpoints and only for the origins that use them. Do not set it as a default for the whole application.

## Reporting Guidance

Ask the client which origins depend on credentials. The header alone does not show whether it is needed.

If untrusted origins can also pass the origin check, that finding carries the risk of credentials. Report this finding as well if credentials are not needed, because correcting the origin check would leave them in place. Do not raise its risk for the same reason.
