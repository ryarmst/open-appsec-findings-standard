---
id: OAFS-0079
title: Sensitive Data in URL
kind: exposure
type: data-handling-and-exposure
targets: [interface, interaction, observation]
status: draft
revision: 1
item_types: [http-endpoint, websocket-message, code-location]
baseline_risk:
  rating: low
  assumptions: >-
    The URLs contain personal data, or a token of an ordinary user, and are recorded only
    in the browser and in logs of the organization.
modifiers:
  - id: exposes-sensitive-data
  - id: shared-devices-are-common
  - id: url-reaches-other-parties
    condition: The complete URL is sent to another organization, such as an analytics service.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: More people can read the data, and the organization does not control how it is stored.
  - id: token-has-usually-expired
    condition: The only sensitive value is a token that expires within minutes.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: The token has usually expired before someone finds the URL.
suggested_by:
  - all:
      url-sensitive-data: [sensitive-data]
    confirm: The data is sensitive to the user or the organization.
mappings:
  cre: ["333-888", "402-133"]
  cwe:
    id: 598
    fit: narrower
    note: Covers only the query of a GET request, and not other parts of a URL.
  asvs_5_0: ["14.2.1"]
  owasp_top10_2025: [A06]
  owasp_api_top10_2023: [API8]
  wasms: information-disclosure
references:
  - title: OWASP REST Security Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html
---

## Scope

**Includes:** sensitive data in the path or query of a URL, such as a session token, an API key, a password, or personal data. This also covers data after the `#` sign, which is not sent to the server but remains in the browser.

**Excludes:**

- a token that works once and must be in a link, such as one to reset a password; its lifetime and use have findings of their own
- identifiers that reveal nothing alone, such as a random order number
- how much of a URL the browser sends to other origins, which a referrer policy controls

## Summary

The application placed sensitive data in URLs.

## Background

A URL is recorded in many places. These include the browser history, bookmarks, and the logs of servers, proxies, and monitoring services. People also copy URLs into messages, and scripts of third parties often report the URL of each page. Depending on the referrer policy, the browser can send the URL to other origins as well.

The part after the `#` sign is an exception. The browser does not send it in requests or in the `Referer` header, so it does not reach server logs that way. It remains in the history, in bookmarks, and in copied URLs, and scripts in the page can read it and send it elsewhere.

Most of these places are not designed to protect secrets. People who may read the logs are often not allowed to see the data itself. If the URL contains a session token or API key, anyone who finds it can use the access until the token expires or is revoked. HTTPS protects the URL on the way to the server, but not in these places.

## Technical Details

The following URLs contained sensitive data:

| Endpoint | Parameter or path | Data |
| --- | --- | --- |
| `{{affected_endpoint}}` | `{{parameter}}` | `{{kind_of_data}}` |

For example:

```http
{{request}}
```

The URL was also recorded in or sent to `{{observed_places}}`.

## Recommendation

Send sensitive data in the body of a request or in a header. Send tokens in the `Authorization` header or in a cookie. For a search with personal data, use a `POST` request, or save the search on the server and place only a random identifier in the URL.

If a connection cannot carry a header, such as some WebSocket connections from browsers, use a token that works once and expires within seconds.

Replace tokens and keys that were already sent this way. Remove the data from existing logs as far as possible.

## Reporting Guidance

Remove tokens and personal data from the URLs in the report.

Name the places where the URL was seen, such as a request to an analytics service. This shows who could have read the data, and it affects the likelihood.
