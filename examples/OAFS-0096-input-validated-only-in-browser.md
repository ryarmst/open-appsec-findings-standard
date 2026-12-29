---
finding: OAFS-0096
finding_revision: 1
fictional: true
groups:
  - name: Event registration
    risk: low
    rationale: The values led to wrong entries in the user's own registration only.
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: POST, path: /api/registrations, parameter: age_group, role: Participant}
      - type: http-endpoint
        values: {method: POST, path: /api/registrations, parameter: comment, role: Participant}
---

## Technical Details

The page refused certain values for the following fields. The server accepted them when they were sent directly:

| Endpoint | Field | Rule in the page | Accepted value |
| --- | --- | --- | --- |
| `POST /api/registrations` | `age_group` | One of four choices | `none` |
| `POST /api/registrations` | `comment` | At most 200 characters | Text with 50,000 characters |

For example:

```http
POST /api/registrations HTTP/1.1
Host: run.example.org
Content-Type: application/json
Cookie: session=[test session]

{"event": 12, "age_group": "none", "comment": "test"}

HTTP/1.1 201 Created
```

The value had the following effect: the registration appeared without an age group in the list for organizers.
