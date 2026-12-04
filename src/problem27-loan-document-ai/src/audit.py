
import sqlite3
import json
from datetime import datetime, timezone
from pathlib import Path

DB_PATH = "outputs/audit.db"


def initialize_audit_db():

    Path("outputs").mkdir(
        parents=True,
        exist_ok=True
    )


    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS audit_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            application_id TEXT NOT NULL,
            document_name TEXT,
            event_type TEXT NOT NULL,
            actor TEXT NOT NULL,
            event_details TEXT,
            timestamp TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def log_event(
    application_id,
    event_type,
    details,
    document_name=None,
    actor="system"
):

    conn = sqlite3.connect(DB_PATH)

    timestamp = datetime.now(
        timezone.utc
    ).isoformat()

    conn.execute("""
        INSERT INTO audit_events (
            application_id,
            document_name,
            event_type,
            actor,
            event_details,
            timestamp
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        application_id,
        document_name,
        event_type,
        actor,
        json.dumps(details),
        timestamp
    ))

    conn.commit()
    conn.close()


def get_audit_events(application_id):

    conn = sqlite3.connect(DB_PATH)

    rows = conn.execute("""
        SELECT
            id,
            document_name,
            event_type,
            actor,
            event_details,
            timestamp
        FROM audit_events
        WHERE application_id = ?
        ORDER BY id
    """, (application_id,)).fetchall()

    conn.close()

    return rows
