---
id: OAFS-0097
title: Server Request Destination Not Restricted
aliases: [Server-Side Request Forgery, SSRF]
kind: vulnerability
type: input-validation
targets: [interface, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0098
    reason: Both let a user choose where the server connects. The difference is whether a check exists.
  - id: OAFS-0030
    reason: Both can make the server request a URL. The difference is whether an XML parser or the application sends the request.
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message, code-location]
baseline_risk:
  rating: medium
  assumptions: >-
    An authenticated user can make the server connect to internal systems, but sees at
    most whether the request succeeded.
modifiers:
  - id: reaches-credential-service
  - id: response-is-returned
  - id: reachable-without-authentication
  - id: internal-systems-unreachable
suggested_by:
  - all:
      server-request-destination: [any-destination]
    confirm: The value comes from a user or another source that is not trusted.
  - result: review
    all:
      server-request-destination: [any-public-host]
    confirm: The function needs only certain hosts.
mappings:
  cre: ["657-084", "814-322"]
  cwe: {id: 918, fit: exact}
  asvs_5_0: ["1.3.6"]
  wstg_4_2: [WSTG-INPV-19]
  owasp_top10_2025: [A01]
  owasp_api_top10_2023: [API7]
  wasms: ssrf
references:
  - title: OWASP Server-Side Request Forgery Prevention Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html
---

## Scope

**Includes:** a server that connects to a destination from untrusted input without checking whether it is allowed. The input can be a complete URL, a host name, or a part of one, and can also come from a file or a header. Examples are functions that import a file from a URL, create a preview of a link, or send notifications to a webhook.

**Excludes:**

- a check that exists but can be avoided; use Server Request Destination Allow-List Bypass
- a request that an XML parser sends; use XML Parser Resolves External Entities
- redirects that the browser follows; use Redirect Accepts Untrusted Target
- network rules that let servers connect to any destination; use Missing Egress Controls

## Summary

The server sent requests to destinations that a user could choose without restriction.

## Background

Some functions make the server fetch content or send data to another system. The server often has a different position in the network than the user. It can reach internal systems, and these may trust requests that come from it.

If a user can choose the destination, the server acts on their behalf. An attacker can make it contact internal services, such as administration pages, databases with a web interface, or the metadata service of a cloud platform. That service can hand out credentials. If the response is returned, the attacker can read it. If not, differences in time or error messages can still show which systems exist, and some requests cause an action without a response.

This is commonly called server-side request forgery (SSRF).

## Technical Details

The `{{parameter}}` parameter of `{{affected_endpoint}}` controlled where the server connected. The following request made the server contact `{{destination}}`:

```http
{{request}}
```

This was confirmed by `{{evidence}}`. The response `{{was_or_was_not}}` returned to the user.

The server was able to reach `{{reachable_systems}}`.

## Recommendation

If the function needs only certain destinations, keep a list on the server and let the user choose an entry. Compare the scheme, host, and port with the list.

If users must be able to enter any public URL, resolve the host name once, and refuse the request if any resulting address is internal, local, or reserved. Connect to the address that was checked. Accept only `https` where possible, and do not follow redirects without the same check.

Send such requests from a separate system that cannot reach internal services. Configure the metadata service so that a simple request does not return credentials. Do not return responses or detailed errors to the user.

## Reporting Guidance

Prove the issue with a server that you control. Before requesting internal systems, agree on this with the client, because a request can cause an action.

If the response contained credentials, do not use them unless this was agreed. Tell the client at once.
