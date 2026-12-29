---
id: OAFS-0061
title: Deserialization of Untrusted Data
aliases: [Insecure Deserialization, Object Injection]
kind: vulnerability
type: injection
targets: [interaction]
status: draft
revision: 1
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message, code-location]
baseline_risk:
  rating: medium
  assumptions: >-
    An authenticated user can make the application create objects that it did not expect,
    but no way to run code or reach protected data is known.
modifiers:
  - id: code-execution-confirmed
    condition: The available types allow an attacker to run code or commands.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker can take control of the application.
  - id: reachable-without-authentication
  - id: code-runs-with-broad-access
  - id: code-runs-in-isolation
  - id: data-is-signed
    condition: The data is signed, and the signature is verified before deserialization with a key that is not known to the attacker.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: The issue cannot be exploited unless the key is disclosed or the verification fails.
mappings:
  cre: ["831-563", "736-554"]
  cwe: {id: 502, fit: exact}
  asvs_5_0: ["1.5.2"]
  owasp_top10_2025: [A08]
  wasms: injection
references:
  - title: OWASP Deserialization Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Deserialization_Cheat_Sheet.html
---

## Scope

**Includes:** untrusted data that the application turns into objects in a way that lets the data choose their type. This applies to formats of a programming language, such as Java serialization or Python pickle, and to JSON, XML, or YAML libraries that read type names from the data.

**Excludes:**

- data that is read into a fixed type or into simple values, even if those values are not checked
- external entities in XML; use XML Parser Resolves External Entities
- properties that a user should not be able to set; use Improper Authorization to Modify Object Properties

## Summary

The application created objects from untrusted data without restricting their types.

## Background

Serialization turns an object into data that can be stored or sent, and deserialization turns the data back into an object. Some formats record the type of each object. When the application reads them, it creates whatever types the data names.

Creating an object can run code that belongs to its type. An attacker can choose types that are already present in the application or its libraries, and combine them so that their code does something harmful. The result can be denial of service, access to files or internal systems, or full control of the application. The code can run before the application has a chance to check the object.

## Technical Details

The `{{parameter}}` value in `{{affected_endpoint}}` contained serialized data in the `{{format}}` format. The application deserialized it without restricting the types.

A request was sent with an object of the type `{{test_type}}`, which the application does not use for this purpose:

```http
{{request}}
```

The following showed that the application created the object: `{{evidence}}`.

The application contained `{{known_dangerous_components}}`.

## Recommendation

Exchange data in a format that holds only simple values, such as JSON, and read it into types that the application chooses. Turn off features that read type names from the data.

If the format cannot be replaced, permit only a fixed list of types, and check each type before the object is created. Protect data that passes through the browser with a signature or a message authentication code (MAC), and verify it before deserialization. This helps only while the key stays secret, so it does not replace the list of types.

Remove libraries that the application does not need. Do not rely on a list of blocked types, because new ones are found regularly.

## Reporting Guidance

Prove the issue with an object that does no harm, such as one that causes a name lookup. Agree with the client before testing anything that runs code.

An application can be vulnerable even if no combination of types is known to run code. Rate that case with the baseline, and explain that a later library change can make it worse.

If the application verifies a signature before deserialization and the attacker does not know the key, the issue cannot be exploited as it stands. Report it only to strengthen defenses, and explain that disclosure of the key would make it exploitable.
