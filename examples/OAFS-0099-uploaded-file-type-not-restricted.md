---
finding: OAFS-0099
finding_revision: 1
fictional: true
groups:
  - name: Application documents
    risk: critical
    rationale: Anyone could upload a script that the web server ran.
    modifiers:
      - id: server-runs-file
      - id: reachable-without-authentication
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: POST, path: /careers/apply, parameter: resume, role: Unauthenticated}
  - name: Profile picture
    risk: low
    rationale: The file was stored in a separate service and could be opened only by the user.
    modifiers:
      - id: only-uploader-can-open-file
    arrangement: single
    items:
      - type: http-endpoint
        values: {method: PUT, path: /api/me/picture, parameter: file, role: Employee}
---

## Technical Details

The `POST /careers/apply` function is meant for PDF documents. It accepted the following files:

| File | Content | Result |
| --- | --- | --- |
| `test.php` | Script that prints a fixed text | Stored and run by the web server |

For example:

```http
POST /careers/apply HTTP/1.1
Host: jobs.example.com
Content-Type: multipart/form-data; boundary=x

--x
Content-Disposition: form-data; name="resume"; filename="test.php"
Content-Type: application/pdf

<?php echo "upload-test";
--x--

HTTP/1.1 200 OK
```

The files were stored at `/uploads/` in the published folder and could be opened by anyone. A request for `/uploads/test.php` returned the text `upload-test`. The file was removed after the test.

The `PUT /api/me/picture` function accepted a text file named `picture.png`. It was stored in a separate service and could be opened only by the user.
