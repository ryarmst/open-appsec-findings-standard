---
id: OAFS-0077
title: OAuth Redirect URI Not Strictly Validated
kind: vulnerability
type: authentication
tags: [oauth]
protocols: [document]
targets: [interaction, authScheme]
status: draft
revision: 1
related:
  - id: OAFS-0028
    reason: A redirect on a trusted host can pass on an authorization code that is sent to it.
item_types: [http-endpoint, code-location]
baseline_risk:
  rating: medium
  assumptions: >-
    A user must open a link while signed in. The attacker then needs a further step to use
    the response, and can act as an ordinary user.
modifiers:
  - id: response-can-be-used-directly
    condition: The response contains a token, or a code that anyone can exchange because the client has no secret and does not use PKCE.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: An attacker needs no further step to act as the user.
  - id: accepted-uris-are-all-trusted
    condition: Every URI that the server accepts is on a host of the client, and no page there is known to pass the response on.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: An attacker needs a second flaw on a trusted host.
  - id: affects-admin-users
  - id: exposes-sensitive-data
suggested_by:
  - all:
      oauth-redirect-uri-check: [any-uri, partial-match]
    confirm: The difference is not only the port of a loopback URI.
mappings:
  cre: ["232-217"]
  cwe:
    id: 601
    fit: broader
    note: Covers every redirect to an untrusted URL.
  asvs_5_0: ["10.4.1"]
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: OWASP OAuth 2.0 Protocol Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html
  - title: Best Current Practice for OAuth 2.0 Security (RFC 9700)
    url: https://www.rfc-editor.org/info/rfc9700/
---

## Scope

**Includes:** an OAuth authorization server or OpenID provider that accepts a redirect URI that the client did not register. This covers a missing check and one that compares only a part, such as the host, the start of the URI, or a pattern with a wildcard.

**Excludes:**

- a registered redirect URI that itself passes users on to an untrusted URL; use Redirect Accepts Untrusted Target
- a different port in a loopback redirect URI, which native applications may use
- a client that does not check that the response belongs to its request

## Summary

The authorization server sent authorization responses to redirect URIs that the client had not registered.

## Background

With OAuth, users sign in at an authorization server, which then sends them back to the application, called the client. The response goes to a redirect URI and contains an authorization code or, in older flows, a token. Each client registers its redirect URIs in advance, so that the response reaches only that client.

The request for authorization passes through the browser, so an attacker can create a link with a redirect URI of their choice. If the server accepts it, the code or token is sent there. The user sees the genuine sign-in page, or no page at all if already signed in. The attacker may then be able to act as the user.

A check that compares only a part is often not enough. A host pattern can include a host that an attacker controls. A different path on the right host can lead to a page that passes the code on.

## Technical Details

The client `{{client_id}}` had registered `{{registered_uri}}`. The authorization server also accepted `{{accepted_uri}}`:

```http
{{request}}
```

The server sent the authorization response to that URI:

```http
{{response}}
```

The code or token could `{{result_of_use}}`.

## Recommendation

Compare the redirect URI with the complete registered values, character by character, and refuse the request if none matches. Do not use wildcards, patterns, or comparisons of a part. Show an error page and do not redirect the user.

Register the complete URI of each environment, and remove those that are no longer used. For native applications that use a loopback address, only the port may vary.

Require Proof Key for Code Exchange (PKCE) for all clients, and turn off flows that return tokens through the browser. These measures limit the harm if a response is disclosed.

## Reporting Guidance

Report the finding for the authorization server. If the flaw comes from an entry of one client, such as a wildcard, name that client.

Show that an attacker could receive the response. If only other paths of a trusted host are accepted, look for a page there that passes the URL on, and rate the risk without it if none was found.
