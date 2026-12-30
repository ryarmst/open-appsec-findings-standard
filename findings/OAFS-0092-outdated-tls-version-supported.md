---
id: OAFS-0092
title: Outdated TLS Version Supported
kind: weakness
type: cryptography
targets: [targetScope, technology]
status: draft
revision: 1
related:
  - id: OAFS-0093
    reason: Both weaken encrypted connections for clients that still use old settings.
concepts: [transport-layer-security]
item_types: [tls-setting, host-or-service]
baseline_risk:
  rating: low
  assumptions: >-
    The server also supports current versions, and all known clients use them. The oldest
    version that it accepts is TLS 1.0.
modifiers:
  - id: clients-use-old-version
    condition: Clients are known to connect with an outdated version, or the server supports no current one.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: Real connections have the weaknesses of the old version.
  - id: ssl-supported
    condition: The server accepts SSL 2.0 or 3.0.
    direction: raises
    affects: [likelihood]
    strength: minor
    reason: These versions have flaws that are easier to use in practice.
  - id: internal-network-only
suggested_by:
  - all:
      tls-versions: [tls-1-0-or-1-1, ssl]
    confirm: The service is in use.
mappings:
  cre: ["248-646"]
  cwe:
    id: 326
    fit: broader
    note: Covers every kind of encryption that is too weak, and not only protocol versions.
  asvs_5_0: ["12.1.1"]
  owasp_top10_2025: [A04]
  owasp_api_top10_2023: [API8]
  wasms: tls
references:
  - title: OWASP Transport Layer Security Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html
  - title: Deprecating TLS 1.0 and TLS 1.1 (RFC 8996)
    url: https://www.rfc-editor.org/info/rfc8996/
---

## Scope

**Includes:** a server that accepts Transport Layer Security (TLS) 1.0 or 1.1, or any version of Secure Sockets Layer (SSL), even if it also accepts current versions.

**Excludes:**

- weak algorithms in a current version; use Weak TLS Cipher Suite Supported
- outdated TLS software with a known vulnerability; use Component with Known Vulnerability
- a server that does not yet support TLS 1.3 but has TLS 1.2

## Summary

The server accepted connections with outdated versions of TLS or SSL.

## Background

TLS has been improved several times. Versions 1.0 and 1.1 rely on MD5 and SHA-1 and do not support cipher suites with authenticated encryption. The standards body for the internet deprecated them in 2021, and current browsers no longer use them. SSL 2.0 and 3.0 are older still and have flaws that an attacker can use in practice.

A client and a server normally choose the newest version that both support. Current clients are therefore not affected directly. The risk concerns clients that support only an old version, or that try an old version when a connection fails. An attacker on the network path may then be able to read or change parts of the traffic.

Support for old versions also keeps old clients in use without anyone noticing. Some rules, such as those for payment cards, do not permit these versions.

## Technical Details

The following services accepted outdated versions:

| Host and port | Versions |
| --- | --- |
| `{{host}}:{{port}}` | `{{versions}}` |

The services `{{did_or_did_not}}` also support TLS 1.2 or 1.3.

## Recommendation

Accept only TLS 1.2 and 1.3, and turn off all older versions. Apply the setting to every service that ends a TLS connection, such as load balancers and content delivery networks.

Before the change, use the server logs to find clients that still need an old version, and update them. If a few of them cannot be updated, give them a separate service with limited access until they are replaced.

## Reporting Guidance

Report all services in one finding, with an item for each. If a service supports no current version, state this, because then every client is affected.

Do not name an attack unless its conditions are met. Most attacks on old versions also need a certain cipher suite or client.
