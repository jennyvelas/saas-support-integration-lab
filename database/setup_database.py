
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "connectlab.db"

conn = sqlite3.connect(DB_PATH)
conn.execute("PRAGMA foreign_keys = ON")
cursor = conn.cursor()

cursor.executescript("""
CREATE TABLE IF NOT EXISTS accounts (
    id INTEGER PRIMARY KEY,
    company TEXT NOT NULL,
    plan TEXT,
    status TEXT
);

CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    account_id INTEGER REFERENCES accounts(id),
    name TEXT,
    email TEXT,
    role TEXT,
    status TEXT
);

CREATE TABLE IF NOT EXISTS contacts (
    id INTEGER PRIMARY KEY,
    account_id INTEGER REFERENCES accounts(id),
    name TEXT,
    email TEXT,
    sync_status TEXT,
    created_at TEXT
);

CREATE TABLE IF NOT EXISTS call_logs (
    id INTEGER PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    phone_number TEXT,
    status TEXT,
    duration INTEGER,
    error_code TEXT,
    timestamp TEXT
);

CREATE TABLE IF NOT EXISTS webhook_events (
    id INTEGER PRIMARY KEY,
    contact_id INTEGER REFERENCES contacts(id),
    event_type TEXT,
    http_status INTEGER,
    delivery_status TEXT,
    retry_count INTEGER,
    timestamp TEXT
);

INSERT OR IGNORE INTO accounts VALUES
(1001, 'BrightPath Solutions', 'Professional', 'active'),
(1002, 'Northstar Technologies', 'Enterprise', 'active'),
(1003, 'Summit Consulting', 'Basic', 'suspended');

INSERT OR IGNORE INTO users VALUES
(1, 1001, 'John Smith', 'john@example.com', 'admin', 'active'),
(2, 1001, 'Sarah Johnson', 'sarah@example.com', 'agent', 'active'),
(3, 1001, 'Michael Brown', 'michael@example.com', 'viewer', 'inactive'),
(4, 1002, 'Emily Wilson', 'emily@example.com', 'admin', 'active'),
(5, 1002, 'David Miller', 'david@example.com', 'agent', 'active'),
(6, 1003, 'Laura Davis', 'laura@example.com', 'admin', 'active');

INSERT OR IGNORE INTO contacts VALUES
(1, 1001, 'Robert Jones', 'robert@example.com', 'synced', '2026-12-05'),
(2, 1001, 'Mary Davis', 'mary@example.com', 'failed', '2026-12-05'),
(3, 1001, 'James Wilson', 'james@example.com', 'pending', '2026-12-06'),
(4, 1001, 'Robert Jones', 'robert@example.com', 'synced', '2026-12-06'),
(5, 1001, 'Anna Taylor', NULL, 'failed', '2026-12-06'),
(6, 1002, 'Daniel Clark', 'daniel@example.com', 'synced', '2026-12-05'),
(7, 1002, 'Lisa White', 'lisa@example.com', 'failed', '2026-12-06'),
(8, 1002, 'Mark Lewis', 'mark@example.com', 'synced', '2026-12-06'),
(9, 1003, 'Paul Walker', 'paul@example.com', 'pending', '2026-12-06'),
(10, 1001, 'Emma Hall', 'emma@example.com', 'failed', '2026-12-07');

INSERT OR IGNORE INTO call_logs VALUES
(1, 1, '+12025550101', 'completed', 120, NULL, '2026-12-07 09:00:00'),
(2, 2, '+12025550102', 'failed', 0, 'SIP_408', '2026-12-07 09:05:00'),
(3, 2, '+12025550103', 'failed', 0, 'SIP_503', '2026-12-07 09:10:00'),
(4, 4, '+12025550104', 'completed', 240, NULL, '2026-12-07 09:15:00'),
(5, 5, '+12025550105', 'failed', 0, 'SIP_403', '2026-12-07 09:20:00'),
(6, 1, '+12025550106', 'completed', 85, NULL, '2026-12-07 09:25:00'),
(7, 2, '+12025550107', 'failed', 0, 'SIP_408', '2026-12-07 09:30:00');

INSERT OR IGNORE INTO webhook_events VALUES
(1, 1, 'contact.created', 200, 'delivered', 0, '2026-12-05 10:00:00'),
(2, 2, 'contact.created', 404, 'failed', 2, '2026-12-05 10:05:00'),
(3, 5, 'contact.created', 422, 'failed', 0, '2026-12-06 11:00:00'),
(4, 6, 'contact.created', 200, 'delivered', 0, '2026-12-06 11:05:00'),
(5, 7, 'contact.created', 429, 'failed', 3, '2026-12-06 11:10:00'),
(6, 8, 'contact.created', 200, 'delivered', 0, '2026-12-06 11:15:00'),
(7, 10, 'contact.created', 500, 'failed', 2, '2026-12-07 12:00:00');
""")

conn.commit()
conn.close()

print("ConnectLab database created successfully.")
print(f"Database location: {DB_PATH}")
