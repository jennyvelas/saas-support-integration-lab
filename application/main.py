from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import (
    APIKeyHeader,
    HTTPBearer,
    HTTPAuthorizationCredentials)
from pydantic import BaseModel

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