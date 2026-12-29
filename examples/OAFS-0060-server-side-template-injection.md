---
finding: OAFS-0060
finding_revision: 1
fictional: true
groups:
  - name: Reminder emails
    risk: high
    rationale: >-
      Any clinic employee could evaluate expressions on the server, but the engine blocked
      access to classes, and no way to run code was found.
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /api/reminders/preview, parameter: message, role: Clinic employee}
---

## Technical Details

The `message` parameter of `POST /api/reminders/preview` was evaluated by the FreeMarker template engine. The following request contained an expression:

```http
POST /api/reminders/preview HTTP/1.1
Host: clinic.example.com
Content-Type: application/json

{"message": "Hello ${7 * 191}, version ${.version}"}
```

The output contained the result of the expression and not its text:

```http
HTTP/1.1 200 OK
Content-Type: application/json

{"preview": "Hello 1,337, version 2.3.32"}
```

The expressions could reach the appointment and patient objects that the application passes to every template, including fields that the preview did not show.
