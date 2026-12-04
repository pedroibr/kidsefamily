#!/usr/bin/env python3
"""Servidor local para revisão; salva somente o feedback deste conjunto."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
import json, os, tempfile, re

ROOT = Path(__file__).resolve().parent
FEEDBACK = ROOT / 'feedback-cortes-cris.json'
os.chdir(ROOT)

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/api/feedback':
            try:
                payload = FEEDBACK.read_bytes() if FEEDBACK.exists() else b'null'
            except OSError:
                self.send_error(500)
                return
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Content-Length', str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
        elif re.fullmatch(r'/D(?:08|09|10|11|12)-fim-contexto\.mp4', self.path):
            file = ROOT / self.path[1:]
            size = file.stat().st_size
            start, end = 0, size - 1
            range_header = self.headers.get('Range')
            if range_header:
                match = re.fullmatch(r'bytes=(\d+)-(\d*)', range_header)
                if not match or int(match.group(1)) >= size:
                    self.send_error(416)
                    return
                start = int(match.group(1))
                end = min(int(match.group(2)) if match.group(2) else size - 1, size - 1)
                if end < start:
                    self.send_error(416)
                    return
            self.send_response(206 if range_header else 200)
            self.send_header('Content-Type', 'video/mp4')
            self.send_header('Accept-Ranges', 'bytes')
            self.send_header('Content-Length', str(end - start + 1))
            if range_header:
                self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
            self.end_headers()
            try:
                with file.open('rb') as stream:
                    stream.seek(start)
                    remaining = end - start + 1
                    while remaining:
                        chunk = stream.read(min(65536, remaining))
                        if not chunk:
                            break
                        self.wfile.write(chunk)
                        remaining -= len(chunk)
            except (BrokenPipeError, ConnectionResetError):
                pass
        else:
            super().do_GET()

    def do_POST(self):
        origin = self.headers.get('Origin', '')
        if self.path != '/api/feedback' or origin != f'http://127.0.0.1:{self.server.server_port}':
            self.send_error(403)
            return
        try:
            size = int(self.headers.get('Content-Length', '0'))
            if not 0 < size <= 128000:
                raise ValueError('invalid size')
            payload = json.loads(self.rfile.read(size))
            if not isinstance(payload, dict) or payload.get('version') != 1 or not isinstance(payload.get('segments'), dict):
                raise ValueError('invalid payload')
            fd, tmp = tempfile.mkstemp(prefix='.feedback-', suffix='.tmp', dir=ROOT)
            try:
                with os.fdopen(fd, 'w', encoding='utf-8') as stream:
                    json.dump(payload, stream, ensure_ascii=False, indent=2)
                    stream.write('\n')
                os.replace(tmp, FEEDBACK)
            finally:
                if os.path.exists(tmp):
                    os.unlink(tmp)
            self.send_response(204)
            self.end_headers()
        except (OSError, ValueError, json.JSONDecodeError):
            self.send_error(400)

    def log_message(self, fmt, *args):
        pass

if __name__ == '__main__':
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    print(f'http://127.0.0.1:{server.server_port}/revisao.html', flush=True)
    server.serve_forever()
