"""Snowflake-safe regex & token trigger matching for Discord meme personas."""

from __future__ import annotations

import json
import random
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Any

CLEAN_NOISE_RE = re.compile(
    r"https?://\S+|<a?:\w+:\d+>|<[@#][!&]?\d+>|<t:\d+(?::[tTdDfFR])?>|```[\s\S]*?```|`[^`]+`"
)


@dataclass(frozen=True)
class MatchResult:
    persona_key: str
    username: str
    rule_id: str
    reply: str


def normalize_text(text: str) -> str:
    """Strip Discord snowflakes, URLs, and code blocks, then fold accents to lowercase."""
    stripped = CLEAN_NOISE_RE.sub(" ", text)
    nfkd = unicodedata.normalize("NFKD", stripped)
    return "".join(ch for ch in nfkd if not unicodedata.combining(ch)).lower()


def load_config(path: Path | None = None) -> dict[str, Any]:
    cfg_path = path or Path(__file__).with_name("triggers.json")
    return json.loads(cfg_path.read_text(encoding="utf-8"))


def match_message(text: str, config: dict[str, Any]) -> MatchResult | None:
    """Return the first matching persona rule reply for the normalized message, or None."""
    norm = normalize_text(text)
    if not norm.strip():
        return None

    personas: dict[str, Any] = config.get("personas", {})
    for persona_key, persona in personas.items():
        username = str(persona.get("username", persona_key))
        for rule in persona.get("rules", []):
            rule_type = rule.get("type")
            matched = False
            if rule_type == "regex":
                matched = bool(re.search(rule["pattern"], norm))
            elif rule_type == "all_tokens":
                also = rule.get("also_match_regex")
                tokens_ok = all(re.search(tok, norm) for tok in rule.get("tokens", []))
                also_ok = bool(also and re.search(also, norm))
                matched = tokens_ok or also_ok
            if matched and rule.get("replies"):
                return MatchResult(
                    persona_key=persona_key,
                    username=username,
                    rule_id=str(rule["id"]),
                    reply=random.choice(rule["replies"]),
                )
    return None
