---
id: OAFS-0080
title: Sensitive Data in Browser Storage
kind: exposure
type: data-handling-and-exposure
targets: [interface, observation, state]
status: draft
revision: 1
concepts: [browser-storage]
item_types: [storage-entry, code-location]
baseline_risk:
  rating: low
  assumptions: >-
    The storage contains personal data of the current user. No script injection issue is
    known, and devices are not shared.
modifiers:
  - id: script-injection-confirmed
  - id: shared-devices-are-common
  - id: affects-admin-users
  - id: data-is-regulated
  - id: token-expires-quickly
suggested_by:
  - all:
      other-browser-storage-content: [sensitive-data]
    confirm: The data is sensitive to the user or the organization.
  - result: review
    all:
      other-browser-storage-content: [tokens-only]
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

**Includes:** sensitive data in browser storage that no finding below this one describes. Examples are IndexedDB, the Cache API, and cookies that scripts can read.

**Excludes:**

- Local Storage; use Sensitive Data in Local Storage
- Session Storage; use Sensitive Data in Session Storage
- a session cookie that scripts can read; use Session Cookie Missing HttpOnly Attribute
- copies that the browser keeps in its HTTP cache; use Sensitive Response Missing Cache Restrictions

## Summary

The application stored sensitive data in the browser, where scripts and users of the device could read it.

## Background

Browsers can store structured data and complete responses for an application. Applications use this to work faster or without a connection. The data often includes everything that the user has viewed.

Every script that runs in the origin can read this storage. If an attacker finds a way to run script in the page, they can copy all stored data, including data that the current page does not show. The data usually stays on the device after the browser is closed, so other people who use the device may also be able to read it.

## Technical Details

The application stored the following data in `{{storage}}` of the origin `{{origin}}`:

| Key | Data |
| --- | --- |
| `{{key}}` | `{{kind_of_data}}` |

The data was still present after `{{event}}`.

## Recommendation

Do not store sensitive data in the browser unless the function cannot work without it. Keep it on the server, and request it when a page needs it.

If the application must work without a connection, limit the stored data to what is needed for that time. Do not let a service worker store responses with sensitive data by default.

If some data must stay in the browser, store the smallest part that is needed. Delete it as soon as it is no longer used, and when the user signs out.

## Reporting Guidance

Describe the kind of data, and do not include real values.

Check what remains after sign-out and after the browser is closed. State both, because they decide how long the data is exposed.
