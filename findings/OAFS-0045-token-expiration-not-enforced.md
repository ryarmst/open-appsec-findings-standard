---
id: OAFS-0045
title: Token Expiration Not Enforced
kind: vulnerability
type: security-tokens
tags: [jwt]
targets: [authScheme, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0038
    reason: A token is limited in time only if its lifetime is suitable and the server also enforces it.
concepts: [security-tokens]
item_types: [security-token, http-endpoint, code-location]
baseline_risk:
  rating: medium
  assumptions: >-
    An attacker must first obtain a token of an ordinary user, but can then use it without
    a time limit.
modifiers:
  - id: token-is-easily-disclosed
    condition: The token is stored or sent where others can read it, such as in URLs, logs, or a shared device.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: An attacker has a realistic way to obtain an old token.
  - id: affects-admin-users
  - id: exposes-sensitive-data
  - id: internal-network-only
mappings:
  cre: ["483-883"]
  cwe:
    id: 613
    fit: broader
    note: Covers every session that stays valid too long, including missing timeouts.
  asvs_5_0: ["9.2.1"]
  wstg_4_2: {none: No test covers the validation of signed tokens.}
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: JSON Web Token Best Current Practices (RFC 8725)
    url: https://www.rfc-editor.org/info/rfc8725/
---

## Scope

**Includes:** a security token that the application accepts outside the period of validity that the token or the issuer states. This covers a token that has expired and one that is not yet valid.

**Excludes:**

- a token that states an unsuitably long period; use Excessive Token Expiration Time
- a session that remains valid after sign-out; use Session Not Revoked on Sign-Out
- a difference of a few minutes that allows for clocks that are not synchronized

## Summary

The application accepted a security token after its expiration time.

## Background

A self-contained token usually states when it expires. In a JSON Web Token (JWT), the `exp` claim holds this time, and `nbf` can state when the token becomes valid. The information has no effect unless each application that accepts the token checks it.

If the check is missing, a token stays valid for as long as its signing key is in use. An attacker who finds an old token, for example in a log or a backup, can use it like a new one. The issuer and the user believe that the token has expired, so nobody has a reason to revoke it.

## Technical Details

The token stated that it expired at `{{expiration_time}}`. It was sent to `{{affected_endpoint}}` at `{{time_of_request}}`, and the application accepted it:

```http
{{request_and_response}}
```

The oldest token that was accepted had expired `{{longest_time_after_expiry}}` earlier.

## Recommendation

Check the period of validity each time a token is received, and refuse the token if it has expired or is not yet valid. Most libraries do this when they verify the token, unless the check is disabled or only the signature is verified.

Refuse tokens that have no expiration time. Allow no more than a few minutes for differences between clocks. Check every service that accepts the token, because each one must enforce the limit itself.

## Reporting Guidance

Compare the time in the token with the clock of the server, for example from the `Date` response header.

Test with a token that expired well before the request, to rule out a short tolerance or a cached result.
