---
id: cors
title: Cross-Origin Resource Sharing
status: draft
revision: 1
references:
  - title: Cross-Origin Resource Sharing (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS
  - title: Access-Control-Allow-Origin header (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Origin
---

## What It Is

Browsers normally prevent a script from one origin from reading responses from another. This rule is the same-origin policy. An origin is the combination of scheme, host, and port, such as `https://www.example.com`. Cross-Origin Resource Sharing (CORS) lets a server relax the rule for origins it chooses.

## How It Works

The browser adds an `Origin` header to cross-origin requests. It names the origin that caused the request. The server answers with headers that state what is allowed:

| Header | Purpose |
| --- | --- |
| `Access-Control-Allow-Origin` | Names the origin that may read the response, or `*` for any origin |
| `Access-Control-Allow-Credentials` | Allows the response to be read when the request carried cookies or other credentials |
| `Access-Control-Allow-Methods` | Lists further methods that the origin may use, such as `DELETE` |
| `Access-Control-Allow-Headers` | Lists further request headers that the origin may send |
| `Access-Control-Expose-Headers` | Lists further response headers that the origin may read |

The browser enforces the answer. It does not accept `*` for requests that carry credentials, so a server that supports several trusted origins has to compare the `Origin` header with a list and return the one that matches.

For some requests, such as those that use `PUT` or send JSON, the browser first sends a separate preflight request to ask for permission.

When the answer depends on the origin, the response also needs `Vary: Origin`, so that caches keep a separate copy for each origin.

## What Can Go Wrong

Returning whatever origin the request contains is an easy way to make CORS work for every client, and it trusts every origin. Lists can also be checked loosely. A rule that accepts any origin ending in `example.com` also accepts `https://notexample.com`.

The origin `null` is a further risk. Browsers use it for sandboxed frames, which a page from any origin can create.

Methods, headers, and credentials are often allowed for every trusted origin because that is easier than finding out what each one needs.

## Security Implications

Each part of the policy limits the harm when another part fails. An unused method or an unneeded credentials setting may appear harmless while the origin check holds, but it decides what an attacker can do if that check is bypassed.

If a server trusts the wrong origin and allows credentials, a page on a malicious origin may be able to read a visitor's data from the application. The browser must also send the visitor's session with the request. The `SameSite` cookie attribute can prevent this for unrelated sites, but not for other subdomains of the same site.

CORS controls who can read responses in a browser. It does not replace authorization, and it does not affect requests sent by other software.
