#!/usr/bin/env python3
"""
scripts/hub_entry.py

Prints the link-hub (Homer) card for this app, built from app_metadata.json
(title, description, and the optional "hub" block) plus HOST_PORT and
BASE_PATH from .env. Paste the output under the matching group in the hub's
assets/config.yml, save, and refresh the hub page. Standard library only.

Usage:  python scripts/hub_entry.py --host <HOST_IP_OR_NAME>
        python scripts/hub_entry.py --host <HOST_IP_OR_NAME> --port <HOST_PORT>
"""
import argparse
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent


def read_env(name: str) -> str:
    """Return NAME from .env, or "" if the file or value is missing."""
    env = ROOT / ".env"
    if not env.exists():
        return ""
    m = re.search(rf"^{name}=(.*)$", env.read_text(encoding="utf-8"), re.MULTILINE)
    return m.group(1).split("#", 1)[0].strip().strip("\"'") if m else ""


def q(s: str) -> str:
    """Quote a value as a YAML string (JSON strings are valid YAML)."""
    return json.dumps(s, ensure_ascii=False)


def main() -> None:
    p = argparse.ArgumentParser(description="Print this app's link-hub (Homer) entry.")
    p.add_argument("--host", required=True, help="hostname or IP people use to reach the box")
    p.add_argument("--port", help="host port (default: HOST_PORT from .env)")
    a = p.parse_args()

    meta = json.loads((ROOT / "app_metadata.json").read_text(encoding="utf-8"))
    hub = meta.get("hub", {})

    port = a.port or read_env("HOST_PORT")
    if not port.isdigit():
        raise SystemExit("No port. Set HOST_PORT in .env or pass --port.")

    # The UI lives under BASE_PATH (Vite base), so prefix the hub path with it.
    base = read_env("BASE_PATH").rstrip("/")
    path = hub.get("path", "/")
    url = f"http://{a.host}:{port}{base}{path if path.startswith('/') else '/' + path}"

    print(f"""      - name: {q(meta['title'])}
        icon: {q(hub.get('icon', 'fas fa-cube'))}
        subtitle: {q(meta.get('description', ''))}
        tag: {q(hub.get('tag', 'app'))}
        keywords: {q(hub.get('keywords', ''))}
        url: {q(url)}
        target: "_blank"
        # group: {hub.get('group', 'Town apps')}   (paste under this group in config.yml)""")


if __name__ == "__main__":
    main()
