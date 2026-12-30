---
id: OAFS-0099
title: Uploaded File Type Not Restricted
aliases: [Unrestricted File Upload]
kind: vulnerability
type: input-validation
tags: [files]
targets: [interface, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0063
    reason: An uploaded file that the browser displays can also run script in the origin.
  - id: OAFS-0067
    reason: A browser that guesses the type of a file can treat an upload as something else.
item_types: [http-endpoint, graphql-operation, soap-operation, code-location]
baseline_risk:
  rating: medium
  assumptions: >-
    An authenticated user can upload files that other users can open. The server does not
    run them.
modifiers:
  - id: server-runs-file
    condition: The server runs an uploaded file, or a program that processes it does.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker can run code on the server.
  - id: reachable-without-authentication
  - id: only-uploader-can-open-file
    condition: Only the user who uploaded the file can open it, and the server does not process it.
    direction: lowers
    affects: [impact]
    strength: major
    reason: The file cannot affect others at present.
suggested_by:
  - all:
      uploaded-file-types: [any-type, name-or-declared-type-only]
    confirm: The function does not need to accept every type, as a general file storage service does.
mappings:
  cre: ["175-235", "545-243"]
  cwe: {id: 434, fit: exact}
  asvs_5_0: ["5.2.2", "5.3.1"]
  wstg_4_2: [WSTG-BUSL-08, WSTG-BUSL-09]
  owasp_top10_2025: [A06]
references:
  - title: OWASP File Upload Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html
---

## Scope

**Includes:** an upload function that accepts types of files that it does not need. The type may not be checked at all, or the check may look only at the name or at the type that the client declares.

**Excludes:**

- an uploaded file that runs script in the browser of another user; use Stored Cross-Site Scripting
- a missing limit on the size or number of files
- files of a permitted type that contain malware
- a file name that changes where the file is stored; use Untrusted Input Used in File Path

## Summary

The application accepted uploads of file types that the function does not need.

## Background

An upload function usually needs only a few types, such as images or documents. The name of a file and the type that the client sends with it are both chosen by the user. They do not show what the file contains.

If other types are accepted, the effect depends on where the file is stored and who opens it. A web server may run a script that is stored in a published folder, which gives the attacker control over the server. A program that converts or displays files may have flaws that a special file can use. Other users may receive a harmful program from a source that they trust.

## Technical Details

The `{{affected_endpoint}}` function is meant for `{{intended_types}}`. It accepted the following files:

| File | Content | Result |
| --- | --- | --- |
| `{{file_name}}` | `{{actual_content}}` | `{{result}}` |

For example:

```http
{{request_and_response}}
```

The files were stored at `{{storage_location}}` and could be opened by `{{who_can_open}}`.

## Recommendation

Define the types that each function needs, and refuse all others. Check the extension against this list, and check that the content matches it. Convert images to a new file, which also removes unexpected content.

Store files outside the folder that the web server publishes, under a name that the server creates. Make sure that the server cannot run them. Serve them from a separate origin, with the correct `Content-Type`, with `X-Content-Type-Options: nosniff`, and as a download where they need not be displayed.

## Reporting Guidance

Use harmless files. To show that the server runs an uploaded file, a script that prints a fixed text is enough. Remove test files, or list them in the report so that the client can do so.

State what happens to the file after the upload. The type check alone says little about the risk.
