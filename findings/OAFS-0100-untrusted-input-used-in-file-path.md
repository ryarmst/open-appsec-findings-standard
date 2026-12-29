---
id: OAFS-0100
title: Untrusted Input Used in File Path
aliases: [Path Traversal, Directory Traversal]
kind: vulnerability
type: input-validation
tags: [files]
targets: [interface, interaction]
status: draft
revision: 1
item_types: [http-endpoint, graphql-operation, soap-operation, websocket-message, code-location]
baseline_risk:
  rating: high
  assumptions: >-
    An authenticated user can read files of the application or server that are not public.
modifiers:
  - id: exposes-sensitive-data
  - id: reachable-without-authentication
  - id: files-can-be-written
    condition: The function can create, replace, or delete files outside the intended folder.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker may be able to run code on the server or disrupt the application.
  - id: choice-of-files-is-limited
    condition: Only files of a harmless type or in a harmless folder can be reached.
    direction: lowers
    affects: [impact]
    strength: major
    reason: The accessible files reveal little.
suggested_by:
  - all:
      file-path-input: [other-files]
    confirm: The file is not meant for the user.
mappings:
  cre: ["737-086", "675-168"]
  cwe: {id: 73, fit: exact}
  asvs_5_0: ["5.3.2"]
  owasp_top10_2025: [A01]
references:
  - title: OWASP Web Security Testing Guide 4.2, Directory Traversal and File Include
    url: https://owasp.org/www-project-web-security-testing-guide/v42/4-Web_Application_Security_Testing/05-Authorization_Testing/01-Testing_Directory_Traversal_File_Include
  - title: OWASP Input Validation Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html
---

## Scope

**Includes:** a file name or path from untrusted input that can make the server read, write, or delete a file other than the intended one. The input can be a parameter, a header, the name of an uploaded file, or a stored value.

**Excludes:**

- names inside an archive that is unpacked
- a file that is chosen correctly but belongs to another user; use Broken Object Level Authorization
- files that the web server publishes without help of the application; use Internal Files Publicly Accessible or a finding below it
- URLs from untrusted input that the server requests; use Server Request Destination Not Restricted

## Summary

A user could make the application access files other than the intended ones.

## Background

Applications often use input to choose a file, for example to download a document or load a language. If the input becomes part of the path, it can also change the folder. The sequence `../` leads to the folder above, and some functions replace the whole path if the input is an absolute path.

The application opens the file with its own rights. An attacker may be able to read source code, configuration, and credentials. If the function writes files, the attacker may replace files or place a script where the server runs it. If it deletes files, they can disrupt the application.

Removing `../` from the input is often not enough. The sequence can be encoded, nested, or written with another separator.

This is commonly called path traversal or directory traversal.

## Technical Details

The `{{parameter}}` parameter of `{{affected_endpoint}}` became part of a file path. The following request accessed `{{accessed_file}}`:

```http
{{request}}
```

```http
{{response}}
```

The function allowed files to be `{{read_written_or_deleted}}`, with the rights of `{{system_account}}`.

## Recommendation

Do not use input in file paths. Give each file an identifier, and look up the path on the server.

If a name from input is needed, accept only expected characters or a fixed list of names. Then build the path, resolve it to its final form, and confirm that it is inside the intended folder. Compare whole folder names, because `/data/files-private` also begins with `/data/files`.

Create the names of uploaded files on the server. Run the application with an account that can access only the files it needs.

## Reporting Guidance

Read a file that shows the issue and contains no secrets, such as a public file of the operating system. Do not write or delete files unless this was agreed.

State which files the account of the application can access, because this decides the impact.
