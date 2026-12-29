"""Shared HTTP client with gzip decompression and explicit HTTP status reporting."""

import gzip
import urllib.error
import urllib.request
from typing import Optional, Tuple

DEFAULT_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36",
    "Accept": "*/*",
    "Accept-Encoding": "gzip",
    "Accept-Language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7",
}


def http_get(url: str, timeout: int = 10) -> Tuple[Optional[bytes], int]:
    """Fetch URL with gzip support. Returns (bytes, status) on 2xx or (None, status) on error (0 = network/timeout)."""
    try:
        req = urllib.request.Request(url, headers=DEFAULT_HEADERS)
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            status = int(getattr(resp, "status", 200))
            body = resp.read()
            if (resp.headers.get("Content-Encoding") or "").lower() == "gzip" or body[:2] == b"\x1f\x8b":
                try:
                    body = gzip.decompress(body)
                except OSError:
                    pass
            return body, status
    except urllib.error.HTTPError as e:
        return None, int(e.code)
    except Exception:
        return None, 0


def is_http_4xx(status: int) -> bool:
    return 400 <= status < 500
