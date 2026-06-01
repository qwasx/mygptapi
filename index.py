"""Vercel serverless entry point for the FastAPI app."""
from __future__ import annotations

from api import create_app

app = create_app()
