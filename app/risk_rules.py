"""Conservative checks for user-submitted campaign metadata."""
import re
from urllib.parse import urlparse

BLOCK_TERMS = (
    "seed phrase", "recovery phrase", "private key", "deposit",
    "buy token", "purchase token", "mint fee", "unlimited approval",
    "connect wallet to verify", "send usdt"
)

def assess(item: dict) -> dict:
    text = " ".join(str(item.get(k, "")) for k in ("name", "url", "notes", "requirements")).lower()
    reasons = [f"blocked keyword: {term}" for term in BLOCK_TERMS if term in text]
    parsed = urlparse(str(item.get("url", "")).strip())
    if parsed.scheme != "https" or not parsed.netloc:
        reasons.append("URL must use HTTPS")
    host = (parsed.hostname or "").lower()
    if host.endswith((".zip", ".mov")) or "xn--" in host or "@" in host:
        reasons.append("suspicious hostname pattern")
    return {
        "decision": "blocked" if reasons else "manual_review",
        "reasons": reasons,
        "disclaimer": "Automated checks are not proof of legitimacy; independently verify the official domain."
    }
