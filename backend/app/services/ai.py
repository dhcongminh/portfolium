"""Thin client for an OpenAI-compatible chat completion endpoint.

Configured via AI_BASE_URL / AI_API_KEY / AI_MODEL. Returns None when no
endpoint is configured or the call fails, so callers can fall back.
"""

import logging

import httpx

from ..config import settings

logger = logging.getLogger(__name__)


def complete(prompt: str, max_tokens: int = 2000) -> str | None:
    if not settings.AI_BASE_URL:
        return None
    try:
        response = httpx.post(
            f"{settings.AI_BASE_URL.rstrip('/')}/chat/completions",
            headers={"Authorization": f"Bearer {settings.AI_API_KEY or 'none'}"},
            json={
                "model": settings.AI_MODEL,
                "messages": [{"role": "user", "content": prompt}],
                "max_tokens": max_tokens,
                "temperature": 0.4,
            },
            timeout=90,
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except Exception as exc:  # noqa: BLE001 — any failure means "no AI available"
        logger.warning("AI completion failed: %s", exc)
        return None


BIO_STYLES = {
    "professional": "formal, confident, corporate tone",
    "startup": "energetic, impact-focused, startup tone",
    "creative": "playful, vivid, creative tone",
    "minimal": "short, understated, minimal tone",
}


def generate_bio(data: dict, style: str = "professional") -> str | None:
    tone = BIO_STYLES.get(style, BIO_STYLES["professional"])
    hero = data.get("hero", {})
    experience = [
        "{} at {}".format(e.get("role", ""), e.get("company", ""))
        for e in data.get("experience", [])[:5]
    ]
    prompt = (
        f"Write a first-person 'About Me' bio (3-4 sentences, {tone}) for a portfolio "
        "website, based on this data. Respond with only the bio text, same language "
        f"as the input data.\n\nName: {hero.get('name', '')}\n"
        f"Headline: {hero.get('headline', '')}\n"
        f"Skills: {', '.join(data.get('skills', [])[:15])}\n"
        f"Experience: {'; '.join(experience)}"
    )
    return complete(prompt, max_tokens=400)
