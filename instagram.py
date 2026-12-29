from core.api_client import get_json, require_key


def lookup(username, settings):
    """Query only a public Instagram username; response is treated as unverified API data."""
    require_key(settings["shadow_api_key"], "SHADOW_API_KEY")
    username = username.strip().lstrip("@").replace(" ", "")
    if not username:
        raise ValueError("Username cannot be empty.")
    return get_json(settings["shadow_api_url"], params={"type": "instagram", "username": username, "key": settings["shadow_api_key"]}, timeout=settings["timeout"])
