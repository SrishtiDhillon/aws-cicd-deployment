from datetime import datetime, timezone
from flask import Flask, jsonify

app = Flask(__name__)

APP_VERSION = "1.0.0"


@app.route("/")
def home():
    return jsonify(
        {
            "application": "AWS CI/CD Portfolio App",
            "status": "running",
            "version": APP_VERSION,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
    ), 200


@app.route("/health")
def health():
    return jsonify(
        {
            "status": "healthy",
            "version": APP_VERSION,
        }
    ), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
