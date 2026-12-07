"""Serve the Indexer v1 protocol over HTTP."""

import argparse
import hmac
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .algorithm import match


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        token = os.environ.get("INDEXER_BEARER_TOKEN")
        if self.path != "/match":
            self.send_error(404)
            return
        if token and not hmac.compare_digest(
            self.headers.get("Authorization", ""), "Bearer " + token
        ):
            self.send_error(401)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= 1048576:
                raise ValueError()
            payload = json.loads(self.rfile.read(length))
            if payload.get("protocol") != "hivelane.indexer.v1":
                raise ValueError("Unsupported protocol")
            result = match(payload)
            body = json.dumps(result).encode()
        except (ValueError, KeyError, TypeError, AttributeError):
            self.send_error(400)
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8831)
    args = parser.parse_args()
    ThreadingHTTPServer(("127.0.0.1", args.port), Handler).serve_forever()


if __name__ == "__main__":
    main()
