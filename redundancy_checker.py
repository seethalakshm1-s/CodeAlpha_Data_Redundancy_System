from database import collection


def check_redundancy(record):

    # Check whether email already exists
    existing_email = collection.find_one({
        "email": record["email"]
    })

    if existing_email:
        return True

    # Check whether phone already exists
    existing_phone = collection.find_one({
        "phone": record["phone"]
    })

    if existing_phone:
        return True

    return False