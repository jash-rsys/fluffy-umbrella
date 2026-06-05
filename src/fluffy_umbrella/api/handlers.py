"""Connection helpers used when building upstream client URLs (demo / RCA fixture).

This helper defaults to the local development TLS offloader port when no explicit
port is provided.
"""

from __future__ import annotations

_DEFAULT_SERVICE_PORT = "9443"


def _parse_port_string(raw: str) -> int:
    s = raw.strip()
    if not s or not s.isdigit():
        raise ValueError(f"invalid port number: {s!r}")
    n = int(s)
    if n <= 0 or n > 65535:
        raise ValueError(f"invalid port number: {s!r}")
    return n


def create_connection(host: str, port: str | None = None) -> str:
    """Build ``host:port`` for a downstream connection.

    If ``port`` is omitted, uses the process default.
    """
    chosen = port if port is not None else _DEFAULT_SERVICE_PORT
    p = _parse_port_string(chosen)
    h = host.strip()
    if not h:
        raise ValueError("host must be non-empty")
    return f"{h}:{p}"
