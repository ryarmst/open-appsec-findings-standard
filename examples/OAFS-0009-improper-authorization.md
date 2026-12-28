---
finding: OAFS-0009
finding_revision: 1
fictional: true
groups:
  - name: Account administration
    risk: critical
    rationale: >-
      Any signed-in student could create an administrator account and take control of the
      application.
    modifiers:
      - id: allows-modification
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /api/admin/users, role: Student}
  - name: Student records
    risk: high
    rationale: Any student could read other students' grades and disability support plans.
    modifiers:
      - id: exposes-sensitive-data
    arrangement: set
    items:
      - type: http-endpoint
        values: {method: GET, path: "/api/students/{id}/grades", parameter: id, role: Student}
      - type: http-endpoint
        values: {method: GET, path: "/api/students/{id}/support-plan", parameter: id, role: Student}
  - name: Timetable layout
    risk: low
    rationale: Students could change a shared display setting that staff could easily restore.
    modifiers:
      - id: failure-is-contained
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: PUT, path: /api/timetable/layout, role: Student}
---

## Technical Details

Authorization was not enforced consistently in the campus API. A user with the `Student` role was able to:

- use functions intended for other roles, such as `POST /api/admin/users`
- act on records that belonged to other users, such as `GET /api/students/{id}/grades`

Of 36 operations tested, 21 lacked correct authorization. The following request and response show one case:

```http
POST /api/admin/users HTTP/1.1
Host: campus.example.com
Content-Type: application/json

{"username": "test-admin", "role": "administrator"}

HTTP/1.1 201 Created
Content-Type: application/json

{"id": 913, "username": "test-admin", "role": "administrator"}
```

The shared cause appeared to be a gateway rule that checked only whether the user was signed in. The test account was deleted after testing.
