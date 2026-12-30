---
id: OAFS-0094
title: Untrusted TLS Certificate
aliases: [Invalid TLS Certificate]
kind: weakness
type: cryptography
targets: [targetScope, technology]
status: draft
revision: 1
concepts: [transport-layer-security]
item_types: [tls-setting, host-or-service]
baseline_risk:
  rating: medium
  assumptions: >-
    People use the service and can continue after a warning. An attacker needs access to
    the network path.
modifiers:
  - id: clients-ignore-certificate-errors
    condition: Clients are set up to accept any certificate because of the problem.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: An attacker on the network path can take the place of the server without a warning.
  - id: users-cannot-continue
    condition: Browsers refuse the connection because of HTTP Strict Transport Security (HSTS).
    direction: lowers
    affects: [likelihood]
    strength: minor
    reason: Users cannot ignore the warning, although the service is not available to them.
  - id: internal-network-only
suggested_by:
  - all:
      tls-certificate-status: [expired, wrong-host, untrusted-issuer, incomplete-chain, revoked]
    confirm: The clients of the service are not set up to trust a private issuer.
mappings:
  cre: ["430-636"]
  cwe:
    none: >-
      CWE-295 and its more specific entries describe a client that does not check a
      certificate properly, and not a server that presents one that cannot be verified.
  asvs_5_0: ["12.2.2"]
  wstg_4_2: [WSTG-CRYP-01]
  owasp_top10_2025: [A02]
  owasp_api_top10_2023: [API8]
  wasms: tls
references:
  - title: OWASP Transport Layer Security Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html
---

## Scope

**Includes:** a server that presents a Transport Layer Security (TLS) certificate that its clients cannot verify. The certificate may have expired, may not cover the host name, may be self-signed or revoked, or may come from an issuer that clients do not trust. An intermediate certificate may also be missing.

**Excludes:**

- internal services whose clients are set up to trust a private issuer
- an application that does not check the certificates of other services
- certificates that expire soon but are still valid

## Summary

The server presented a certificate that clients could not verify.

## Background

A certificate lets a client verify that it is connected to the right server. Encryption alone is not enough, because an attacker on the network path can also offer an encrypted connection and pass the data on.

If the certificate cannot be verified, browsers show a warning. Users who need the application learn to ignore it. They then have no way to tell the usual warning from one that an attacker causes. Clients without a user interface refuse the connection, and developers may turn off the check to make it work. This removes the protection completely.

If HTTP Strict Transport Security (HSTS) is active, browsers do not let the user continue. The application is then not available to them until the certificate is replaced.

## Technical Details

The service `{{host}}:{{port}}` presented a certificate that could not be verified:

| Property | Value |
| --- | --- |
| Names | `{{certificate_names}}` |
| Issuer | `{{issuer}}` |
| Valid | `{{valid_from_and_to}}` |
| Problem | `{{problem}}` |

## Recommendation

Install a certificate from an issuer that the clients trust. It must cover every host name in use and must be sent together with the intermediate certificates.

Renew certificates automatically, and monitor their end dates from outside. For internal services, use a private issuer and install its root certificate on the clients.

Find clients that were set up to ignore certificate problems, and turn the check on again.

## Reporting Guidance

Check the certificate for each host name that users open, and from outside the client's network. A proxy in between can present a certificate of its own.

A browser may hide a missing intermediate certificate, because it can obtain it in another way. Other clients then still fail.
