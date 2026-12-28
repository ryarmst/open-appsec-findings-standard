---
id: access-control-levels
title: Access Control Levels
status: draft
revision: 1
references:
  - title: OWASP Authorization Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html
---

## What It Is

Access control decides what a user may do. It applies to signed-in users and to those who have not signed in. An application usually makes that decision at three levels:

| Level | Question | Example |
| --- | --- | --- |
| Function | May this user perform this action? | Only managers may approve refunds |
| Object | May this user act on this record? | Customers may view only their own orders |
| Property | May this user read or change this field of the record? | Customers may see an order's status but not its fraud score |

## How It Works

Each request passes through the levels in turn. The server uses the user's identity, role, and relationship to the record to decide. A user may pass the first two checks and still have no right to a particular property.

The decision must be made on the server. Hiding a button or a field in the interface changes what the user sees, not what the user can request.

## What Can Go Wrong

A check can be missing, incorrect, or made only in the browser. A check at one level is also easily mistaken for a check at another. For example, code may confirm that a user owns an account and then return or accept every property of that account.

## Security Implications

A failure at the function level exposes whole features. A failure at the object level exposes other users' records. A failure at the property level exposes or changes specific fields in records that the user can otherwise reach legitimately, which makes it easy to miss in normal use.
