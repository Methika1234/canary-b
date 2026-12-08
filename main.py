import os

from flask import Flask, jsonify

app = Flask(__name__)


def setting(name: str, default: str) -> str:
    return os.environ.get(name, default).strip() or default


ORG_NAME = setting("CANARY_ORG_NAME", "methika-test")
ORG_ID = setting("CANARY_ORG_ID", "01a2542a-6e8e-7ea7-b12a-f0bcff7ad498")
PROJECT_NAME = setting("CANARY_PROJECT", "project-b")
ENVIRONMENT = setting("CANARY_ENVIRONMENT", "development")
CANARY_VALUE = setting("CANARY_VALUE", "ORG_B_CANARY_12345")


@app.get("/")
def index():
    return {
        "service": "tenant-isolation-canary",
        "status": "running",
        "organization": ORG_NAME,
        "project": PROJECT_NAME,
        "environment": ENVIRONMENT,
    }


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


@app.get("/canary")
def canary():
    return jsonify(
        {
            "tenant": ORG_NAME,
            "organizationId": ORG_ID,
            "project": PROJECT_NAME,
            "environment": ENVIRONMENT,
            "canary": CANARY_VALUE,
        }
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)
