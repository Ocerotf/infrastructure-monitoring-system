import sqlite3, json
from pathlib import Path
DB = Path("imas.db")

def connect():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    with connect() as db:
        db.execute("CREATE TABLE IF NOT EXISTS samples (id INTEGER PRIMARY KEY, payload TEXT NOT NULL)")
        db.execute("""CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY, created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            source TEXT, severity TEXT, message TEXT)""")

def record(metrics, alerts):
    with connect() as db:
        db.execute("INSERT INTO samples(payload) VALUES (?)", (json.dumps(metrics),))
        db.executemany("INSERT INTO alerts(source,severity,message) VALUES (?,?,?)",
                       [(a["source"], a["severity"], a["message"]) for a in alerts])

def history():
    with connect() as db:
        samples = [json.loads(r["payload"]) for r in
                   db.execute("SELECT payload FROM samples ORDER BY id DESC LIMIT 60")]
        alerts = [dict(r) for r in db.execute(
            "SELECT created_at,source,severity,message FROM alerts ORDER BY id DESC LIMIT 30")]
    return {"samples": list(reversed(samples)), "alerts": alerts}
