---
id: content-security-policy
title: Content Security Policy
status: draft
revision: 1
references:
  - title: Content Security Policy guide (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP
  - title: OWASP Content Security Policy Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html
---

## What It Is

Content Security Policy (CSP) lets an application tell the browser which content a document may load and run. It is a second layer of protection. It does not replace safe handling of untrusted input.

## How It Works

The server sends a `Content-Security-Policy` response header that contains directives. The browser enforces them for the document in that response.

| Directive | Controls |
| --- | --- |
| `script-src` | Which scripts may run |
| `object-src` | Embedded plugin content |
| `base-uri` | Which base addresses the document may set |
| `frame-ancestors` | Which sites may display the document in a frame |
| `sandbox` | Whether the document may run scripts, submit forms, or keep its origin |

A strict policy identifies trusted scripts by a random value, called a nonce, or by a hash of their content. The `Content-Security-Policy-Report-Only` header reports violations but does not block them.

## What Can Go Wrong

A policy may be missing, may run only in report-only mode, or may allow too much. Permitting `'unsafe-inline'` scripts without a nonce or hash, or permitting broad lists of hosts, can leave little real protection.

## Security Implications

An effective policy can stop injected script from running, even when the flaw that allowed the injection remains. It can also prevent other sites from framing a page. Without one, the browser runs any script that reaches the document.
