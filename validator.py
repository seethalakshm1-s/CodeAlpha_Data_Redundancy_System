import re


def validate_record(record):

    # Check ID
    if record.get("id") is None:
        return False

    # Check required fields
    if not record.get("name"):
        return False

    if not record.get("email"):
        return False

    if not record.get("phone"):
        return False

    if not record.get("address"):
        return False

    # Validate email
    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    if not re.match(email_pattern, record["email"]):
        return False

    # Validate phone
    if not record["phone"].isdigit():
        return False

    if len(record["phone"]) != 10:
        return False

    return True