---
id: OAFS-0072
title: Multi-Factor Authentication Not Required
aliases: [Missing Multi-Factor Authentication, Single-Factor Authentication]
kind: missing-defense
type: authentication
targets: [interface, interaction, authScheme]
status: draft
revision: 1
related:
  - id: OAFS-0069
    reason: A second factor and a limit on attempts each reduce the harm from weak passwords.
concepts: [multi-factor-authentication]
item_types: [ui-function, http-endpoint]
baseline_risk:
  rating: low
  assumptions: >-
    The accounts belong to ordinary users and give access only to their own data, which is
    not sensitive.
modifiers:
  - id: affects-admin-users
  - id: exposes-sensitive-data
  - id: internal-network-only
  - id: second-factor-is-optional
    condition: Users can add a second factor, and are encouraged to do so.
    direction: lowers
    affects: [likelihood]
    strength: minor
    reason: Some accounts are protected.
suggested_by:
  - all:
      second-factor-requirement: [not-offered, optional]
    confirm: No other service in front of the application requires a second factor.
  - result: review
    all:
      second-factor-requirement: [for-some-users]
    confirm: The accounts without a second factor give access to something that needs one.
mappings:
  cre: ["524-446", "201-246"]
  cwe: {id: 308, fit: exact}
  asvs_5_0: ["6.3.3"]
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: OWASP Multifactor Authentication Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html
---

## Scope

**Includes:** accounts that can sign in with one factor, usually a password. The application may offer no second factor, or may leave it to users to add one.

**Excludes:**

- a second factor that is required but can be avoided; use Multi-Factor Authentication Not Enforced on Server
- sign-in with one step that combines two factors, such as a passkey that requires a PIN or fingerprint
- a central sign-in service that already requires a second factor

## Summary

The application allowed users to sign in with a single factor.

## Background

A password can be guessed, disclosed in a breach, or entered on a page that imitates the application. The user often does not notice. With a second factor of a different kind, the password alone does not give access.

If a second factor is not required, one disclosed password can be enough to take over an account. An optional second factor protects only the users who add it, and these are often not the ones at highest risk. Accounts with administrative access need it most, because they give an attacker the most.

## Technical Details

Accounts with the `{{role}}` role could sign in to `{{application_or_function}}` with `{{single_factor}}` alone. The application `{{did_or_did_not}}` offer a second factor.

The accounts gave access to `{{data_and_functions}}`. Sign-in was possible from `{{network_location}}`.

## Recommendation

Require a second factor for all users, and begin with accounts that have administrative access or can reach sensitive data. Apply the requirement to every way of signing in, including APIs and older clients.

Prefer methods that are bound to the origin of the application, such as passkeys and security keys, because they also protect against pages that imitate it. Codes from an authenticator application are better than codes sent by text message.

Plan how users can recover access if they lose a factor. The recovery must need evidence as strong as the original sign-in.

## Reporting Guidance

State which roles were affected. If administrators must use a second factor and ordinary users need not, the risk differs from an application without any.

Some applications hold little that is worth protecting. The client may accept the risk for them, and the finding records this decision.
