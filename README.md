# OpenTrace OSINT

A Termux-friendly CLI starter for public-source and authorized OSINT.

## Included in this starter

- GST business lookup (your GST API)
- IFSC lookup (Shadow API)
- Indian PIN-code lookup (Shadow API)
- UPI verification (your UPI API; report keeps non-identifying verification fields)
- Public Instagram username lookup (Shadow API)
- Phone numbering-plan metadata (local library; no subscriber lookup)
- Email-domain MX/TXT intelligence (DNS)
- JSON reports saved locally

## Install on Termux

```bash
pkg update && pkg upgrade -y
pkg install python git -y
cd OpenTrace
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
nano .env
python main.py
```

Put your own API keys in `.env`. Never commit `.env` to GitHub.

## API inventory from the supplied bot source

The source also contains endpoints for phone-to-person data, email-to-phone, user-ID-to-phone, Aadhaar, PAN, vehicle registration owner data, Pakistan-number identity data, and OTP/SMS bombing. Those are not wired into this starter because they can expose private identity/contact/financial information or enable harassment. The Hitek endpoints need their response schema and intended data scope reviewed before an adapter is written.

The API responses are third-party data and should be independently verified. A matching username or identifier is not proof that two accounts belong to the same person.
