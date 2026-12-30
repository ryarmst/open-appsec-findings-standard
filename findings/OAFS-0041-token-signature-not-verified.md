---
id: OAFS-0041
title: Token Signature Not Verified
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
    note: Covers signatures on any data, and signatures that are verified incorrectly.
  asvs_5_0: ["9.1.1"]
  wstg_4_2: {none: No test covers the validation of signed tokens.}
  owasp_top10_2025: [A04]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: JSON Web Token Best Current Practices (RFC 8725)
    url: https://www.rfc-editor.org/info/rfc8725/
---

## Scope

**Includes:** a self-contained token, such as a JSON Web Token (JWT), whose contents the application trusts without verifying the signature or message authentication code (MAC). This includes a component that relies on another one to verify the token when that does not always happen.

**Excludes:**

- a signature that is verified, but with an algorithm that the token chooses; use Token Signature Algorithm Not Restricted
- a signature that is verified, but with a key that the token supplies; use Token Verified with Untrusted Key
- reading a token only to display something, without making a security decision

## Summary

The application trusted the contents of a security token without verifying its signature.

## Background

A self-contained token carries information about the user, such as an identifier and a role. Its holder can change it, and can usually read it. Only a valid signature or MAC shows that the contents come from the issuer and were not altered.

If the application does not verify the signature, anyone can write a token with any contents. An attacker may be able to act as any user, including an administrator, without a password. The cause is often a library function that decodes a token but does not verify it. Another is a service that expects the gateway in front of it to have done so.

## Technical Details

The application accepted a token whose signature was not valid. The following contents were changed: `{{changed_contents}}`. The signature was `{{signature_change}}`.

```http
{{request}}
```

The application treated the request as coming from `{{resulting_identity}}`:

```http
{{response}}
```

## Recommendation

Verify the signature of every token on the server before using any of its contents, and refuse the token if verification fails. Use an established library, and call the function that verifies the token and not one that only decodes it.

Verify the token in every service that relies on it, even if a gateway verifies it as well. Set the permitted algorithm and key in the configuration of the application. Add automated tests that send an altered token and one without a signature.

## Reporting Guidance

Show that the changed contents had an effect, such as access to another test account. A successful response alone does not prove it, because the application may ignore the token.

State which services were tested. Services behind the same gateway often behave differently.
