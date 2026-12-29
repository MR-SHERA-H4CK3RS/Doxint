from core.api_client import get_json, require_key


def lookup(gstin, settings):
    require_key(settings["gst_api_key"], "GST_API_KEY")
    if len(gstin.strip()) != 15:
        raise ValueError("A GSTIN should contain 15 characters.")
    return get_json(settings["gst_api_url"], params={"number": gstin.strip(), "key": settings["gst_api_key"]}, timeout=settings["timeout"])
