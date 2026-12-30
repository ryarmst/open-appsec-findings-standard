---
id: OAFS-0098
title: Server Request Destination Allow-List Bypass
kind: vulnerability
type: input-validation
targets: [interface, interaction]
status: draft
revision: 1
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
      server-request-destination: [flawed-check]
    confirm: The value comes from a user or another source that is not trusted.
mappings:
  cre: ["657-084", "814-322"]
  cwe:
    id: 918
    fit: broader
    note: Also covers requests with no check at all.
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

**Includes:** a server that checks the destination of a request from untrusted input, when some forbidden destinations pass the check. The check may be a list of allowed or of blocked destinations.

**Excludes:**

- a destination that is not checked at all; use Server Request Destination Not Restricted
- a listed destination that is itself no longer trustworthy
- the same kind of flaw in a browser redirect; use Redirect Target Allow-List Bypass

## Summary

The check on the destination of server requests could be bypassed.

## Background

An application that connects to a destination from untrusted input should check it first. The check is difficult, because the same destination can be written and reached in many ways.

| Way around the check | Example |
| --- | --- |
| Redirect | An allowed host answers with a redirect to an internal address |
| Name lookup | A host name of the attacker resolves to an internal address |
| Change between check and use | The name resolves to a public address during the check and to an internal one for the connection |
| Other notation | `http://2130706433/`, `http://0x7f.1/`, and `http://[::ffff:127.0.0.1]/` can all mean `127.0.0.1` |
| Partial comparison | `https://trusted.example.com.attacker.example/` begins with the expected text |

An attacker who finds one of these ways can make the server contact systems that the check was meant to protect. The effect is the same as without a check. The check can also give the impression that the function is safe.

## Technical Details

The `{{parameter}}` parameter of `{{affected_endpoint}}` controlled where the server connected. The application refused `{{refused_value}}`, but accepted `{{accepted_value}}`:

```http
{{request}}
```

The server then contacted `{{destination}}`. This was confirmed by `{{evidence}}`. The response `{{was_or_was_not}}` returned to the user.

The check failed because `{{reason}}`.

## Recommendation

Parse the URL with the same library that sends the request. Compare the complete scheme, host, and port with a list of exact values.

If any public host must be allowed, resolve the name once, check every resulting address against all internal, local, and reserved ranges, and connect to the checked address. Cover IPv4 and IPv6. Do not follow redirects, or repeat the complete check for each one.

Do not try to block known bad values only. Send the requests from a separate system that cannot reach internal services, so that a flaw in the check has less effect.

## Reporting Guidance

Give the reason for the bypass and not only the value that worked. Otherwise, the fix may block that value alone.

Before requesting internal systems, agree on this with the client, because a request can cause an action.
