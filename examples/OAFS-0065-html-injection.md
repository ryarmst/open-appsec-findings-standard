---
finding: OAFS-0065
finding_revision: 1
fictional: true
groups:
  - name: Invitation emails
    risk: medium
    rationale: >-
      Anyone could register and send emails with their own links to any recipient. The
      messages came from the genuine mail system of the application.
    modifiers:
      - id: reaches-people-directly
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /api/invitations, parameter: team_name, role: Member}
---

## Technical Details

The `team_name` parameter of `POST /api/invitations` was included in the invitation email, within the text of the first paragraph. The following request added markup:

```http
POST /api/invitations HTTP/1.1
Host: teams.example.com
Content-Type: application/json

{"email": "recipient@example.net", "team_name": "<a href='https://attacker.example/'>Confirm your account</a>"}
```

The output contained the markup unchanged:

```html
<p>You have been invited to join <a href='https://attacker.example/'>Confirm your account</a>.</p>
```

Script did not run, because the email programs tested do not run it. The markup allowed a link of the attacker's choice in a message from `notifications@teams.example.com`.
