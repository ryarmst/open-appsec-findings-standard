---
finding: OAFS-0089
finding_revision: 1
fictional: true
groups:
  - name: Environment file
    risk: critical
    rationale: >-
      Anyone could read a cloud storage key, which gave access to the documents of all
      customers.
    modifiers:
      - id: credentials-can-be-used
    arrangement: single
    items:
      - type: public-file
        values: {url: https://visa.example.com/.env, content: "Database password, session signing key, and cloud storage key"}
---

## Technical Details

The following files could be downloaded without signing in:

| URL | Content |
| --- | --- |
| `https://visa.example.com/.env` | Settings of the application, including secrets |

For example:

```http
GET /.env HTTP/1.1
Host: visa.example.com

HTTP/1.1 200 OK
Content-Type: application/octet-stream

APP_ENV=production
STORAGE_KEY=[removed]
```

The files contained the database password, the key that signs session tokens, and a cloud storage key. The credentials could be used from the internet in the case of the storage key, which the client confirmed. The database accepted connections only from the internal network.
