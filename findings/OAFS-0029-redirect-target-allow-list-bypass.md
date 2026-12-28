---
id: OAFS-0029
title: Redirect Target Allow-List Bypass
kind: vulnerability
type: input-validation
protocols: [document, rest]
targets: [interface, interaction]
status: draft
revision: 1
parent: OAFS-0028
item_types: [http-endpoint, ui-function, code-location]
baseline_risk:
  rating: low
  assumptions: >-
    A user must follow a link, and the redirect passes on no secret. The attacker gains only the trust that the user places in the address of the application.
modifiers:
  - id: redirect-exposes-token
    condition: The redirect passes on a secret, such as an authorization code or session token, to the chosen address.
    direction: raises
    affects: [impact]
    strength: major
    reason: The attacker obtains access and not only the attention of the user.
  - id: target-can-run-script
    condition: The redirect is performed by script and accepts an address that runs code, such as one with the javascript scheme.
    direction: raises
    affects: [impact]
    strength: major
    reason: The attacker can run script in the origin of the application, which should also be reported as cross-site scripting.
  - id: user-sees-target-first
    condition: The application shows the destination and asks the user to confirm it.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: The user has a clear chance to notice the untrusted address.
suggested_by:
  - all:
      redirect-target-handling: [flawed-check]
    confirm: The browser reaches an origin that the application does not trust.
mappings:
  cre: ["232-217"]
  cwe:
    id: 601
    fit: broader
    note: Also covers redirects with no check at all.
  asvs_5_0: ["3.7.2"]
  owasp_top10_2025: [A01]
  wasms: open-redirect
references:
  - title: OWASP Unvalidated Redirects and Forwards Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html
---

## Scope

**Includes:** a redirect whose destination is checked, when the check accepts some untrusted destinations. The check may match only part of the address or read it differently from the browser.

**Excludes:**

- a destination that is not checked at all; use Redirection to Untrusted Target Allowed
- a listed destination that is itself no longer trustworthy
- the same kind of flaw in a Cross-Origin Resource Sharing (CORS) policy; use CORS Origin Allow-List Bypass

## Summary

The application's check on redirect destinations could be bypassed, so users could be sent to an untrusted address.

## Background

An application that takes a redirect destination from the request should check it. Checks often look at the text of the address, for example whether it begins with a slash or contains the expected host name. Browsers read addresses by more complex rules. A value can therefore look like a local path or a trusted host and still lead elsewhere.

An attacker can then create a link that starts with the genuine address of the application and ends on a page they control. This can be used for a copy of the sign-in page, or as one step in a larger attack. The check makes the redirect appear safe, so the flaw can remain unnoticed.

## Technical Details

The `{{parameter}}` parameter of `{{affected_endpoint}}` controlled the destination of a redirect. The application refused `{{refused_value}}`, but accepted `{{accepted_value}}`.

```http
{{request}}
```

```http
{{response}}
```

The browser opened `{{final_address}}`. The check failed because `{{reason}}`.

## Recommendation

Compare the complete origin of the destination with a list of exact values. Parse the address with a standard URL library first, and redirect to the parsed result instead of the original text.

Do not search for expected text at the start, end, or middle of the address, and do not try to remove dangerous characters. Where possible, accept a short name and look up the address on the server.

## Reporting Guidance

Confirm the final destination in a browser. The value of the `Location` header may be read differently by a browser than by a testing tool.

Give the reason for the bypass and not only the value that worked. Otherwise, the fix may block that value alone.
