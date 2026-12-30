---
id: OAFS-0101
title: Cloud Storage Permissions Allow Public Access
aliases: [Public Cloud Storage Bucket]
kind: vulnerability
type: authorization
tags: [files]
targets: [targetScope, interaction]
status: draft
revision: 1
related:
  - id: OAFS-0085
    reason: Both make files available to anyone. The difference is whether storage permissions or the web server publishes them.
item_types: [cloud-storage, public-file]
baseline_risk:
  rating: medium
  assumptions: >-
    Anyone can read files that are not public. The files are not sensitive and cannot be
    changed.
modifiers:
  - id: exposes-sensitive-data
  - id: files-can-be-changed
    condition: Anyone can add, change, or delete files.
    direction: raises
    affects: [impact]
    strength: major
    reason: An attacker can destroy data or replace files that others rely on.
  - id: names-cannot-be-found
    condition: Files cannot be listed, and their names are random and do not appear elsewhere.
    direction: lowers
    affects: [likelihood]
    strength: minor
    reason: An attacker must first learn the name of a file.
suggested_by:
  - all:
      cloud-storage-access: [more-than-intended, change]
    confirm: The files are not meant to be public.
mappings:
  cre: ["123-124"]
  cwe:
    id: 732
    fit: broader
    note: Covers wrong permissions for every kind of resource, and not only for cloud storage.
  wstg_4_2: [WSTG-CONF-11]
  owasp_top10_2025: [A01]
  wasms: information-disclosure
references:
  - title: OWASP Secure Cloud Architecture Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Secure_Cloud_Architecture_Cheat_Sheet.html
---

## Scope

**Includes:** a storage location at a cloud provider, such as a bucket or container, whose permissions let anyone list, read, add, change, or delete files that are not meant to be public. This also covers permissions for every account of the provider, because anyone can create such an account.

**Excludes:**

- files that are published on purpose and can only be read
- files that the application's own web server publishes; use Internal Files Publicly Accessible or a finding below it
- links that give access to one file for a limited time
- a file that the application returns to the wrong user; use Broken Object Level Authorization

## Summary

The permissions of a cloud storage location gave the public more access than intended.

## Background

Applications often keep uploads, exports, and backups in cloud storage. The provider makes this storage available on the internet, and permissions decide who may use it. These permissions apply to every request, whether or not it comes through the application. The access checks of the application therefore do not protect the files.

Public access is often turned on for one purpose, such as showing images, and then also applies to files that are added later. The names of storage locations are often easy to guess or appear in pages, and attackers search for them automatically.

If files can be read, their content is disclosed. If the storage also returns a list of its files, an attacker does not need to know any names. If files can be changed, an attacker can replace documents or scripts that others rely on, or delete data.

## Technical Details

The storage location `{{storage_name}}` at `{{provider}}` allowed the following without permission from its owner:

| Action | Result |
| --- | --- |
| List files | `{{list_result}}` |
| Read files | `{{read_result}}` |
| Add, change, or delete files | `{{change_result}}` |

For example:

```http
{{request_and_response}}
```

The storage contained `{{kind_of_data}}`, and is used for `{{purpose}}`.

## Recommendation

Remove public access from the storage location, and allow only the identities that need it. Turn on the setting that blocks public access for the whole account, if the provider offers one.

Keep files that are meant to be public in a separate location that contains nothing else. Allow the public only to read them, and not to list them.

If users need access to private files, let the application check each request. It can then return the file or a link that is valid for a short time.

Use the access logs to find out whether others have read or changed files. If files contained secrets, replace those secrets.

## Reporting Guidance

Open only as many files as needed to show the kind of data, and do not download the complete content. Test write access with a harmless new file, and remove it afterwards. Never change or delete existing files.

Confirm that the storage belongs to the client. A name that contains the name of the client is not enough.
