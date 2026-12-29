---
finding: OAFS-0085
finding_revision: 1
fictional: true
groups:
  - name: Import log
    risk: high
    rationale: >-
      Anyone could download a log with names, addresses, and bank details of customers.
    modifiers:
      - id: exposes-sensitive-data
    arrangement: single
    items:
      - type: public-file
        values: {url: https://donate.example.org/import/import.log, content: Names and bank details from the last import}
---

## Technical Details

The following files could be downloaded without signing in:

| URL | Content |
| --- | --- |
| `https://donate.example.org/import/import.log` | Names, addresses, and bank details from the last import |

For example:

```http
GET /import/import.log HTTP/1.1
Host: donate.example.org
Range: bytes=0-199

HTTP/1.1 206 Partial Content
Content-Type: text/plain

2026-03-02 04:10:07 INFO row 1 name="[removed]" account="[removed]" imported
```

Only the first 200 bytes were requested. The client was told on the same day.
