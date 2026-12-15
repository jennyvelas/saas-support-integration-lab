# ConnectLab – SaaS Technical Support & Integration Lab

## Project Overview

ConnectLab is an independent, hands-on technical support laboratory designed to simulate real-world SaaS application issues, REST API failures, authentication problems, data synchronization errors, event-driven integration incidents, application monitoring issues, and network connectivity problems.

The project demonstrates a structured approach to technical troubleshooting, incident investigation, root cause analysis, resolution validation, engineering escalation, and customer-facing technical communication.

## Project Highlights

| Category | Scope |
|---|---:|
| Saved Postman Requests | 81 |
| API Testing Modules | 9 |
| Postman Evidence Files | 72 |
| Datadog Evidence Files | 24 |
| Wireshark Evidence Files | 10 |
| Total Evidence Files | 106 |
| SQLite Database Tables | 5 |

## Technical Skills Demonstrated

### REST APIs and Integrations

- REST API troubleshooting.
- HTTP status code analysis.
- JSON request and response payload validation.
- CRUD operations.
- API Key and Bearer Token authentication.
- Role-Based Access Control (RBAC).
- Pagination and rate limiting troubleshooting.
- Webhook delivery and integration troubleshooting.
- CRM data mapping and synchronization analysis.
- Data reconciliation.
- Webhook recovery and idempotency.
- Duplicate event investigation.

### Application Observability

- Datadog Log Management.
- Application Performance Monitoring (APM).
- Distributed tracing.
- Python application instrumentation using ddtrace.
- Log and trace correlation.
- Trace Explorer and span analysis.
- Flame chart interpretation.
- Trace sampling investigation.
- Application error investigation.
- Python traceback analysis.
- Application recovery validation.

### Networking and Protocol Analysis

- Network interface identification.
- TCP/IP fundamentals.
- HTTP traffic inspection.
- TCP stream analysis.
- TCP three-way handshake analysis.
- TCP connectivity troubleshooting.
- TCP error and anomaly investigation.
- UDP traffic analysis.
- WebRTC traffic inspection.
- STUN and DTLS protocol analysis.
- RTP traffic filtering.
- Wireshark packet analysis.

### Database and Data Investigation

- Relational database fundamentals.
- SQLite database initialization.
- Data validation and reconciliation.
- Duplicate record investigation.
- Missing data identification.
- Account and user status investigation.
- Synchronization failure analysis.

### Technical Support and Incident Management

- Incident investigation.
- Root cause analysis.
- Issue reproduction.
- Evidence collection.
- Hypothesis testing.
- Problem isolation.
- Resolution validation.
- Technical documentation.
- Engineering escalation.
- Customer-facing technical communication.

## System Architecture

ConnectLab simulates a SaaS platform that manages customer accounts, users, contacts, call records, and integration events.

The laboratory includes a local REST API, a Postman testing collection, a SQLite database initialization script, simulated CRM and webhook scenarios, application observability exercises, network traffic analysis, and technical troubleshooting documentation.

### Architecture Overview

```mermaid
flowchart TD
    A[Postman API Client] --> B[FastAPI Application]
    B --> C[Authentication and RBAC]
    C --> D[Application Operations]
    D --> E[API Responses]

    B --> F[Application Logs and Traces]
    F --> G[Datadog Logs and APM]

    H[Simulated CRM and Webhook Scenarios] --> I[Integration Troubleshooting]
    J[SQLite Sample Database] --> K[Data Investigation]

    L[Network Traffic] --> M[Wireshark]
    M --> N[Protocol and Connectivity Analysis]

    E --> O[Technical Support Investigation]
    G --> O
    I --> O
    K --> O
    N --> O

    O --> P[Root Cause Analysis]
    P --> Q[Resolution and Validation]
    Q --> R[Documentation and Customer Communication]
```

The SQLite database provides sample records for data investigation. CRM and webhook scenarios represent controlled integration exercises rather than a production SaaS deployment.

Datadog and Wireshark provide additional diagnostic perspectives for investigating application behavior and network connectivity.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development and troubleshooting |
| FastAPI | REST API implementation |
| Uvicorn | Local application server |
| Postman | API testing and issue reproduction |
| SQLite | Relational database and sample data |
| JSON | Request and response payload analysis |
| HTTP | API communication and error analysis |
| Datadog | Log management, APM, and incident investigation |
| Datadog Agent | Collection of monitoring data |
| ddtrace | Python application instrumentation |
| Wireshark | Network traffic and protocol analysis |
| TCP/IP | Network communication and connectivity analysis |
| WebRTC | Real-time communication traffic analysis |
| STUN | NAT traversal investigation |
| DTLS | Secure datagram communication analysis |
| RTP | Real-time media traffic analysis |
| Git | Version control |
| GitHub | Project documentation and portfolio hosting |

## API Testing Collection

The project includes a Postman collection containing 81 saved requests organized into nine testing modules.

| Module | Requests |
|---|---:|
| Baseline Testing | 7 |
| POST and Data Validation | 5 |
| CRUD Operations | 12 |
| Authentication and Authorization | 11 |
| Role-Based Access Control | 13 |
| Pagination and Rate Limiting | 16 |
| Webhooks | 5 |
| CRM Data Mapping | 4 |
| Webhook Recovery and Idempotency | 8 |
| **Total** | **81** |

[View Postman Collection](api-testing/ConnectLab.postman_collection.json)

## Technical Testing Scenarios

### 1. Baseline Testing

- Application health checks.
- API availability validation.
- Endpoint accessibility.
- Contact retrieval.
- Invalid endpoint identification.
- Resource existence validation.

[View Evidence](evidence/day-01/01-baseline/)

### 2. POST and Data Validation

- Valid and invalid JSON payloads.
- Missing required fields.
- Incorrect data types.
- Default value behavior.
- Email format validation investigation.

[View Evidence](evidence/day-01/02-post/)

### 3. CRUD Operations

- Create, read, update, and delete operations.
- GET, POST, PUT, PATCH, and DELETE requests.
- PUT and PATCH request behavior.
- Resource existence validation.
- Repeated deletion attempts.
- Contact state verification.

[View Evidence](evidence/day-01/03-crud/)

### 4. Authentication and Authorization

- API Key authentication.
- Bearer Token authentication.
- Missing and invalid credentials.
- Incorrect authentication schemes.
- HTTP 401 troubleshooting.
- Authentication failure investigation.
- Authentication fix validation.

[View Evidence](evidence/day-01/04-authentication/)

### 5. Role-Based Access Control

The laboratory includes three simulated user roles:

- Administrator.
- Support Agent.
- Viewer.

Testing scenarios include:

- Resource access validation.
- Role permission restrictions.
- Unauthorized operations.
- HTTP 403 troubleshooting.
- Create, update, and delete permission validation.
- Insufficient permission incident investigation.

[View Evidence](evidence/day-01/05-RBAC/)

### 6. Pagination and Rate Limiting

#### Pagination

- Default pagination behavior.
- Page and limit parameters.
- Multiple-page data retrieval.
- Custom page sizes.
- Invalid pagination parameters.
- Out-of-range page requests.
- Missing records caused by incomplete pagination.

#### Rate Limiting

- Successful requests within allowed limits.
- HTTP 429 Too Many Requests.
- Retry-After header analysis.
- Rate limit recovery.
- Request retry considerations.

Pagination requests remain available in the Postman collection. Some corresponding screenshots are unavailable.

[View Rate Limiting Evidence](evidence/day-01/07-rate-limiting/)

### 7. Webhook Troubleshooting

- Event-driven integration concepts.
- Successful webhook delivery.
- Webhook endpoint configuration.
- Invalid callback URL investigation.
- Invalid webhook payload investigation.
- Duplicate webhook events.
- HTTP response analysis.
- Integration failure isolation.

[View Evidence](evidence/day-01/08-webhooks/)

### 8. CRM Data Mapping

- CRM synchronization validation.
- Field mapping failure investigation.
- Correct field mapping validation.
- Missing or incompatible data.
- Upsert operations.
- Existing contact updates.
- Data reconciliation.

[View Evidence](evidence/day-01/09-crm-mapping/)

### 9. Webhook Recovery and Idempotency

- CRM baseline validation before recovery.
- Original webhook event processing.
- Failed event recovery scenarios.
- Event replay.
- Duplicate webhook event investigation.
- Duplicate contact prevention.
- Existing contact updates.
- Final CRM state validation.
- Idempotency concepts in event-driven integrations.

[View Evidence](evidence/day-01/10-webhook-recovery-idempotency/)

## Application Observability and APM — Datadog

This module focuses on application monitoring, log investigation, distributed tracing, and evidence-based troubleshooting using Datadog.

### Datadog Agent and Log Management

Practical exercises include:

- Datadog Agent operational validation.
- Agent access denied investigation.
- Log access denied investigation.
- Log permission validation.
- Agent recovery.
- Application monitoring baseline validation.
- HTTP 401 log searches.
- Individual log attribute analysis.

### Application Performance Monitoring

Practical exercises include:

- Initial APM configuration.
- ddtrace installation.
- FastAPI application instrumentation.
- Instrumented application startup.
- APM Trace Explorer.
- Trace detail investigation.
- Flame chart interpretation.
- Span list analysis.
- Request execution analysis.

### Missing Trace Investigation

This scenario focuses on investigating an application that generates requests but does not display the expected traces in Datadog.

The investigation includes:

- Application request validation.
- Missing trace identification.
- Trace Explorer result validation.
- APM TCP connectivity testing.
- Tracer diagnostics.
- Trace sampling investigation.

### HTTP 500 Incident Investigation

This scenario focuses on investigating an application failure using logs, traces, and Python traceback information.

The investigation includes:

- Health check failure identification.
- HTTP 500 filtering.
- Log and trace correlation.
- APM trace inspection.
- Python traceback analysis.
- Root cause investigation.
- Application service recovery validation.

### Datadog Evidence

The repository includes 24 evidence files covering Datadog Agent diagnostics, Log Management, APM, distributed tracing, application instrumentation, and incident investigation.

[View Datadog Evidence](evidence/day-02/01-datadog/)

## Network and Protocol Troubleshooting — Wireshark

This module focuses on network traffic inspection, protocol analysis, and connectivity troubleshooting relevant to SaaS and real-time communication environments.

### Network Interface Analysis

- Network interface identification.
- Traffic capture interface selection.
- Network traffic observation.

### HTTP Traffic Analysis

- HTTP request inspection.
- HTTP response inspection.
- Request and response correlation.
- Application communication analysis.

### TCP Troubleshooting

- TCP stream inspection.
- Follow TCP Stream.
- TCP three-way handshake analysis.
- TCP connection establishment.
- TCP error investigation.
- Network anomaly analysis.

### WebRTC Traffic Analysis

- WebRTC traffic identification.
- UDP traffic analysis.
- STUN protocol inspection.
- DTLS protocol inspection.
- RTP traffic filtering.
- Real-time communication traffic investigation.

These exercises provide foundational network troubleshooting experience relevant to browser-based communication applications and SaaS environments.

They do not represent a complete production VoIP infrastructure or carrier-level deployment.

### Wireshark Evidence

The repository includes 10 evidence files covering network interfaces, HTTP, TCP, WebRTC, STUN, DTLS, RTP filtering, and UDP traffic analysis.

[View Wireshark Evidence](evidence/day-03/01-wireshark/)

## HTTP Status Code Reference

| Status Code | Meaning | Investigation Focus |
|---|---|---|
| 200 | OK | Successful request |
| 201 | Created | Resource creation |
| 204 | No Content | Successful request without a response body |
| 400 | Bad Request | Invalid request |
| 401 | Unauthorized | Missing or invalid authentication |
| 403 | Forbidden | Insufficient permissions |
| 404 | Not Found | Missing resource or incorrect endpoint |
| 422 | Unprocessable Content | Request data validation |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Internal Server Error | Server-side failure investigation |

These status codes provide a troubleshooting reference for the application and simulated integration scenarios.

## Incident Investigation

The laboratory incorporates controlled customer support incidents involving API behavior, authentication, permissions, pagination, and integration failures.

| Incident | Investigation Focus |
|---|---|
| INC-002 | Incomplete contact retrieval and pagination |
| INC-003 | Webhook endpoint configuration and synchronization failure |
| INC-004 | API authentication failure |
| INC-005 | Insufficient role permissions |

Additional technical investigation exercises include:

- Datadog Agent access and log permission issues.
- Missing APM traces.
- Trace sampling configuration.
- HTTP 500 application failures.
- Python traceback analysis.
- TCP connectivity investigation.
- Webhook recovery and duplicate event prevention.

The investigation process emphasizes distinguishing application defects from configuration issues, authentication failures, permission restrictions, network problems, and external integration failures.

## Troubleshooting Methodology

The project follows a structured technical support workflow.

### 1. Understand the Issue

- Identify the reported behavior.
- Understand the expected behavior.
- Determine when the issue started.
- Identify recent configuration changes.

### 2. Determine Scope and Impact

- Identify affected users or accounts.
- Determine affected application components.
- Assess business impact.
- Establish whether the issue is isolated or widespread.

### 3. Gather Evidence

Depending on the issue, collect:

- Error messages.
- HTTP status codes.
- Request and response payloads.
- Timestamps.
- Application logs.
- Distributed traces.
- Account configuration.
- Authentication details.
- Network traffic.
- Reproduction steps.

### 4. Reproduce and Validate

- Reproduce API behavior using Postman.
- Validate configuration and permissions.
- Review application logs and traces.
- Compare expected and actual results.
- Inspect network communication when relevant.

### 5. Isolate the Issue

Determine whether the issue originates from:

- Client application.
- Authentication.
- Authorization.
- Application configuration.
- API endpoint.
- Request payload.
- Database or data mapping.
- External integration.
- Application infrastructure.
- Network connectivity.

### 6. Identify Root Cause

- Formulate hypotheses.
- Test each hypothesis systematically.
- Correlate available evidence.
- Identify the underlying cause when supported by evidence.
- Distinguish confirmed findings from assumptions.

### 7. Resolve or Escalate

- Recommend or implement an appropriate resolution.
- Provide a temporary workaround when available.
- Escalate confirmed application defects to Engineering.
- Obtain authorization before making sensitive customer account changes.

### 8. Validate Recovery

- Repeat the original request or operation.
- Confirm the expected application behavior.
- Validate affected records.
- Review logs or traces for recurring errors.
- Confirm recovery with the customer when applicable.

### 9. Document and Communicate

- Document the investigation.
- Record the root cause or current findings.
- Explain the resolution.
- Provide customer-facing communication.
- Document remaining risks or follow-up actions.

### Troubleshooting Workflow

```mermaid
flowchart TD
    A[Customer Reports an Issue] --> B[Understand Issue and Impact]
    B --> C[Gather Evidence]
    C --> D[Reproduce and Validate]
    D --> E[Formulate Hypotheses]
    E --> F[Isolate Affected Component]
    F --> G{Root Cause Confirmed?}
    G -->|No| C
    G -->|Yes| H{Support Can Resolve?}
    H -->|Yes| I[Implement Resolution]
    H -->|No| J[Escalate to Engineering]
    J --> K[Track Resolution]
    I --> L[Validate Recovery]
    K --> L
    L --> M[Document Findings]
    M --> N[Communicate with Customer]
```

## Engineering Escalation

When an issue requires engineering assistance, the escalation should include:

- Incident summary.
- Customer and business impact.
- Affected application components.
- Environment details.
- Relevant timestamps.
- Reproduction steps.
- Expected behavior.
- Actual behavior.
- HTTP status codes.
- Relevant request and response payloads.
- Application logs.
- Trace identifiers when available.
- Python traceback information.
- Network diagnostic findings when relevant.
- Troubleshooting actions already performed.
- Confirmed findings and remaining hypotheses.
- Available workarounds.

The objective is to provide sufficient technical context for Engineering to continue the investigation without unnecessarily repeating the initial troubleshooting process.

## Database Investigation

The project includes a SQLite initialization script containing five related tables.

| Table | Purpose |
|---|---|
| accounts | Customer account information |
| users | User roles and account relationships |
| contacts | Contact records and synchronization status |
| call_logs | Simulated call records and SIP errors |
| webhook_events | Event delivery status and retry information |

The sample dataset contains 33 simulated records.

### Investigation Scenarios

- Duplicate contact records.
- Missing email addresses.
- Failed synchronization.
- Pending synchronization.
- Inactive users.
- Suspended accounts.
- Simulated SIP call failures.
- Webhook delivery failures.
- Event retry counts.
- Account and user relationship validation.

The database provides sample data for technical support investigation exercises. It is not presented as a production database.

[View Database Setup Script](database/setup_database.py)

## Python Traceback Analysis

The laboratory covers the interpretation of common Python exceptions.

| Exception | Investigation Focus |
|---|---|
| KeyError | Missing dictionary key or expected data |
| NameError | Undefined variable or identifier |
| TimeoutError | Operation exceeding its allowed execution time |

The troubleshooting approach focuses on identifying:

- Exception type.
- Error message.
- Affected file.
- Line number.
- Function or operation.
- Relevant request context.
- Potential root cause.

Traceback information can be correlated with API responses, application logs, and distributed traces to support incident investigation and engineering escalation.

## Diagnostic Tools and Their Roles

| Tool | Primary Troubleshooting Purpose |
|---|---|
| Postman | Reproduce API requests and validate responses |
| Datadog Logs | Investigate recorded application events and errors |
| Datadog APM | Analyze request execution, traces, spans, and application failures |
| Wireshark | Inspect network traffic and communication behavior |
| SQLite | Investigate sample records and data relationships |
| Git | Track application and documentation changes |

These tools provide complementary perspectives during technical investigations.

For example, Postman can reproduce an HTTP 500 response, Datadog can provide application-level diagnostic information, and Wireshark can help investigate underlying communication behavior when network connectivity is suspected.

## Repository Structure

```text
saas-support-integration-lab/
|
|-- application/
|   |-- main.py
|
|-- api-testing/
|   |-- ConnectLab.postman_collection.json
|   |-- API-TEST-001.md
|   |-- API-TEST-002.md
|   |-- API-TEST-003.md
|
|-- database/
|   |-- setup_database.py
|
|-- evidence/
|   |-- day-01/
|   |   |-- 01-baseline/
|   |   |-- 02-post/
|   |   |-- 03-crud/
|   |   |-- 04-authentication/
|   |   |-- 05-RBAC/
|   |   |-- 07-rate-limiting/
|   |   |-- 08-webhooks/
|   |   |-- 09-crm-mapping/
|   |   |-- 10-webhook-recovery-idempotency/
|   |
|   |-- day-02/
|   |   |-- 01-datadog/
|   |
|   |-- day-03/
|       |-- 01-wireshark/
|
|-- .gitignore
|-- requirements.txt
|-- README.md
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later, subject to dependency compatibility.
- Git.
- Postman.

Datadog and Wireshark are additional tools used for the observability and network analysis exercises. They are not required to start the local REST API.

### 1. Clone the Repository

```bash
git clone https://github.com/jennyvelas/saas-support-integration-lab.git
cd saas-support-integration-lab
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```cmd
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize the Sample Database

```bash
python database/setup_database.py
```

### 5. Start the Application

```bash
python -m uvicorn application.main:app --reload
```

### 6. Access the API

Local application server:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 7. Import the Postman Collection

Import the following file into Postman:

```text
api-testing/ConnectLab.postman_collection.json
```

Configure the collection's base URL to point to:

```text
http://127.0.0.1:8000
```

Some requests depend on application state, authentication credentials, previously created resources, or the execution of earlier requests.

### Optional Observability and Network Analysis Tools

The observability exercises use Datadog Agent and ddtrace instrumentation.

The network troubleshooting exercises use Wireshark.

External monitoring infrastructure, Datadog account credentials, and account-specific configuration are not included in the repository.

Additional configuration is required to reproduce these exercises in a separate environment.

## Laboratory Credentials

The following credentials are intentionally simulated for local educational testing.

| Authentication Type | Test Credential |
|---|---|
| API Key | connectlab-test-key |
| Administrator Token | connectlab-admin-token |
| Support Agent Token | connectlab-agent-token |
| Viewer Token | connectlab-viewer-token |

These credentials must never be used in production environments.

## Evidence and Documentation

The laboratory includes 106 graphical evidence files distributed across three technical areas.

### Day 01 — REST APIs and Integrations

| Module | Evidence Files |
|---|---:|
| Baseline Testing | 7 |
| POST and Data Validation | 5 |
| CRUD Operations | 12 |
| Authentication and Authorization | 11 |
| Role-Based Access Control | 16 |
| Rate Limiting | 3 |
| Webhooks | 4 |
| CRM Data Mapping | 5 |
| Webhook Recovery and Idempotency | 9 |
| **Total** | **72** |

[View REST API and Integration Evidence](evidence/day-01/)

### Day 02 — Application Observability

| Module | Evidence Files |
|---|---:|
| Datadog Agent, Logs, APM, and Incident Investigation | 24 |
| **Total** | **24** |

[View Datadog Evidence](evidence/day-02/01-datadog/)

### Day 03 — Network Troubleshooting

| Module | Evidence Files |
|---|---:|
| Wireshark and Protocol Analysis | 10 |
| **Total** | **10** |

[View Wireshark Evidence](evidence/day-03/01-wireshark/)

### Total Evidence Inventory

| Technical Area | Evidence Files |
|---|---:|
| Postman | 72 |
| Datadog | 24 |
| Wireshark | 10 |
| **Total** | **106** |

## Security Considerations

- The laboratory uses simulated customer information.
- Local authentication credentials are intended exclusively for educational testing.
- Local database files are excluded from version control.
- Virtual environments, application logs, and common secret files are excluded through .gitignore.
- Real API keys and external account credentials must not be committed.
- Diagnostic evidence should be reviewed and sanitized before public distribution.
- Sensitive network information should be redacted from packet analysis screenshots.
- External monitoring credentials are not required to start the local REST API.
- The application is intended for controlled educational use, not production deployment.

## Project Limitations

- ConnectLab is a controlled educational environment.
- The application does not represent a production SaaS platform.
- CRM and webhook scenarios simulate integration behavior.
- The SQLite dataset is intended for sample data investigation.
- Some pagination and rate limiting screenshots are unavailable.
- The Postman collection contains 81 saved requests, which do not constitute an independently verified automated test suite.
- Datadog and Wireshark exercises are documented through captured evidence.
- External monitoring infrastructure and account configurations are not included.
- Network analysis exercises do not represent a complete production VoIP deployment.
- Installation in a clean environment has not been independently validated.

## Project Outcomes

ConnectLab demonstrates hands-on technical support practice across multiple diagnostic layers.

The project covers:

- REST API troubleshooting.
- Authentication and authorization.
- Data validation and synchronization.
- Webhook troubleshooting.
- CRM data mapping.
- Rate limiting and pagination.
- Webhook recovery and idempotency.
- Application observability.
- Log and distributed trace investigation.
- Network traffic analysis.
- Database investigation.
- Root cause analysis.
- Engineering escalation.
- Technical documentation.
- Customer-facing technical communication.

The laboratory emphasizes systematic problem-solving, evidence-based investigation, reproducible testing, and effective technical communication.

## Project Status

Portfolio laboratory covering REST APIs, SaaS integrations, application observability, network troubleshooting, database investigation, and technical support incident management.

The current project includes:

- 81 saved Postman requests.
- 9 API testing modules.
- 106 graphical evidence files.
- FastAPI application source code.
- SQLite sample database initialization script.
- Technical testing documentation.
- Incident investigation exercises.
- Datadog monitoring and APM evidence.
- Wireshark network analysis evidence.

## Author

Jenny Velasquez

Technical Support | SaaS Applications | API Troubleshooting | Application Observability | Networking | Cybersecurity

GitHub: https://github.com/jennyvelas

## Disclaimer

ConnectLab is an independent educational project using simulated customer data and controlled technical scenarios.

It is not affiliated with any commercial SaaS provider and is not intended for production use.