---
finding: OAFS-0011
finding_revision: 1
fictional: true
groups:
  - name: Prescriptions
    risk: high
    rationale: >-
      Any patient could read another patient's prescriptions by counting through
      sequential numbers.
    modifiers:
      - id: exposes-sensitive-data
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: GET, path: "/api/prescriptions/{id}", parameter: id, role: Patient}
      - type: graphql-operation
        values: {operation: query prescription, field: id, role: Patient}
  - name: Appointment reminders
    risk: low
    rationale: >-
      A patient could turn off another patient's reminder, but needed a random identifier
      that the application did not reveal.
    modifiers:
      - id: allows-modification
      - id: identifiers-are-hard-to-obtain
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: DELETE, path: "/api/reminders/{uuid}", parameter: uuid, role: Patient}
---

## Technical Details

The application did not check whether the user was authorized to access the `Prescription` object identified by the `id` parameter of `GET /api/prescriptions/{id}`.

Two accounts were used. `patient-a` requested a record that belonged to `patient-b`:

```http
GET /api/prescriptions/40217 HTTP/1.1
Host: clinic.example.com
```

The application returned the other account's record:

```http
HTTP/1.1 200 OK
Content-Type: application/json

{"id": 40217, "patient": "patient-b", "medicine": "Sample medicine 10 mg"}
```

Identifiers were sequential numbers. The `reminders` endpoint had the same problem but used random identifiers.
