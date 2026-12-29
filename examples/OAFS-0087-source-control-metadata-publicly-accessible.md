---
finding: OAFS-0087
finding_revision: 1
fictional: true
groups:
  - name: Campaign site
    risk: high
    rationale: >-
      Anyone could rebuild the code, whose history contained a working database password.
    modifiers:
      - id: exposes-sensitive-data
    arrangement: single
    items:
      - type: public-file
        values: {url: https://campaign.example.com/.git/, content: Complete repository with history}
---

## Technical Details

The folder `https://campaign.example.com/.git/` could be read without signing in. The following response shows valid metadata:

```http
GET /.git/HEAD HTTP/1.1
Host: campaign.example.com

HTTP/1.1 200 OK
Content-Type: application/octet-stream

ref: refs/heads/main
```

It was possible to obtain the complete code with its history, after the client had agreed to this. The files did contain secrets: an earlier version had the password of the live database, which still worked.
