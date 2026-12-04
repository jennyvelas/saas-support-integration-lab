# API-TEST-002 — POST and Data Validation

## Objective

Validate contact creation, required fields, data types,
default values, and business validation rules.

## Environment

- Application: ConnectLab
- API Version: v1
- Framework: FastAPI
- Server: Uvicorn
- API Client: Postman

## Test Preconditions

- The application was restarted before baseline testing.
- Baseline Testing was completed.
- The initial contact IDs were 1, 2, and 3.
- No application restart occurred during testing.
- Requests were executed in sequential order.

## Endpoint

POST /api/v1/contacts

## Request Headers

Content-Type: application/json

## Controlled Test Results

| Request | Expected | Actual | Result |
|---|---|---|---|
| 08 - Create Contact | 201 | 201 | PASS |
| 09 - Missing Required Field | 422 | 422 | PASS |
| 10 - Invalid Data Type | 422 | 422 | PASS |
| 11 - Default Value | 201 | 201 | PASS |
| 12 - Invalid Email Format | 201 | 201 | PASS - Validation Gap |

## Expected Contact State After Testing

| ID | Name | Email | Status |
|---|---|---|---|
| 1 | John Smith | john@example.com | active |
| 2 | Sarah Johnson | sarah@example.com | active |
| 3 | Michael Brown | michael@example.com | inactive |
| 4 | David Miller | david@example.com | active |
| 5 | Laura Davis | laura@example.com | active |
| 6 | Robert Jones | invalid-email | active |

Total contacts: 6.

## Technical Findings

### Successful Contact Creation

Valid requests created new contact records.
GET requests were used to verify resource creation.

### Missing Required Field

The email field was missing from the request.
The API returned HTTP 422.

### Invalid Data Type

The name field received an integer instead of a string.
The API returned HTTP 422.

### Default Value

When the status field was omitted, the application
assigned the configured default value: active.

### Email Validation Gap

The API accepted an invalid email address because
the email field only validates the string data type.

Observed behavior: HTTP 201 Created.

### Duplicate Contact Records

During exploratory testing, multiple contacts with
identical names and email addresses were accepted
with different IDs.

The current implementation does not enforce
email uniqueness.

## Potential Business Impact

- Failed email notifications.
- Duplicate CRM records.
- Data quality issues.
- Integration and synchronization problems.

## Recommended Actions

- Confirm email format requirements.
- Confirm contact uniqueness requirements.
- Implement additional validation where required.
- Validate successful operations using GET requests.

## Evidence

- Postman collection: ConnectLab.postman_collection.json
- Screenshots: ../evidence/day-01/02-post/

## Conclusion

The API demonstrated its implemented contact creation
and request validation behavior.

Potential email format and duplicate record validation
gaps were identified during testing.