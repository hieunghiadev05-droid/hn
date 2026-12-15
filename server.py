
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import quote
import json

BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "img"

class MyHandler(SimpleHTTPRequestHandler):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def do_GET(self):
        if self.path == "/api/images":
            extensions = {
                ".jpg", ".jpeg", ".png",
                ".webp", ".gif", ".avif"
            }

            images = []

            if IMG_DIR.exists():
                for file in sorted(IMG_DIR.iterdir()):
                    if file.is_file() and file.suffix.lower() in extensions:
                        images.append(
                            "/" + quote("img/" + file.name)
                        )

            data = json.dumps(images).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)
            return

        super().do_GET()


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8080), MyHandler)

    print("Website đang chạy tại http://localhost:8080")
    print("Đang tự động lấy ảnh trong thư mục img...")

    server.serve_forever()
