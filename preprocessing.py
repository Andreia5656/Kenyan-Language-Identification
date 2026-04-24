from __future__ import annotations

import re


SHENG_NORMALIZATION = {
    "nlikuwa": "nilikuwa",
    "sai": "sasa",
    "doo": "pesa",
    "dem": "msichana",
    "msee": "mtu",
    "morio": "rafiki",
    "rada": "tayari",
    "tao": "town",
    "mat": "matatu",
    "mbogi": "kikundi",
    "buda": "baba",
    "budaa": "baba",
    "fiti": "safi",
    "noma": "ngumu",
    "bash": "sherehe",
}


def normalize_sheng(text: str) -> str:
    words = text.split()
    normalized = [SHENG_NORMALIZATION.get(word, word) for word in words]
    return " ".join(normalized)


def preprocess_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    text = normalize_sheng(text)
    return text
