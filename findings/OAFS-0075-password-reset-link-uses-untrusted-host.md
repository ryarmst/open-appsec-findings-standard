---
id: OAFS-0075
title: Password Reset Link Uses Untrusted Host
aliases: [Password Reset Poisoning]
kind: vulnerability
type: authentication
targets: [interaction, observation]
status: draft
revision: 1
item_types: [http-endpoint, graphql-operation, code-location]
baseline_risk:
  rating: medium
  assumptions: >-
    A user must open a link in an unexpected but genuine email. The attacker can then take
    over the account of an ordinary user.
modifiers:
  - id: affects-admin-users
  - id: second-factor-required
    note: Applies only if the second factor is still required after a password reset.
  - id: link-is-opened-automatically
    condition: Mail systems of the affected users open links without an action by the user.
    direction: raises
    affects: [likelihood]
    strength: major
    reason: The attack does not depend on the user.
  - id: host-choice-is-limited
    condition: The host can be changed only to one that the organization controls.
    direction: lowers
    affects: [likelihood]
    strength: major
    reason: An attacker also needs control of such a host.
suggested_by:
  - all:
      password-reset-host: [follows-request]
    confirm: The link also contains the reset token.
mappings:
  cre: ["581-525"]
  cwe:
    id: 640
    fit: broader
    note: Covers every weakness in the recovery of a password.
  asvs_5_0: ["6.4.3"]
  wstg_4_2: [WSTG-INPV-17]
  owasp_top10_2025: [A07]
  owasp_api_top10_2023: [API2]
  wasms: authentication
references:
  - title: OWASP Forgot Password Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html
---

## Scope

**Includes:** a password reset link whose host comes from the request. The usual source is the `Host` header or a header that a proxy sets, such as `X-Forwarded-Host`. It can also be a parameter that names the page to open.

**Excludes:**

- a reset token that can be predicted, or that stays valid too long; use the finding on security tokens that fits
- redirects in the browser to an untrusted URL; use Redirect Accepts Untrusted Target
- other content in the email that an attacker can change; use HTML Injection

## Summary

The application created password reset links with a host that the sender of the request could choose.

## Background

A password reset link contains a token that lets its holder set a new password. The link must lead to the application. To create the link, the application needs its own host name. Some applications take it from the request, because this works in every environment without configuration.

The sender of the request controls that value. An attacker can request a reset for another user and supply their own host. The user then receives a genuine email from the application with a link to the attacker. When the link is opened, the token is sent to the attacker, who can set a new password. Some mail systems open links automatically to check them, and the user then does not have to do anything.

## Technical Details

A password reset was requested for a test account through `{{affected_endpoint}}`, with a different host in `{{header_or_parameter}}`:

```http
{{request}}
```

The email contained a link to that host together with the reset token:

```text
{{link_in_email}}
```

The token `{{was_or_was_not}}` valid when it was used on the correct host.

## Recommendation

Set the public URL of the application in its configuration, and use only this value to create links. If several hosts are needed, choose one from a fixed list.

Configure the web server or proxy to refuse requests for unknown hosts. Accept forwarded headers only from the application's own proxies, and remove them from all other requests.

Check other emails and pages that contain complete links, such as invitations, account activation, and sign-in by email.

## Reporting Guidance

Use an account and a mailbox that belong to the test. Never request a reset for a real user with a changed host.

Test the application as users reach it, with all proxies in place. A proxy may refuse the changed host, or may add a header that makes the attack possible.
