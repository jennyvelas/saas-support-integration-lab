import logging
import json
import uuid
from pathlib import Path
from datetime import datetime, timezone
import requests
import time
from threading import Lock
from fastapi import FastAPI, HTTPException, Depends, Query, Request
from fastapi.security import (
    APIKeyHeader,
    HTTPBearer,
    HTTPAuthorizationCredentials)
from pydantic import BaseModel
import math

app = FastAPI(
    title="ConnectLab API",
    description="SaaS Technical Support Training Environment",
    version="1.0.0"
)

# Simulated customer records
contacts = [
    {
        "id": 1,
        "name": "John Smith",
        "email": "john@example.com",
        "status": "active"
    },
    {
        "id": 2,
        "name": "Sarah Johnson",
        "email": "sarah@example.com",
        "status": "active"
    },
    {
        "id": 3,
        "name": "Michael Brown",
        "email": "michael@example.com",
        "status": "inactive"
    }
]


@app.get("/")
def home():
    return {
        "application": "ConnectLab",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "ConnectLab API"
    }


@app.get("/api/v1/contacts")
def get_contacts():
    return {
        "total": len(contacts),
        "contacts": contacts
    }


@app.get("/api/v1/contacts/{contact_id}")
def get_contact(contact_id: int):
    for contact in contacts:
        if contact["id"] == contact_id:
            return contact

    raise HTTPException(
        status_code=404,
        detail="Contact not found"
    )

class ContactCreate(BaseModel):
    name: str
    email: str
    status: str = "active"


@app.post("/api/v1/contacts", status_code=201)
def create_contact(contact: ContactCreate):

    new_id = max(
        (c["id"] for c in contacts),
        default=0
    ) + 1

    new_contact = {
        "id": new_id,
        "name": contact.name,
        "email": contact.email,
        "status": contact.status
    }

    contacts.append(new_contact)

    return new_contact

    # PUT - Full contact update

class ContactReplace(BaseModel):
    name: str
    email: str
    status: str


@app.put("/api/v1/contacts/{contact_id}")
def replace_contact(contact_id: int, contact: ContactReplace):

    for existing_contact in contacts:
        if existing_contact["id"] == contact_id:

            existing_contact.update(contact.model_dump())

            return existing_contact

    raise HTTPException(
        status_code=404,
        detail="Contact not found"
    )


# PATCH - Partial contact update

class ContactUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    status: str | None = None


@app.patch("/api/v1/contacts/{contact_id}")
def update_contact(contact_id: int, contact: ContactUpdate):

    for existing_contact in contacts:
        if existing_contact["id"] == contact_id:

            update_data = contact.model_dump(
                exclude_unset=True
            )

            existing_contact.update(update_data)

            return existing_contact

    raise HTTPException(
        status_code=404,
        detail="Contact not found"
    )


# DELETE - Remove a contact

@app.delete("/api/v1/contacts/{contact_id}", status_code=204)
def delete_contact(contact_id: int):

    for existing_contact in contacts:
        if existing_contact["id"] == contact_id:

            contacts.remove(existing_contact)

            return

    raise HTTPException(
        status_code=404,
        detail="Contact not found"
    )

    # ==========================================
# API Key Authentication
# ==========================================

VALID_API_KEY = "connectlab-test-key"

api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


def verify_api_key(
    api_key: str | None = Depends(api_key_header)
):

    if api_key is None:
        raise HTTPException(
            status_code=401,
            detail="API key is missing"
        )

    if api_key != VALID_API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )

    return api_key


@app.get("/api/v1/account")
def get_account(
    api_key: str = Depends(verify_api_key)
):

    return {
        "account_id": 1001,
        "company": "ConnectLab Demo",
        "plan": "Professional",
        "status": "active"
    }

    # ==========================================
# Bearer Token Authentication
# ==========================================

VALID_TOKENS = {
    "connectlab-admin-token": {
        "id": 1,
        "name": "Admin User",
        "email": "admin@connectlab.example",
        "role": "admin"
    },
    "connectlab-agent-token": {
        "id": 2,
        "name": "Support Agent",
        "email": "agent@connectlab.example",
        "role": "agent"
    },
    "connectlab-viewer-token": {
        "id": 3,
        "name": "Viewer User",
        "email": "viewer@connectlab.example",
        "role": "viewer"
    }
}

bearer_scheme = HTTPBearer(auto_error=False)


def verify_bearer_token(
    credentials: HTTPAuthorizationCredentials | None = Depends(
        bearer_scheme
    )
):
    if credentials is None:
        raise HTTPException(
            status_code=401,
            detail="Bearer token is missing or invalid authentication scheme",
            headers={"WWW-Authenticate": "Bearer"}
        )

    token = credentials.credentials

    if token not in VALID_TOKENS:
        raise HTTPException(
            status_code=401,
            detail="Invalid bearer token",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return VALID_TOKENS[token]


@app.get("/api/v1/profile")
def get_profile(
    current_user: dict = Depends(verify_bearer_token)
):
    return current_user

# ==========================================
# Role-Based Access Control (RBAC)
# ==========================================

ROLE_PERMISSIONS = {
    "admin": ["read", "create", "update", "delete"],
    "agent": ["read", "create", "update"],
    "viewer": ["read"]
}


def require_permission(permission: str):

    def check_permission(
        current_user: dict = Depends(verify_bearer_token)
    ):
        role = current_user["role"]

        permissions = ROLE_PERMISSIONS.get(role, [])

        if permission not in permissions:
            raise HTTPException(
                status_code=403,
                detail=f"Insufficient permissions: {permission} required"
            )

        return current_user

    return check_permission


@app.get("/api/v1/secure/contacts")
def secure_get_contacts(
    current_user: dict = Depends(require_permission("read"))
):
    return get_contacts()


@app.post("/api/v1/secure/contacts", status_code=201)
def secure_create_contact(
    contact: ContactCreate,
    current_user: dict = Depends(require_permission("create"))
):
    return create_contact(contact)


@app.put("/api/v1/secure/contacts/{contact_id}")
def secure_replace_contact(
    contact_id: int,
    contact: ContactReplace,
    current_user: dict = Depends(require_permission("update"))
):
    return replace_contact(contact_id, contact)


@app.patch("/api/v1/secure/contacts/{contact_id}")
def secure_update_contact(
    contact_id: int,
    contact: ContactUpdate,
    current_user: dict = Depends(require_permission("update"))
):
    return update_contact(contact_id, contact)


@app.delete("/api/v1/secure/contacts/{contact_id}", status_code=204)
def secure_delete_contact(
    contact_id: int,
    current_user: dict = Depends(require_permission("delete"))
):
    return delete_contact(contact_id)

# ==========================================
# Pagination
# ==========================================

paginated_contacts = [
    {
        "id": i,
        "name": f"Contact {i}",
        "email": f"contact{i}@example.com",
        "status": "active"
    }
    for i in range(1, 251)
]

@app.get("/api/v1/paginated/contacts")
def get_paginated_contacts(
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=100, ge=1, le=100)
):
    total = len(paginated_contacts)

    offset = (page - 1) * limit

    total_pages = math.ceil(total / limit)

    results = paginated_contacts[offset:offset + limit]

    return {
        "total": total,
        "current_page": page,
        "limit": limit,
        "total_pages": total_pages,
        "has_next": page < total_pages,
        "has_previous": page > 1,
        "returned_count": len(results),
        "contacts": results
    }

# ==========================================
# RATE LIMITING
# ==========================================

RATE_LIMIT = 5
RATE_LIMIT_WINDOW = 60

rate_limit_state = {
    "window_start": None,
    "request_count": 0
}

rate_limit_lock = Lock()

def check_rate_limit():

    with rate_limit_lock:

        current_time = time.monotonic()

        window_start = rate_limit_state["window_start"]

        if (
            window_start is None
            or current_time - window_start >= RATE_LIMIT_WINDOW
        ):
            rate_limit_state["window_start"] = current_time
            rate_limit_state["request_count"] = 0

        elapsed_time = (
            current_time - rate_limit_state["window_start"]
        )

        if rate_limit_state["request_count"] >= RATE_LIMIT:

            retry_after = math.ceil(
                RATE_LIMIT_WINDOW - elapsed_time
            )

            raise HTTPException(
                status_code=429,
                detail="Rate limit exceeded",
                headers={
                    "Retry-After": str(retry_after)
                }
            )

        rate_limit_state["request_count"] += 1

        return {
            "limit": RATE_LIMIT,
            "remaining": (
                RATE_LIMIT - rate_limit_state["request_count"]
            ),
            "window_seconds": RATE_LIMIT_WINDOW
        }


@app.get("/api/v1/rate-limited/contacts")
def get_rate_limited_contacts(
    rate_info: dict = Depends(check_rate_limit)
):
    return {
        "status": "success",
        "rate_limit": rate_info,
        "total": len(paginated_contacts),
        "contacts": paginated_contacts[:10]
    }


# ==========================================
# WEBHOOKS
# ==========================================

processed_events = set()
crm_contacts = {}


class WebhookEvent(BaseModel):
    event_id: str
    event: str
    timestamp: str
    data: ContactCreate


class WebhookTrigger(BaseModel):
    callback_url: str = (
        "http://127.0.0.1:8000/webhooks/contacts"
    )
    data: ContactCreate


# WEBHOOK RECEIVER

@app.post("/webhooks/contacts")
def receive_webhook(payload: WebhookEvent):

    if payload.event != "contact.created":
        raise HTTPException(
            status_code=422,
            detail="Unsupported event type"
        )

    if payload.event_id in processed_events:
        return {
            "status": "duplicate_ignored",
            "event_id": payload.event_id
        }

    crm_contacts[payload.data.email] = (
        payload.data.model_dump()
    )

    processed_events.add(payload.event_id)

    return {
        "status": "processed",
        "event_id": payload.event_id,
        "event": payload.event,
        "crm_total": len(crm_contacts)
    }


# WEBHOOK SENDER

@app.post("/api/v1/webhooks/trigger")
def trigger_webhook(config: WebhookTrigger):

    payload = {
        "event_id": str(uuid.uuid4()),
        "event": "contact.created",
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "data": config.data.model_dump()
    }

    allowed_urls = {
        "http://127.0.0.1:8000/webhooks/contacts",
        "http://127.0.0.1:8000/webhooks/invalid"
    }

    if config.callback_url not in allowed_urls:
        raise HTTPException(
            status_code=400,
            detail="Callback URL not allowed in this lab"
        )

    try:
        response = requests.post(
            config.callback_url,
            json=payload,
            timeout=5
        )

        return {
            "event_id": payload["event_id"],
            "callback_url": config.callback_url,
            "delivery_status": (
                "delivered" if response.ok
                else "failed"
            ),
            "receiver_http_status": response.status_code,
            "receiver_response": response.text,
            "payload": payload
        }

    except requests.exceptions.RequestException as error:
        raise HTTPException(
            status_code=502,
            detail=str(error)
        )


# CRM VERIFICATION

@app.get("/api/v1/crm/contacts")
def get_crm_contacts():

    return {
        "total": len(crm_contacts),
        "contacts": list(crm_contacts.values())
    }


# ==========================================
# CRM DATA MAPPING
# ==========================================

mapped_crm_contacts = {}


class CRMContact(BaseModel):
    external_id: int
    full_name: str
    email_address: str
    contact_status: str


@app.post("/api/v1/crm/import")
def import_crm_contact(contact: CRMContact):

    operation = (
        "updated"
        if contact.external_id in mapped_crm_contacts
        else "created"
    )

    mapped_crm_contacts[contact.external_id] = (
        contact.model_dump()
    )

    return {
        "status": "success",
        "operation": operation,
        "contact": contact.model_dump(),
        "total": len(mapped_crm_contacts)
    }


@app.get("/api/v1/crm/imported-contacts")
def get_imported_contacts():

    return {
        "total": len(mapped_crm_contacts),
        "contacts": list(mapped_crm_contacts.values())
    }

# ==========================================
# APPLICATION LOGGING
# ==========================================

LOG_DIR = Path(__file__).resolve().parent.parent / "logs"
LOG_DIR.mkdir(exist_ok=True)

logger = logging.getLogger("connectlab")
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:
    handler = logging.FileHandler(
        LOG_DIR / "connectlab.log",
        encoding="utf-8"
    )
    handler.setFormatter(logging.Formatter("%(message)s"))
    logger.addHandler(handler)

@app.middleware("http")
async def log_requests(request: Request, call_next):

    request_id = str(uuid.uuid4())
    start_time = time.perf_counter()

    try:
        response = await call_next(request)
        status_code = response.status_code

    except Exception:
        status_code = 500
        raise

    finally:
        duration_ms = round(
            (time.perf_counter() - start_time) * 1000, 2
        )
        level = (
            "ERROR" if status_code >= 500
            else "WARNING" if status_code >= 400
            else "INFO"
        )

        log_entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "service": "connectlab",
            "env": "development",
            "level": level,
            "request_id": request_id,
            "method": request.method,
            "endpoint": request.url.path,
            "http_status": status_code,
            "duration_ms": duration_ms,
            "message": f"{request.method} {request.url.path} returned {status_code}"
        }

        logger.log(
            getattr(logging, level),
            json.dumps(log_entry)
        )

    response.headers["X-Request-ID"] = request_id

    return response
