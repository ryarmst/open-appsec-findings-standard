---
id: OAFS-0111
title: Security Events Not Logged
aliases: [Insufficient Logging]
kind: missing-defense
type: logging
targets: [application, interface, interaction]
status: draft
revision: 1
item_types: [security-event, http-endpoint, ui-function]
baseline_risk:
  rating: low
  assumptions: >-
    Some events are missing, but the most important actions can still be traced.
modifiers:
  - id: critical-actions-leave-no-record
    condition: Administrative actions, changes of permissions, or access to sensitive data leave no usable record.
    direction: raises
    affects: [impact]
    strength: major
    reason: Serious misuse cannot be noticed or investigated.
  - id: recorded-elsewhere
    condition: Another system records the same events with enough detail.
    direction: lowers
    affects: [impact]
    strength: major
    reason: An investigation can use the other records.
suggested_by:
  - all:
      security-event-logging: [incomplete, not-recorded]
    confirm: No other system records the events with enough detail.
mappings:
  cre: ["184-284", "841-710"]
  cwe: {id: 778, fit: exact}
  asvs_5_0: ["16.3.1", "16.3.2", "16.3.3", "16.3.4"]
  wstg_4_2: [WSTG-CONF-02]
  owasp_top10_2025: [A09]
references:
  - title: OWASP Logging Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html
---

## Scope

**Includes:** events that matter for security and that leave no record, or a record without the details needed to understand them. Examples are sign-ins, failed sign-ins, refused access, changes to accounts and permissions, administrative actions, and access to sensitive data.

**Excludes:**

- records that exist, but cause no alert
- records that someone can change or delete without being noticed
- passwords, tokens, or other sensitive data in logs
- untrusted input that creates false entries in a log

## Summary

The application did not record events that are needed to detect and investigate attacks.

## Background

Logs show what happened in an application. An organization needs them to notice an attack, to find out what the attacker reached, and to decide whom to inform. If an event was not recorded at the time, it usually cannot be reconstructed later.

Many applications record technical errors but not actions that succeed. An attacker with a stolen password then leaves no trace, because the application works as intended. An entry is also of little use if it does not show who caused the event, when, and what was affected.

Missing records do not make an attack easier. They let it continue for longer and make its effect larger, because nobody notices it.

## Technical Details

The following events were caused during the test and compared with the logs:

| Event | Time | Record |
| --- | --- | --- |
| `{{event}}` | `{{time}}` | `{{record_or_missing}}` |

The logs were checked in `{{log_system}}` together with `{{who_checked}}`.

## Recommendation

Record at least the following events: successful and failed authentication, refused access, changes to accounts, credentials, and permissions, administrative actions, and errors in security controls. Also record access to sensitive data where its protection requires it.

For each event, record the time with its time zone, the account, the source, the action, the affected object, and the result. Do not record passwords, session tokens, or the sensitive data itself.

Use the same format in all parts of the application. Send the logs to a separate system, so that an attacker who controls the application cannot remove them. Create alerts for the most important events, and test regularly whether events arrive.

## Reporting Guidance

This finding needs access to the logs or the help of the client. A response of the application does not show whether an event was recorded.

List the missing events in one finding. Check all places where an event may be recorded, such as a central sign-in service or a proxy, before stating that no record exists.
