---
id: OAFS-0030
title: XML Parser Resolves External Entities
aliases: [XML External Entity Injection, XXE]
kind: vulnerability
type: injection
tags: [xml]
targets: [interface, interaction]
status: draft
revision: 1
item_types: [http-endpoint, soap-operation, code-location]
baseline_risk:
  rating: high
  assumptions: >-
    An authenticated, non-administrative user can read files that the application can
    read, but no credentials for other systems have been found in them.
modifiers:
  - id: exposes-sensitive-data
  - id: reachable-without-authentication
  - id: requires-admin-privileges
  - id: reaches-internal-systems
    condition: The parser can connect to internal systems that the attacker cannot reach directly.
    direction: raises
    affects: [impact]
    strength: minor
    reason: The server can be used to explore or misuse systems that trust it.
  - id: no-content-returned
    condition: The parser contacts the named host, but no content could be obtained in the response or in any other way.
    direction: lowers
    affects: [impact]
    strength: major
    reason: The attacker can cause requests but cannot read files.
suggested_by:
  - all:
      xml-doctype-handling: [external-entities-resolved]
    confirm: An untrusted sender can supply the XML.
mappings:
  cre: ["764-507"]
  cwe: {id: 611, fit: exact}
  asvs_5_0: ["1.5.1"]
  owasp_top10_2025: [A02]
  wasms: xxe
references:
  - title: OWASP XML External Entity Prevention Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html
---

## Scope

**Includes:** an XML parser that loads content from a file or URL named in untrusted XML. This covers entities, external document type definitions, and similar features such as XInclude.

**Excludes:**

- entities defined inside the document that expand to an extreme size, which exhausts resources but loads nothing
- untrusted input placed into XML that the application creates
- requests to a URL taken from an ordinary field and not from the XML syntax; use Server Request Destination Not Restricted

## Summary

The application's XML parser loaded files or URLs named in the XML it received.

## Background

XML documents can define entities, which are names that stand for other content. An external entity refers to a file or URL, and some parsers load it automatically. Few applications need this, but some parsers support it by default.

If the parser handles untrusted XML, the sender decides what the server loads. An attacker may be able to read files from the server, including configuration and keys. They may also send requests to internal systems, or exhaust the resources of the server. The content does not have to appear in the response, because it can be sent to a host that the attacker controls. The flaw is commonly called XML external entity injection (XXE).

XML can arrive in less obvious places, such as office documents, SVG images, and SAML sign-in messages.

## Technical Details

The application parsed XML received through `{{affected_endpoint}}` and resolved an external entity. The entity referred to `{{entity_target}}`.

```http
{{request}}
```

The result was `{{observed_result}}`.

The XML was processed by `{{parser}}`.

## Recommendation

Disable document type definitions in every XML parser that handles untrusted input. This removes external entities and most related features at once.

If a definition is required, disable external entities, parameter entities, and the loading of external definitions separately. Disable XInclude as well. The settings differ between libraries, so follow the documentation of the parser in use and test the result.

Limit the files the application can read and the systems it can connect to, so that a missed parser causes less harm.

## Reporting Guidance

Use a file without sensitive content or a host under the tester's control as evidence. Remove any secrets from the output before including it.

Check every feature that accepts XML, because one application often uses several parsers with different settings.
