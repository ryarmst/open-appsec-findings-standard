---
finding: OAFS-0061
finding_revision: 1
fictional: true
groups:
  - name: Saved filter cookie
    risk: high
    rationale: >-
      Anyone on the internet could make the server create unexpected objects. No way to
      run code was found in the installed libraries.
    modifiers:
      - id: reachable-without-authentication
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: GET, path: /catalog, parameter: Cookie "filters", role: Unauthenticated}
---

## Technical Details

The `filters` cookie value in `GET /catalog` contained serialized data in the Java serialization format. The application deserialized it without restricting the types.

A request was sent with an object of the type `java.util.HashMap` that contained a `java.net.URL`, which the application does not use for this purpose:

```http
GET /catalog HTTP/1.1
Host: parts.example.com
Cookie: filters=rO0ABXNyABFqYXZhLnV0aWwuSGFzaE1hcA[shortened]
```

The following showed that the application created the object: the server looked up the made-up host name `d41f.tester.example`, which appeared only inside the object.

The application contained no library version with a publicly known combination of types that runs code.
