from fastapi import FastAPI, HTTPException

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
