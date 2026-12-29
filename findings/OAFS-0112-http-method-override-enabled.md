---
id: OAFS-0112
title: HTTP Method Override Enabled
aliases: [HTTP Verb Tunneling]
kind: exposure
type: configuration
targets: [interface, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0010
    reason: An override can avoid an access rule that considers only the method that was sent. The difference is whether the check fails without an override too.
  - id: OAFS-0024
    reason: A policy that allows every request header also lets a trusted origin state another method in a header.
  - id: OAFS-0025
    reason: An override can turn a request that browsers treat as safe into one that changes data.
item_types: [http-endpoint]
baseline_risk:
  rating: low
  assumptions: >-
    No control is known to be avoided, and only POST requests can state another method.
modifiers:
  - id: override-avoids-control
    condition: The override was confirmed to avoid an access rule, request forgery protection, or another control.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker can use a function that the control was meant to protect.
  - id: grants-account-control
  - id: get-requests-can-state-method
    condition: A GET request can state another method.
    direction: raises
    affects: [likelihood]
    strength: minor
    reason: A link is enough to send the request, and more controls treat it as safe.
suggested_by:
  - all:
      method-override: [get-requests]
    confirm: The stated method was used, and not only accepted without effect.
  - result: review
    all:
      method-override: [post-only]
    confirm: The application does not need the override, or a control considers only the method that was sent.
mappings:
  cre: ["532-878"]
  cwe:
    id: 650
    fit: narrower
    note: Covers only protection that assumes that GET requests change nothing, and not other controls that an override avoids.
  asvs_5_0: ["4.1.4"]
  owasp_top10_2025: [A02]
  owasp_api_top10_2023: [API8]
references:
  - title: OWASP Web Security Testing Guide 4.2, Test HTTP Methods
    url: https://owasp.org/www-project-web-security-testing-guide/v42/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/06-Test_HTTP_Methods
---

## Scope

**Includes:** a server that lets a request state another HTTP method than the one it was sent with, when the application does not need this or when it avoids a control. The method can be stated in a parameter, such as `_method`, or in a header, such as `X-HTTP-Method-Override`.

**Excludes:**

- an override that the application needs, that works only in `POST` requests, and that every control takes into account
- a function that can also be used without permission or request forgery protection when no override is stated; use Broken Function Level Authorization or Missing Browser-Based Request Forgery Protection
- methods that the server accepts directly although the application does not use them

## Summary

The application allowed a request to replace its HTTP method with another one.

## Background

HTML forms can send only `GET` and `POST` requests, and some older networks block other methods. Many frameworks therefore let a request state the method that is meant. The server then handles a `POST` request that contains `_method=DELETE` as a `DELETE` request.

The request now has two methods, the one it was sent with and the one it states. Controls may look at different ones:

| Request | Control that can be avoided |
| --- | --- |
| `GET` that states `POST` | `SameSite=Lax`, because browsers send such a cookie when the user follows a link from another site |
| `POST` that states `DELETE` | A rule in a proxy or firewall that blocks `DELETE` |
| `POST` that states `GET` | A request forgery check that covers only methods that change data, if the action still runs, for example because its handler accepts every method |

Common frameworks accept an override only in `POST` requests by default. Some can be configured to accept it in every request, and then a link is enough to change data.

## Technical Details

The application handled requests by the method stated in `{{parameter_or_header}}`. The following request was sent as `{{sent_method}}` and handled as `{{stated_method}}`:

```http
{{request_and_response}}
```

The following methods could be stated: `{{accepted_methods}}`. Without the override, the same request `{{result_without_override}}`.

The override avoided the following control: `{{control_or_none}}`.

## Recommendation

Turn off the override if the application does not need it. Check each parameter and header that the framework supports, because they may be configured separately.

If forms need it, accept the override only in `POST` requests, and permit only the methods that the forms use, such as `PUT` and `DELETE`. Never permit an override to a method that should change nothing, such as `GET` or `HEAD`, and never accept an override in such a request.

Apply the override before access checks and request forgery protection, so that these controls see the method that is used. Remove override headers at the proxy if its rules depend on the method.

## Reporting Guidance

Compare the result with the same request without the override. Some applications handle all methods in the same way, and the override then has no effect.

If the override avoids a control, report the result here and not a second time under the name of the control. The rating must then reflect what the control protected. An override that gives access to an administrative function, for example, can carry a high or critical risk.

If no control is known to be avoided, the finding is still valid, because it describes a function that is not needed.
