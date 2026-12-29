---
id: multi-factor-authentication
title: Multi-Factor Authentication
status: draft
revision: 1
references:
  - title: OWASP Multifactor Authentication Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html
---

## What It Is

Authentication factors are kinds of evidence that show who a user is. Multi-factor authentication requires at least two different kinds.

| Factor | Examples |
| --- | --- |
| Something the user knows | Password, PIN |
| Something the user has | Phone, authenticator application, security key |
| Something the user is | Fingerprint, face |

## How It Works

In a common form, the user first enters a password and then a one-time code. The server records that the first step is complete, but gives access only after the second.

Some authenticators combine two factors in one step. A security key or passkey can require a PIN or fingerprint before it responds. Its key is limited to the domain of the application, and its signed response names the origin of the page that asked for it. The application can therefore refuse a response that a page on another origin obtained.

## What Can Go Wrong

An application may not offer a second factor, may leave it optional, or may ask for it in one way of signing in but not in another. The server may also rely on the page to ask for it. One-time codes can be guessed if they are short and attempts are not limited, and users can be led to enter them on a page of an attacker.

## Security Implications

Passwords are often guessed, reused, or disclosed. With a second factor, a password alone does not give access. Without one, a single disclosed password can be enough to take over an account.
