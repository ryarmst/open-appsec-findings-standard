---
id: cookies
title: HTTP Cookies
status: draft
revision: 1
references:
  - title: Using HTTP cookies (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies
  - title: Set-Cookie header (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie
---

## What It Is

A cookie is a small named value that a server asks the browser to store. The browser returns it with later requests to that server. Many applications use a cookie to hold the token that identifies a signed-in session.

## How It Works

A server sets a cookie with the `Set-Cookie` response header. Attributes in that header control how the browser handles the cookie:

| Attribute | Effect |
| --- | --- |
| `Secure` | Sends the cookie only over HTTPS, apart from exceptions for local development |
| `HttpOnly` | Prevents scripts from reading the cookie |
| `SameSite` | Limits when the cookie is sent with requests that start on other sites |
| `Domain` and `Path` | Control which hosts and paths receive the cookie |
| `Expires` and `Max-Age` | Control how long the browser keeps the cookie |

A name that starts with `__Host-` or `__Secure-` makes the browser reject the cookie unless certain attributes are set correctly.

## What Can Go Wrong

Browsers apply permissive defaults to several attributes. A cookie set without the right attributes can be readable by scripts, sent over unencrypted connections, or shared with more hosts than intended.

## Security Implications

A session cookie is usually enough to act as its user. Anyone who obtains its value may be able to use the session until it ends, without knowing the password. Cookie attributes reduce the ways the value can leak, but they do not correct the flaws that attackers use to reach it.
