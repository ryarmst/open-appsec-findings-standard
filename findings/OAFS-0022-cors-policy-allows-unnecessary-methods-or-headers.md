---
id: OAFS-0022
title: CORS Policy Allows Unnecessary Methods or Headers
kind: exposure
type: browser-protections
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
    The origin check appears sound, so no untrusted website is known to benefit. At least
    one unneeded setting has an effect: a method that changes data, a request header that
    the application treats specially, or a response header with information that is not
    public.
modifiers:
  - id: cors-origin-bypass-confirmed
  - id: header-is-a-defense
    condition: >-
      The application relies on the presence of an allowed request header to refuse
      forged requests.
    direction: raises
    affects: [impact]
    strength: major
    reason: Allowing the header lets other origins pass that defense.
  - id: exposes-sensitive-data
  - id: affects-admin-users
  - id: cors-credentials-not-allowed
suggested_by:
  - all:
      cors-allowed-methods: [wildcard, reflects-request]
    confirm: Trusted origins do not need every method that the application supports.
  - all:
      cors-allowed-headers: [wildcard, reflects-request]
    confirm: Trusted origins do not need every request header that the application uses.
  - all:
      cors-exposed-headers: [wildcard]
    confirm: Trusted origins do not need every response header.
  - result: review
    all:
      cors-allowed-methods: [fixed-list]
    confirm: >-
      At least one listed method, other than GET, HEAD, and POST, is not needed by any
      trusted origin.
  - result: review
    all:
      cors-allowed-headers: [fixed-list]
    confirm: At least one listed request header is not needed by any trusted origin.
  - result: review
    all:
      cors-exposed-headers: [fixed-list]
    confirm: At least one listed response header is not needed by any trusted origin.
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

**Includes:** a policy that gives other origins more than they need in any of these settings, including through a wildcard or by repeating what the browser asks for:

- methods, such as `PUT`, `PATCH`, or `DELETE`
- request headers that scripts may send
- response headers that scripts may read

**Excludes:**

- the methods `GET`, `HEAD`, and `POST`, and simple headers such as `Accept` and `Content-Type`, which browsers allow for other origins without being told
- unnecessary credentials; use CORS Policy Allows Unnecessary Credentials
- missing authorization, methods the server should not accept from anyone, and trust in a header that should be verified
- sensitive information in headers that should not be sent to any client

## Summary

The application's cross-origin policy allowed methods or headers that no other website needed.

## Background

Before a script sends certain requests to another origin, the browser asks the application for permission. This is a Cross-Origin Resource Sharing (CORS) preflight request. The answer lists the methods and request headers that are allowed, and the browser sends the real request only if they cover it. A separate setting lists the response headers that the script may read.

These settings limit what another website can do. A method such as `DELETE` can change data. A request header may carry an access token, change the request method, or show that a request came from the application's own pages. A response header may contain a token or an internal identifier. If the origin check can be bypassed or a trusted website is compromised, everything the policy allows may become available to an attacker.

## Technical Details

The policy of `{{affected_endpoint}}` allowed more than trusted origins needed:

| Setting | Allowed | Needed |
| --- | --- | --- |
| Methods | `{{allowed_methods}}` | `{{needed_methods}}` |
| Request headers | `{{allowed_request_headers}}` | `{{needed_request_headers}}` |
| Exposed response headers | `{{exposed_response_headers}}` | `{{needed_response_headers}}` |

```http
{{preflight_request_and_response}}
```

```http
{{actual_response}}
```

`{{excess_setting}}` mattered because `{{reason}}`.

## Recommendation

List only the methods and headers that trusted origins use on each endpoint. Do not use a wildcard, and do not copy the requested method or headers into the response.

Remove the CORS headers from endpoints that no other origin uses. Continue to check authorization for every request, because CORS applies only to browsers. Do not treat the presence of a custom header as the only defense against forged requests if the policy allows other origins to send it.

Do not send tokens or internal details in response headers unless a client needs them.

## Reporting Guidance

Report one finding that lists every excessive setting. Delete the table rows that do not apply. Use separate risk groups when one setting is clearly more serious than the others.

Look for headers that change how the application works, such as `X-HTTP-Method-Override`. They matter more than a long list of ordinary ones.

Browsers treat a wildcard as a literal name when a request carries credentials, so it has less effect there. The Fetch standard also says that a wildcard does not cover the `Authorization` request header, which must be listed by name. Not every browser enforces this, so do not rely on it.

If untrusted origins can pass the origin check, describe the combined effect in that finding and refer to it here.
