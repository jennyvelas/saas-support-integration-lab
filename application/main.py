from fastapi import FastAPI, HTTPException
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