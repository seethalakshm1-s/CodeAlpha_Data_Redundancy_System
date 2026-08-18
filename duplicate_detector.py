def is_duplicate(collection, record):

    # Check duplicate ID
    if collection.find_one({"id": record["id"]}):
        return True

    # Check duplicate email
    if collection.find_one({"email": record["email"]}):
        return True

    # Check duplicate phone
    if collection.find_one({"phone": record["phone"]}):
        return True

    # Check duplicate complete record
    if collection.find_one({
        "name": record["name"],
        "address": record["address"]
    }):
        return True

    return False