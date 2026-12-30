---
id: OAFS-0035
title: GraphQL Introspection Enabled
kind: exposure
type: configuration
protocols: [graphql]
targets: [targetScope, interface]
status: draft
revision: 1
item_types: [host-or-service]
baseline_risk:
  rating: low
  assumptions: >-
    Anyone can read the schema of an API that is not meant for outside parties, but every
    operation checks authorization correctly.
modifiers:
  - id: schema-reveals-internal-operations
    condition: The schema names operations or fields that are meant only for staff.
    direction: raises
    affects: [likelihood]
    strength: minor
    reason: An attacker learns where powerful functions are.
  - id: schema-is-available-elsewhere
    condition: The schema can be obtained in another way, such as from published documentation or client code.
    direction: lowers
    affects: [likelihood]
    strength: minor
    reason: Introspection reveals little that is new.
  - id: internal-network-only
suggested_by:
  - all:
      graphql-introspection: [public]
    confirm: The schema is not meant for outside parties.
  - result: review
    all:
      graphql-introspection: [signed-in-only]
    confirm: Signed-in users have no need to read the schema.
mappings:
  cre:
    none: >-
      OpenCRE has no requirement about access to the schema of an API.
  cwe:
    none: >-
      The matching entry, CWE-200, is one that MITRE discourages for mapping, and no more
      specific entry describes a readable API schema.
  asvs_5_0: ["4.3.2"]
  wstg_4_2: [WSTG-APIT-01]
  owasp_top10_2025: [A02]
  owasp_api_top10_2023: [API8]
  wasms: graphql-introspection
references:
  - title: OWASP GraphQL Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/GraphQL_Cheat_Sheet.html
---

## Scope

**Includes:** a GraphQL API in a live environment that returns its full schema to people who do not need it.

**Excludes:**

- a public API whose schema is meant to be known
- operations in the schema that lack authorization; report each as an authorization finding
- queries that are too costly for the server

## Summary

The GraphQL API returned a complete description of its operations and data to people who did not need it.

## Background

GraphQL has a built-in feature called introspection. It lets a client ask which operations, fields, and types an API offers. Development tools use it to provide documentation and completion.

In a live environment, the same feature gives an attacker a map of the API. This can include internal operations, old fields, and functions that the interface never uses. Introspection does not give access to data. It makes missing authorization and other flaws faster to find.

## Technical Details

The GraphQL API at `{{graphql_endpoint}}` answered introspection queries sent by `{{role}}`:

```http
{{request}}
```

The schema described `{{number_of_operations}}` operations, including `{{example_operations}}`, which `{{why_not_public}}`.

## Recommendation

Disable introspection in the live environment unless outside parties need the schema. If some users need it, allow it only for them.

Turn off suggestions in error messages as well, because these can reveal field names one at a time. Remove operations and fields that are no longer used.

Do not rely on a hidden schema for protection. Every operation must check authorization, because names can be guessed or found in the client's code.

## Reporting Guidance

Ask the client whether the schema is meant to be public before reporting this finding.

Use the schema to find operations that lack authorization, and report those separately. They usually carry a much higher risk than the schema itself.
