---
id: OAFS-0036
title: Insufficient Token Entropy
aliases: [Predictable Token]
kind: weakness
type: security-tokens
targets: [authScheme, interaction]
status: draft
revision: 1
concepts: [security-tokens]
item_types: [security-token, http-endpoint, code-location]
baseline_risk:
  rating: low
  assumptions: >-
    The token gives access to the account or data of an ordinary user. Its entropy is
    below common guidance, but no practical way to predict or guess a token is known.
modifiers:
  - id: token-can-be-predicted
    condition: A valid token of another user can be predicted or guessed with realistic effort.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: An attacker can use the weakness now.
  - id: affects-admin-users
  - id: exposes-sensitive-data
  - id: token-is-short-lived
    condition: The token expires within minutes, or guesses are strictly limited.
    direction: lowers
    affects: [likelihood]
    strength: minor
    reason: An attacker has little opportunity to find a valid token.
mappings:
  cre: ["704-530", "542-488"]
  cwe:
    id: 331
    fit: broader
    note: Covers any value that needs entropy, and not only tokens.
  asvs_5_0: ["7.2.3", "11.5.1"]
  wstg_4_2: [WSTG-SESS-01]
  owasp_top10_2025: [A04]
  owasp_api_top10_2023: [API2]
  wasms: session-management
references:
  - title: OWASP Session Management Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
  - title: OWASP Forgot Password Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html
---

## Scope

**Includes:** any security token that is too short, or that is generated in a way that makes its value partly or fully predictable. Examples are session tokens, password reset tokens, invitation links, and API keys. The finding applies even if no practical way to guess a token was found.

**Excludes:**

- short codes that a user types in, such as second-factor codes; use One-Time Code Has Insufficient Entropy
- keys that sign tokens; use Token Signing Key Has Insufficient Entropy
- identifiers that are not secret and grant nothing

## Summary

The application generated security tokens with too little entropy.

## Background

Whoever holds a security token can use what it grants. A token without a signature is protected only by the difficulty of guessing it. Entropy, measured in bits, describes how unpredictable the value is. It depends on how the value is generated and not only on its length.

A long token can still be predictable, for example if it is derived from the time, a counter, a username, or a random number generator that is not designed for security. An attacker may then be able to predict or find valid tokens of other users. Predicting becomes easier if the attacker can request many tokens and study them. Common guidance asks for at least 128 bits from a cryptographically secure generator.

## Recommendation

Every security token must come from a cryptographically secure random number generator and have at least 128 bits of entropy. Use the function that the platform or framework provides for this purpose.

Do not derive tokens from the time, identifiers, or other known values, and do not use a hash of such values. Limit the lifetime of tokens and the number of failed attempts as further layers.

## Reporting Guidance

**Evidence:** how the token is generated, the estimated entropy, and the basis for the estimate.

Source code gives a reliable answer. A sample of tokens can show a pattern, but cannot prove that a generator is secure.

A random UUID (version 4) contains at most 122 random bits, and only if it comes from a secure generator. Other versions can contain predictable parts, such as the time.
