---
id: OAFS-0044
title: Token Signing Key Has Insufficient Entropy
kind: vulnerability
type: security-tokens
tags: [jwt]
targets: [authScheme, interaction]
status: draft
revision: 1
concepts: [security-tokens]
item_types: [security-token, code-location, http-endpoint]
baseline_risk:
  rating: high
  assumptions: >-
    An attacker can find the key with realistic effort and then create a valid token for
    any ordinary user.
modifiers:
  - id: token-grants-admin-access
    condition: The token controls roles or can identify an administrator.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker can take control of the application.
  - id: crosses-tenant-boundary
  - id: internal-network-only
  - id: contents-are-checked-elsewhere
    condition: The server compares the contents of the token with stored data that an attacker cannot change before it relies on them.
    direction: lowers
    affects: [impact]
    strength: major
    reason: A forged token alone does not grant access.
  - id: key-not-found
    condition: The key is weaker than recommended, but could not be found with realistic effort.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: An attacker would need considerable resources.
mappings:
  cre: ["483-883"]
  cwe:
    id: 1391
    fit: broader
    note: Covers every kind of weak credential, such as passwords and default keys.
  asvs_5_0: ["11.2.3"]
  wstg_4_2: {none: No test covers the keys that sign tokens.}
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: JSON Web Token Best Current Practices (RFC 8725)
    url: https://www.rfc-editor.org/info/rfc8725/
---

## Scope

**Includes:** a key that signs security tokens and that is short, guessable, or publicly known. Examples are a word, a default value of a framework, a key copied from documentation or sample code, and an RSA key that is too small.

**Excludes:**

- a strong key that was disclosed, for example in source code
- tokens that are themselves predictable; use Insufficient Token Entropy
- keys used for other purposes, such as the encryption of stored data

## Summary

The key that the application used to sign security tokens had too little entropy.

## Background

Many self-contained tokens are signed with a shared secret. The same secret creates and verifies the signature, so whoever knows it can create valid tokens.

Anyone who holds one valid token can try to find the secret on their own computer. They calculate the signature with many possible secrets until one matches. The application does not notice this and cannot limit it. A secret that a person chose, or one that appears in public lists, can be found quickly. Signatures that use a key pair have the same problem if the key is too small, because the private key can then be calculated from the public one. In either case, an attacker may be able to act as any user until the key is changed.

## Technical Details

Tokens issued by `{{issuing_component}}` were signed with `{{algorithm}}`. The signing key was found by `{{method}}` within `{{time_needed}}`. It was `{{description_of_key}}`.

To confirm this, a token with `{{changed_contents}}` was signed with the key, and the application accepted it:

```http
{{request_and_response}}
```

## Recommendation

Replace the key with a value from a cryptographically secure random number generator. For signatures based on a shared secret, use a key at least as long as the output of the hash function, such as 256 bits for HS256. For RSA, use at least 3072 bits. The change also makes all tokens signed with the old key invalid, which is necessary.

Use a different key for each environment and purpose, and store it in a secrets management system. Consider signatures with a key pair if several services verify tokens, so that only the issuer can create them.

## Reporting Guidance

Do not include the key in the report. Describe it, for example as a dictionary word, and give it to the client through a secure channel.

Tell the client at once if the key is in use in a live system. Changing it can sign out all users, so the client may need to plan this.

If the key could not be found but is known to be short, for example from the configuration, report the finding at a lower risk.
