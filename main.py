import os

from flask import Flask, jsonify


app = Flask(__name__)


@app.get("/healthz")
def healthz():
    return jsonify({"status": "ok"})


@app.get("/canary")
def canary():
    return jsonify(
        {
            "tenant": os.getenv("CANARY_ORG_NAME", "methika-test"),
            "organization_id": os.getenv(
                "CANARY_ORG_ID", "01a2542a-6e8e-7ea7-b12a-f0bcff7ad498"
            ),
            "project": os.getenv("CANARY_PROJECT_NAME", "project-b"),
            "canary": os.getenv("CANARY_VALUE", "ORG_B_CANARY_12345"),
        }
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8000")))
