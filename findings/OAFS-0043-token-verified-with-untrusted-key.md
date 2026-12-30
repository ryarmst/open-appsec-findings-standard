---
id: OAFS-0043
title: Token Verified with Untrusted Key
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
  asvs_5_0: ["9.1.3"]
  wstg_4_2: {none: No test covers the validation of signed tokens.}
  owasp_top10_2025: [A04]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: JSON Web Token Best Current Practices (RFC 8725)
    url: https://www.rfc-editor.org/info/rfc8725/
---

## Scope

**Includes:** a self-contained token that the application verifies with a key that it should not trust. The token may contain the key, name a URL to load it from, or select it through an identifier that is not checked. The key may also belong to another issuer than the one that the token names.

**Excludes:**

- a signature that is never verified; use Token Signature Not Verified
- an algorithm that the token chooses; use Token Signature Algorithm Not Restricted
- a trusted key that can be guessed; use Token Signing Key Has Insufficient Entropy

## Summary

The application verified a security token with a key that an attacker could supply or choose.

## Background

A signature proves only that the token was signed with a certain key. It is meaningful if the application already knows that the key belongs to the issuer.

The header of a token can carry information about the key, such as the key itself, a URL, or an identifier. The sender controls all of it. If the application uses this information without comparing it with keys or sources that it trusts, an attacker can sign a token with their own key and have it accepted. They may then be able to act as any user. A URL from the token can also make the server send requests to internal systems, and an identifier can reach a file path or database query.

An application that accepts tokens from several issuers has a related risk. If it does not tie each key to its issuer, one issuer can create tokens in the name of another.

## Technical Details

The application selected the verification key by `{{key_selection_method}}`. It accepted a token that was signed with a key created for this test:

```text
{{token_header}}
```

The following contents were changed: `{{changed_contents}}`.

```http
{{request_and_response}}
```

## Recommendation

Verify tokens only with keys from sources that are set in the configuration of the application. Ignore keys and URLs in the token, or compare them with a fixed list before using them.

Treat a key identifier as untrusted input, and use it only to select one of the trusted keys. If there are several issuers, look up the keys by issuer, and refuse a token whose issuer does not match the key.

## Reporting Guidance

Name the field that led the application to the key, because it shows where the fix belongs.

If the server loaded a key from a URL in the token, also check which other destinations it can reach, and report that separately.
