#!/usr/bin/env python3
"""Simple download server with correct Content-Disposition headers."""

import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote

ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "Internship-Report")
)
PORT = int(os.environ.get("PORT", "8765"))

FILES = {
    "/download/report.pdf": (
        "DecodeLabs_Full_Stack_Internship_Report_Shiv_Pratap_Singh.pdf",
        "application/pdf",
    ),
    "/download/report.docx": (
        "DecodeLabs_Full_Stack_Internship_Report_Shiv_Pratap_Singh.docx",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ),
}


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def end_headers(self):
        # Allow preview iframe / cross-origin fetch
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

    def do_GET(self):
        path = unquote(self.path.split("?", 1)[0])
        if path in FILES:
            filename, ctype = FILES[path]
            full = os.path.join(ROOT, filename)
            if not os.path.isfile(full):
                self.send_error(404, "File not found")
                return
            size = os.path.getsize(full)
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(size))
            self.send_header(
                "Content-Disposition",
                f'attachment; filename="{filename}"',
            )
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            with open(full, "rb") as f:
                self.wfile.write(f.read())
            return

        # Friendly aliases
        if path in ("/report.pdf", "/pdf"):
            self.path = "/DecodeLabs_Full_Stack_Internship_Report_Shiv_Pratap_Singh.pdf"
        elif path in ("/report.docx", "/docx"):
            self.path = "/DecodeLabs_Full_Stack_Internship_Report_Shiv_Pratap_Singh.docx"

        return super().do_GET()

    def log_message(self, fmt, *args):
        print("[%s] %s" % (self.log_date_time_string(), fmt % args))


if __name__ == "__main__":
    os.chdir(ROOT)
    server = ThreadingHTTPServer(("0.0.0.0", PORT), Handler)
    print(f"Serving {ROOT} on 0.0.0.0:{PORT}", flush=True)
    print(f"Download PDF:  http://0.0.0.0:{PORT}/download/report.pdf", flush=True)
    print(f"Landing page:  http://0.0.0.0:{PORT}/", flush=True)
    server.serve_forever()
