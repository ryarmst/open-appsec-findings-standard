---
id: OAFS-0040
title: One-Time Code Not Revoked After Use
kind: weakness
type: authentication
targets: [authScheme, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0039
    reason: Both concern a value that works again after its single use. The difference is whether it is an authentication factor.
concepts: [security-tokens]
item_types: [security-token, http-endpoint, code-location]
baseline_risk:
  rating: low
  assumptions: >-
    An attacker must observe a code, know the password, and use both within a few minutes.
modifiers:
  - id: code-does-not-expire-soon
    condition: The code stays valid for longer than a few minutes, as recovery codes do.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: An attacker has much more time to obtain and use the code.
  - id: code-is-only-factor
    condition: The code alone gives access, for example in a password reset or a sign-in without a password.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker needs nothing else to take over the account.
  - id: affects-admin-users
mappings:
  cre: ["404-126", "168-186", "101-217"]
  cwe:
    none: >-
      No entry describes a code that stays valid after its single use. CWE-294 covers the
      replay of intercepted messages.
  asvs_5_0: ["6.5.1"]
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: OWASP Multifactor Authentication Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html
---

## Scope

**Includes:** codes used as an authentication factor that are accepted more than once. This covers codes sent by text message or email, codes from an authenticator application, and recovery codes.

**Excludes:**

- links and other single-use tokens; use Single-Use Token Not Revoked After Use
- codes with too few possible values; use One-Time Code Has Insufficient Entropy
- a device that the user has chosen to trust, which does not ask for a code

## Summary

The application did not revoke a one-time code after it was used.

## Background

A one-time code proves that the user controls a device or an account at that moment. The proof holds only if each code works once. Codes from an authenticator application change every 30 seconds, but the server must still refuse a code that it has already accepted.

If it does not, an attacker who observes a code can use it as well while it is valid. This can happen on a page that imitates the sign-in page, on a device that the attacker monitors, or over the user's shoulder. The attacker usually needs the password too, which the same observation often reveals.

## Technical Details

`{{code_description}}` was used to sign in through `{{affected_endpoint}}`. The same code was then used in a second, separate sign-in after `{{time_between_uses}}`, and the server accepted it:

```http
{{second_request_and_response}}
```

The code could be used again for `{{period}}`.

## Recommendation

Revoke each code when it is used successfully. For codes from an authenticator application, store the time step of the last accepted code for each user, and refuse that step and all earlier ones.

Bind codes that the application sends to the sign-in attempt for which they were requested, and revoke earlier codes when a new one is sent. Make sure that two requests with the same code at the same time cannot both succeed.

## Reporting Guidance

Use separate browser sessions for the two attempts, to show that the second sign-in did not depend on the first.

State how long the code could be used again. Many servers also accept the codes before and after the current one, which extends the period.
