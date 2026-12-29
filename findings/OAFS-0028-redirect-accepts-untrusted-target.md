---
id: OAFS-0028
title: Redirect Accepts Untrusted Target
aliases: [Open Redirect, Unvalidated Redirect]
kind: vulnerability
type: input-validation
protocols: [document, rest]
targets: [interface, interaction]
status: draft
revision: 1
item_types: [http-endpoint, ui-function, code-location]
baseline_risk:
  rating: low
  assumptions: >-
    A user must follow a link, and the redirect passes on no secret. The attacker gains
    only a link that starts with the genuine URL of the application.
modifiers:
  - id: redirect-exposes-token
    condition: The redirect passes on a secret, such as an authorization code or session token, to the chosen destination.
    direction: raises
    affects: [impact]
    strength: major
    reason: The attacker obtains access and not only the attention of the user.
  - id: target-can-run-script
    condition: The redirect is performed by script and accepts a URL that runs code, such as one with the javascript scheme.
    direction: raises
    affects: [impact]
    strength: major
    reason: The attacker can run script in the origin of the application, which should also be reported as cross-site scripting.
  - id: user-sees-target-first
    condition: The application shows the destination and asks the user to confirm it.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: The user can see the untrusted destination before the browser opens it.
suggested_by:
  - all:
      redirect-target-handling: [any-target]
    confirm: The user does not have to approve the destination first.
mappings:
  cre: ["232-217"]
  cwe: {id: 601, fit: exact}
  asvs_5_0: ["3.7.2"]
  owasp_top10_2025: [A01]
  wasms: open-redirect
references:
  - title: OWASP Unvalidated Redirects and Forwards Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html
---

## Scope

**Includes:** a redirect whose destination comes from untrusted input and is not checked. The redirect can be performed in any way, for example by a `Location` header, a `meta` element, or a script.

**Excludes:**

- a destination check that exists but can be avoided; use Redirect Target Allow-List Bypass
- links that the user can see and chooses to follow
- requests that the server itself sends to a URL from untrusted input; use Server Request Destination Not Restricted
- redirect URIs of OAuth clients; use OAuth Redirect URI Not Strictly Validated

## Summary

The application redirected users to a destination taken from untrusted input, without checking that it was trusted.

## Background

Applications often redirect users, for example to return them to a page after they sign in. If the destination comes from untrusted input, an attacker can choose where the user is sent. The input is often a parameter in a link, but can also be a stored value or a request header. This is commonly called an open redirect.

A link of this kind starts with the genuine URL of the application, so users and filters are more likely to trust it. An attacker can use it, for example, to send users to a copy of the sign-in page or to a malicious download. A redirect can also be one step in a larger attack, for example when it passes on a secret or satisfies a check that only looks at the first URL.

## Technical Details

The `{{parameter}}` parameter of `{{affected_endpoint}}` controlled the destination of a redirect. The application did not restrict its value.

The following request and response show a redirect to an unrelated host:

```http
{{request}}
```

```http
{{response}}
```

The redirect happened `{{when_redirect_happened}}`.

## Recommendation

Redirect only to destinations that the application has approved. Where possible, do not accept a URL from the client at all. Accept an identifier and look up the URL on the server.

If users must return to any page of the application, accept only a path. Combine it with the application's own origin, parse the result with a standard URL library, and confirm that the origin has not changed. If other hosts are needed, compare the complete origin with a list.

## Reporting Guidance

State whether the user must sign in first, because a redirect after a genuine sign-in is more convincing.

Do not rate the finding on phishing alone if the redirect also passes on a token. Follow what the destination receives, including the URL fragment and the `Referer` header.
