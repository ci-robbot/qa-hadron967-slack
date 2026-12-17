import sys, http.server, json
status = int(sys.argv[1])
class H(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        with open("/tmp/posts.jsonl", "a") as f:
            f.write(json.dumps({"path": self.path, "ctype": self.headers.get("Content-Type"), "body": body.decode()}) + "\n")
        self.send_response(status); self.end_headers(); self.wfile.write(b"ok" if status == 200 else b"boom")
http.server.HTTPServer(("127.0.0.1", 8099), H).serve_forever()
