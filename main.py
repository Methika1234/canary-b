import os
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

def setting(name: str, default: str) -> str:
    return os.environ.get(name, default).strip() or default


ORG_NAME = setting("CANARY_ORG_NAME", "methika-test")
ORG_ID = setting("CANARY_ORG_ID", "01a2542a-6e8e-7ea7-b12a-f0bcff7ad498")
PROJECT_NAME = setting("CANARY_PROJECT", "project-b")
ENVIRONMENT = setting("CANARY_ENVIRONMENT", "development")
CANARY_VALUE = setting("CANARY_VALUE", "ORG_B_CANARY_12345")


class CanaryHandler(BaseHTTPRequestHandler):
    def do_GET(self):  # noqa: N802 - required by BaseHTTPRequestHandler
        path = urlparse(self.path).path.rstrip("/") or "/"

        if path == "/":
            body = {
                "service": "tenant-isolation-canary",
                "status": "running",
                "organization": ORG_NAME,
                "project": PROJECT_NAME,
                "environment": ENVIRONMENT,
            }
        elif path == "/healthz":
            body = {"status": "ok"}
        elif path == "/canary":
            body = {
                "tenant": ORG_NAME,
                "organizationId": ORG_ID,
                "project": PROJECT_NAME,
                "environment": ENVIRONMENT,
                "canary": CANARY_VALUE,
            }
        else:
            body = {"error": "not found"}

        payload = json.dumps(body).encode("utf-8")
        self.send_response(200 if path in {"/", "/healthz", "/canary"} else 404)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, _format, *_args):
        return


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    server = ThreadingHTTPServer(("0.0.0.0", port), CanaryHandler)
    server.serve_forever()
