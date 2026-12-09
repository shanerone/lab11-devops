"""HTTP server for the CI/CD lab."""

from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from functools import partial

PORT = 8000


class TestMe:
    """Expose deterministic values for the unit tests."""

    @staticmethod
    def take_five():
        """Return the value expected by the demo test."""
        return 5

    @staticmethod
    def port():
        """Return the HTTP listening port."""
        return PORT


def main():
    """Serve files from the application directory."""
    handler = partial(SimpleHTTPRequestHandler, directory=Path(__file__).parent)
    with ThreadingHTTPServer(("", PORT), handler) as server:
        print(f"Serving at port {PORT}", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
