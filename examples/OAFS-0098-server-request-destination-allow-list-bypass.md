---
finding: OAFS-0098
finding_revision: 1
fictional: true
groups:
  - name: Webhook test
    risk: high
    rationale: >-
      The server followed a redirect to the metadata service, which returned temporary
      credentials of the server.
    modifiers:
      - id: reaches-credential-service
      - id: response-is-returned
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /api/webhooks/test, parameter: url, role: Administrator of a customer}
---

## Technical Details

The `url` parameter of `POST /api/webhooks/test` controlled where the server connected. The application refused `http://169.254.169.254/`, but accepted `https://tester.example/redirect`:

```http
POST /api/webhooks/test HTTP/1.1
Host: forms.example.com
Content-Type: application/json
Authorization: Bearer [test token]

{"url": "https://tester.example/redirect"}
```

The server then contacted the metadata service of the cloud platform, because the test host answered with a redirect to it. This was confirmed by the response, which contained the name of a role and temporary credentials. The response was returned to the user as the result of the test.

The check failed because it was made only for the first URL and not for the destination of the redirect. The credentials were not used, and the client was told at once.
