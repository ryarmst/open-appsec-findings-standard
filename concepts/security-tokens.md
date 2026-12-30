---
id: security-tokens
title: Security Tokens
status: draft
revision: 1
references:
  - title: JSON Web Token Best Current Practices (RFC 8725)
    url: https://www.rfc-editor.org/info/rfc8725/
  - title: OWASP Session Management Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
---

## What It Is

A security token is a secret or signed value that grants something to whoever holds it. Examples are session tokens, access tokens, password reset links, and one-time codes.

## How It Works

There are two basic designs:

| Design | How the server validates it | Example |
| --- | --- | --- |
| Reference token | Looks up the value in stored data | Random session token |
| Self-contained token | Verifies a signature or message authentication code (MAC), then trusts the contents | Signed JSON Web Token (JWT) |

The security of a reference token depends on its entropy, which is a measure of how unpredictable it is. The security of a self-contained token depends on the signing key and on complete validation. The server has to verify the signature with an algorithm and key that it trusts, and then check what the token says about itself. This can include when it expires, who issued it, which service it is for, and which type of token it is.

Tokens also have a lifecycle. They are issued, used, renewed, and revoked, and they expire. A reference token is revoked by deleting the stored data. A self-contained token stays valid until it expires, unless the server also consults stored data such as a list of revoked tokens.

## What Can Go Wrong

A token can be predictable, valid for longer than needed, or usable more than once. A server can skip part of the validation, or let the token decide how it is validated. Events that should revoke a token, such as signing out or changing a password, may have no effect on it.

## Security Implications

Whoever holds a valid token can use what it grants, often without a password or second factor. Entropy and complete validation prevent an attacker from creating a token. Expiration and revocation limit what an attacker can do with a token that was disclosed. Each protection is needed, because a token can be disclosed in ways that the application does not control.
