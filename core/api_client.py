import requests


class APIError(RuntimeError):
    pass


def get_json(url, *, params=None, timeout=20):
    try:
        response = requests.get(url, params=params, timeout=timeout, headers={"User-Agent": "OpenTraceOSINT/0.1"})
        response.raise_for_status()
    except requests.RequestException as exc:
        raise APIError(f"Request failed: {exc}") from exc
    try:
        return response.json()
    except ValueError as exc:
        raise APIError("The API returned a non-JSON response") from exc


def require_key(key, label):
    if not key:
        raise APIError(f"{label} is missing. Add it to your .env file.")
