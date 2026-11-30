import os
import json
import logging
import time

from flask import Flask, jsonify, request, g

app = Flask(__name__)

# Configure structured application logging
handler = logging.StreamHandler()
handler.setFormatter(logging.Formatter("%(message)s"))

app.logger.handlers.clear()
app.logger.addHandler(handler)
app.logger.setLevel(logging.INFO)
app.logger.propagate = False


@app.before_request
def start_timer():
    g.start_time = time.perf_counter()


@app.after_request
def log_request(response):
    duration = (time.perf_counter() - g.start_time) * 1000

    app.logger.info(json.dumps({
        "method": request.method,
        "endpoint": request.url_rule.rule if request.url_rule else "unmatched",
        "status_code": response.status_code,
        "duration_ms": round(duration, 2)
    }))

    return response


@app.route("/")
def home():
    return "Welcome to my DevOps CI/CD Pipeline Project!"


@app.route("/health")
def health():
    return jsonify(status="healthy"), 200


@app.route("/ready")
def readiness():
    return jsonify(status="ready"), 200


@app.route("/version")
def version():
    return jsonify(
        application="devops-cicd-pipeline",
        version=os.getenv("APP_VERSION", "1.0.0"),
        environment=os.getenv("APP_ENV", "development")
    ), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
