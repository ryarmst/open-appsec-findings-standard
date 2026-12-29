---
id: browser-storage
title: Browser Storage
status: draft
revision: 1
references:
  - title: OWASP HTML5 Security Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html
  - title: Web Storage API (MDN)
    url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API
---

## What It Is

Browsers offer several places where an application can keep data on the user's device. They differ in how long the data stays and in who can read it.

| Storage | How long data stays | Notes |
| --- | --- | --- |
| Local Storage | Until the application, the user, or the browser deletes it | Shared by all tabs of the origin |
| Session Storage | Until the tab is closed | Separate for each tab |
| IndexedDB | Until the application, the user, or the browser deletes it | Holds larger and structured data |
| Cache API | Until the application, the user, or the browser deletes it | Holds complete responses, often for use without a connection |
| Cookies | Until they expire or are deleted | Sent to the server with requests |

## How It Works

Except for cookies, browser storage belongs to an origin. Every script that runs in a page of that origin can read and change all of it, including scripts that were loaded from a third party. Pages of other origins cannot.

Session Storage is limited further to one tab. It survives a reload. A page that is opened by script, or by a link that keeps a connection to the first page, starts with a copy.

Scripts can read a cookie only if it does not have the `HttpOnly` attribute. The other kinds of storage have no such protection.

## What Can Go Wrong

An application may store more than it needs, or keep data after the user signs out. The data is usually stored without encryption that the application controls. Encryption in the browser helps little if the page also has the key.

## Security Implications

If an attacker can run script in the origin, they can read everything in its storage. Someone with access to the device or the browser profile may also be able to read it. The longer data stays, the more likely this becomes.
