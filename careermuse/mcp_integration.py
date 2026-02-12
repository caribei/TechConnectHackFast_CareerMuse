import json
import os
from pathlib import Path
from typing import Dict, Any, Optional


def sync_user_goals(user_id: str, goals: Dict[str, Any], data_dir: str = "data") -> Path:
    """Simple MCP-like stub that saves user goals locally.

    Use `sync_user_goals_mcp` to post to a real MCP endpoint (if available).
    """
    d = Path(data_dir)
    d.mkdir(parents=True, exist_ok=True)
    path = d / f"goals_{user_id}.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(goals, f, indent=2)
    return path


def sync_user_goals_mcp(user_id: str, goals: Dict[str, Any], endpoint: Optional[str] = None) -> Dict[str, Any]:
    """Attempt to sync goals to a remote MCP endpoint.

    - If `endpoint` is None, tries environment variable `MCP_ENDPOINT`.
    - Requires `requests` to be installed. On failure, raises a RuntimeError with guidance.
    """
    ep = endpoint or os.environ.get("MCP_ENDPOINT")
    if not ep:
        raise RuntimeError("No MCP endpoint provided. Set MCP_ENDPOINT or pass `endpoint`.")

    try:
        import requests
    except Exception:
        raise RuntimeError("`requests` is required to post to MCP endpoint. Install it or use local stub.")

    res = requests.post(ep, json={"user_id": user_id, "goals": goals}, timeout=10)
    res.raise_for_status()
    return res.json()

