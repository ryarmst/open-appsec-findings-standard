---
id: OAFS-0042
title: Token Signature Algorithm Not Restricted
kind: vulnerability
type: security-tokens
tags: [jwt]
targets: [authScheme, interaction]
status: draft
revision: 1
concepts: [security-tokens]
item_types: [security-token, http-endpoint, code-location]
baseline_risk:
  rating: high
  assumptions: >-
    An attacker can create a valid token for any ordinary user, and needs only the format
    of the token.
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
mappings:
  cre: ["483-883"]
  cwe:
    id: 347
    fit: broader
    note: Covers signatures on any data, and signatures that are not verified at all.
  asvs_5_0: ["9.1.2"]
  wstg_4_2: {none: No test covers the validation of signed tokens.}
  owasp_top10_2025: [A04]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: JSON Web Token Best Current Practices (RFC 8725)
    url: https://www.rfc-editor.org/info/rfc8725/
---

## Scope

**Includes:** an application that verifies a self-contained token with whatever algorithm the token names. This covers tokens that state that they have no signature, and tokens that make the application use a public key as a shared secret.

**Excludes:**

- a signature that is never verified; use Token Signature Not Verified
- a key that the token supplies or points to; use Token Verified with Untrusted Key
- a permitted algorithm that is weak by itself

## Summary

The application let a security token decide which algorithm was used to verify it.

## Background

The header of a self-contained token, such as a JSON Web Token (JWT), names the algorithm that was used to sign it. The header is part of the token, so whoever writes the token chooses the value. The application must not rely on it to decide how to verify the token.

If it does, an attacker can choose an algorithm that they can satisfy. The value `none` declares that the token has no signature. In another case, the application normally verifies signatures with a public key. The attacker names an algorithm that uses a shared secret, and the application then uses the public key as that secret, which is known as algorithm confusion. Because the public key is not secret, the attacker can calculate a value that passes. In both cases, an attacker may be able to act as any user.

## Technical Details

The application expected tokens signed with `{{expected_algorithm}}`. It also accepted a token whose header named `{{accepted_algorithm}}`:

```text
{{token_header}}
```

The token was signed with `{{key_used_or_none}}`. The following contents were changed: `{{changed_contents}}`.

```http
{{request_and_response}}
```

## Recommendation

Set the permitted algorithms in the configuration of the application, and refuse every token that names another one. Permit a single algorithm for each key where possible, and never permit `none`.

Use a library that ties each key to its algorithm, so that a public key cannot serve as a shared secret. Keep the library up to date, because older versions of several libraries followed the header by default.

## Reporting Guidance

State which algorithm was accepted and why this allowed the signature to pass, because the cases have different causes in the code.

Show that the changed contents had an effect, such as access to another test account.
