---
finding: OAFS-0088
finding_revision: 1
fictional: true
groups:
  - name: Database export
    risk: critical
    rationale: >-
      Anyone could download all accounts, with addresses and password hashes.
    modifiers:
      - id: exposes-sensitive-data
    arrangement: single
    items:
      - type: public-file
        values: {url: https://club.example.org/club.sql.gz, content: "Export of the complete database, 48 MB"}
  - name: Old script
    risk: medium
    rationale: The file disclosed source code, but no credentials.
    arrangement: single
    items:
      - type: public-file
        values: {url: https://club.example.org/contact.php.bak, content: Source code of the contact form}
---

## Technical Details

The following files could be downloaded without signing in:

| URL | Content |
| --- | --- |
| `https://club.example.org/club.sql.gz` | Export of the complete database, 48 MB |
| `https://club.example.org/contact.php.bak` | Source code of the contact form |

For example:

```http
HEAD /club.sql.gz HTTP/1.1
Host: club.example.org

HTTP/1.1 200 OK
Content-Type: application/gzip
Content-Length: 50331648
```

Only the first part of the export was downloaded, to confirm its content. It showed the definition of a table with accounts and one record. The downloaded part was deleted after the test. The client was told on the same day.
