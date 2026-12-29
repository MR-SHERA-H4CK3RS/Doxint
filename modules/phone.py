import phonenumbers
from phonenumbers import carrier, geocoder, number_type


def lookup(value):
    parsed = phonenumbers.parse(value, None)
    return {
        "input": value,
        "possible": phonenumbers.is_possible_number(parsed),
        "valid_numbering_plan": phonenumbers.is_valid_number(parsed),
        "international_format": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL),
        "country_code": parsed.country_code,
        "region": geocoder.description_for_number(parsed, "en"),
        "carrier_metadata": carrier.name_for_number(parsed, "en"),
        "number_type": str(number_type(parsed)),
        "note": "Numbering-plan metadata only; this does not identify the subscriber.",
    }
