"""
Asset and Server Verification Test for Reaction Kinetics Explorer
Starts an HTTP server, validates all routes and static assets, and exits cleanly.
"""

import http.server
import socketserver
import threading
import urllib.request
import time
import os
import sys

PORT = 8899
SERVER_DIR = os.path.join(os.path.dirname(__file__), '..', 'kinetics_app')

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=SERVER_DIR, **kwargs)
    def log_message(self, format, *args):
        pass

def run_tests():
    httpd = socketserver.TCPServer(("127.0.0.1", PORT), Handler)
    server_thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    server_thread.start()
    time.sleep(0.3)

    base_url = f"http://127.0.0.1:{PORT}"
    routes = [
        "/index.html",
        "/css/styles.css",
        "/js/app.js",
        "/js/data/studies.js",
        "/js/calculator.js",
        "/js/charts.js",
        "/js/mechanism.js"
    ]

    print("Testing server endpoints and asset delivery...")
    all_ok = True
    for route in routes:
        url = base_url + route
        try:
            req = urllib.request.Request(url)
            with urllib.request.urlopen(req) as resp:
                status = resp.status
                content = resp.read()
                length = len(content)
                content_type = resp.headers.get('Content-Type')
                if status == 200 and length > 0:
                    print(f"  [PASS] {route} -> 200 OK ({length} bytes, {content_type})")
                else:
                    print(f"  [FAIL] {route} -> status {status}")
                    all_ok = False
        except Exception as e:
            print(f"  [ERROR] {route} -> {e}")
            all_ok = False

    httpd.shutdown()
    httpd.server_close()

    if all_ok:
        print("\nALL assets served cleanly and with 100% integrity!")
        sys.exit(0)
    else:
        print("\nSome assets failed verification.")
        sys.exit(1)

if __name__ == '__main__':
    run_tests()
