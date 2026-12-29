---
id: OAFS-0091
title: Missing HTTP Strict Transport Security
aliases: [Missing HSTS]
kind: missing-defense
type: cryptography
targets: [targetScope, interface, interaction, observation]
status: draft
revision: 1
related:
  - id: OAFS-0048
    reason: With a strict transport policy, browsers do not send a cookie without encryption, even if its Secure attribute is missing.
  - id: OAFS-0090
    reason: An application should use only encrypted connections, and tell browsers to do the same.
concepts: [transport-layer-security]
item_types: [tls-setting, host-or-service, http-endpoint]
baseline_risk:
  rating: low
  assumptions: >-
    An attacker needs access to the network path and must act when the browser first uses
    HTTP. The application redirects to HTTPS.
modifiers:
  - id: users-often-use-untrusted-networks
    condition: Users often connect through networks that others control, such as public wireless networks.
    direction: raises
    affects: [likelihood]
    strength: minor
    reason: An attacker can reach the network path more easily.
  - id: covered-by-parent-policy
    condition: A parent domain on the preload list already covers the host.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: Current browsers never use HTTP for the host.
  - id: affects-admin-users
suggested_by:
  - all:
      hsts-policy: [absent, disabled]
    confirm: People use the host with a browser, and no preloaded parent domain covers it.
mappings:
  cre: ["036-147"]
  cwe:
    id: 523
    fit: narrower
    note: Covers only the transport of credentials, and not of other data.
  asvs_5_0: ["3.4.1"]
  owasp_top10_2025: [A04]
  wasms: security-headers
references:
  - title: OWASP HTTP Strict Transport Security Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Strict_Transport_Security_Cheat_Sheet.html
---

## Scope

**Includes:** an application on HTTPS that sets no HTTP Strict Transport Security (HSTS) policy. This also covers a header with `max-age=0`, which removes the policy, and a header that is sent only over HTTP, which browsers ignore.

**Excludes:**

- a policy that is set, but is short or does not cover subdomains
- an application that works without encryption; use Application Available over Unencrypted HTTP
- APIs that no browser uses, because other clients usually ignore the header

## Summary

The application did not tell browsers to use only encrypted connections.

## Background

A browser may contact a host over unencrypted HTTP first, for example when a user follows an old link. The server usually answers with a redirect to HTTPS. An attacker on the network path can stop this redirect and answer in place of the server. The user then stays on an unencrypted connection, and the attacker can read and change everything.

HSTS prevents this. It is a response header that tells the browser to use only HTTPS for the host for a certain time. The browser then changes each URL to HTTPS before it sends a request. It also refuses to connect if the certificate is not valid, and does not let the user continue.

The browser learns the policy during the first visit over HTTPS. A preload list in the browser can protect the first visit as well.

## Technical Details

The responses of `{{host}}` did not contain an effective `Strict-Transport-Security` header:

```http
{{response_headers}}
```

A request over HTTP was answered with `{{http_behavior}}`.

## Recommendation

Send the following header with every HTTPS response, including errors and redirects:

```http
Strict-Transport-Security: max-age=31536000; includeSubDomains
```

First confirm that every subdomain works over HTTPS. Begin with a short time, such as five minutes, and increase it when no problems appear. A browser keeps the policy until it expires, so a mistake cannot be undone at once.

When the policy is stable, consider the preload list. Removal from that list takes months.

## Reporting Guidance

Check the responses that users receive first, such as the main page and the redirect from the bare domain. Each host needs its own policy, unless a parent domain covers it with `includeSubDomains`.

A policy of a parent domain takes effect only after the browser has visited that domain, or if it is on the preload list.
