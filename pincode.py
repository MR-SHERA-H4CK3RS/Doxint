from core.api_client import get_json, require_key


def lookup(pin, settings):
    require_key(settings["shadow_api_key"], "SHADOW_API_KEY")
    pin = pin.strip()
    if not (pin.isdigit() and len(pin) == 6):
        raise ValueError("An Indian PIN code must contain 6 digits.")
    return get_json(settings["shadow_api_url"], params={"type": "pincode", "query": pin, "key": settings["shadow_api_key"]}, timeout=settings["timeout"])
