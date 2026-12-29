---
id: cross-site-scripting
title: Cross-Site Scripting
status: draft
revision: 1
references:
  - title: Cross-site scripting (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/XSS
  - title: OWASP Cross Site Scripting Prevention Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html
---

## What It Is

Cross-site scripting (XSS) occurs when untrusted input becomes script in a page of the application. The browser runs that script with the same rights as the application's own code, because both belong to the same origin.

## How It Works

A page mixes content, markup, and script. Each place in a page has its own rules for where data ends and code begins. The text of an element, the value of an attribute, a URL, and a string in a script are examples of such contexts. Input that is harmless in one context can start a script in another.

XSS is grouped by where the flaw is:

| Form | Where the input becomes script |
| --- | --- |
| Reflected | The server places input from a request in the response to that request |
| Stored | The server places input that was saved earlier in a page |
| DOM-based | Code in the browser passes input to a function or property that can run it |

## What Can Go Wrong

Common causes are output that is not encoded, encoding that does not match the context, URLs with a scheme that runs script, and functions that insert text as HTML. Rich text needs a different treatment, because the application must keep some markup and remove the rest.

## Security Implications

Injected script can read what the user can read in that origin and send requests with the user's session. It can change data, show false content, and record what the user types. Marking a session cookie `HttpOnly` stops script from reading the cookie, but not from using the session while the page is open.
