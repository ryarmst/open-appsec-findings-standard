---
id: OAFS-0066
title: Content Security Policy Too Permissive
kind: weakness
type: injection
tags: [csp]
protocols: [document]
targets: [interface, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0007
    reason: Both leave pages with little or no protection from a CSP. The difference is whether a policy exists.
concepts: [content-security-policy]
item_types: [policy-directive, http-endpoint]
baseline_risk:
  rating: low
  assumptions: >-
    The pages belong to an application with signed-in users, and no script injection issue
    has been confirmed.
modifiers:
  - id: script-injection-confirmed
  - id: affects-admin-users
  - id: origin-has-little-to-protect
  - id: injected-script-is-still-blocked
    condition: The policy still blocks injected script, and only other content, such as form targets, is too open.
    direction: lowers
    affects: [impact]
    strength: minor
    reason: The most harmful use of an injection flaw remains limited.
suggested_by:
  - all:
      csp-inline-scripts: [allowed]
    confirm: The policy applies to a page and not to a data response.
  - all:
      csp-dynamic-code: [allowed]
    confirm: The policy applies to a page and not to a data response.
  - all:
      csp-script-sources: [broad-sources, not-restricted]
    confirm: The policy applies to a page and not to a data response.
  - all:
      csp-host-bypass: [known]
    unless:
      csp-script-sources: [nonce-or-hash-only]
    confirm: The policy applies to a page and not to a data response.
  - all:
      csp-base-uri: [not-restricted]
    confirm: The policy applies to a page and not to a data response.
  - all:
      csp-object-sources: [not-restricted]
    confirm: The policy applies to a page and not to a data response.
  - all:
      csp-form-targets: [not-restricted]
    confirm: The policy applies to a page and not to a data response.
  - result: review
    all:
      csp-script-sources: [named-hosts]
    confirm: A named host is not needed, or serves content that an attacker can use.
mappings:
  cre: ["257-668"]
  cwe:
    none: >-
      The usual choice, CWE-693, is a pillar that MITRE discourages for mapping. CWE-942
      covers only policies that trust hosts they should not, and most permissive values,
      such as inline scripts, do not concern hosts.
  asvs_5_0: ["3.4.3"]
  wstg_4_2: {none: No test covers a content security policy.}
  owasp_top10_2025: [A02]
  wasms: security-headers
references:
  - title: OWASP Content Security Policy Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html
  - title: Content Security Policy guide (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP
---

## Scope

**Includes:** an enforced Content Security Policy (CSP) that allows more than the page needs. Examples are inline scripts, dynamic code, broad script sources, a trusted host with a known bypass, and missing limits on base URLs, embedded objects, or form targets.

**Excludes:**

- pages without an enforced policy; use Web Page Missing Content Security Policy
- a nonce that is used in more than one response
- which origins may display the page in a frame; use Missing Protection Against Framing by Untrusted Origins
- script injection itself; use the cross-site scripting finding that fits

## Summary

The application's Content Security Policy allowed more than its pages needed, which reduced its protection against injected content.

## Background

A CSP limits the damage when untrusted input reaches a page. It can do this only if its directives are strict. One permissive value can undo the effect of all others.

| Weakness | What it allows |
| --- | --- |
| `'unsafe-inline'` without a nonce or hash | Script and event handlers that are injected into the page run. |
| `'unsafe-eval'` | The page can run text as code, so input that reaches such a function runs. |
| A wildcard for every host, or a scheme such as `https:` or `data:`, as a script source | An attacker can load script from their own host or include it in a URL. |
| A trusted host that also serves content an attacker can use | A public library host or a JSONP endpoint can supply script that carries out the attacker's instructions. |
| No `script-src` or `default-src` | Scripts are not limited at all. |
| No `base-uri` | An injected `base` element can change where scripts with relative URLs load from. |
| No `object-src` or `default-src` | Embedded objects can load from any origin. |
| No `form-action` | An injected form can send data to any origin. The `default-src` directive does not cover this. |

These weaknesses do not create an injection flaw. They decide how much an attacker can do with one.

## Technical Details

The application sent the following policy with `{{affected_pages}}`:

```http
{{policy}}
```

The affected directives are listed with this finding. Together they allowed `{{effect}}`.

`{{test_result}}`

## Recommendation

Limit scripts with a nonce or hash, and set every directive that `default-src` does not cover. For example:

```http
Content-Security-Policy: default-src 'self'; script-src 'nonce-{RANDOM}' 'strict-dynamic'; object-src 'none'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'
```

Generate a new, unpredictable nonce for each response. Remove `'unsafe-inline'` and `'unsafe-eval'` once the scripts that need them have been changed. With `'strict-dynamic'`, browsers ignore the listed hosts and schemes, so trusted hosts cannot be used to avoid the policy.

Test each change with the `Content-Security-Policy-Report-Only` header first, and then enforce it.

## Reporting Guidance

List each permissive directive as an affected item, and state what it allows. Use separate risk groups only if the risk differs.

Read the directives together. With a nonce or hash, browsers ignore `'unsafe-inline'`. A broad source such as `https:` still counts next to a nonce, unless `'strict-dynamic'` is present.

Values that remain for older browsers and have no effect in current ones are not a weakness.
