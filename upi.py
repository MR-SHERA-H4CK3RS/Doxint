from core.api_client import get_json, require_key


def lookup(upi_id, settings):
    """Verify a UPI ID supplied by its owner or with authorization.

    Only non-identifying verification fields are retained in the report.
    """
    require_key(settings["upi_api_key"], "UPI_API_KEY")
    upi_id = upi_id.strip()
    if "@" not in upi_id or upi_id.startswith("@") or upi_id.endswith("@"):
        raise ValueError("Enter a UPI ID in name@bank format.")
    raw = get_json(settings["upi_api_url"], params={"key": settings["upi_api_key"], "upi": upi_id}, timeout=settings["timeout"])
    data = raw.get("data", {}) if isinstance(raw, dict) else {}
    # Do not store account-holder identity or raw payment-recipient identifiers.
    return {
        "success": raw.get("success") if isinstance(raw, dict) else None,
        "upi": data.get("upi", upi_id),
        "valid": data.get("valid"),
        "account_type": data.get("account_type"),
        "bank": data.get("bank"),
        "is_merchant": data.get("is_merchant"),
        "status": data.get("status"),
        "source": settings["upi_api_url"],
    }
