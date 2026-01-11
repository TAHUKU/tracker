import phonenumbers
import time
from phonenumbers import carrier, geocoder, timezone

def analyze_number(number):
    time.sleep(2)

    try:
        parsed = phonenumbers.parse(number, "ID")
    except phonenumbers.NumberParseException:
        raise ValueError("Format nomor salah")

    if not phonenumbers.is_valid_number(parsed):
        raise ValueError("Nomor tidak terdaftar")

    region_code = phonenumbers.region_code_for_number(parsed)
    is_foreign = region_code != "ID"

    return {
        "number": number,
        "region_code": region_code,
        "is_foreign": is_foreign,
        "country": geocoder.description_for_number(parsed, "id"),
        "operator": carrier.name_for_number(parsed, "id"),
        "timezone": ", ".join(timezone.time_zones_for_number(parsed))
    }
