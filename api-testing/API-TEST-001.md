# API-TEST-001 — REST API Baseline Testing

## Objective

Validate REST API behavior under valid and invalid
request conditions using Postman.

## Environment

- Application: ConnectLab
- API Version: v1
- Server: Uvicorn
- Framework: FastAPI
- API Client: Postman
- Base URL: http://127.0.0.1:8000

## Test Results

| Test | Expected | Actual | Result |
|---|---|---|---|
| Health Check | 200 | 200 | PASS |
| Application Info | 200 | 200 | PASS |
| Get All Contacts | 200 | 200 | PASS |
| Get Contact by ID | 200 | 200 | PASS |
| Contact Not Found | 404 | 404 | PASS |
| Invalid Contact ID | 422 | 422 | PASS |
| Invalid Endpoint | 404 | 404 | PASS |

## Technical Findings

### Resource Not Found — HTTP 404

- Request: GET /api/v1/contacts/999
- Root Cause: The requested contact ID does not exist.
- Recommended Action: Verify the contact ID and confirm
  that the resource exists.

### Invalid Data Type — HTTP 422

- Request: GET /api/v1/contacts/abc
- Root Cause: The contact ID requires an integer value.
- Recommended Action: Correct the path parameter
  according to the API documentation.

### Invalid API Route — HTTP 404

- Request: GET /api/v2/contacts
- Root Cause: The requested API version and route
  are not implemented.
- Recommended Action: Verify the supported API version
  and endpoint in the documentation.

## Key Lessons

- Identical HTTP status codes can have different causes.
- Response bodies provide important diagnostic evidence.
- Path parameters must comply with expected data types.
- API documentation helps identify supported endpoints.
- Negative testing validates application error handling.

## Evidence

- Postman collection: ConnectLab.postman_collection.json
- Screenshots: ../evidence/day-01/

## Conclusion

All seven tests returned the expected HTTP status codes.
The API demonstrated the expected behavior under the
tested conditions.