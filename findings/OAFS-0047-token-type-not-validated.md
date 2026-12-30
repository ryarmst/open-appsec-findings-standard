---
id: OAFS-0047
title: Token Type Not Validated
kind: vulnerability
type: security-tokens
tags: [jwt]
targets: [authScheme, interaction]
status: draft
revision: 1
concepts: [security-tokens]
item_types: [security-token, http-endpoint, code-location]
baseline_risk:
  rating: medium
  assumptions: >-
    The exchange lets a user keep access for longer or reach more functions than intended,
    but does not skip an authentication factor.
modifiers:
  - id: skips-authentication-factor
    condition: The accepted token is issued before authentication is complete, or without authentication.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker can enter an account without providing every factor.
  - id: exposes-sensitive-data
  - id: affects-admin-users
mappings:
  cre: ["483-883"]
  cwe:
    none: >-
      No entry describes a genuine token that is accepted for another purpose. CWE-345
      covers data whose authenticity is not verified, and this token is authentic.
  asvs_5_0: ["9.2.2"]
  wstg_4_2: {none: No test covers the validation of signed tokens.}
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: JSON Web Token Best Current Practices (RFC 8725)
    url: https://www.rfc-editor.org/info/rfc8725/
---

## Scope

**Includes:** an application that accepts a genuine token for a purpose other than the one it was issued for. Examples are an ID token used as an access token, a refresh token used to call an API, and a token from an unfinished sign-in used as a session token.

**Excludes:**

- a token issued for another service; use Token Audience Not Validated
- an access token that is limited to certain actions, when those limits are not enforced; use Broken Function Level Authorization
- a second factor that is not enforced for any other reason; use Multi-Factor Authentication Not Enforced on Server

## Summary

The application accepted a security token that was issued for a different purpose.

## Background

Applications use several types of token, and each has its own purpose, lifetime, and level of trust. An access token permits calls to an API. An ID token tells a client who signed in. Other tokens confirm an email address, reset a password, or remember that a user still has to provide a second factor.

These tokens often share a format and a signing key, so a valid signature does not show the type. If the application does not check it, a token with few restrictions can replace one with many. An attacker may be able to skip a second factor, keep access after an access token has expired, or turn a link for a minor purpose into a full session.

## Technical Details

The `{{affected_endpoint}}` endpoint is meant to accept only `{{expected_type}}`. It also accepted `{{accepted_type}}`, which is issued for `{{intended_purpose}}`:

```json
{{token_claims}}
```

```http
{{request_and_response}}
```

This allowed a user to `{{effect}}`.

## Recommendation

State the type in every token, and check it wherever a token is received. Refuse tokens with a missing or unexpected type. For JSON Web Tokens (JWT), the `typ` header field or a separate claim can hold this value.

Use a separate signing key or audience for each type where possible, so that a missed check does not lead to acceptance. Keep tokens for unfinished sign-ins distinct from session tokens.

## Reporting Guidance

Describe what the exchange of tokens made possible. Acceptance alone may have little effect if both types grant the same access.

List the types of token that the application issues and the endpoints where each was tried. This shows the client what was covered.
