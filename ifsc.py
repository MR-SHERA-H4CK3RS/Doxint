from core.api_client import get_json, require_key


def lookup(code, settings):
    require_key(settings["shadow_api_key"], "SHADOW_API_KEY")
    code = code.strip().upper()
    if len(code) != 11:
        raise ValueError("An IFSC code should contain 11 characters.")
    return get_json(settings["shadow_api_url"], params={"type": "ifsc", "query": code, "key": settings["shadow_api_key"]}, timeout=settings["timeout"])
