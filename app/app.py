from flask import Flask, jsonify, render_template
import os
import socket
import time

app = Flask(__name__, template_folder="templates", static_folder="static")

START_TIME = time.time()

@app.route("/")
def ui():
    data = {
        "status": "ok",
        "service": "aown-pipeline",
        "version": os.getenv("APP_VERSION", "0.1.0"),
        "host": socket.gethostname(),
        "uptime_seconds": round(time.time() - START_TIME, 2),
    }
    return render_template("index.html", data=data)

@app.route("/api/status")
def status():
    return jsonify({
        "status": "ok",
        "service": "aown-pipeline",
        "version": os.getenv("APP_VERSION", "0.1.0"),
        "host": socket.gethostname(),
        "uptime_seconds": round(time.time() - START_TIME, 2),
    })

@app.route("/health")
def health():
    return jsonify({"health": "pass"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))
