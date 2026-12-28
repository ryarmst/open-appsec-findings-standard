---
id: OAFS-0032
title: Session Not Revoked on Logout
kind: weakness
type: session-management
targets: [authScheme, interaction]
status: draft
revision: 1
item_types: [http-endpoint, graphql-operation, soap-operation]
baseline_risk:
  rating: low
  assumptions: >-
    An attacker must first obtain a session token, and no way to do so has been confirmed.
modifiers:
  - id: affects-admin-users
  - id: shared-devices-are-common
    condition: Users often sign in on shared or public computers.
    direction: raises
    affects: [likelihood]
    strength: minor
    reason: Other people are more likely to obtain a token that was left behind.
  - id: remaining-lifetime-is-long
    condition: The token stays valid for days or longer.
    direction: raises
    affects: [likelihood]
    strength: minor
    reason: An attacker has more time to obtain and use the token.
  - id: remaining-lifetime-is-short
    condition: The token expires within a few minutes and cannot be renewed.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: A copied token is of little use.
suggested_by:
  - all:
      logout-session-handling: [cleared-in-browser-only, unchanged]
    confirm: The same request fails without the session.
mappings:
  cre: ["457-165"]
  cwe:
    id: 613
    fit: broader
    note: Covers every session that stays valid too long, including missing timeouts.
  asvs_5_0: ["7.4.1"]
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: session-management
references:
  - title: OWASP Session Management Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
---

## Scope

**Includes:** a session that the server still accepts after the user signs out. This covers sessions stored on the server and self-contained tokens, such as a JSON Web Token (JWT).

**Excludes:**

- sessions that never expire when unused
- other sessions of the same user, which may continue by design
- sessions that continue after a password change or after the account is disabled
- private pages that remain visible in the browser after sign-out

## Summary

The application continued to accept a session after the user had signed out.

## Background

Users sign out to end access, for example on a shared computer or when they suspect misuse. Removing the session token from the browser is not enough, because a copy of the token still works. The server must stop accepting it.

If it does not, anyone who obtained the token can keep using the account until the token expires. The user has no way to stop this and believes that the session has ended. The problem is common with self-contained tokens, because the server checks only their signature and expiry time.

## Technical Details

The session token was still accepted after signing out through `{{logout_endpoint}}`.

A request to `{{test_endpoint}}` was sent before and after sign-out with the same token. Both requests succeeded:

```http
{{request_and_response_after_logout}}
```

The token remained valid for `{{remaining_lifetime}}`.

## Recommendation

Revoke the session on the server when the user signs out, and refuse every later request that uses it. For sessions stored on the server, delete the stored session.

For self-contained tokens, keep a list of revoked tokens until they expire, or store the time before which a user's tokens are no longer accepted. Give access tokens a short lifetime, and revoke the refresh token at sign-out.

## Reporting Guidance

Use a request that needs a signed-in user, and confirm that it fails without the token. Otherwise, the result shows nothing about the session.

Check refresh tokens as well as access tokens. A short-lived access token that works for a few more minutes matters much less than a refresh token that works for weeks.
