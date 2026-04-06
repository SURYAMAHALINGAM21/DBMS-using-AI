"""
Vercel serverless entry: exposes the FastAPI ASGI app.
The parent directory (backend root) must be on sys.path so `main` and siblings import correctly.
"""
import os
import sys

_BACKEND_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _BACKEND_ROOT not in sys.path:
    sys.path.insert(0, _BACKEND_ROOT)

from main import app  # noqa: E402

__all__ = ["app"]
