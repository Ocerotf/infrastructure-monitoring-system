from flask import Flask, jsonify, render_template
from monitor.collector import collect
from monitor.storage import init_db, record, history
from monitor.checks import check_urls
import json, os

app = Flask(__name__)
init_db()
CONFIG = json.load(open("config.json", encoding="utf-8"))

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/health")
def health():
    return jsonify(status="ok", service="IMAS")

@app.get("/api/metrics")
def metrics():
    data = collect()
    alerts = []
    for key, limit in CONFIG["thresholds"].items():
        if data[key] >= limit:
            alerts.append({"source": "host", "severity": "warning",
                           "message": f"{key} usage {data[key]:.1f}% exceeds {limit}%"})
    record(data, alerts)
    return jsonify(metrics=data, alerts=alerts)

@app.get("/api/history")
def api_history():
    return jsonify(history())

@app.get("/api/targets")
def targets():
    return jsonify(check_urls(CONFIG["targets"]))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
