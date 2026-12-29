---
id: OAFS-0058
title: Operating System Command Injection
aliases: [OS Command Injection, Shell Injection]
kind: vulnerability
type: injection
targets: [interaction]
status: draft
revision: 1
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message, code-location]
baseline_risk:
  rating: high
  assumptions: >-
    An authenticated, non-administrative user can run commands with the limited privileges
    of the application account.
modifiers:
  - id: reachable-without-authentication
  - id: code-runs-with-broad-access
  - id: code-runs-in-isolation
  - id: crosses-tenant-boundary
  - id: requires-admin-privileges
mappings:
  cre: ["857-718"]
  cwe: {id: 78, fit: exact}
  asvs_5_0: ["1.2.5"]
  owasp_top10_2025: [A05]
  wasms: injection
references:
  - title: OWASP OS Command Injection Defense Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html
---

## Scope

**Includes:** untrusted input that a system shell, such as Bash or PowerShell, interprets as part of a command. The input can come directly from a request or from data that was stored earlier.

**Excludes:**

- input that adds options to a program that is started without a shell
- input that runs as code in the application's own language; use Untrusted Input Evaluated as Application Code
- a function that is meant to run commands, such as an administrator console

## Summary

The application included untrusted input in an operating system command in a way that allowed the input to run other commands.

## Background

Applications sometimes start other programs, for example to convert a file or test a network connection. If they do this through a shell, the shell first interprets the text of the command. Certain characters have a special meaning. They can end one command and start another, or insert the output of a second command.

If untrusted input is part of that text, it can use these characters. An attacker can then run commands with the privileges of the application. They may be able to read its files and secrets, change its behavior, and reach other systems that trust the host.

## Technical Details

The `{{parameter}}` parameter of `{{affected_endpoint}}` was included in a command that a shell interpreted. The following request ran an additional command:

```http
{{request}}
```

The additional command was `{{injected_command}}`. Its effect was visible in `{{evidence}}`:

```text
{{output}}
```

Commands ran as the `{{system_account}}` account on `{{host}}`.

## Recommendation

Avoid starting operating system commands with untrusted input. A library or a function of the platform can often do the same task.

If a program is necessary, start it directly and without a shell. Pass each argument as a separate value, so that no part of the input is interpreted as command text. Accept only expected values, for example from a fixed list. Make sure that a value cannot be read as an option, because this can cause harm even without a shell.

Run the application with an account that has only the privileges it needs. Do not rely on removing or escaping special characters, because the rules differ between shells.

## Reporting Guidance

Prove the issue with a command that changes nothing, such as one that prints the current account. If there is no output, a delay or a network request to a host under the tester's control can serve as evidence.

State the account and host on which commands ran, because they decide the impact.
