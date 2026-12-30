---
id: OAFS-0046
title: Token Audience Not Validated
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
    All services that share the issuer belong to the same organization. An attacker must
    compromise one of them to obtain the tokens of other users.
modifiers:
  - id: others-can-register-applications
    condition: Outside parties or many teams can register applications with the same issuer.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: More people can receive tokens of other users without attacking anything.
  - id: exposes-sensitive-data
  - id: affects-admin-users
  - id: crosses-tenant-boundary
mappings:
  cre: ["483-883"]
  cwe:
    none: >-
      No entry describes a genuine token that is accepted outside its audience. CWE-345
      covers data whose authenticity is not verified, and this token is authentic.
  asvs_5_0: ["9.2.3", "10.3.1"]
  wstg_4_2: {none: No test covers the validation of signed tokens.}
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: JSON Web Token Best Current Practices (RFC 8725)
    url: https://www.rfc-editor.org/info/rfc8725/
  - title: OWASP OAuth 2.0 Protocol Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html
---

## Scope

**Includes:** an application that accepts a valid token that was issued for another application, service, or tenant. This includes tokens that do not state an audience, if the same issuer serves several applications.

**Excludes:**

- a token meant for this application but for another purpose; use Token Type Not Validated
- a token from an issuer that the application should not trust; use Token Verified with Untrusted Key
- a token whose audience is correct but which grants too much

## Summary

The application accepted security tokens that were issued for a different service.

## Background

One sign-in service often issues tokens for many applications. The audience states which of them a token is for. In a JSON Web Token (JWT), the `aud` claim holds this value. The signature is valid for all of them, so it does not show whether the token was meant for the application that receives it.

If the application does not check the audience, a token issued for one service can be used at another. The operator of a less trusted application, or an attacker who has compromised it, can then use the tokens of its users to act as them elsewhere. A user may also be able to use their own token for a service that they were not meant to reach.

## Technical Details

The `{{accepting_service}}` service accepted a token that was issued for `{{intended_audience}}`:

```json
{{token_claims}}
```

The token was obtained by `{{how_token_was_obtained}}`.

```http
{{request_and_response}}
```

## Recommendation

Check that the audience of every token names the service that receives it, and refuse the token otherwise. Compare the complete value with the one set in the configuration of the service.

Make sure that the issuer includes an audience in every token and uses a separate value for each service. If tokens cannot carry an audience, ask the issuer about the token through its introspection endpoint, and check the same information there.

## Reporting Guidance

Explain who can obtain a token for the other service, because this decides the risk. It is highest if outside parties can register applications with the same issuer.

Confirm that the services are meant to be separate. Some applications share an audience by design.
