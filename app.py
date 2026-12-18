import os
from flask import Flask, jsonify

app = Flask(__name__)

# Reads secret safely from environment variables (never hardcoded)
APP_ENV = os.getenv("APP_ENV", "production")
API_KEY_STATUS = "configured" if os.getenv("API_SECRET_KEY") else "missing"

@app.route("/")
def home():
    return jsonify({
        "service": "DevSecOps Cloud API",
        "status": "healthy",
        "environment": APP_ENV,
        "secret_status": API_KEY_STATUS
    })

@app.route("/health")
def health():
    return jsonify({"status": "UP"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
