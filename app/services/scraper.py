from __future__ import annotations
import requests
from typing import Dict, Any, List

from app.config import settings


def _post_json(base: str, path: str, data: Dict[str, Any] | None = None, timeout: int = 60):
    url = base.rstrip("/") + path
    r = requests.post(url, json=(data or {}), timeout=timeout)
    r.raise_for_status()
    return r.json()


def scrape_sercop_list() -> int:
    # Placeholder: no external services. Implement real scraping or API as needed.
    return 0


def scrape_sercop_detail(proc_id: int) -> Dict[str, Any]:
    # Placeholder detail fetch without external services.
    return {"id": proc_id, "files": []}


def supercias_validate_ruc(ruc: str) -> bool:
    # Local-only fallback: basic format validation (no external lookup)
    return len(ruc) >= 10 and ruc.isdigit()
