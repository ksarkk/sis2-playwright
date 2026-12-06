import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

CATALOG = [{"id": i, "name": f"Item {i}"} for i in range(100)]
SLOTS = threading.Semaphore(4)


class CatalogHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):
        with SLOTS:
            time.sleep(0.040)
            if self.path == "/items":
                result = CATALOG[:10]
            elif self.path.startswith("/items/") and self.path[7:].isdigit():
                index = int(self.path[7:])
                if index >= len(CATALOG):
                    self.send_error(404)
                    return
                result = CATALOG[index]
            else:
                self.send_error(404)
                return
            body = json.dumps(result).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8000), CatalogHandler).serve_forever()
