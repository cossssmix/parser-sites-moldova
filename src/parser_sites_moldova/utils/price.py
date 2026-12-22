"""Price parsing helpers."""

from __future__ import annotations

import re


def parse_price(text: str) -> str:
    cleaned = re.sub(r"[^\d.,]", "", text)
    if not cleaned:
        return "0"
    if "," in cleaned and "." in cleaned:
        # last separator is decimal
        if cleaned.rfind(",") > cleaned.rfind("."):
            cleaned = cleaned.replace(".", "").replace(",", ".")
        else:
            cleaned = cleaned.replace(",", "")
    elif "," in cleaned:
        # if comma is thousands separator (groups of 3) treat as such
        parts = cleaned.split(",")
        if len(parts) > 1 and all(len(p) == 3 for p in parts[1:]):
            cleaned = cleaned.replace(",", "")
        else:
            cleaned = cleaned.replace(",", ".")
    elif "." in cleaned:
        parts = cleaned.split(".")
        if len(parts) > 1 and all(len(p) == 3 for p in parts[1:]):
            cleaned = cleaned.replace(".", "")
    # collapse multiple dots
    parts = cleaned.split(".")
    if len(parts) > 2:
        cleaned = "".join(parts[:-1]) + "." + parts[-1]
    return cleaned or "0"