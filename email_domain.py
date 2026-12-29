import re
import dns.resolver


def lookup(address):
    address = address.strip()
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", address):
        raise ValueError("Enter a valid email address.")
    domain = address.rsplit("@", 1)[1].lower()
    result = {"email": address, "domain": domain, "mx": [], "txt": [], "note": "Domain-level DNS intelligence only; no mailbox or person lookup."}
    for record_type, key in (("MX", "mx"), ("TXT", "txt")):
        try:
            answers = dns.resolver.resolve(domain, record_type, lifetime=8)
            result[key] = [str(item).strip('"') for item in answers]
        except Exception as exc:
            result[key] = [f"Unavailable: {type(exc).__name__}"]
    return result
