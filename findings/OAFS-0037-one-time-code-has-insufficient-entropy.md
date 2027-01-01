---
id: OAFS-0037
title: One-Time Code Has Insufficient Entropy
kind: weakness
type: authentication
targets: [authScheme, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0036
    reason: Both concern secret values that are too easy to predict. The difference is whether the value is a short code that a user types in.
concepts: [multi-factor-authentication, security-tokens]
item_types: [security-token, http-endpoint, code-location]
baseline_risk:
  rating: low
  assumptions: >-
    The number of attempts for each account is limited, so that guessing a code is
    unlikely to succeed. A password is needed as well.
modifiers:
  - id: many-attempts-possible
    condition: An attacker can make enough attempts to guess a code with realistic effort, for example by requesting new codes.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: The missing entropy can be exploited.
  - id: code-is-only-factor
  - id: affects-admin-users
mappings:
  cre: ["346-640", "206-254"]
  cwe:
    id: 331
    fit: broader
    note: Covers any value that needs entropy, and not only codes.
  asvs_5_0: ["6.5.3", "6.5.4"]
  owasp_top10_2025: [A04]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: OWASP Multifactor Authentication Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html
---

## Scope

**Includes:** short codes that prove control of a device or account, when they have too few possible values or are generated predictably. Examples are codes sent by text message or email, recovery codes, and codes from an authenticator application.

**Excludes:**

- links and other tokens that a user does not type in; use Insufficient Token Entropy
- a missing limit on the number of attempts, even if the code has enough entropy; use One-Time Code Attempts Not Limited
- a code that is accepted again; use One-Time Code Not Revoked After Use

## Summary

The application generated one-time codes with too little entropy.

## Background

One-time codes are short so that users can type them. They need less entropy than other tokens, because they expire quickly and the number of attempts can be limited. Common guidance asks for at least 20 bits, which corresponds to about six random digits.

A code falls short if it has fewer digits, if some values occur more often, or if it comes from a generator that is not designed for security. An attacker then needs fewer attempts than intended, or can calculate the code. The code may be the only protection of an account after a password was disclosed, or the only requirement for a password reset.

## Recommendation

One-time codes must come from a cryptographically secure random number generator, and have at least six random digits or equal strength. Use longer codes if they are valid for more than a few minutes, as recovery codes are.

Keep the lifetime short and limit the number of attempts for each code and account. These measures add to the entropy of the code and do not replace it.

## Reporting Guidance

**Evidence:** the format of the code, how it is generated, its entropy, its lifetime, and the attempts permitted.

Rate the risk from the entropy, lifetime, and permitted attempts together. Report a missing limit on attempts separately, because it has a different fix.

Consider how many codes an attacker can request. If each request gives new attempts, the limit for a single code has little effect.
