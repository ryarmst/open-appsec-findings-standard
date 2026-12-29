---
finding: OAFS-0112
finding_revision: 1
fictional: true
groups:
  - name: Account changes
    risk: high
    rationale: >-
      A link from another site was enough to change the email address of a signed-in user,
      because the browser sent the session cookie. A password reset then gives control of
      the account.
    modifiers:
      - id: override-avoids-control
      - id: grants-account-control
      - id: get-requests-can-state-method
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /account/email, parameter: _method, role: Member}
---

## Technical Details

The application handled requests by the method stated in the `_method` parameter. The following request was sent as `GET` and handled as `POST`:

```http
GET /account/email?_method=POST&email=tester%40example.com HTTP/1.1
Host: library.example.org
Cookie: session=[test session]

HTTP/1.1 200 OK
Content-Type: text/html

<p>Your email address was changed.</p>
```

The following methods could be stated: `POST`, `PUT`, and `DELETE`. Without the override, the same request returned the page with the form and changed nothing.

The override avoided the following control: the session cookie had the attribute `SameSite=Lax`, which was the only protection against request forgery. A link on a page of another site changed the address of the test account. The application did not ask for confirmation and sent the next password reset link to the new address.
