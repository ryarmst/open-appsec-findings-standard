---
id: OAFS-0052
title: Session Token Not Renewed After Authentication
aliases: [Session Fixation]
kind: vulnerability
type: session-management
targets: [authScheme, interaction]
status: draft
revision: 1
concepts: [security-tokens, cookies]
item_types: [http-endpoint, graphql-operation, soap-operation]
baseline_risk:
  rating: low
  assumptions: >-
    No practical way to obtain the token before sign-in, or to set it in the browser of a
    user, has been confirmed.
modifiers:
  - id: token-can-be-set-or-obtained
    condition: An attacker can set the token in the browser of a user, or read it before the user authenticates.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: The remaining condition for an attack is met.
  - id: affects-admin-users
  - id: shared-devices-are-common
mappings:
  cre: ["002-630"]
  cwe: {id: 384, fit: exact}
  asvs_5_0: ["7.2.4"]
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: session-management
references:
  - title: OWASP Session Management Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
---

## Scope

**Includes:** a session token that existed before the user authenticated and still identifies the session afterward. This applies to the first sign-in, to a second factor, and to any later step that gives the session more access.

**Excludes:**

- a new token that is issued while the old one stays valid without the new access
- a token that is predictable; use Insufficient Token Entropy
- a session that remains valid after sign-out; use Session Not Revoked on Sign-Out

## Summary

The application did not issue a new session token when a user authenticated.

## Background

Applications often create a session before the user signs in, for example to store a language or a shopping basket. The token of this session has little value at first. Signing in turns it into the token of an authenticated session, unless the application issues a new one.

Anyone who knew the token before the user signed in then has access to the account. An attacker may have chosen the token and placed it in the user's browser, which is known as session fixation. This can be possible through another host on the same site, an unencrypted connection, or a token in a URL. An attacker may also have read an earlier token, for example on a shared device or because it was less protected before the user signed in.

## Technical Details

The `{{token_name}}` session token did not change when the user authenticated through `{{affected_endpoint}}`:

| Moment | Token |
| --- | --- |
| Before | `{{token_before}}` |
| After | `{{token_after}}` |

A second browser that held only the token from before authentication then had access to `{{authenticated_function}}`.

An attacker could obtain or set the token in advance by `{{method_or_none_found}}`.

## Recommendation

Issue a new session token when a user authenticates, and revoke the previous one. Most frameworks provide a function for this.

Do the same whenever the access of a session increases, such as after a second factor or when an administrator function is unlocked. Accept only tokens that the server has issued, and never take a session token from a URL.

## Reporting Guidance

Show that the old token gives access to the authenticated session. An unchanged cookie alone is not proof, because the application may use another value to identify the user.

State whether a way to obtain or set the token was found. Report the finding without one as well, because such ways can exist without being known.
