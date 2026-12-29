import json
from datetime import datetime, timezone
from pathlib import Path

REPORT_DIR = Path(__file__).resolve().parents[1] / "reports"


def save_report(title, result):
    REPORT_DIR.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    safe_title = "".join(c.lower() if c.isalnum() else "_" for c in title).strip("_")
    path = REPORT_DIR / f"{stamp}_{safe_title}.json"
    document = {
        "tool": "OpenTrace OSINT",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "module": title,
        "result": result,
    }
    path.write_text(json.dumps(document, indent=2, ensure_ascii=False), encoding="utf-8")
    return str(path)
