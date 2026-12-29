import os
from dotenv import load_dotenv


def load_settings():
    load_dotenv()
    return {
        "shadow_api_key": os.getenv("SHADOW_API_KEY", ""),
        "gst_api_key": os.getenv("GST_API_KEY", ""),
        "upi_api_key": os.getenv("UPI_API_KEY", ""),
        "upi_api_url": os.getenv("UPI_API_URL", "https://dg-drift-apis.onrender.com/upi-info"),
        "shadow_api_url": os.getenv("SHADOW_API_URL", "https://shadow-osint.vercel.app/"),
        "gst_api_url": os.getenv("GST_API_URL", "https://gst-to-info.vercel.app/"),
        "timeout": int(os.getenv("REQUEST_TIMEOUT", "20")),
    }
