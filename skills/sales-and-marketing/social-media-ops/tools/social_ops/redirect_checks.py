"""Selftest of redirects: two servers on 127.0.0.1 and an invented token, no other network."""
from __future__ import annotations

import os
import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from unittest import mock

from . import http

SIGN_IN = {"Authorization": "Bearer invented-token", "Cookie": "session=invented", "X-Api-Key": "invented"}


def _server(seen: list, targets: dict[str, str]) -> HTTPServer:
    class Handler(BaseHTTPRequestHandler):
        def _answer(self) -> None:
            body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
            seen.append((self.command, self.path, {k.lower(): v for k, v in self.headers.items()}, body))
            target = targets.get(self.path)
            self.send_response(int(self.path.rsplit("/", 1)[1]) if target else 200)
            if target:
                self.send_header("Location", target)
            self.send_header("Content-Length", "0")
            self.end_headers()

        do_GET = do_POST = _answer

        def log_message(self, *args) -> None:
            pass

    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def _refused(old: str, new: str) -> bool:
    try:
        http._SafeRedirect().redirect_request(urllib.request.Request(old, headers=SIGN_IN), None, 302, "", {}, new)
    except urllib.error.URLError as exc:
        return "refused" in str(exc) and new not in str(exc)
    return False


def _keeps_sign_in(old: str, new: str) -> bool:
    req = http._SafeRedirect().redirect_request(urllib.request.Request(old, headers=SIGN_IN), None, 302, "", {}, new)
    return req.get_header("Authorization") == SIGN_IN["Authorization"]


def run() -> dict[str, bool]:
    first_seen: list = []
    other_seen: list = []
    targets: dict[str, str] = {}
    first, other = _server(first_seen, targets), _server(other_seen, {})
    base = f"http://127.0.0.1:{first.server_port}"
    for code in (301, 302, 303, 307, 308):
        targets[f"/same/{code}"] = "/end"
        targets[f"/other/{code}"] = f"http://127.0.0.1:{other.server_port}/end"
    same_ok = other_ok = body_ok = True
    try:
        with mock.patch.dict(os.environ, {"no_proxy": "127.0.0.1", "NO_PROXY": "127.0.0.1"}):
            for code in (301, 302, 303, 307, 308):
                first_seen.clear()
                resp = http._urllib_transport(urllib.request.Request(f"{base}/same/{code}", headers=SIGN_IN), 5)
                got = first_seen[-1]
                same_ok &= resp.status == 200 and got[1] == "/end" and all(
                    got[2].get(k.lower()) == v for k, v in SIGN_IN.items())
                other_seen.clear()
                resp = http._urllib_transport(urllib.request.Request(f"{base}/other/{code}", headers=SIGN_IN), 5)
                other_ok &= resp.status == 200 and len(other_seen) == 1 and "invented" not in str(other_seen)
                other_seen.clear()
                http._urllib_transport(urllib.request.Request(
                    f"{base}/other/{code}", headers=SIGN_IN, data=b"invented body", method="POST"), 5)
                # 301 to 303 are followed as a bare GET; 307 and 308 are not followed with a body.
                body_ok &= len(other_seen) == (1 if code < 304 else 0) and all(
                    got[0] == "GET" and got[3] == b"" for got in other_seen) and "invented" not in str(other_seen)
    finally:
        for server in (first, other):
            server.shutdown()
            server.server_close()
    return {
        "redirect on the same host keeps the sign-in": same_ok and
        _keeps_sign_in("http://a.example/x", "https://a.example/y"),
        "redirect to another host carries no sign-in": other_ok and
        not _keeps_sign_in("https://a.example/x", "https://b.example/x"),
        "redirect to another host carries no body": body_ok,
        "redirect from https to http is refused": _refused("https://a.example/x", "http://a.example/x"),
    }
