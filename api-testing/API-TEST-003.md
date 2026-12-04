# API-TEST-003 — CRUD Operations

## Objective

Validate full updates, partial updates, resource
deletion, request validation, and error handling.

## Test Preconditions

- Baseline Testing was completed.
- POST and Data Validation testing was completed.
- Six contacts existed before CRUD testing.
- Contact IDs 1 through 6 were available.
- Requests were executed in sequential order.
- The application was not restarted during testing.

## Controlled Test Results

| Request | Expected | Actual | Result |
|---|---|---|---|
| 13 - Replace Contact | 200 | 200 | PASS |
| 14 - Incomplete PUT | 422 | 422 | PASS |
| 15 - Partial Update | 200 | 200 | PASS |
| 16 - Contact Not Found | 404 | 404 | PASS |
| 17 - Delete Contact | 204 | 204 | PASS |
| 18 - Repeat Deletion | 404 | 404 | PASS |
| 19 - Verify Deleted Contact | 404 | 404 | PASS |
| 20 - Replace Existing Contact | 200 | 200 | PASS |
| 21 - Incomplete PUT Existing Contact | 422 | 422 | PASS |
| 22 - Update Existing Contact | 200 | 200 | PASS |
| 23 - Verify Updated Contact | 200 | 200 | PASS |

## Technical Findings

### Full Resource Update

PUT successfully updated all editable contact fields.

### Incomplete PUT Request

The API requires name, email, and status for PUT.

A request containing only the status field returned
HTTP 422 because required fields were missing.

### Partial Resource Update

PATCH successfully modified individual fields
without replacing the remaining contact information.

### Missing Resource

Requests targeting contact ID 999 returned HTTP 404.

### Successful Resource Deletion

DELETE /api/v1/contacts/3 returned HTTP 204.

A subsequent GET request confirmed that the
deleted resource was no longer available.

### Repeated Deletion and Idempotency

Repeating the DELETE request returned HTTP 404.

The final resource state remained unchanged:
contact ID 3 was absent.

Different response codes do not invalidate the
idempotent behavior of DELETE.

## Exploratory Testing Findings

During the initial exploratory execution,
contact ID 1 was unavailable.

PUT and PATCH requests targeting that contact
returned HTTP 404.

GET /api/v1/contacts confirmed the resource
was missing.

The issue was related to test data availability,
not an API update defect.

A controlled execution was subsequently performed
using a known initial application state.

## Expected Final Application State

| ID | Name | Email | Status |
|---|---|---|---|
| 1 | John Smith Updated | john.updated@example.com | active |
| 2 | Sarah Johnson Updated | sarah.updated@example.com | active |
| 4 | David Miller | david@example.com | active |
| 5 | Laura Davis | laura@example.com | active |
| 6 | Robert Jones | invalid-email | active |

Total contacts: 5.

Contact ID 3 was successfully deleted.

## Known Limitations

- Contact records are stored in memory.
- Application restarts reset contact data.
- Email format validation is not implemented.
- Duplicate email addresses are accepted.
- Contact status values are not restricted.
- PATCH accepts explicit null values.
- Deleted IDs may be reused under certain conditions.

## Key Lessons

- Verify test preconditions before execution.
- PUT and PATCH have different validation requirements.
- Identical HTTP codes may have different causes.
- Use GET requests to validate resource modifications.
- Successful HTTP responses do not guarantee
  compliance with business requirements.
- Idempotency refers to the intended resource effect,
  not necessarily identical HTTP responses.

## Evidence

- Postman collection: ConnectLab.postman_collection.json
- Screenshots: ../evidence/day-01/03-crud/

## Conclusion

The controlled execution validated full updates,
partial updates, deletion, and negative test scenarios.

Exploratory findings demonstrated the importance of
test data management and evidence-based troubleshooting.