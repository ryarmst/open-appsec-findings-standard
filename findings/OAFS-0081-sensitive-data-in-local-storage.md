---
id: OAFS-0081
title: Sensitive Data in Local Storage
kind: exposure
type: data-handling-and-exposure
targets: [interface, observation, state]
status: draft
revision: 1
parent: OAFS-0080
related:
  - id: OAFS-0006
    reason: Both let a script read a value that identifies a session.
concepts: [browser-storage]
item_types: [storage-entry, code-location]
baseline_risk:
  rating: low
  assumptions: >-
    The storage contains personal data or a token of the current user. No script injection
    issue is known, and devices are not shared.
modifiers:
  - id: script-injection-confirmed
  - id: shared-devices-are-common
  - id: affects-admin-users
  - id: data-is-regulated
  - id: token-expires-quickly
suggested_by:
  - all:
      local-storage-content: [sensitive-data]
    confirm: The data is sensitive to the user or the organization.
  - result: review
    all:
      local-storage-content: [tokens-only]
    confirm: The token gives access to something of value, and could be kept where scripts cannot read it.
mappings:
  cre: ["617-524"]
  cwe:
    id: 922
    fit: broader
    note: Covers storage of every kind, and not only storage in the browser.
  asvs_5_0: ["14.3.3"]
  owasp_top10_2025: [A01]
  wasms: information-disclosure
references:
  - title: OWASP HTML5 Security Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html
---

## Scope

**Includes:** sensitive data that the application keeps in Local Storage. This covers personal data, credentials, and tokens that give access.

**Excludes:**

- Session Storage; use Sensitive Data in Session Storage
- other storage, such as IndexedDB; use Sensitive Data in Browser Storage
- settings that reveal nothing, such as the chosen language

## Summary

The application stored sensitive data in Local Storage, where scripts of the origin could read it.

## Background

Local Storage keeps values for an origin until the application, the user, or the browser deletes them. All tabs of the origin share it. The values stay when the browser is closed, and signing out does not remove them unless the application does so.

Every script that runs in the origin can read all of it. An attacker who can run script in the page can copy the values and use them elsewhere. This includes tokens, which then give access from another device until they expire or are revoked. People who use the same device may also be able to read the values.

## Technical Details

The application stored the following data in `{{storage}}` of the origin `{{origin}}`:

| Key | Data |
| --- | --- |
| `{{key}}` | `{{kind_of_data}}` |

The data was still present after `{{event}}`.

## Recommendation

Do not store sensitive data in the browser unless the function cannot work without it. Keep it on the server, and request it when a page needs it.

Keep session tokens in a cookie with the `HttpOnly` attribute, so that scripts cannot read them. A page that calls APIs of other services can use a server component that holds the access tokens.

If some data must stay in the browser, store the smallest part that is needed. Delete it as soon as it is no longer used, and when the user signs out.

## Reporting Guidance

Describe the kind of data, and do not include real values.

ASVS 5.0 allows session tokens in browser storage. Report a stored token to strengthen defenses: a script that an attacker injects can read it there, but could not read it from a cookie with `HttpOnly`. Say so in the report, and rate it lower than other sensitive data if the token expires quickly.
